"""Chat (v4.18.90): tras enviar un mensaje o un archivo desde la ventana grande del chat, la ventana se cierra y la
conversación sigue en la burbuja, como en el equipo de quien lo recibe.

La idea y el desarrollo de la aplicación Organizador Princess, incluidas sus pruebas, son de
Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

Uso: python test_chat_seguir_burbuja.py  (necesita Tkinter y pantalla; en Linux, con xvfb-run; si no hay, se
salta). Abre la ventana del chat y las burbujas de verdad, con el servidor del chat simulado (sin red):
1. Un mensaje de texto en un grupo: se cierra la ventana, se abre la burbuja del grupo y el mensaje sale una vez
   (también cuando llega su eco del servidor), al final del historial.
2. Una conversación nueva con una persona (todavía sin canal): la burbuja es la del privado con ella.
3. Un archivo: la ventana se cierra cuando se ha enviado, con lo que hubiera a medio escribir en la burbuja.
4. Un error del archivo con la ventana ya cerrada no se pierde (sale un aviso).
5. Con "chat_seguir_en_burbuja": false en config.json, la ventana no se cierra.
6. Un mensaje que llega mientras la burbuja carga el historial sale después del historial, no encima.
"""
import os
import sys
import threading
import time
import types
from unittest import mock

RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(RAIZ, "app"))

fallos = []


def ok(nombre, cond, det=""):
    print(("OK    " if cond else "FALLO ") + nombre + ("" if cond else f"  → {det}"))
    if not cond:
        fallos.append(nombre)


try:
    import tkinter as tk
    import ttkbootstrap as ttk
    app = ttk.Window()
    app.withdraw()
except Exception as exc:  # noqa: BLE001 — sin Tkinter o sin pantalla
    print(f"Sin Tkinter o sin pantalla ({exc}): se salta la prueba de la burbuja.")
    sys.exit(0)

import services.chat_client as cc        # noqa: E402
import ui.chat_bubbles as chat_bubbles   # noqa: E402
import ui.chat_popup as chat_popup       # noqa: E402
import ui.ventana_chat as ventana_chat   # noqa: E402

# ── Lo que se pinta en cada burbuja (texto y si es propio) ───────────────────
PINTADO = {}
_agregar_original = chat_bubbles.BubbleList.agregar_burbuja


def _agregar(self, texto, hora, propio, *a, **k):
    PINTADO.setdefault(id(self), []).append((texto, propio))
    return _agregar_original(self, texto, hora, propio, *a, **k)


chat_bubbles.BubbleList.agregar_burbuja = _agregar


def textos_de_burbuja(canal_id):
    """Textos pintados en la burbuja de ese canal (la BubbleList que cuelga de su ventana)."""
    info = chat_popup._POPUPS.get(canal_id)
    if not info:
        return None
    pila = [info["win"]]
    while pila:
        w = pila.pop()
        if isinstance(w, chat_bubbles.BubbleList):
            return [t for t, _p in PINTADO.get(id(w), [])]
        pila.extend(w.winfo_children())
    return None


# ── Servidor del chat simulado ────────────────────────────────────────────────
HISTORIAL = {
    "grp:1": [{"id": 1, "canal_id": "grp:1", "remitente": "beto", "contenido": "buenos días", "tipo": "texto",
               "creado_en": "2026-12-16T08:00:00+00:00", "adjunto": None}],
    "dm:ana:carla": [],
}
RETRASO_HISTORIAL = {"s": 0.0}


def _get_rest(path, params=None, _reintentado=False):
    if path == "/api/chat/canales":
        return {"canales": [
            {"canal_id": "general", "tipo": "general", "no_leidos": 0},
            {"canal_id": "grp:1", "tipo": "grupo", "nombre": "Compras", "participantes": ["beto"], "no_leidos": 0},
        ]}
    if path == "/api/chat/mensajes":
        time.sleep(RETRASO_HISTORIAL["s"])
        cid = (params or {}).get("canal_id")
        if not cid and (params or {}).get("destinatario"):
            cid = chat_popup.canal_privado("ana", params["destinatario"])
        return {"canal_id": cid, "mensajes": [dict(m) for m in HISTORIAL.get(cid, [])]}
    if path == "/api/chat/usuarios":
        return {"usuarios": [{"username": "beto", "nombre": "Beto"}, {"username": "carla", "nombre": "Carla"}]}
    return {}


