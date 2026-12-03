"""(v4.18.84) Cierre diario a las 22:00 con aviso para reiniciar el equipo.

La idea y el desarrollo de la aplicación Organizador Princess, incluidas sus pruebas, son de
Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

Uso: python test_cierre_diario.py  (en cualquier sistema; sin Tkinter, la parte de la ventana se salta).
No cierra nada ni reinicia el equipo: los procesos se sustituyen por unos de prueba.
"""
import os
import sys
from datetime import datetime, timedelta

RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(RAIZ, "app"))
sys.path.insert(0, RAIZ)

from services import cierre_diario as cd  # noqa: E402

fallos = []


def ok(nombre, cond, det=""):
    print(("OK    " if cond else "FALLO ") + nombre + ("" if cond else f"  → {det}"))
    if not cond:
        fallos.append(nombre)


D = datetime(2026, 12, 3)

# 1. Ajustes de config.json
ok("por defecto, activo a las 22:00", cd.ajustes({}) == (True, (22, 0)))
ok("sin config, igual", cd.ajustes(None) == (True, (22, 0)))
ok("se puede desactivar en un equipo", cd.ajustes({"cierre_diario": {"activo": False}}) == (False, (22, 0)))
ok("y cambiar la hora", cd.ajustes({"cierre_diario": {"hora": "21:30"}}) == (True, (21, 30)))
ok("una hora mala vuelve a las 22:00", cd.ajustes({"cierre_diario": {"hora": "25:99"}}) == (True, (22, 0)))
ok("un ajuste con otra forma no rompe nada", cd.ajustes({"cierre_diario": "sí"}) == (True, (22, 0)))

# 2. Próximo cierre
ok("abierto por la mañana: a las 22:00 de hoy", cd.proximo_cierre(D.replace(hour=9), (22, 0)) == D.replace(hour=22))
ok("abierto a las 22:00 en punto o después: mañana",
   cd.proximo_cierre(D.replace(hour=22), (22, 0)) == D.replace(hour=22) + timedelta(days=1)
   and cd.proximo_cierre(D.replace(hour=23, minute=10), (22, 0)) == D.replace(hour=22) + timedelta(days=1))

# 3. Vigilante
v = cd.Vigilante(D.replace(hour=8, minute=30), (22, 0))
ok("durante el día no cierra", not v.revisar(D.replace(hour=21, minute=59, second=59)))
ok("a las 22:00 cierra", v.revisar(D.replace(hour=22, second=10)))
ok("y solo una vez", not v.revisar(D.replace(hour=22, minute=1)))
ok("el siguiente, mañana a las 22:00", v.objetivo == D.replace(hour=22) + timedelta(days=1))

v = cd.Vigilante(D.replace(hour=22, minute=30), (22, 0))
ok("abierto después de las 22:00: no se cierra esa noche", not v.revisar(D.replace(hour=23, minute=59)))
ok("sino al día siguiente", v.revisar(D.replace(hour=22) + timedelta(days=1, seconds=5)))

v = cd.Vigilante(D.replace(hour=18), (22, 0))
ok("equipo suspendido a las 22:00 y despierto a las 23:30: cierra al despertar", v.revisar(D.replace(hour=23, minute=30)))

v = cd.Vigilante(D.replace(hour=18), (22, 0))
ok("despierto a la mañana siguiente: NO cierra", not v.revisar(D.replace(hour=8) + timedelta(days=1)))
ok("y espera a las 22:00 de ese día", v.objetivo == D.replace(hour=22) + timedelta(days=1))

# 4. El aviso como proceso aparte
ok("se reconoce la orden del aviso", cd.es_aviso(["--aviso-reinicio", "22:00"]) and not cd.es_aviso(["abrir"]))
ok("lleva la hora", cd.hora_del_aviso(["--aviso-reinicio", "21:30"]) == "21:30")
ok("sin hora o con una mala, las 22:00",
   cd.hora_del_aviso(["--aviso-reinicio"]) == "22:00" and cd.hora_del_aviso(["--aviso-reinicio", "x"]) == "22:00")
ok("instalado o portátil: el mismo .exe con --aviso-reinicio",
   cd.orden_aviso("22:00", frozen=True, ejecutable=r"C:\P\OrganizadorPrincess.exe")
   == [r"C:\P\OrganizadorPrincess.exe", "--aviso-reinicio", "22:00"])
ok("desde el código: python main_agenda.py --aviso-reinicio",
   cd.orden_aviso("22:00", frozen=False, ejecutable="python", script="/x/main_agenda.py")
   == ["python", "/x/main_agenda.py", "--aviso-reinicio", "22:00"])

