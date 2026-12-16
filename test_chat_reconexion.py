"""Chat (v4.18.88): el Organizador vuelve a conectarse solo al chat y recupera lo que llegó mientras estaba cortado.

La idea y el desarrollo de la aplicación Organizador Princess, incluidas sus pruebas, son de
Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

Uso: python test_chat_reconexion.py  (en Windows o en cualquier sistema: si no hay Tkinter, se simula).
No sale a Internet: levanta en este equipo (127.0.0.1) un servidor de chat mínimo con python-socketio que, como el
de verdad, solo acepta sesiones del día («login_date» de hoy) y lo maneja: arranque sin servidor, reinicio del
servidor, mensaje enviado durante el corte, cambio de día (PC suspendido por la noche), día que cambia en el
servidor antes que en el PC y contraseña rechazada.
"""
import importlib.abc
import importlib.machinery
import json
import os
import socket
import sys
import threading
import time
from datetime import date, datetime, timedelta, timezone
from socketserver import ThreadingMixIn
from unittest import mock
from wsgiref.simple_server import WSGIRequestHandler, WSGIServer, make_server

RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(RAIZ, "app"))

try:
    import tkinter  # noqa: F401
except ImportError:
    class _Simulado(importlib.abc.MetaPathFinder, importlib.abc.Loader):
        def find_spec(self, name, path, target=None):
            if name.split(".")[0] in ("tkinter", "_tkinter", "ttkbootstrap"):
                return importlib.machinery.ModuleSpec(name, self, is_package=True)
        def create_module(self, spec):
            m = mock.MagicMock()
            m.__path__, m.__name__, m.__spec__ = [], spec.name, spec
            return m
        def exec_module(self, m):
            pass
    sys.meta_path.insert(0, _Simulado())

import socketio  # noqa: E402

import services.chat_client as cc  # noqa: E402

fallos = []


def ok(nombre, cond, det=""):
    print(("OK    " if cond else "FALLO ") + nombre + ("" if cond else f"  → {det}"))
    if not cond:
        fallos.append(nombre)


def esperar(cond, segundos=15.0):
    fin = time.time() + segundos
    while time.time() < fin:
        if cond():
            return True
        time.sleep(0.05)
    return cond()


class _ServidorHilos(ThreadingMixIn, WSGIServer):
    daemon_threads = True
    allow_reuse_address = True


class _Silencioso(WSGIRequestHandler):
    def log_message(self, *a):
        pass