cliente = cc.ChatClient()
cliente.username, cliente.nombre, cliente._logged_in = "ana", "Ana", True
cliente._sio = mock.MagicMock(connected=True)
cliente._get_rest = _get_rest
cliente.login = lambda *a, **k: True
cliente.conectar = lambda *a, **k: None
cliente.refrescar_mapa_nombres = lambda: None
cliente.descargar_bytes = lambda url: b""       # miniaturas: sin red
RESULTADO_ARCHIVO = {"r": None}
cliente.enviar_archivo = lambda ruta, canal_id=None, destinatario=None: (time.sleep(0.2), RESULTADO_ARCHIVO["r"])[1]

for mod in (cc, chat_popup, ventana_chat):
    mod.get_chat_client = lambda: cliente
cc.get_bridge_credentials = lambda *a: ("ana", "clave")

ctx = types.SimpleNamespace(app=app, config={}, apply_icon=lambda w: None)
errores_mostrados = []
ventana_chat.messagebox.showerror = lambda *a, **k: errores_mostrados.append(a)


def bombear(segundos=0.6, hasta=None):
    """Deja correr el bucle de Tk (los hilos del chat vuelven a él con after) hasta `segundos` o hasta que se
    cumpla `hasta`. Es un generador: se usa con «yield from» dentro de los pasos."""
    fin = time.time() + segundos
    while time.time() < fin:
        if hasta and hasta():
            return True
        yield 0.03
    return bool(hasta and hasta())


def widgets(raiz, clase):
    pila, encontrados = [raiz], []
    while pila:
        w = pila.pop()
        if isinstance(w, clase):
            encontrados.append(w)
        pila.extend(w.winfo_children())
    return encontrados


def abrir_ventana():
    ventana_chat._ventana_chat(ctx)
    win = ventana_chat._VENTANA_ACTUAL
    yield from bombear(1.0)
    entrada = next(e for e in widgets(win, tk.Entry) if e.bind("<Return>"))
    lista = widgets(win, ttk.Treeview)[0]
    return win, entrada, lista


def elegir_fila(lista, texto):
    for item in lista.get_children():
        if texto in lista.item(item, "text"):
            lista.selection_set(item)
            lista.event_generate("<<TreeviewSelect>>")
            yield from bombear(0.8)
            return True
    return False


def pulsar_enviar(win):
    next(b for b in widgets(win, ttk.Button) if str(b.cget("text")) == "Enviar").invoke()


def eco(canal_id, contenido, mid):
    """El servidor reenvía el mensaje a todos, también a quien lo envió (como poll_chat de main_agenda)."""
    m = {"id": mid, "canal_id": canal_id, "remitente": "ana", "contenido": contenido, "tipo": "texto",
         "creado_en": "2026-12-16T09:00:00+00:00", "adjunto": None}
    chat_popup.procesar_evento({"tipo": cc.EVT_NUEVO_MENSAJE, "mensaje": m})


def cerrar_burbujas():
    for info in list(chat_popup._POPUPS.values()):
        if info["win"].winfo_exists():
            info["win"].destroy()
    chat_popup._POPUPS.clear()
    yield from bombear(0.2)


