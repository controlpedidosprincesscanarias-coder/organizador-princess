"""
ui/ventana_chat.py  ·  v1.0  ·  © VAMA 2026
============================================
Ventana de chat interno entre usuarios de Control de Pedidos, visto desde
main_agenda. Lista de conversaciones (General + privados) a la izquierda,
mensajes a la derecha.

HILOS — igual que el resto de la app: los eventos del socket llegan en un
hilo de fondo (ver services/chat_client.py) y se drenan aquí con
ventana.after(...), nunca tocando widgets desde el hilo del socket.
"""

import os
import threading
import logging
import tempfile as _tempfile
import tkinter as tk
import tkinter.font as tkfont
import ttkbootstrap as ttk
from datetime import datetime
from tkinter import messagebox, filedialog

from services.chat_client import get_chat_client, cuenta_chat_configurada, nombre_adjunto_seguro, es_canal_avisos, EVT_CONECTADO, EVT_DESCONECTADO, \
    EVT_NUEVO_MENSAJE, EVT_ERROR, EVT_AVATAR, EVT_ELIMINADO, EVT_GRUPO, EVT_OCULTA, DESTINO_DESACTIVADO, DESTINO_NO_EXISTE
from services import voz
from ui import avatares, miniaturas, acciones_chat, grupo_info, vista_previa, sonidos_chat, chat_popup
from utils import enlaces
from ui.chat_bubbles import BubbleList, fecha_hora_local
from ui.emoticonos import abrir_panel, imagen as imagen_emoticono
from ui.chat_movil import abrir_chat_movil
from db.sqlite import filtrar_mensajes_limpiados

_VENTANA_ACTUAL = None  # evita abrir dos veces (instancia única de la ventana)
_CANAL_VISIBLE  = None  # canal_id que se está viendo AHORA en la ventana (o None si está cerrada)
_HANDLER        = None  # función que procesa un evento del chat mientras la ventana está abierta;
                         # la rellena poll_chat() en main_agenda.py, que es quien de verdad drena
                         # cliente.eventos desde que arranca el Organizador (v1.2) — así solo hay
                         # UN consumidor de la cola, nunca esta ventana y main_agenda.py a la vez.
_CERRAR         = None  # (v4.18.16) cierra la ventana y devuelve lo que se estaba escribiendo

# (v4.18.28) Tamaños de las fotos de perfil, en píxeles
_TAM_FOTO_LISTA    = 28
_ALTO_FILA         = 36
_TAM_FOTO_CABECERA = 34
_TAM_FOTO_BURBUJA  = 26


def cerrar_para_seguir_en_burbuja():
    """(v4.18.16, petición de Víctor) Cuando el otro contesta en la conversación que se está
    viendo, la conversación sigue en la burbuja flotante: se cierra esta ventana y se devuelve
    el texto que hubiera a medio escribir, para no perderlo. Devuelve None si no estaba abierta."""
    if _CERRAR is None:
        return None
    try:
        return _CERRAR()
    except Exception:  # noqa: BLE001
        logging.getLogger("chat").exception("No se pudo cerrar la ventana del chat")
        return None


