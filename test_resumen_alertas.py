"""Ventana «Alertas de pedidos» (v4.18.86): todos los pedidos en alerta en una sola ventana.

La idea y el desarrollo de la aplicación Organizador Princess, incluidas sus pruebas, son de
Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

Uso: python test_resumen_alertas.py  (no se conecta a ningún servidor).
1. Textos sin Tk (utils/resumen_alertas.py): reconocer el resumen de Control Pedidos (v12.34.56), construirlo con
   las alertas de /api/bridge/alertas (causa por días o por fecha de entrega), pastillas, subtítulo y enlace.
2. El puente: un aviso con «datos» de resumen va a la ventana nueva; sin «datos», como siempre; varias alertas de
   /api/bridge/alertas a la vez salen en UNA ventana y una sola, como antes.
3. La ventana (ui/popup_resumen.py), si hay Tkinter y pantalla (en Linux, con xvfb-run): apartados en orden, una
   tarjeta por pedido, «Abrir ↗» abre ese pedido, «Entendido» y Escape la cierran, y no pasa del 80 % del alto.
"""
import os
import sys
from datetime import date, timedelta
from unittest import mock

RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(RAIZ, "app"))
sys.path.insert(0, RAIZ)

fallos = []


def ok(nombre, cond, det=""):
    print(("OK    " if cond else "FALLO ") + nombre + ("" if cond else f"  → {det}"))
    if not cond:
        fallos.append(nombre)


from utils import resumen_alertas as RA  # noqa: E402

# Resumen como lo manda Control Pedidos v12.34.56 (datos inventados)
DATOS = {
    "tipo": "resumen_alertas", "version": 1, "fecha": "2026-12-07",
    "totales": {"urgente": 2, "aviso": 1, "supervision": 1, "reclamados": 1},
    "secciones": [
        {"clave": "supervision", "icono": "👁", "titulo": "Supervisión · urgentes de otros hoteles", "elementos": [
            {"pedido_id": 9, "hotel": "LP", "hotel_nombre": "Hotel Uno", "pedido": "SAP 4500999",
             "proveedor": "Pan Caliente SL", "estado": "Enviado al proveedor", "causa": "40 días sin respuesta",
             "dias": 40, "nivel": "urgente", "reclamado": False}]},
        {"clave": "urgente", "icono": "🔴", "titulo": "Urgentes", "elementos": [
            {"pedido_id": 1, "hotel": "GC", "hotel_nombre": "Hotel Dos", "pedido": "SAP 4500111",
             "proveedor": "Frutas del Norte SL", "estado": "Enviado al proveedor", "causa": "30 días sin respuesta",
             "dias": 30, "nivel": "urgente", "reclamado": True},
            {"pedido_id": 3, "hotel": "TF", "hotel_nombre": "", "pedido": "SAP 4500333",
             "proveedor": "Carnes Isla SA", "estado": "Entrega parcial",
             "causa": "Entrega prevista 05/12/2026 superada hace 2 día(s)", "dias": 2, "nivel": "urgente",
             "reclamado": False}]},
        {"clave": "aviso", "icono": "🟡", "titulo": "Avisos", "elementos": [
            {"pedido_id": 2, "hotel": "GC", "hotel_nombre": "Hotel Dos", "pedido": "Nº 77",
             "proveedor": "Lácteos Sur SA", "estado": "Enviado al proveedor", "causa": "18 días sin respuesta",
             "dias": 18, "nivel": "aviso", "reclamado": False}]},
    ],
}

# ── 1. Textos ────────────────────────────────────────────────────────────────
print("Textos:")
ok("reconoce el resumen de Control Pedidos", RA.es_resumen(DATOS))
ok("…y no un aviso normal ni otro tipo", not RA.es_resumen(None) and not RA.es_resumen({"tipo": "otro"})
   and not RA.es_resumen({"tipo": "resumen_alertas"}))
ok("apartados en orden: urgentes, avisos, supervisión",
   [s["clave"] for s in RA.secciones_ordenadas(DATOS)] == ["urgente", "aviso", "supervision"])
ok("pastillas con los recuentos", RA.fichas_totales(DATOS) == [
    ("urgente", "2 urgentes"), ("aviso", "1 aviso"), ("supervision", "1 en supervisión"),
    ("reclamados", "1 reclamado hoy")], RA.fichas_totales(DATOS))
ok("subtítulo con cuántos pedidos y la fecha", RA.subtitulo(DATOS) == "4 pedidos necesitan atención · 07/12/2026",
   RA.subtitulo(DATOS))
ok("segunda línea de la tarjeta: hotel, pedido y estado",
   RA.linea_pedido(DATOS["secciones"][1]["elementos"][0]) == "🏨 GC · Hotel Dos   ·   📄 SAP 4500111   ·   Enviado al proveedor")