class ChatDePrueba:
    """Lo mínimo del servicio del chat y de /api/bridge/login de Control Pedidos, en un solo servidor local."""

    def __init__(self, puerto):
        self.puerto = puerto
        self.dia = "D1"              # «login_date» que acepta el servidor (en el real, el día de hoy en Canarias)
        self.clave_buena = True
        self.logins = 0
        self.rechazos = 0
        self.mensajes = []           # mensajes del canal privado con «beto»
        self.httpd = None
        self.sio = None

    # ── HTTP ──
    def _wsgi(self, environ, start_response):
        ruta = environ.get("PATH_INFO", "")
        cookie = environ.get("HTTP_COOKIE", "")

        def responder(codigo, cuerpo, cabeceras=()):
            datos = json.dumps(cuerpo).encode()
            start_response(codigo, [("Content-Type", "application/json"), *cabeceras])
            return [datos]

        if ruta == "/api/bridge/login":
            self.logins += 1
            if not self.clave_buena:
                return responder("401 UNAUTHORIZED", {"ok": False, "error": "Usuario o contraseña incorrectos"})
            return responder("200 OK", {"ok": True, "username": "ana", "nombre": "Ana"},
                             [("Set-Cookie", f"sesion={self.dia}; Path=/")])
        if f"sesion={self.dia}" not in cookie:
            return responder("401 UNAUTHORIZED", {"error": "Tu sesión ha caducado"})
        if ruta == "/api/chat/canales":
            ult = self.mensajes[-1] if self.mensajes else None
            return responder("200 OK", {"canales": [
                {"canal_id": "general", "tipo": "general", "no_leidos": 0, "ultimo_mensaje": None},
                {"canal_id": "dm:ana:beto", "tipo": "privado", "otro_usuario": "beto",
                 "no_leidos": len(self.mensajes),
                 "ultimo_mensaje": ult and {k: ult[k] for k in ("contenido", "remitente", "creado_en")}}]})
        if ruta == "/api/chat/mensajes":
            return responder("200 OK", {"canal_id": "dm:ana:beto", "mensajes": list(self.mensajes)})
        return responder("200 OK", {"usuarios": []} if ruta == "/api/chat/usuarios" else {})

    # ── Socket.IO ──
    def arrancar(self):
        self.sio = socketio.Server(async_mode="threading", ping_interval=1, ping_timeout=1)

        @self.sio.event
        def connect(sid, environ, auth=None):
            if f"sesion={self.dia}" not in environ.get("HTTP_COOKIE", ""):
                self.rechazos += 1
                return False             # como chat/sockets.py con una sesión de otro día
            self.sio.enter_room(sid, "user:ana")

        app = socketio.WSGIApp(self.sio, self._wsgi)
        self.httpd = make_server("127.0.0.1", self.puerto, app, server_class=_ServidorHilos,
                                 handler_class=_Silencioso)
        threading.Thread(target=self.httpd.serve_forever, kwargs={"poll_interval": 0.1}, daemon=True).start()

    def cortar(self):
        for sid in list(self.sio.manager.get_participants("/", "user:ana")):
            self.sio.disconnect(sid[0] if isinstance(sid, tuple) else sid)

    def parar(self, brusco=False):
        if not brusco:
            self.cortar()                # el servidor despide a los clientes; si no, caída brusca de la red
        self.httpd.shutdown()
        self.httpd.server_close()

    def nuevo_mensaje(self, texto, emitir=True):
        m = {"id": 100 + len(self.mensajes), "canal_id": "dm:ana:beto", "remitente": "beto", "contenido": texto,
             "creado_en": datetime.now(timezone.utc).isoformat(), "tipo": "texto", "adjunto": None,
             "responde_a": None, "reenviado": False}
        self.mensajes.append(m)
        if emitir:
            self.sio.emit("nuevo_mensaje", m, to="user:ana")
        return m


def puerto_libre():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def eventos(cliente):
    sacados = []
    while not cliente.eventos.empty():
        sacados.append(cliente.eventos.get_nowait())
    return sacados