def _ventana_chat(ctx):
    global _VENTANA_ACTUAL, _HANDLER, _CERRAR
    if _VENTANA_ACTUAL is not None and _VENTANA_ACTUAL.winfo_exists():
        _VENTANA_ACTUAL.lift()
        _VENTANA_ACTUAL.focus_force()
        return

    # (v4.18.42) Sin cuenta de Control de Pedidos el chat no puede entrar: se avisa y no se abre
    # (antes se abría vacía, sin conversaciones, y parecía que el chat no funcionaba).
    if not cuenta_chat_configurada():
        messagebox.showwarning(
            "Chat",
            "Para usar el chat necesitas tu cuenta de Control de Pedidos.\n\n"
            "Configúrala en Administración → Mi Usuario (usuario y contraseña de "
            "Control de Pedidos) y vuelve a abrir el chat.",
            parent=ctx.app)
        return

    cliente = get_chat_client()

    win = ttk.Toplevel(ctx.app)
    win.title("💬 Chat — Control de Pedidos")
    win.geometry("880x560")
    win.minsize(700, 460)
    ctx.apply_icon(win)
    _VENTANA_ACTUAL = win

    canal_actual = {"id": "general", "otro": None}

    # ── Layout: lista de conversaciones | mensajes ───────────────────────
    paned = ttk.Panedwindow(win, orient="horizontal")
    paned.pack(fill="both", expand=True, padx=8, pady=8)

    frm_lista = ttk.Frame(paned, padding=(0, 0, 6, 0))
    frm_chat  = ttk.Frame(paned, padding=(6, 0, 0, 0))
    paned.add(frm_lista, weight=1)
    paned.add(frm_chat, weight=3)

    lbl_estado = ttk.Label(frm_lista, text="Conectando…", bootstyle="light")
    lbl_estado.pack(fill="x", pady=(0, 6))

    ttk.Label(frm_lista, text="Conversaciones", font=("-size", 10, "-weight", "bold")).pack(
        anchor="w")
    # (v4.18.28) Lista con la foto de cada persona o grupo (o sus iniciales en color)
    _estilo = ttk.Style()
    _estilo.configure("Conversaciones.Treeview", rowheight=_ALTO_FILA)
    lista = ttk.Treeview(frm_lista, show="tree", selectmode="browse", style="Conversaciones.Treeview")
    lista.column("#0", width=200, stretch=True)
    lista.pack(fill="both", expand=True, pady=(4, 6))
    _canales_por_indice = []  # paralelo a las filas de `lista`
    _imagenes_lista = []      # referencias de las fotos que se ven en la lista

    _BTN_NUEVA_TXT = "＋  Nueva conversación"
    ttk.Button(frm_lista, text=_BTN_NUEVA_TXT, bootstyle="info-outline",
               command=lambda: _abrir_nueva_conversacion(cliente, win, ctx,
                                                           lambda cid, otro, titulo=None:
                                                           _cambiar_canal(cid, otro, titulo))
               ).pack(fill="x")

    # ── Ancho del panel lateral medido de verdad, no adivinado a mano ──────
    # (2026-07-27) Un ancho fijo (en caracteres o en px) se queda corto en
    # cuanto aparece un nombre más largo del que se tuvo en cuenta al
    # elegirlo — y sobra espacio cuando los nombres son cortos. En vez de
    # eso, cada vez que se refresca la lista de conversaciones (conexión,
    # mensaje nuevo, alta de usuario) se mide en píxeles el texto más ancho
    # realmente presente (etiquetas de conversación + el botón "＋ Nueva
    # conversación", que casi siempre es el elemento más ancho del panel) y
    # se mueve el separador del Panedwindow a esa medida. Con un tope
    # máximo para que un nombre absurdamente largo no se coma media
    # ventana — a partir de ahí el usuario puede arrastrar el separador a
    # mano si de verdad lo necesita.
    _fuente_lista = tkfont.nametofont("TkDefaultFont")
    _fuente_boton = tkfont.nametofont("TkDefaultFont")

    def _ajustar_ancho_sidebar():
        etiquetas = [lista.item(i, "text") for i in lista.get_children()]
        ancho_px = max([_fuente_lista.measure(t) + _TAM_FOTO_LISTA + 14 for t in etiquetas] or [0])
        ancho_px = max(ancho_px, _fuente_boton.measure(_BTN_NUEVA_TXT))
        ancho_px += 40  # scrollbar/padding/margen interno de la lista y el Frame
        ancho_min = 150
        ancho_max = max(ancho_min, win.winfo_width() - 260)  # deja sitio a los mensajes
        ancho_px = max(ancho_min, min(ancho_px, ancho_max))
        try:
            paned.sashpos(0, ancho_px)
        except tk.TclError:
            pass  # la ventana puede no estar todavía mapeada la primera vez

    win.after(50, _ajustar_ancho_sidebar)

    # ── Panel de mensajes ─────────────────────────────────────────────────
    frm_titulo_chat = ttk.Frame(frm_chat)
    frm_titulo_chat.pack(fill="x")
    lbl_foto_chat = ttk.Label(frm_titulo_chat, image=avatares.imagen_general(win, _TAM_FOTO_CABECERA))
    lbl_foto_chat.pack(side="left", padx=(0, 8))
    lbl_titulo_chat = ttk.Label(frm_titulo_chat, text="General",
                                 font=("-size", 11, "-weight", "bold"))
    lbl_titulo_chat.pack(side="left", anchor="w")
    # (v4.18.64) En un chat privado, si la otra persona está desactivada o ya no existe en Control Pedidos
    lbl_estado_otro = ttk.Label(frm_titulo_chat, text="", foreground="#C0392B")
    lbl_estado_otro.pack(side="left", anchor="w", padx=(8, 0))
    _estado_por_canal = {}      # canal_id → "activo" | "desactivado" | "no_existe" (de obtener_canales)

    def _abrir_info_grupo(_e=None):
        """(v4.18.48) Pulsar la foto o el nombre de un grupo: sus integrantes y, si lo gestionas, añadir,
        quitar, renombrar o eliminar."""
        cid = canal_actual["id"]
        if not str(cid).startswith("grp:"):
            return

        def _renombrado(nombre):
            if nombre and canal_actual["id"] == cid:
                lbl_titulo_chat.configure(text=nombre)
            _refrescar_lista_canales()

        def _fuera():
            _cambiar_canal("general", None, "General")
        grupo_info.abrir(win, cliente, cid, al_cambiar=_renombrado, al_salir=_fuera)

    for _w in (lbl_foto_chat, lbl_titulo_chat):
        _w.bind("<Button-1>", _abrir_info_grupo)

    def _pintar_foto_cabecera():
        if not win.winfo_exists():
            return
        cid, otro = canal_actual["id"], canal_actual["otro"]
        titulo = lbl_titulo_chat.cget("text")
        if (not cid or cid == "general") and not otro:
            img = avatares.imagen_general(win, _TAM_FOTO_CABECERA)
        elif str(cid).startswith("grp:"):
            img = avatares.imagen_grupo(win, cliente.avatar_canal(cid), titulo, _TAM_FOTO_CABECERA,
                                        canal_id=cid, al_cargar=_pintar_foto_cabecera)
        else:
            img = avatares.imagen(win, cliente.avatar_canal(cid, otro), titulo, _TAM_FOTO_CABECERA,
                                  clave=otro, al_cargar=_pintar_foto_cabecera)
        lbl_foto_chat.configure(image=img)
        # (v4.18.48) En los grupos, la cabecera se puede pulsar (integrantes)
        es_grupo = str(cid).startswith("grp:")
        for _w in (lbl_foto_chat, lbl_titulo_chat):
            _w.configure(cursor="hand2" if es_grupo else "")

    def _vaciar_chat():
        # (v4.18.64, petición de Víctor) Vaciar en el servidor, solo para mí y en todos mis dispositivos (Organizador
        # y móvil, chat v1.7.0). Antes «Limpiar chat» solo dejaba de mostrar los mensajes en este equipo; esas marcas
        # antiguas se siguen respetando (filtrar_mensajes_limpiados en _cargar_historial).
        cid = canal_actual["id"]
        if not messagebox.askyesno(
                "Vaciar chat",
                "¿Vaciar esta conversación?\n\n"
                "Dejarás de ver los mensajes que hay ahora, aquí y en la app del móvil. "
                "Los demás participantes siguen viendo los suyos.",
                parent=win):
            return

        def _hilo():
            r = cliente.vaciar_chat(cid)
            win.after(0, lambda: _tras_ocultar(r, cid, eliminada=False))
        threading.Thread(target=_hilo, daemon=True, name="Chat-Vaciar").start()

    def _eliminar_chat(preguntar=True):
        """(v4.18.64) Eliminar un chat privado solo para mí: sale de la lista y solo vuelve si la otra persona
        escribe (chat v1.7.0)."""
        cid = canal_actual["id"]
        if not str(cid).startswith("dm:"):
            return
        if preguntar and not messagebox.askyesno(
                "Eliminar chat",
                f"¿Eliminar el chat con {lbl_titulo_chat.cget('text')}?\n\n"
                "Desaparecerá de tu lista, aquí y en la app del móvil, con todos sus mensajes. "
                "Solo volverá a salir si esa persona te escribe.",
                parent=win):
            return

        def _hilo():
            r = cliente.eliminar_chat(cid)
            win.after(0, lambda: _tras_ocultar(r, cid, eliminada=True))
        threading.Thread(target=_hilo, daemon=True, name="Chat-Eliminar").start()

    def _tras_ocultar(r, cid, eliminada):
        if not win.winfo_exists():
            return
        if not r.get("ok"):
            messagebox.showerror("Chat", r.get("error") or "No se pudo completar.", parent=win)
            return
        _aplicar_oculta(cid, eliminada)

    def _aplicar_oculta(cid, eliminada):
        """Lo vacío o eliminado (aquí o en otro dispositivo, evento conversacion_oculta)."""
        if cid == canal_actual["id"]:
            if eliminada:
                _cambiar_canal("general", None, "General")
                return
            msgs.limpiar()
            _ids_pintados.clear()
        _refrescar_lista_canales()

    # Menú ⋮ de la conversación, como en la app del móvil («Eliminar chat» solo en los privados)
    btn_menu_chat = ttk.Menubutton(frm_titulo_chat, text="⋮", bootstyle="info-outline")
    menu_chat = tk.Menu(btn_menu_chat, tearoff=0)
    btn_menu_chat.configure(menu=menu_chat)

    def _preparar_menu_chat():
        menu_chat.delete(0, "end")
        # (v4.18.76, petición de Víctor) Sonido propio de esta conversación (services/sonidos_chat.py)
        menu_chat.add_command(label="🔔 Sonido de este chat…", command=lambda: sonidos_chat.elegir_sonido_canal(
            ctx, win, canal_actual["id"], lbl_titulo_chat.cget("text")))
        menu_chat.add_separator()
        menu_chat.add_command(label="🧹 Vaciar chat", command=lambda: _vaciar_chat())
        if str(canal_actual["id"]).startswith("dm:"):
            menu_chat.add_command(label="🗑 Eliminar chat", command=lambda: _eliminar_chat())
    menu_chat.configure(postcommand=_preparar_menu_chat)
    btn_menu_chat.pack(side="right")

    # (v4.18.28) Fotos de perfil: la tuya y la del grupo abierto
    def _elegir_imagen(titulo):
        return filedialog.askopenfilename(
            parent=win, title=titulo,
            filetypes=[("Imágenes", "*.png *.jpg *.jpeg *.webp *.bmp *.gif"), ("Todos los archivos", "*.*")])

    def _cambiar_foto(canal_id=None, quitar=False):
        if quitar:
            que = "la foto del grupo" if canal_id else "tu foto"
            if not messagebox.askyesno("Fotos", f"¿Quitar {que}? Se verán las iniciales.", parent=win):
                return
            ruta = None
        else:
            ruta = _elegir_imagen("Elegir la foto del grupo" if canal_id else "Elegir tu foto")
            if not ruta:
                return
        lbl_estado.configure(text="⏳ Guardando la foto…", bootstyle="info")

        def _hilo():
            r = cliente.cambiar_avatar(ruta, canal_id=canal_id)
            def _fin():
                if not win.winfo_exists():
                    return
                if r.get("ok"):
                    lbl_estado.configure(text="🟢 Foto guardada" if ruta else "🟢 Foto quitada",
                                         bootstyle="success")
                    _pintar_foto_cabecera()
                    _refrescar_lista_canales()
                else:
                    lbl_estado.configure(text=f"🔴 {r.get('error', 'No se pudo guardar la foto')}",
                                         bootstyle="danger")
            win.after(0, _fin)
        threading.Thread(target=_hilo, daemon=True, name="Chat-Foto-Subir").start()

    btn_fotos = ttk.Menubutton(frm_titulo_chat, text="🖼 Fotos", bootstyle="info-outline")
    menu_fotos = tk.Menu(btn_fotos, tearoff=0)
    btn_fotos.configure(menu=menu_fotos)

    def _preparar_menu_fotos():
        menu_fotos.delete(0, "end")
        menu_fotos.add_command(label="Cambiar mi foto…", command=lambda: _cambiar_foto())
        if cliente.mi_foto:
            menu_fotos.add_command(label="Quitar mi foto", command=lambda: _cambiar_foto(quitar=True))
        cid = canal_actual["id"]
        if str(cid).startswith("grp:"):
            menu_fotos.add_separator()
            menu_fotos.add_command(label="Cambiar la foto del grupo…", command=lambda: _cambiar_foto(cid))
            if cliente.avatar_canal(cid):
                menu_fotos.add_command(label="Quitar la foto del grupo",
                                       command=lambda: _cambiar_foto(cid, quitar=True))
    menu_fotos.configure(postcommand=_preparar_menu_fotos)
    btn_fotos.pack(side="right", padx=(0, 6))
    # (v4.18.24) Enlace a la app Android: QR y pasos para instalarla
    ttk.Button(frm_titulo_chat, text="📱 Chat en el móvil", bootstyle="info-outline",
               command=lambda: abrir_chat_movil(win)).pack(side="right", padx=(0, 6))

    # Paleta a juego con ui/chat_popup.py, para que las burbujas se vean
    # igual en la ventana principal y en la ventana emergente flotante.
    _COLOR_PROPIO = "#1f8f63"
    _COLOR_AJENO  = "#3a4a63"
    _COLOR_META   = "#8fa3b8"

    # Fila de escribir/adjuntar/enviar — se empaqueta ANTES que el área de
    # mensajes y anclada a side="bottom" (2026-07-27, fix de layout): así
    # reserva siempre su hueco fijo desde abajo, y es la zona de mensajes
    # ajusta al espacio que quede, en vez de al revés. Con el orden antiguo
    # (mensajes primero, expand=True, y esta fila después con side="top"),
    # en ventanas justas de alto — pantalla pequeña, escalado de Windows al
    # 125-150% — el área de mensajes se comía todo el hueco disponible y
    # esta fila quedaba sin sitio y desaparecía del todo.
    frm_envio = ttk.Frame(frm_chat)
    frm_envio.pack(side="bottom", fill="x", pady=(6, 0))
    entry_msg = ttk.Entry(frm_envio)
    entry_msg.pack(side="left", fill="x", expand=True, padx=(0, 6))

    def _enviar(event=None):
        contenido = entry_msg.get().strip()
        if not contenido:
            return
        canal_envio = canal_actual["id"] if canal_actual["id"] != "general" else "general"
        citado = respondiendo["m"]          # (v4.18.46) responder citando
        cliente.enviar_mensaje(
            contenido,
            canal_id=canal_envio,
            destinatario=canal_actual["otro"] if canal_actual["id"] != "general" else None,
            responde_a=citado.get("id") if citado else None,
        )
        entry_msg.delete(0, "end")
        # Pintado optimista — no esperamos al eco del servidor para que se
        # sienta instantáneo; cuando llegue el eco con su id real (ver
        # _pintar_mensaje), se reconoce por contenido+canal en
        # _pendientes_propios y no se repinta (solo se le pone el menú completo).
        pendiente = {"canal_id": canal_envio, "contenido": contenido, "cv": None}
        _pendientes_propios.append(pendiente)
        cita = ({"id": citado["id"], "remitente": citado.get("remitente"),
                 "contenido": acciones_chat.texto_cita(citado)} if citado else None)
        pendiente["cv"] = _pintar_mensaje({
            "remitente": cliente.username, "contenido": contenido, "creado_en": "",
            "responde_a": cita}, propio=True)
        _cancelar_respuesta()
        # (v4.18.90) La conversación sigue en la burbuja, como en el equipo de quien lo recibe
        _seguir_en_burbuja(enviado={"contenido": contenido, "responde_a": cita})

    entry_msg.bind("<Return>", _enviar)

    def _enviar_rutas(rutas):
        """Envía uno o varios archivos al canal abierto (cada uno en su propio hilo)."""
        canal_envio = canal_actual["id"] if canal_actual["id"] != "general" else "general"
        destinatario = canal_actual["otro"] if canal_actual["id"] != "general" else None
        for ruta in rutas:
            def _hilo(ruta=ruta):
                resultado = cliente.enviar_archivo(ruta, canal_id=canal_envio, destinatario=destinatario)
                if "captura_chat_" in ruta and ruta.startswith(_tempfile.gettempdir()):
                    try: os.remove(ruta)       # temporal de una captura pegada
                    except OSError: pass
                # (v4.18.90) Con ctx.app: si la ventana ya se cerró para seguir en la burbuja (otro archivo de la
                # misma tanda terminó antes), win.after fallaría desde este hilo.
                ctx.app.after(0, lambda r=resultado: _archivo_enviado(r))
            threading.Thread(target=_hilo, daemon=True, name="Chat-EnviarArchivo").start()

    def _archivo_enviado(resultado):
        abierta = win.winfo_exists()
        if resultado.get("ok"):
            # Si la ventana ya se cerró, el archivo llega a la burbuja por el eco del servidor
            if abierta:
                _pintar_mensaje(resultado["mensaje"], propio=True)
                canal = (resultado.get("mensaje") or {}).get("canal_id")
                _seguir_en_burbuja(canal_id=canal, borrador=entry_msg.get())   # (v4.18.90)
            return
        error = resultado.get("error", "No se pudo enviar el archivo")
        if abierta:
            lbl_estado.configure(text=f"🔴 {error}", bootstyle="danger")
        else:
            messagebox.showerror("Chat", error, parent=ctx.app)

    def _seguir_en_burbuja(canal_id=None, enviado=None, borrador=""):
        """(v4.18.90) Tras enviar un mensaje o un archivo, la ventana grande se cierra y la conversación sigue en
        la burbuja, igual que en el equipo de quien lo recibe: la ventana grande queda para buscar contactos y
        empezar conversaciones. Se desactiva con "chat_seguir_en_burbuja": false en config.json."""
        if not ctx.config.get("chat_seguir_en_burbuja", True) or not win.winfo_exists():
            return
        cid = canal_id or canal_actual["id"]
        if not cid and canal_actual["otro"] and cliente.username:
            cid = chat_popup.canal_privado(cliente.username, canal_actual["otro"])   # conversación nueva
        if not cid or es_canal_avisos(cid):
            return
        titulo = lbl_titulo_chat.cget("text") or "General"
        if str(cid).startswith("grp:") and not titulo.endswith("  (grupo)"):
            titulo += "  (grupo)"       # como las burbujas que abre un mensaje recibido
        _on_cerrar()
        chat_popup.mostrar_popup_chat(ctx, cid, titulo, borrador=borrador, enviado=enviado)

    def _destino_texto():
        return "el chat General" if canal_actual["id"] == "general" else f"«{canal_actual['otro'] or 'esta conversación'}»"

    def _confirmar_y_enviar(rutas, etiquetas=None):
        """Arrastrar y pegar piden confirmación: un archivo soltado por error en una
        conversación no se puede deshacer."""
        _os = os
        rutas = [r for r in rutas if _os.path.isfile(r)]
        if not rutas:
            lbl_estado.configure(text="🔴 Solo se pueden enviar archivos, no carpetas", bootstyle="danger")
            return
        if len(rutas) > 5:
            messagebox.showwarning("Chat", "Se pueden enviar como máximo 5 archivos a la vez.", parent=win)
            return
        nombres = etiquetas or [_os.path.basename(r) for r in rutas]
        lista = "\n".join(f"  • {n}" for n in nombres)
        if messagebox.askyesno("Chat", f"¿Enviar a {_destino_texto()}?\n\n{lista}", parent=win):
            _enviar_rutas(rutas)
        else:
            for r in rutas:        # capturas pegadas: se borra el temporal si no se envía
                if r.startswith(_tempfile.gettempdir()) and "captura_chat_" in r:
                    try: _os.remove(r)
                    except OSError: pass

    def _adjuntar():
        ruta = filedialog.askopenfilename(
            parent=win,
            title="Elegir imagen o documento para enviar",
            filetypes=[
                ("Imágenes y documentos", "*.png *.jpg *.jpeg *.gif *.bmp *.webp "
                                           "*.pdf *.doc *.docx *.xls *.xlsx"),
                ("Todos los archivos", "*.*"),
            ],
        )
        if not ruta:
            return
        _enviar_rutas([ruta])

    def _pegar(event=None):
        """Ctrl+V: si el portapapeles trae una imagen (captura de pantalla) o archivos
        copiados en el Explorador, se ofrece enviarlos; si trae texto, pega como siempre."""
        try:
            from PIL import ImageGrab
            contenido = ImageGrab.grabclipboard()
        except Exception:
            return None                       # sin soporte → pegado normal de texto
        if contenido is None:
            return None
        if isinstance(contenido, (list, tuple)):
            _confirmar_y_enviar([str(r) for r in contenido])
            return "break"
        try:                                   # es una imagen
            _os = os
            nombre = "captura_chat_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"
            ruta = _os.path.join(_tempfile.gettempdir(), nombre)
            contenido.save(ruta, format="PNG")
            _confirmar_y_enviar([ruta], etiquetas=["Imagen del portapapeles"])
            return "break"
        except Exception as exc:
            logging.getLogger("chat").warning("No se pudo pegar la imagen del portapapeles: %s", exc)
            return None

    entry_msg.bind("<Control-v>", _pegar)
    entry_msg.bind("<Control-V>", _pegar)

    # (v4.18.18) Emoticonos y respuestas rápidas
    _img_emo = imagen_emoticono("😊", pequena=True)   # (v4.18.22) en color
    btn_emo = (ttk.Button(frm_envio, image=_img_emo, bootstyle="info-outline", padding=(10, 4)) if _img_emo is not None
               else ttk.Button(frm_envio, text="😊", bootstyle="info-outline", width=4))
    btn_emo.configure(command=lambda: abrir_panel(btn_emo, entry_msg))
    btn_emo.pack(side="left", padx=(0, 6))
    ttk.Button(frm_envio, text="📎", bootstyle="info-outline", width=4,
               command=_adjuntar).pack(side="left", padx=(0, 6), ipady=4, ipadx=2)
    ttk.Button(frm_envio, text="Enviar", bootstyle="success",
               command=_enviar).pack(side="left")

    def _click_adjunto(url, nombre_archivo):
        if voz.es_url_de_voz(url):          # (v4.18.70) mensaje de voz: escuchar / parar
            voz.pulsar(url, nombre_archivo, cliente.descargar_bytes,
                       despues=lambda ms, f: win.winfo_exists() and win.after(ms, f),
                       al_error=lambda t: messagebox.showerror("Chat", t, parent=win))
            return

        def _hilo():
            try:
                ruta = cliente.descargar_adjunto(url, nombre_archivo)
                cliente.abrir_archivo(ruta)
            except Exception as exc:
                logging.getLogger("chat").warning("No se pudo descargar/abrir el adjunto: %s", exc)
                # (v4.18.06) `exc` se pasa como argumento por defecto: Python
                # borra la variable del except al salir del bloque, y la
                # lambda, que se ejecuta después, daba NameError y el aviso
                # de error nunca llegaba a mostrarse.
                win.after(0, lambda e=exc: messagebox.showerror(
                    "Chat", f"No se pudo descargar «{nombre_archivo}»:\n{e}", parent=win))
        threading.Thread(target=_hilo, daemon=True, name="Chat-DescargarAdjunto").start()

    def _guardar_adjunto(url, nombre_archivo):
        """(v4.18.44) «Guardar como…»: el usuario elige dónde y con qué nombre."""
        destino = filedialog.asksaveasfilename(parent=win, title="Guardar adjunto",
                                               initialfile=nombre_adjunto_seguro(nombre_archivo))
        if not destino:
            return

        def _hilo():
            try:
                cliente.guardar_adjunto_como(url, destino)
            except Exception as exc:
                logging.getLogger("chat").warning("No se pudo guardar el adjunto: %s", exc)
                win.after(0, lambda e=exc: messagebox.showerror(
                    "Chat", f"No se pudo guardar «{nombre_archivo}»:\n{e}", parent=win))
        threading.Thread(target=_hilo, daemon=True, name="Chat-GuardarAdjunto").start()

    # Burbujas de verdad (rectángulos redondeados en Canvas), con hora
    # HH:MM y copia por clic derecho — ver ui/chat_bubbles.py. Comparte
    # implementación con la burbuja flotante (ui/chat_popup.py), así que
    # cualquier mejora futura de las burbujas se hace en un solo sitio.
    msgs = BubbleList(frm_chat, bg="#1e2530", color_propio=_COLOR_PROPIO,
                       color_ajeno=_COLOR_AJENO, color_texto="#f2f5f8",
                       color_meta=_COLOR_META, on_click_adjunto=_click_adjunto,
                       on_guardar_adjunto=_guardar_adjunto,
                       cargar_imagen=lambda url, listo: miniaturas.cargar(win, cliente, url, listo),
                       # (v4.18.74, chat v1.9.0) tarjeta de los enlaces de vídeo
                       cargar_tarjeta=lambda url, listo: vista_previa.cargar(win, cliente, url, listo))
    msgs.pack(fill="both", expand=True, pady=(4, 6))

    lbl_solo_avisos = ttk.Label(frm_chat, text="🔔  Aquí llegan los avisos de Control Pedidos (antes por Telegram). "
                                               "No se puede escribir en esta conversación.",
                                foreground=_COLOR_META, wraplength=520, justify="left")

    # (v4.18.46) Barra «↩ Respondiendo a …» encima de la caja de escribir (se quita con ✕ o al enviar)
    respondiendo = {"m": None}
    frm_resp = ttk.Frame(frm_chat)
    lbl_resp = ttk.Label(frm_resp, text="", foreground=_COLOR_META)
    lbl_resp.pack(side="left", fill="x", expand=True)

    def _cancelar_respuesta():
        respondiendo["m"] = None
        frm_resp.pack_forget()

    ttk.Button(frm_resp, text="✕", bootstyle="secondary-link", command=_cancelar_respuesta).pack(side="right")

    def _responder(m):
        respondiendo["m"] = m
        lbl_resp.configure(text=acciones_chat.resumen_barra(m, cliente))
        frm_resp.pack(side="bottom", fill="x", after=frm_envio, pady=(4, 0))
        entry_msg.focus_set()

    _ids_pintados = set()
    # Los mensajes propios se pintan al vuelo (optimista, ver _enviar) SIN
    # id porque el socket es "fire and forget" — no hay id real hasta que
    # llega el eco por EVT_NUEVO_MENSAJE. Antes, ese eco se volvía a pintar
    # aparte (mismo texto, sin deduplicar porque _ids_pintados solo mira
    # "id"), y el mensaje salía duplicado: una burbuja sin hora (la
    # optimista) y otra con hora (el eco). Al reabrir la ventana, el
    # historial ya no tiene la copia optimista — por eso solo quedaba la
    # buena. _pendientes_propios hace de puente: guarda qué contenidos
    # propios ya están pintados a la espera de su eco, para no repetirlos.
    _pendientes_propios = []

    def _pintar_mensaje(m, propio=None):
        mid = m.get("id")
        if propio is None:
            propio = (m.get("remitente") == cliente.username)
        if mid is not None:
            if mid in _ids_pintados:
                return
            if propio:
                contenido_m = m.get("contenido", "")
                canal_m = m.get("canal_id", canal_actual["id"])
                for i, pend in enumerate(_pendientes_propios):
                    if pend["canal_id"] == canal_m and pend["contenido"] == contenido_m:
                        del _pendientes_propios[i]
                        _ids_pintados.add(mid)
                        # (v4.18.46) ya tiene id: Responder, Reenviar y Eliminar en su menú
                        if pend.get("cv") is not None:
                            msgs.poner_acciones(pend["cv"], acciones_chat.acciones(
                                m, cliente, win, _responder, _recargar))
                        return  # ya está en pantalla desde el pintado optimista
            _ids_pintados.add(mid)
        quien = "Tú" if propio else cliente.nombre_de(m.get("remitente", ""))
        hora = fecha_hora_local(m)
        # (v4.18.28) En General y en los grupos, la foto de quien escribe junto a su burbuja
        foto = None
        cid = str(m.get("canal_id") or canal_actual["id"] or "")
        if not propio and (cid == "general" or cid.startswith("grp:")):
            remitente = m.get("remitente", "")
            foto = avatares.imagen(win, cliente.avatar_de(remitente), quien, _TAM_FOTO_BURBUJA,
                                   clave=remitente)
        if m.get("tipo") == "sistema":          # (v4.18.48) «👥 Ana ha añadido a Carla»
            return msgs.agregar_aviso(m.get("contenido", ""), hora)
        # (v4.18.46) Cita, «Reenviado», eliminado y el menú Responder / Reenviar / Eliminar
        extra = dict(acciones_chat.datos_burbuja(m, cliente),
                     acciones=acciones_chat.acciones(m, cliente, win, _responder, _recargar))
        adjunto = m.get("adjunto")
        if adjunto and voz.registrar(m):
            # (v4.18.70, chat v1.8.0) Mensaje de voz: un clic lo escucha (y otro lo para); no se abre como archivo
            return msgs.agregar_burbuja(voz.texto_burbuja(m), hora, propio, meta_nombre=quien, es_adjunto=True,
                                         adjunto_url=adjunto["url"], adjunto_nombre_archivo=adjunto["nombre_archivo"],
                                         foto=foto, **extra)
        if adjunto:
            # (v4.18.74) Un vídeo se abre al pulsarlo con el reproductor de Windows
            icono = "📷" if m.get("tipo") == "imagen" else ("🎬" if enlaces.es_video(m) else "📎")
            texto_adj = f"{icono}  {adjunto['nombre_archivo']}" + ("   ▶ clic para ver" if icono == "🎬" else "")
            return msgs.agregar_burbuja(texto_adj, hora, propio,
                                         meta_nombre=quien, es_adjunto=True,
                                         adjunto_url=adjunto["url"],
                                         adjunto_nombre_archivo=adjunto["nombre_archivo"], foto=foto,
                                         es_imagen=miniaturas.es_imagen(m), **extra)
        return msgs.agregar_burbuja(m.get("contenido", ""), hora, propio, meta_nombre=quien, foto=foto, **extra)

    def _recargar():
        """(v4.18.46) Vuelve a cargar la conversación abierta (p. ej. tras eliminar un mensaje)."""
        if win.winfo_exists():
            _cargar_historial(canal_actual["id"], canal_actual["otro"])

    def _cargar_historial(canal_id, destinatario):
        msgs.limpiar()
        _ids_pintados.clear()

        def _fetch():
            data = cliente.obtener_mensajes(
                canal_id=canal_id if canal_id != "general" else "general",
                destinatario=destinatario,
            )
            # Orden cronológico explícito antes de pintar (no depender de
            # en qué orden los devuelva la API) — la más reciente siempre
            # queda abajo, justo encima de la caja de escribir.
            mensajes = sorted(data.get("mensajes", []), key=lambda m: m.get("creado_en") or "")
            resolved_canal = data.get("canal_id", canal_id)
            # (2026-08-01) Descartar los que quedaron "limpiados" en este
            # equipo — ver _limpiar_chat() y db/sqlite.py.
            mensajes = filtrar_mensajes_limpiados(resolved_canal, mensajes)
            win.after(0, lambda: win.winfo_exists() and [_pintar_mensaje(m) for m in mensajes])
            canal_actual["id"] = resolved_canal
            cliente.unirse_canal(resolved_canal)

        threading.Thread(target=_fetch, daemon=True).start()

    def _cambiar_canal(canal_id, otro_usuario, titulo=None):
        global _CANAL_VISIBLE
        canal_actual["id"]  = canal_id
        canal_actual["otro"] = otro_usuario
        _CANAL_VISIBLE = canal_id
        lbl_titulo_chat.configure(text=titulo or otro_usuario or "General")
        _pintar_foto_cabecera()
        _pintar_estado_otro()
        # (v4.18.50) En la conversación de avisos de Control Pedidos no se escribe
        if es_canal_avisos(canal_id):
            _cancelar_respuesta()
            frm_envio.pack_forget()
            lbl_solo_avisos.pack(side="bottom", fill="x", pady=(6, 0), before=msgs)
        else:
            lbl_solo_avisos.pack_forget()
            frm_envio.pack(side="bottom", fill="x", pady=(6, 0), before=msgs)
        _cargar_historial(canal_id, otro_usuario)
        _refrescar_lista_canales()

    _TEXTO_ESTADO = {"desactivado": "⏸ Temporalmente desactivado", "no_existe": "⛔ Ya no existe"}

    def _pintar_estado_otro():
        """(v4.18.64) Junto al nombre: si la otra persona del chat privado está desactivada o ya no existe."""
        cid = str(canal_actual["id"])
        lbl_estado_otro.configure(text=_TEXTO_ESTADO.get(_estado_por_canal.get(cid), ""))

    def _refrescar_lista_canales():
        def _fetch():
            canales = cliente.obtener_canales()
            def _pintar():
                if not win.winfo_exists():   # (v4.18.16) la ventana se cerró mientras se cargaba
                    return
                seleccionado = canal_actual["id"]
                _pintando["si"] = True
                lista.delete(*lista.get_children())
                _canales_por_indice.clear()
                _imagenes_lista.clear()
                for c in canales:
                    tipo = c.get("tipo")
                    otro = c.get("otro_usuario")
                    if tipo == "general":
                        nombre = "General"
                        img = avatares.imagen_general(win, _TAM_FOTO_LISTA)
                    elif tipo == "grupo":
                        nombre = c.get("nombre") or "Grupo"
                        img = avatares.imagen_grupo(win, c.get("avatar"), nombre, _TAM_FOTO_LISTA,
                                                    canal_id=c["canal_id"], al_cargar=_repintar_lista)
                    else:
                        nombre = cliente.nombre_de(otro) if otro else "?"
                        img = avatares.imagen(win, c.get("avatar") or cliente.avatar_de(otro), nombre,
                                              _TAM_FOTO_LISTA, clave=otro, al_cargar=_repintar_lista)
                    no_leidos = c.get("no_leidos", 0)
                    etiqueta = f"  {nombre}"
                    estado_otro = c.get("otro_estado")      # (v4.18.64) chat v1.7.0
                    if estado_otro:
                        _estado_por_canal[c["canal_id"]] = estado_otro
                    if estado_otro == "desactivado":
                        etiqueta += "  ⏸"
                    elif estado_otro == "no_existe":
                        etiqueta += "  ⛔"
                    if no_leidos:
                        etiqueta += f"  ({no_leidos})"
                    _imagenes_lista.append(img)
                    iid = lista.insert("", "end", text=etiqueta, image=img)
                    _canales_por_indice.append((c["canal_id"], otro, nombre))
                    if c["canal_id"] == seleccionado:
                        lista.selection_set(iid)
                _pintando["si"] = False
                _ajustar_ancho_sidebar()
                _pintar_estado_otro()
            win.after(0, _pintar)
        threading.Thread(target=_fetch, daemon=True).start()

    _pintando = {"si": False}    # al repintar la lista se reselecciona sin cambiar de conversación
    _repintado_pendiente = {"si": False}

    def _repintar_lista():
        """Ha llegado una foto: se vuelve a pedir la lista (ya con la foto en memoria)."""
        if _repintado_pendiente["si"] or not win.winfo_exists():
            return
        _repintado_pendiente["si"] = True

        def _ya():
            _repintado_pendiente["si"] = False
            _refrescar_lista_canales()
        win.after(300, _ya)

    def _on_seleccion_lista(event=None):
        if _pintando["si"]:
            return
        sel = lista.selection()
        if not sel:
            return
        i = lista.index(sel[0])
        if i >= len(_canales_por_indice):
            return
        canal_id, otro, nombre = _canales_por_indice[i]
        if canal_id == canal_actual["id"] and nombre == lbl_titulo_chat.cget("text"):
            return
        _cambiar_canal(canal_id, otro, nombre)

    lista.bind("<<TreeviewSelect>>", _on_seleccion_lista)

    # ── Manejo de eventos del socket mientras la ventana está abierta ──────
    # v1.2: quien de verdad drena cliente.eventos es poll_chat() en
    # main_agenda.py, desde que arranca el Organizador (no solo mientras
    # esta ventana está abierta) — así el chat puede avisar con un popup
    # aunque la ventana esté cerrada. Esta función solo actualiza la UI
    # local cuando SÍ está abierta; el sonido y el popup los decide el
    # poller central para no duplicarlos.
    def _manejar_evento(ev):
        if not win.winfo_exists():
            return
        tipo = ev.get("tipo")
        if tipo == EVT_CONECTADO:
            lbl_estado.configure(text="🟢 Conectado", bootstyle="success")
            _refrescar_lista_canales()
        elif tipo == EVT_DESCONECTADO:
            lbl_estado.configure(text="🟡 Reconectando…", bootstyle="warning")
        elif tipo == EVT_NUEVO_MENSAJE:
            m = ev["mensaje"]
            if m.get("canal_id") == canal_actual["id"]:
                _pintar_mensaje(m)
            _refrescar_lista_canales()
        elif tipo == EVT_GRUPO:
            # (v4.18.48) Un grupo ha cambiado: si es el abierto y se ha eliminado (o ya no soy miembro), al
            # General; si no, se refresca la lista y el título.
            g = ev.get("grupo") or {}
            if g.get("canal_id") == canal_actual["id"]:
                if g.get("eliminado"):
                    _cambiar_canal("general", None, "General")
                else:
                    def _comprobar(cid=g.get("canal_id"), nombre=g.get("nombre")):
                        sigo = bool(cliente.detalle_grupo(cid).get("miembros"))
                        def _aplicar():
                            if not win.winfo_exists() or canal_actual["id"] != cid:
                                return
                            if sigo:
                                if nombre:
                                    lbl_titulo_chat.configure(text=nombre)
                            else:
                                _cambiar_canal("general", None, "General")
                        win.after(0, _aplicar)
                    threading.Thread(target=_comprobar, daemon=True, name="Chat-GrupoCambiado").start()
            _refrescar_lista_canales()
        elif tipo == EVT_ELIMINADO:
            # (v4.18.46) Un mensaje de la conversación abierta se ha eliminado: se vuelve a cargar
            if (ev.get("mensaje") or {}).get("canal_id") == canal_actual["id"]:
                _recargar()
            _refrescar_lista_canales()
        elif tipo == EVT_OCULTA:
            # (v4.18.64) Vacié o eliminé un chat (aquí o en el móvil)
            c = ev.get("conversacion") or {}
            if c.get("canal_id"):
                _aplicar_oculta(c["canal_id"], bool(c.get("eliminada")))
        elif tipo == EVT_ERROR and ev.get("codigo") in (DESTINO_DESACTIVADO, DESTINO_NO_EXISTE):
            _destino_no_disponible(ev)
        elif tipo == EVT_ERROR:
            lbl_estado.configure(text="🔴 Error de conexión", bootstyle="danger")
        elif tipo == EVT_AVATAR:
            _pintar_foto_cabecera()
            _refrescar_lista_canales()

    def _destino_no_disponible(ev):
        """(v4.18.64, petición de Víctor) El mensaje no se ha enviado porque la otra persona está desactivada o
        ya no existe en Control Pedidos: se quita la burbuja pintada de antemano, se devuelve el texto a la caja y
        se avisa; si ya no existe, se ofrece eliminar el chat."""
        cid = canal_actual["id"]
        if ev.get("canal_id") and ev.get("canal_id") != cid:
            return
        for p in reversed(_pendientes_propios):
            if p.get("canal_id") == cid:
                _pendientes_propios.remove(p)
                if not entry_msg.get().strip():
                    entry_msg.insert(0, p.get("contenido") or "")
                break
        es_privado = str(cid).startswith("dm:")
        if es_privado:          # (el estado solo tiene sentido en un chat privado)
            _recargar()
            _estado_por_canal[cid] = "desactivado" if ev.get("codigo") == DESTINO_DESACTIVADO else "no_existe"
            _pintar_estado_otro()
            _refrescar_lista_canales()
        if ev.get("codigo") == DESTINO_DESACTIVADO:
            messagebox.showinfo("Usuario temporalmente desactivado", ev.get("mensaje") or
                                "Este usuario está temporalmente desactivado. El mensaje no se ha enviado.",
                                parent=win)
        elif es_privado and messagebox.askyesno("Este usuario ya no existe",
                                 (ev.get("mensaje") or "Este usuario ya no existe en Control Pedidos.")
                                 + "\n\n¿Eliminar ahora el chat con este usuario?", parent=win):
            entry_msg.delete(0, "end")
            _eliminar_chat(preguntar=False)
        elif not es_privado:
            messagebox.showinfo("Este usuario ya no existe", ev.get("mensaje") or
                                "Este usuario ya no existe en Control Pedidos.", parent=win)

    _HANDLER = _manejar_evento
    # Si el chat ya estaba conectado en segundo plano (arranque del
    # Organizador, ver main_agenda.py), refleja el estado real de inmediato
    # en vez de mostrar "Conectando…" un rato de más.
    if cliente.conectado:
        lbl_estado.configure(text="🟢 Conectado", bootstyle="success")
        _refrescar_lista_canales()

    def _iniciar():
        if not cliente.username:
            if not cliente.login():
                win.after(0, lambda: lbl_estado.configure(
                    text="🔴 No se pudo iniciar sesión", bootstyle="danger"))
                return
        cliente.conectar()
        cliente.refrescar_mapa_nombres()   # recoge altas de usuarios nuevos
                                            # sin tener que reiniciar la app

    threading.Thread(target=_iniciar, daemon=True).start()
    _cargar_historial("general", None)

    def _on_cerrar():
        global _VENTANA_ACTUAL, _CANAL_VISIBLE, _HANDLER, _CERRAR
        _VENTANA_ACTUAL = None
        _CANAL_VISIBLE = None
        _HANDLER = None
        _CERRAR = None
        win.destroy()
    win.protocol("WM_DELETE_WINDOW", _on_cerrar)

    def _cerrar_devolviendo_borrador():
        borrador = entry_msg.get() if entry_msg.winfo_exists() else ""
        _on_cerrar()
        return borrador
    _CERRAR = _cerrar_devolviendo_borrador

    # Arrastrar archivos desde el Explorador sobre la ventana (v4.18.00).
    # Si no se puede activar (no es Windows, error de la API) queda el botón 📎 y Ctrl+V.
    # Interruptor: "chat_arrastrar_soltar": false en config.json lo desactiva sin tocar el programa.
    try:
        if ctx.config.get("chat_arrastrar_soltar", True):
            from ui.dnd_windows import hook_dropfiles
            hook_dropfiles(win, _confirmar_y_enviar)
    except Exception as exc:
        logging.getLogger("chat").warning("Arrastrar y soltar no disponible: %s", exc)


