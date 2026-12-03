"""
services/cierre_diario.py — (v4.18.84) Cierre automático del Organizador cada día a las 22:00 con un aviso para
reiniciar el equipo.

La idea y el desarrollo de la aplicación Organizador Princess, incluidas sus pruebas, son de
Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

Petición de Víctor (3 dic 2026): «que el Organizador de escritorio se cierre solo todos los días a las 22:00, pero
que primero lance un mensaje bonito que quede en la pantalla sobre cualquier otra aplicación indicando que debería
reiniciar el equipo, con una explicación técnica de control y verificación del buen funcionamiento del sistema.
Este mensaje se deberá quedar en la pantalla después de cerrarse el Organizador».

Cómo funciona:
  - El Organizador mira cada 30 s si ha llegado la hora (`Vigilante.revisar`). A las 22:00 abre el aviso como un
    proceso aparte (el mismo programa con `--aviso-reinicio`, ver main_agenda.py y ui/aviso_reinicio.py), para que
    siga en pantalla cuando el Organizador ya se ha cerrado, y se cierra como con la ✕ (guarda la agenda).
  - Solo cierra si estaba abierto a esa hora. Si alguien lo abre después de las 22:00, sigue abierto hasta las
    22:00 del día siguiente.
  - Si el equipo estaba suspendido a las 22:00 y se despierta hasta 2 horas después, se cierra al despertar; si
    se despierta más tarde (por ejemplo, a la mañana siguiente), no se cierra y espera a las 22:00 de ese día.
  - Ajuste opcional en config.json de cada equipo: «cierre_diario»: {"activo": false} para desactivarlo, o
    {"hora": "21:30"} para otra hora. Por defecto, activo a las 22:00.
  - El texto del aviso explica para qué sirve reiniciar con motivos reales (no se inventa ninguna comprobación
    que no se haga).

Sin tkinter: la ventana del aviso está en ui/aviso_reinicio.py. Pruebas en test_cierre_diario.py.
"""
import logging
import os
import subprocess
import sys
from datetime import datetime, timedelta

ARG_AVISO = "--aviso-reinicio"
HORA_POR_DEFECTO = "22:00"
MARGEN_TRAS_SUSPENSION = timedelta(hours=2)
INTERVALO_MS = 30 * 1000

log = logging.getLogger("cierre_diario")

# ── Texto del aviso ────────────────────────────────────────────────────────────────────────────────────
TITULO = "Fin de la jornada: reinicia el equipo"
MOTIVOS = [
    ("🧠", "Memoria y recursos",
     "Windows y los programas acumulan memoria ocupada, archivos temporales y procesos en segundo plano a lo "
     "largo del día. Reiniciar los libera por completo y el equipo arranca mañana con todos sus recursos."),
    ("🛡️", "Actualizaciones de seguridad",
     "Muchas actualizaciones de Windows y del antivirus se descargan durante el día pero solo se aplican al "
     "reiniciar. Hasta entonces, el equipo sigue con la versión anterior."),
    ("🔌", "Conexiones y sesiones",
     "Se cierran las conexiones de red, las unidades compartidas y las sesiones con Control de Pedidos y el chat "
     "que llevan todo el día abiertas. Mañana se abren de nuevo, limpias."),
    ("✅", "Arranque comprobado",
     "Al volver a abrirse, el Organizador busca si hay una versión nueva, sincroniza tu agenda con tu usuario de "
     "Control de Pedidos y se conecta otra vez al chat y a los avisos de tus pedidos."),
]
PIE = "Mantenimiento diario recomendado por el Departamento de Central de Compras."


def subtitulo(hora_txt: str) -> str:
    return (f"El Organizador Princess se ha cerrado automáticamente a las {hora_txt} después de guardar tu agenda. "
            "Antes de irte, reinicia el equipo para que mañana empiece en buen estado.")


# ── Ajustes y hora ─────────────────────────────────────────────────────────────────────────────────────
def _hora(texto):
    """«22:00» → (22, 0). Lanza ValueError si no es una hora válida."""
    h, m = str(texto).strip().split(":")
    h, m = int(h), int(m)
    if not (0 <= h <= 23 and 0 <= m <= 59):
        raise ValueError(texto)
    return h, m