ok("enlace al pedido en Control Pedidos (a través del Worker)",
   RA.url_pedido(15) == "https://proxy.controlpedidosprincess-canarias.workers.dev/?pedido=15"
   and RA.url_pedido(None) == RA.URL_CONTROL_PEDIDOS)
ok("nivel urgente si hay urgentes o supervisión", RA.nivel(DATOS) == "urgente"
   and RA.nivel({"totales": {"aviso": 3}}) == "aviso")

hoy = date(2026, 12, 7)
alertas = [
    {"id": 11, "pedido_num": "4500011", "hotel_codigo": "gc", "hotel_nombre": "Hotel Dos", "estado": "ENVIADO AL PROVEEDOR",
     "proveedor_nombre": "Frutas del Norte SL", "dias_tramitacion": 26, "nivel_alerta": "urgente"},
    {"id": 12, "norden": 5, "hotel_codigo": "TF", "estado": "ENTREGA PARCIAL", "proveedor_nombre": None,
     "dias_tramitacion": 16, "nivel_alerta": "aviso"},
    {"id": 13, "pedido_num": "4500013", "hotel_codigo": "LP", "estado": "ENVIADO AL PROVEEDOR",
     "proveedor_nombre": "Carnes Isla SA", "dias_tramitacion": 10, "nivel_alerta": "urgente", "por_plazo": True,
     "fecha_entrega_prevista": "2026-12-04", "dias_exceso": 3},
    {"id": 14, "pedido_num": "4500014", "hotel_codigo": "LP", "estado": "ENVIADO AL PROVEEDOR",
     "proveedor_nombre": "Carnes Isla SA", "dias_tramitacion": 3, "nivel_alerta": "aviso", "por_plazo": True,
     "fecha_entrega_prevista": (date.today() + timedelta(days=2)).isoformat(), "dias_exceso": -2},
]
r = RA.desde_alertas(alertas, hoy)
ok("con /api/bridge/alertas: misma forma que el de Control Pedidos", RA.es_resumen(r) and r["fecha"] == "2026-12-07"
   and r["totales"] == {"urgente": 2, "aviso": 2, "supervision": 0, "reclamados": 0}, r["totales"])
urg = r["secciones"][0]["elementos"]
ok("cada alerta con hotel, identificador, proveedor y estado",
   urg[0]["hotel"] == "GC" and urg[0]["pedido"] == "SAP 4500011" and urg[0]["estado"] == "Enviado al proveedor"
   and r["secciones"][1]["elementos"][0]["pedido"] == "Nº 5"
   and r["secciones"][1]["elementos"][0]["proveedor"] == "Sin proveedor", r)
ok("causa por días sin respuesta", urg[0]["causa"] == "26 días sin respuesta", urg[0])
ok("causa por fecha de entrega superada", urg[1]["causa"] == "Entrega prevista 04/12/2026 superada hace 3 día(s)", urg[1])
ok("causa por fecha de entrega próxima", "faltan 2 días" in r["secciones"][1]["elementos"][1]["causa"],
   r["secciones"][1]["elementos"])

# ── 2. El puente ─────────────────────────────────────────────────────────────
print("Puente con Control Pedidos:")
import pedidos_agenda_bridge as bridge  # noqa: E402

p = bridge._popup_desde_push({"id": 1, "tipo": "alerta_auto", "titulo": "🔔 Alertas de pedidos · 🔴 2 urgentes",
                              "mensaje": "texto llano", "nivel": "urgente", "datos": DATOS})
ok("aviso con «datos» de resumen → ventana «Alertas de pedidos»", p.get("_resumen") is DATOS
   and p["titulo"].startswith("🔔 Alertas de pedidos") and p["_bridge_gestionado"], p)
p2 = bridge._popup_desde_push({"id": 2, "tipo": "techo", "titulo": "T", "mensaje": "M", "nivel": "aviso"})
ok("aviso sin «datos» → la ventana de siempre", "_resumen" not in p2 and p2["mensaje"] == "M", p2)


class _Sesion:
    def __init__(self, alertas):
        self._a = alertas

    def get_alertas_usuario(self):
        return {"alertas": self._a, "total_activas": len(self._a)}


def _sincronizar(lista):
    mostrados = []
    with mock.patch.object(bridge, "_session", _Sesion(lista)), \
            mock.patch.object(bridge, "_descartar_alertas_acumuladas", False):
        bridge._sincronizar_alertas({}, None, mostrados.append)
    return mostrados


m = _sincronizar(alertas)
ok("varias alertas a la vez → una sola ventana con todas", len(m) == 1 and RA.total_pedidos(m[0]["_resumen"]) == 4,
   [x.get("titulo") for x in m])
m1 = _sincronizar(alertas[:1])
ok("una sola alerta → la ventana de siempre", len(m1) == 1 and "_resumen" not in m1[0]
   and "SAP 4500011" in m1[0]["titulo"], m1)