def _abrir_nueva_conversacion(cliente, parent, ctx, on_elegido):
    """Elegir UN compañero abre/crea un privado (como hasta ahora). Elegir
    DOS O MÁS pide un nombre de grupo y crea un canal de grupo nuevo."""
    sel = ttk.Toplevel(parent)
    sel.title("Nueva conversación")
    sel.geometry("460x460")
    sel.minsize(400, 380)
    ctx.apply_icon(sel)

    ttk.Label(sel, text="Elige uno o varios compañeros:", padding=10).pack(anchor="w")
    ttk.Label(sel, text="(1 compañero → chat privado · 2 o más → grupo)",
              bootstyle="light", font=("-size", 8)).pack(anchor="w", padx=10)

    lb = tk.Listbox(sel, selectmode="multiple", exportselection=False)

    frm_nombre = ttk.Frame(sel)
    lbl_nombre = ttk.Label(frm_nombre, text="Nombre del grupo:")
    entry_nombre = ttk.Entry(frm_nombre)

    # Controles fijos de abajo — se reservan ANTES de empaquetar la lista
    # (mismo fix de layout que en la ventana principal del chat, 2026-07-27):
    # se empaquetan con side="bottom", en orden inverso al visual (el
    # primero en empaquetarse queda el más abajo del todo), para que nunca
    # se queden sin sitio en ventanas justas de alto.
    ttk.Button(sel, text="Abrir chat", bootstyle="success",
               command=lambda: _elegir()).pack(side="bottom", pady=(0, 10))
    lbl_estado_sel = ttk.Label(sel, text="", bootstyle="danger")
    lbl_estado_sel.pack(side="bottom", anchor="w", padx=10)

    lb.pack(fill="both", expand=True, padx=10, pady=(6, 10))

    def _actualizar_visibilidad_nombre(event=None):
        n_sel = len(lb.curselection())
        if n_sel >= 2:
            frm_nombre.pack(side="bottom", fill="x", padx=10, pady=(0, 6))
            lbl_nombre.pack(anchor="w")
            entry_nombre.pack(fill="x")
        else:
            frm_nombre.pack_forget()

    lb.bind("<<ListboxSelect>>", _actualizar_visibilidad_nombre)

    # Ancho medido de verdad (2026-07-27), mismo criterio que el panel
    # lateral de la ventana principal: en vez de una anchura fija adivinada
    # a mano (se quedaba corta con "...LLARENA  (hotel)"), se mide en
    # píxeles la entrada más larga que de verdad se cargó y se agranda la
    # ventana si hace falta — nunca se encoge por debajo del tamaño
    # inicial/mínimo, así que un listado con nombres cortos no achica la
    # ventana de golpe.
    def _ajustar_ancho_ventana():
        if lb.size() == 0:
            return
        fuente = tkfont.Font(font=lb.cget("font"))
        ancho_px = max(fuente.measure(lb.get(i)) for i in range(lb.size()))
        ancho_px += 70  # scrollbar + padding interno + margen de la ventana
        ancho_actual = sel.winfo_width()
        if ancho_px > ancho_actual:
            alto_actual = sel.winfo_height()
            ancho_max = 700  # tope — a partir de ahí, que el usuario redimensione a mano
            sel.geometry(f"{min(ancho_px, ancho_max)}x{alto_actual}")

    def _cargar():
        usuarios = cliente.obtener_usuarios()
        def _pintar():
            for u in usuarios:
                lb.insert("end", f"{u['nombre']}  ({u['rol']})")
            lb._usuarios = usuarios  # noqa: SLF001 — referencia simple, ventana efímera
            _ajustar_ancho_ventana()
        sel.after(0, _pintar)
    threading.Thread(target=_cargar, daemon=True).start()

    def _elegir(event=None):
        sel_idx = lb.curselection()
        if not sel_idx or not hasattr(lb, "_usuarios"):
            return
        elegidos = [lb._usuarios[i] for i in sel_idx]

        if len(elegidos) == 1:
            u = elegidos[0]
            sel.destroy()
            # canal_id se deja en None a propósito: el backend lo resuelve y
            # lo crea si hace falta a partir de "destinatario" (ver
            # GET /api/chat/mensajes?destinatario=...).
            on_elegido(None, u["username"], u.get("nombre") or u["username"])
            return

        nombre_grupo = entry_nombre.get().strip()
        if not nombre_grupo:
            lbl_estado_sel.configure(text="Ponle un nombre al grupo antes de crearlo.")
            return

        def _crear():
            usernames = [u["username"] for u in elegidos]
            resultado = cliente.crear_grupo(nombre_grupo, usernames)
            if resultado.get("ok"):
                sel.after(0, lambda: [sel.destroy(),
                                       on_elegido(resultado["canal_id"], None, nombre_grupo)])
            else:
                error = resultado.get("error", "No se pudo crear el grupo")
                sel.after(0, lambda: lbl_estado_sel.configure(text=error))
        threading.Thread(target=_crear, daemon=True).start()