def ajustes(config):
    """(activo, (hora, minuto)) según config.json → «cierre_diario». Si algo no vale, lo de por defecto."""
    cfg = (config or {}).get("cierre_diario") if isinstance(config, dict) else None
    cfg = cfg if isinstance(cfg, dict) else {}
    activo = cfg.get("activo", True) is not False
    try:
        hora = _hora(cfg.get("hora", HORA_POR_DEFECTO))
    except (ValueError, TypeError):
        hora = _hora(HORA_POR_DEFECTO)
    return activo, hora


def texto_hora(hora) -> str:
    return f"{hora[0]:02d}:{hora[1]:02d}"


def proximo_cierre(ahora: datetime, hora) -> datetime:
    """La próxima vez que toca cerrar, siempre DESPUÉS de `ahora` (si ya pasó hoy, mañana)."""
    objetivo = ahora.replace(hour=hora[0], minute=hora[1], second=0, microsecond=0)
    if objetivo <= ahora:
        objetivo += timedelta(days=1)
    return objetivo


class Vigilante:
    """Decide cuándo cerrar. `revisar(ahora)` devuelve True una sola vez, cuando toca."""

    def __init__(self, ahora: datetime, hora, margen=MARGEN_TRAS_SUSPENSION):
        self.hora, self.margen = hora, margen
        self.objetivo = proximo_cierre(ahora, hora)

    def revisar(self, ahora: datetime) -> bool:
        if ahora < self.objetivo:
            return False
        if ahora - self.objetivo < self.margen:
            self.objetivo = proximo_cierre(ahora, self.hora)
            return True
        # Se pasó hace mucho (equipo suspendido toda la noche): no se cierra, espera a la próxima.
        log.info("Cierre de las %s no hecho: el equipo estaba suspendido (son las %s)",
                 texto_hora(self.hora), ahora.strftime("%H:%M"))
        self.objetivo = proximo_cierre(ahora, self.hora)
        return False


# ── Abrir el aviso como proceso aparte ─────────────────────────────────────────────────────────────────
def es_aviso(argv=None) -> bool:
    return ARG_AVISO in (sys.argv[1:] if argv is None else argv)


def hora_del_aviso(argv=None) -> str:
    """La hora que se pasó al aviso («--aviso-reinicio 22:00»), o la de por defecto."""
    argv = sys.argv[1:] if argv is None else argv
    try:
        texto = argv[argv.index(ARG_AVISO) + 1]
        return texto_hora(_hora(texto))
    except (ValueError, IndexError):
        return HORA_POR_DEFECTO


def orden_aviso(hora_txt=HORA_POR_DEFECTO, frozen=None, ejecutable=None, script=None):
    from services.reinicio_limpio import orden_relanzar
    return orden_relanzar(frozen=frozen, ejecutable=ejecutable, script=script) + [ARG_AVISO, hora_txt]


def lanzar_aviso(hora_txt=HORA_POR_DEFECTO, popen=subprocess.Popen) -> bool:
    """Abre el aviso como un proceso independiente (sigue abierto al cerrarse el Organizador). Nunca lanza."""
    try:
        from services.portatil import entorno_limpio
        orden = orden_aviso(hora_txt)
        flags = 0
        if sys.platform.startswith("win"):
            flags = getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
        popen(orden, cwd=os.path.dirname(os.path.abspath(orden[-3])), close_fds=True, creationflags=flags,
              env=entorno_limpio())
        return True
    except Exception as e:  # noqa: BLE001
        log.warning("No se pudo abrir el aviso de reinicio: %s", e)
        return False


def orden_reiniciar():
    """Reinicio de Windows con 60 s de margen (Windows avisa y se puede cancelar con «shutdown /a»)."""
    return ["shutdown", "/r", "/t", "60", "/c",
            "Reinicio diario del equipo solicitado desde el Organizador Princess. Guarda lo que tengas abierto."]