with mock.patch.object(bridge, "_session", _Sesion(alertas)), \
        mock.patch.object(bridge, "_descartar_alertas_acumuladas", True):
    descartadas = []
    bridge._sincronizar_alertas({}, None, descartadas.append)
ok("las acumuladas con el Organizador cerrado se siguen descartando", descartadas == [], descartadas)

spec = open(os.path.join(RAIZ, "main.spec"), encoding="utf-8").read()
ok("main.spec incluye los módulos nuevos", "'ui.popup_resumen'" in spec and "'utils.resumen_alertas'" in spec)

# ── 3. La ventana ────────────────────────────────────────────────────────────
print("Ventana:")
try:
    import tkinter as tk
    raiz = tk.Tk()
    raiz.withdraw()
except Exception as exc:  # noqa: BLE001 — sin Tkinter o sin pantalla
    raiz = None
    print(f"(se salta la ventana: {exc.__class__.__name__})")

if raiz is not None:
    from ui import popup_resumen as PR
    cerrada, abiertos = [], []
    pop = PR.construir(DATOS, lambda: cerrada.append(True), padre=raiz, abrir_url=abiertos.append)
    pop.deiconify()
    pop.update()
    lista = pop._lista

    def _textos(w):
        out = []
        for h in w.winfo_children():
            try:
                out.append(h.cget("text"))
            except tk.TclError:
                pass
            out += _textos(h)
        return out

    textos = [t for t in _textos(pop) if isinstance(t, str)]
    secs = [t for t in _textos(lista) if isinstance(t, str) and t.strip().startswith(("🔴", "🟡", "👁"))]
    ok("apartados en orden en la ventana", [s.split()[0] for s in secs] == ["🔴", "🟡", "👁"], secs)
    ok("una tarjeta por pedido, con su proveedor y su causa",
       all(x in textos for x in ("Frutas del Norte SL", "Carnes Isla SA", "Lácteos Sur SA", "Pan Caliente SL"))
       and "⏳ 30 días sin respuesta" in textos, textos)
    ok("«📧 Reclamado hoy al proveedor» en lo reclamado",
       sum(1 for t in textos if "Reclamado hoy al proveedor" in t) == 1)
    ok("pastillas y título", "Alertas de pedidos" in textos and any("2 urgentes" in t for t in textos))
    enlaces = []

    def _buscar(w):
        for h in w.winfo_children():
            try:
                if h.cget("text") == "Abrir ↗":
                    enlaces.append(h)
            except tk.TclError:
                pass
            _buscar(h)
    _buscar(lista)
    ok("«Abrir ↗» en cada tarjeta", len(enlaces) == 4, len(enlaces))
    enlaces[0].event_generate("<Button-1>")
    ok("…y abre ese pedido en Control Pedidos", abiertos == [RA.url_pedido(1)], abiertos)
    ok("cabe en la pantalla (como mucho el 80 % del alto)", pop.winfo_height() <= int(pop.winfo_screenheight() * 0.8) + 2)
    pop.event_generate("<Escape>")
    ok("Escape la cierra (como «Entendido»)", cerrada == [True])
    pop.destroy()

    # Muchos pedidos: la lista se desplaza y el pie sigue a la vista
    muchos = RA.desde_alertas([dict(alertas[0], id=100 + i, pedido_num=str(4500100 + i)) for i in range(60)], hoy)
    pop2 = PR.construir(muchos, lambda: None, padre=raiz, abrir_url=lambda u: None)
    pop2.deiconify()
    pop2.update()
    ok("con 60 pedidos no pasa del 80 % del alto", pop2.winfo_height() <= int(pop2.winfo_screenheight() * 0.8) + 2,
       pop2.winfo_height())
    antes = pop2._canvas.yview()[0]
    pop2.event_generate("<Button-5>")
    pop2.update()
    ok("la rueda del ratón desplaza la lista", pop2._canvas.yview()[0] > antes, (antes, pop2._canvas.yview()))
    if os.environ.get("CAPTURA_RESUMEN"):
        from PIL import ImageGrab
        pop3 = PR.construir(DATOS, lambda: None, padre=raiz, abrir_url=lambda u: None)
        pop3.deiconify()
        pop3.update()
        pop3.after(300)
        pop3.update()
        x, y, w, h = pop3.winfo_rootx(), pop3.winfo_rooty(), pop3.winfo_width(), pop3.winfo_height()
        ImageGrab.grab(bbox=(x, y, x + w, y + h)).save(os.environ["CAPTURA_RESUMEN"])
        pop3.destroy()
    pop2.destroy()
    raiz.destroy()

if fallos:
    print(f"\n{len(fallos)} FALLO(S)")
    sys.exit(1)
print("\nTodas las comprobaciones OK")