def pasos():
    # 1) Mensaje de texto en un grupo
    win, entrada, lista = yield from abrir_ventana()
    ok("la ventana del chat se abre", win is not None and win.winfo_exists())
    ok("la lista trae el grupo", (yield from elegir_fila(lista, "Compras")))
    entrada.insert(0, "¿Pedimos ya?")
    pulsar_enviar(win)
    yield from bombear(1.0, hasta=lambda: textos_de_burbuja("grp:1") == ["buenos días", "¿Pedimos ya?"])
    ok("se envió el mensaje al grupo", cliente._sio.emit.call_args.args == (
        "enviar_mensaje", {"contenido": "¿Pedimos ya?", "canal_id": "grp:1"}), cliente._sio.emit.call_args)
    ok("la ventana grande se cierra", ventana_chat._VENTANA_ACTUAL is None and not win.winfo_exists())
    ok("se abre la burbuja del grupo", "grp:1" in chat_popup._POPUPS)
    ok("la burbuja: historial y, debajo, el mensaje enviado", textos_de_burbuja("grp:1") == ["buenos días", "¿Pedimos ya?"],
       textos_de_burbuja("grp:1"))
    eco("grp:1", "¿Pedimos ya?", 2)
    yield from bombear(0.3)
    ok("el eco del servidor no lo repite", textos_de_burbuja("grp:1") == ["buenos días", "¿Pedimos ya?"],
       textos_de_burbuja("grp:1"))
    yield from cerrar_burbujas()

    # 2) Conversación nueva con una persona (sin canal todavía)
    win, entrada, lista = yield from abrir_ventana()
    RETRASO_HISTORIAL["s"] = 1.0             # se escribe antes de que el servidor diga cuál es su canal
    # «Nueva conversación» abre un diálogo; aquí se elige directamente a Carla (canal None y su usuario)
    boton = next(b for b in widgets(win, ttk.Button) if "Nueva conversación" in str(b.cget("text")))
    _original = ventana_chat._abrir_nueva_conversacion
    ventana_chat._abrir_nueva_conversacion = lambda c, p, x, cb: cb(None, "carla", "Carla")
    boton.invoke()
    ventana_chat._abrir_nueva_conversacion = _original
    entrada.insert(0, "Hola Carla")
    pulsar_enviar(win)
    yield from bombear(2.0, hasta=lambda: textos_de_burbuja("dm:ana:carla") == ["Hola Carla"])
    RETRASO_HISTORIAL["s"] = 0.0
    envios = [c.args[1] for c in cliente._sio.emit.call_args_list if c.args[0] == "enviar_mensaje"]
    ok("conversación nueva: se envía a la persona", envios[-1] == {"contenido": "Hola Carla", "destinatario": "carla"},
       envios[-1])
    ok("conversación nueva: burbuja del privado con ella", "dm:ana:carla" in chat_popup._POPUPS, list(chat_popup._POPUPS))
    ok("conversación nueva: el mensaje sale una vez", textos_de_burbuja("dm:ana:carla") == ["Hola Carla"],
       textos_de_burbuja("dm:ana:carla"))
    # Si la persona está desactivada, el error vuelve a la burbuja (sin canal en el error, solo el usuario)
    chat_popup.messagebox.showinfo = lambda *a, **k: None
    chat_popup.procesar_evento({"tipo": cc.EVT_ERROR, "codigo": cc.DESTINO_DESACTIVADO, "usuario": "carla",
                                "canal_id": None, "mensaje": "Carla está desactivada"})
    yield from bombear(0.5)
    caja = next(e for e in widgets(chat_popup._POPUPS["dm:ana:carla"]["win"], tk.Entry) if e.bind("<Return>"))
    ok("si no se pudo enviar, el texto vuelve a la caja de la burbuja", caja.get() == "Hola Carla", caja.get())
    yield from cerrar_burbujas()

    # 3) Archivo, con algo a medio escribir
    win, entrada, lista = yield from abrir_ventana()
    yield from elegir_fila(lista, "Compras")
    RESULTADO_ARCHIVO["r"] = {"ok": True, "mensaje": {"id": 3, "canal_id": "grp:1", "remitente": "ana", "contenido": "",
                                                      "tipo": "imagen", "creado_en": "2026-12-16T09:01:00+00:00",
                                                      "adjunto": {"url": "https://x.supabase.co/a.png",
                                                                  "nombre_archivo": "foto.png"}}}
    entrada.insert(0, "y esto")
    # Se pulsa 📎 con un archivo elegido
    with mock.patch.object(ventana_chat.filedialog, "askopenfilename", return_value=os.path.join(RAIZ, "README.md")):
        boton_adj = next(b for b in widgets(win, ttk.Button) if str(b.cget("text")).strip() == "📎")
        boton_adj.invoke()
        yield from bombear(0.1)
        ok("mientras se sube el archivo la ventana sigue abierta", win.winfo_exists())
        yield from bombear(1.5, hasta=lambda: not win.winfo_exists())
    ok("archivo enviado: la ventana se cierra", not win.winfo_exists())
    ok("archivo enviado: burbuja del grupo abierta", "grp:1" in chat_popup._POPUPS)
    caja = next(e for e in widgets(chat_popup._POPUPS["grp:1"]["win"], tk.Entry) if e.bind("<Return>"))
    ok("lo que estaba a medio escribir pasa a la burbuja", caja.get() == "y esto", caja.get())
    yield from cerrar_burbujas()

    # 4) Error del archivo con la ventana ya cerrada
    win, entrada, lista = yield from abrir_ventana()
    yield from elegir_fila(lista, "Compras")
    RESULTADO_ARCHIVO["r"] = {"error": "El archivo pesa demasiado"}
    with mock.patch.object(ventana_chat.filedialog, "askopenfilename", return_value=os.path.join(RAIZ, "README.md")):
        next(b for b in widgets(win, ttk.Button) if str(b.cget("text")).strip() == "📎").invoke()
        win.destroy()                    # la ventana se cierra antes de que termine (otro archivo, o a mano)
        ventana_chat._VENTANA_ACTUAL = None
        yield from bombear(1.0, hasta=lambda: errores_mostrados)
    ok("el error del archivo se avisa aunque la ventana ya no esté", errores_mostrados
       and "pesa demasiado" in str(errores_mostrados[-1]), errores_mostrados)
    yield from cerrar_burbujas()

    # 5) Desactivado en config.json
    ctx.config["chat_seguir_en_burbuja"] = False
    win, entrada, lista = yield from abrir_ventana()
    yield from elegir_fila(lista, "Compras")
    entrada.insert(0, "sin burbuja")
    pulsar_enviar(win)
    yield from bombear(0.5)
    ok("con chat_seguir_en_burbuja = false la ventana sigue abierta", win.winfo_exists() and not chat_popup._POPUPS)
    win.destroy()
    ventana_chat._VENTANA_ACTUAL = None
    ctx.config["chat_seguir_en_burbuja"] = True

    # 6) Un mensaje que llega mientras la burbuja carga el historial sale debajo
    RETRASO_HISTORIAL["s"] = 0.6
    nuevo = {"id": 9, "canal_id": "grp:1", "remitente": "beto", "contenido": "¿alguien?", "tipo": "texto",
             "creado_en": "2026-12-16T09:05:00+00:00", "adjunto": None}
    chat_popup.mostrar_popup_chat(ctx, "grp:1", "Beto  (grupo)", mensaje_inicial=dict(nuevo, id=8, contenido="hola"))
    chat_popup.procesar_evento({"tipo": cc.EVT_NUEVO_MENSAJE, "mensaje": nuevo})
    yield from bombear(1.5, hasta=lambda: len(textos_de_burbuja("grp:1") or []) >= 3)
    ok("lo que llega durante la carga, después del historial",
       textos_de_burbuja("grp:1") == ["buenos días", "hola", "¿alguien?"], textos_de_burbuja("grp:1"))
    RETRASO_HISTORIAL["s"] = 0.0
    yield from cerrar_burbujas()



def _avanzar(gen):
    try:
        espera = next(gen)
    except StopIteration:
        app.quit()
        return
    except Exception:  # noqa: BLE001
        import traceback
        traceback.print_exc()
        fallos.append("excepción en la prueba")
        app.quit()
        return
    app.after(int(espera * 1000), _avanzar, gen)


app.after(0, _avanzar, pasos())
app.mainloop()

print()
print("Todas las comprobaciones OK" if not fallos else f"{len(fallos)} fallo(s): {fallos}")
sys.stdout.flush()
os._exit(1 if fallos else 0)