lanzados = []
os.environ["_PYI_ARCHIVE_FILE"] = "del-organizador-viejo"
ok("lanzar el aviso", cd.lanzar_aviso("22:00", popen=lambda orden, **k: lanzados.append((orden, k))) is True)
ok("con la hora y como proceso independiente", lanzados and lanzados[0][0][-2:] == ["--aviso-reinicio", "22:00"]
   and lanzados[0][1]["close_fds"] is True, lanzados)
ok("sin las variables internas de PyInstaller del Organizador (Failed to load Python DLL)",
   lanzados and "_PYI_ARCHIVE_FILE" not in lanzados[0][1]["env"]
   and lanzados[0][1]["env"].get("PYINSTALLER_RESET_ENVIRONMENT") == "1")


def _popen_roto(*_a, **_k):
    raise OSError("bloqueado")


ok("si no se puede abrir, no rompe el cierre", cd.lanzar_aviso("22:00", popen=_popen_roto) is False)
ok("reiniciar: Windows con 1 minuto de margen", cd.orden_reiniciar()[:4] == ["shutdown", "/r", "/t", "60"])

# 5. Texto del aviso: explica motivos reales
ok("el aviso dice la hora y que la agenda está guardada",
   "22:00" in cd.subtitulo("22:00") and "agenda" in cd.subtitulo("22:00"))
ok("cuatro motivos con título y explicación", len(cd.MOTIVOS) == 4 and all(len(m) == 3 and m[2] for m in cd.MOTIVOS))

# 6. main_agenda: el aviso va antes de todo y el cierre usa la ✕
main = open(os.path.join(RAIZ, "main_agenda.py"), encoding="utf-8").read()
i_aviso = main.find('if "--aviso-reinicio" in sys.argv[1:]:')
ok("la copia del aviso no carga nada más (va antes de la instancia única, la configuración y las conexiones)",
   0 <= i_aviso < main.find("asegurar_instancia_unica()") and i_aviso < main.find("import ttkbootstrap")
   and i_aviso < main.find("config = load_config()") and "sys.exit(0)" in main[i_aviso:i_aviso + 500])
i_cierre = main.find("_cierre_diario.Vigilante(")
ok("el cierre diario abre el aviso y se cierra como con la ✕ (guarda la agenda)",
   i_cierre > 0 and "_cierre_diario.lanzar_aviso(" in main[i_cierre:i_cierre + 900]
   and "app.after(800, _on_close_app)" in main[i_cierre:i_cierre + 900])
spec = open(os.path.join(RAIZ, "main.spec"), encoding="utf-8").read()
ok("los módulos nuevos están en main.spec", "'services.cierre_diario'" in spec and "'ui.aviso_reinicio'" in spec)

# 7. La ventana (solo si hay Tkinter y pantalla)
try:
    import tkinter as tk
    tk.Tk().destroy()
    hay_pantalla = True
except Exception:  # noqa: BLE001
    hay_pantalla = False
if hay_pantalla:
    import ui.aviso_reinicio as av
    visto = {"pedidas": []}
    _orig = tk.Tk.mainloop
    _orig_attr = tk.Tk.attributes

    def _attr(self, *args):
        if len(args) == 2:
            visto["pedidas"].append(args)
        return _orig_attr(self, *args)
    tk.Tk.attributes = _attr

    def _ml(self):
        self.update()
        visto["encima"] = ("-topmost", True) in visto["pedidas"]
        visto["titulo"] = self.title()
        textos = []

        def _recorrer(w):
            for h in w.winfo_children():
                try:
                    textos.append(h.cget("text"))
                except tk.TclError:
                    pass
                _recorrer(h)
        _recorrer(self)
        visto["textos"] = " ".join(str(t) for t in textos)
        self.destroy()
    tk.Tk.mainloop = _ml
    av.mostrar("22:00")
    tk.Tk.mainloop = _orig
    tk.Tk.attributes = _orig_attr
    ok("la ventana se pone por encima de las demás", visto.get("encima") is True, visto.get("pedidas"))
    ok("con el título, la hora y los botones", cd.TITULO in visto.get("textos", "") and "22:00" in visto["textos"]
       and "Reiniciar ahora" in visto["textos"] and "Entendido" in visto["textos"], visto.get("textos", "")[:200])
else:
    print("(sin pantalla: se omite la prueba de la ventana)")

print(f"\n{'Todas las comprobaciones OK.' if not fallos else str(len(fallos)) + ' fallo(s)'}")
sys.exit(1 if fallos else 0)