def main():
    puerto = puerto_libre()
    url = f"http://127.0.0.1:{puerto}"
    srv = ChatDePrueba(puerto)
    parches = [
        mock.patch.object(cc, "CONTROL_PEDIDOS_URL", url),
        mock.patch.object(cc, "CHAT_URL", url),
        mock.patch.object(cc, "TRANSPORTES", ["polling"]),     # wsgiref no admite websocket; el resto es igual
        mock.patch.object(cc, "REINTENTO_MIN_S", 0.2),
        mock.patch.object(cc, "REINTENTO_MAX_S", 0.5),
        mock.patch.object(cc, "VIGILANCIA_CONECTADO_S", 0.3),
        mock.patch.object(cc, "ESPERA_CONEXION_S", 5),
        mock.patch.object(cc, "get_bridge_credentials", lambda *_a: ("ana", "clave")),
        mock.patch.object(cc, "guardar_nombre_si_falta", lambda *_a: None),
    ]
    for p in parches:
        p.start()
    try:
        c = cc.ChatClient()

        # 1) El Organizador arranca sin servidor (PC sin red al encender): antes no se reintentaba nunca.
        c.iniciar_conexion_en_segundo_plano()
        time.sleep(1.0)
        ok("sin servidor no se conecta (y no se rinde)", not c.conectado and c._vigilante.is_alive())
        srv.arrancar()
        ok("en cuanto hay servidor, se conecta solo", esperar(lambda: c.conectado), c._fallos_conexion)
        eventos(c)

        # 2) Mensaje en tiempo real
        srv.nuevo_mensaje("hola en directo")
        ok("mensaje en tiempo real", esperar(lambda: any(
            e.get("tipo") == cc.EVT_NUEVO_MENSAJE for e in list(c.eventos.queue))))
        eventos(c)

        # 3) El servidor se reinicia (despliegue en Render) y durante el corte llega un mensaje: al volver se
        #    reconecta solo y el mensaje sale como nuevo (burbuja y sonido), una sola vez.
        srv.parar(brusco=True)
        ok("detecta el corte (caída brusca)", esperar(lambda: not c.conectado))
        perdido = srv.nuevo_mensaje("enviado durante el corte", emitir=False)
        time.sleep(0.5)
        srv.arrancar()
        ok("tras el reinicio del servidor se reconecta solo", esperar(lambda: c.conectado))
        ok("recupera el mensaje enviado durante el corte", esperar(lambda: any(
            e.get("tipo") == cc.EVT_NUEVO_MENSAJE and e["mensaje"]["id"] == perdido["id"]
            for e in list(c.eventos.queue))), [e.get("tipo") for e in list(c.eventos.queue)])
        time.sleep(0.5)
        evs = eventos(c)
        ids = [e["mensaje"]["id"] for e in evs if e.get("tipo") == cc.EVT_NUEVO_MENSAJE]
        ok("el mensaje recuperado sale una sola vez y no repite el ya visto", ids == [perdido["id"]], ids)
        ok("el recuperado va marcado", all(e.get("recuperado") for e in evs if e.get("tipo") == cc.EVT_NUEVO_MENSAJE))

        # 4) Cambio de día con el PC suspendido: la sesión de ayer ya no vale para el chat. Antes reintentaba
        #    siempre con la cookie de ayer y no volvía a conectar hasta reiniciar el Organizador.
        logins = srv.logins
        manana = date.today() + timedelta(days=1)

        class _Manana(date):
            @classmethod
            def today(cls):
                return manana
        srv.parar()
        ok("corte nocturno detectado", esperar(lambda: not c.conectado))
        srv.dia = "D2"
        with mock.patch.object(cc, "date", _Manana):
            srv.arrancar()
            ok("al día siguiente se reconecta solo", esperar(lambda: c.conectado))
            ok("con un login nuevo (cookie de hoy en el socket)", srv.logins > logins
               and "sesion=D2" in c._cabeceras_socket.get("Cookie", ""), (srv.logins, c._cabeceras_socket))
            time.sleep(0.6)
            ok("conectado, solo un login por día", srv.logins == logins + 1, (logins, srv.logins))
        eventos(c)

        # 5) El día cambia en el servidor antes que en el PC (relojes desajustados): el servidor rechaza la
        #    conexión y el Organizador entra de nuevo y se conecta, sin esperar a cambiar de día él.
        c._dia_sesion = date.today()     # para el PC sigue siendo el mismo día del último login
        rechazos, logins = srv.rechazos, srv.logins
        srv.dia = "D3"
        srv.cortar()                     # el servidor sigue en marcha: solo corta la conexión
        ok("el servidor rechaza la cookie anterior", esperar(lambda: srv.rechazos > rechazos),
           (srv.rechazos, rechazos))
        ok("tras el rechazo, login nuevo y conectado", esperar(lambda: c.conectado and srv.logins > logins
           and "sesion=D3" in c._cabeceras_socket.get("Cookie", "")), (srv.logins, logins, c._cabeceras_socket))
        eventos(c)

        # 6) Contraseña cambiada en Control Pedidos: no se insiste (8 fallos en 15 min bloquean la cuenta,
        #    también para las alertas de pedidos) hasta que se cambie en «Mi Usuario».
        srv.parar()
        ok("corte detectado (6)", esperar(lambda: not c.conectado))
        srv.dia = "D4"
        srv.clave_buena = False
        srv.arrancar()
        time.sleep(2.0)
        intentos = srv.logins
        time.sleep(2.0)
        ok("con la contraseña rechazada no se repiten los logins", srv.logins == intentos and not c.conectado,
           (intentos, srv.logins))
        srv.clave_buena = True
        with mock.patch.object(cc, "get_bridge_credentials", lambda *_a: ("ana", "nueva")):
            c._despertar.set()
            ok("con la contraseña nueva en «Mi Usuario», vuelve a conectar", esperar(lambda: c.conectado))
        srv.parar()
    finally:
        for p in parches:
            p.stop()

    print()
    print("Todo correcto." if not fallos else f"{len(fallos)} fallo(s): {fallos}")
    sys.stdout.flush()
    os._exit(1 if fallos else 0)          # los hilos de fondo del cliente no deben retener la salida


if __name__ == "__main__":
    main()
