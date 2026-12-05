"""
ui/popup_resumen.py — (v4.18.86) Ventana «Alertas de pedidos»: todos los pedidos en alerta en una sola ventana.

Sustituye a la ventana emergente de un pedido cada vez cuando Control Pedidos (v12.34.56) manda el resumen de su
tarea de alertas diarias, y cuando /api/bridge/alertas trae varias alertas a la vez. Los textos y el enlace a
cada pedido salen de utils/resumen_alertas.py (sin Tk); aquí solo se pinta:

  - cabecera con la corona, «Alertas de pedidos», cuántos pedidos y la fecha, y pastillas con los recuentos;
  - lista con desplazamiento por apartados (🔴 Urgentes, 🟡 Avisos, 👁 Supervisión), una tarjeta por pedido con
    franja de color, proveedor, días, hotel, pedido, estado, causa, «📧 Reclamado hoy» y «Abrir ↗» (abre ese
    pedido en Control Pedidos);
  - pie con «Abrir Control Pedidos» y «Entendido».

Se usan widgets tk con el color puesto a mano (como ui/aviso_reinicio.py y ui/estilo_calendario.py): un ttk.Label
dentro de un marco de color pinta el fondo del tema detrás del texto.

`construir` devuelve la ventana OCULTA y con su tamaño: la enseña quien la llama (negocio/alertas.py), que es
quien lleva la cola de ventanas emergentes, el sonido y el cierre automático.

La idea y el desarrollo de la aplicación Organizador Princess, incluidas sus pruebas, son de
Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.
"""
import tkinter as tk
import webbrowser

from utils import resumen_alertas as RA

# Colores del Organizador (los de ui/aviso_reinicio.py)
FONDO = "#0F1F3D"
TARJETA = "#16294A"
TARJETA_SOBRE = "#1C3359"
LINEA = "#26406B"
DORADO = "#C9A84C"
DORADO_ACTIVO = "#D9BA63"
TEXTO = "#E8EDF2"
SUAVE = "#A9B8C9"

COLOR = {"urgente": "#E5534B", "aviso": "#E3B341", "supervision": "#58A6FF", "reclamados": "#3FB950"}
FONDO_FICHA = {"urgente": "#3A2030", "aviso": "#3A3324", "supervision": "#1D3556", "reclamados": "#1B3A33"}
ICONO_FICHA = {"urgente": "●", "aviso": "●", "supervision": "👁", "reclamados": "📧"}

ANCHO = 720


def _familia(root, opciones, defecto="TkDefaultFont"):
    try:
        familias = set(root.tk.call("font", "families"))
    except tk.TclError:
        return defecto
    for f in opciones:
        if f in familias:
            return f
    return defecto


def _etiqueta(padre, texto, fondo, color=TEXTO, fuente=None, **kw):
    return tk.Label(padre, text=texto, bg=fondo, fg=color, font=fuente, bd=0, **kw)


def _boton(padre, texto, orden, principal=False, fuente=None):
    """Botón plano con borde (ttk no deja poner estos colores en Windows)."""
    fondo, color, activo = ((DORADO, FONDO, DORADO_ACTIVO) if principal else (FONDO, TEXTO, TARJETA_SOBRE))
    b = tk.Button(padre, text=texto, command=orden, bg=fondo, fg=color, activebackground=activo,
                  activeforeground=color, relief="flat", bd=0, padx=16, pady=7, cursor="hand2", font=fuente,
                  highlightthickness=1, highlightbackground=DORADO if principal else LINEA)
    b.bind("<Enter>", lambda _e: b.configure(bg=activo))
    b.bind("<Leave>", lambda _e: b.configure(bg=fondo))
    return b


def _tarjeta(padre, e, color, fuentes, abrir_url):
    marco = tk.Frame(padre, bg=TARJETA, highlightthickness=1, highlightbackground=LINEA)
    marco.pack(fill="x", pady=4)
    tk.Frame(marco, bg=color, width=4).pack(side="left", fill="y")
    cuerpo = tk.Frame(marco, bg=TARJETA)
    cuerpo.pack(side="left", fill="both", expand=True, padx=(14, 12), pady=10)

    fila1 = tk.Frame(cuerpo, bg=TARJETA)
    fila1.pack(fill="x")
    dias = int(e.get("dias") or 0)
    if dias:
        _etiqueta(fila1, f" {dias} día{'s' if dias != 1 else ''} ", color, FONDO, fuentes["peque_neg"],
                  padx=4, pady=1).pack(side="right")
    _etiqueta(fila1, e.get("proveedor") or "Sin proveedor", TARJETA, TEXTO, fuentes["negrita"],
              anchor="w").pack(side="left", fill="x", expand=True)

    _etiqueta(cuerpo, RA.linea_pedido(e), TARJETA, SUAVE, fuentes["peque"], anchor="w",
              justify="left", wraplength=ANCHO - 170).pack(fill="x", pady=(3, 0))

    fila3 = tk.Frame(cuerpo, bg=TARJETA)
    fila3.pack(fill="x", pady=(4, 0))
    enlace = None
    if e.get("pedido_id"):
        enlace = _etiqueta(fila3, "Abrir ↗", TARJETA, DORADO, fuentes["peque_neg"], cursor="hand2")
        enlace.pack(side="right")
        enlace.bind("<Button-1>", lambda _ev, pid=e["pedido_id"]: abrir_url(RA.url_pedido(pid)))
    _etiqueta(fila3, "⏳ " + (e.get("causa") or ""), TARJETA, TEXTO, fuentes["normal"], anchor="w",
              justify="left", wraplength=ANCHO - 230).pack(side="left")
    if e.get("reclamado"):
        _etiqueta(fila3, "   📧 Reclamado hoy al proveedor", TARJETA, COLOR["reclamados"],
                  fuentes["peque_neg"]).pack(side="left")

    # Al pasar el ratón, la tarjeta se aclara (como las listas del Calendario)
    def _pintar(fondo):
        pila = [marco]
        while pila:
            w = pila.pop()
            pila.extend(w.winfo_children())
            try:
                if w.cget("bg") in (TARJETA, TARJETA_SOBRE):
                    w.configure(bg=fondo)
            except tk.TclError:
                pass
    marco.bind("<Enter>", lambda _e: _pintar(TARJETA_SOBRE))
    marco.bind("<Leave>", lambda ev: _pintar(TARJETA) if not _dentro(marco, ev) else None)
    return marco


def _dentro(widget, ev):
    try:
        x, y = widget.winfo_pointerxy()
        return widget.winfo_containing(x, y) is not None and str(widget.winfo_containing(x, y)).startswith(str(widget))
    except tk.TclError:
        return False


def construir(datos: dict, al_cerrar, padre=None, abrir_url=webbrowser.open, titulo=None):
    """Crea la ventana (oculta, con su tamaño y centrada). `al_cerrar()` se llama con «Entendido» o la ✕."""
    pop = tk.Toplevel(padre) if padre is not None else tk.Toplevel()
    pop.withdraw()
    pop.title(titulo or "🔔 Alertas de pedidos")
    pop.configure(bg=FONDO)
    pop.resizable(False, True)
    pop.attributes("-topmost", True)
    corona = None
    try:
        from ui.assets import _apply_icon, get_crown_tk
        _apply_icon(pop)
        corona = get_crown_tk(42)
    except Exception:  # noqa: BLE001 — sin icono la ventana sigue valiendo
        pass
    pop._corona = corona   # que no se pierda la imagen

    letra = _familia(pop, ("Segoe UI", "Segoe UI Variable Text", "Inter", "DejaVu Sans", "Helvetica"))
    fuentes = {
        "titulo": (letra, 17, "bold"), "sub": (letra, 10), "normal": (letra, 10), "negrita": (letra, 11, "bold"),
        "peque": (letra, 9), "peque_neg": (letra, 9, "bold"), "seccion": (letra, 10, "bold"), "boton": (letra, 10),
    }

    # ── Cabecera ──────────────────────────────────────────────────────────────
    cab = tk.Frame(pop, bg=FONDO, padx=26, pady=20)
    cab.pack(fill="x")
    fila = tk.Frame(cab, bg=FONDO)
    fila.pack(fill="x")
    if corona:
        tk.Label(fila, image=corona, bg=FONDO).pack(side="left", padx=(0, 14))
    textos = tk.Frame(fila, bg=FONDO)
    textos.pack(side="left", fill="x", expand=True)
    _etiqueta(textos, "Alertas de pedidos", FONDO, TEXTO, fuentes["titulo"], anchor="w").pack(fill="x")
    _etiqueta(textos, RA.subtitulo(datos), FONDO, DORADO, fuentes["sub"], anchor="w").pack(fill="x", pady=(2, 0))

    fichas = tk.Frame(cab, bg=FONDO)
    fichas.pack(fill="x", pady=(14, 0))
    for clave, texto in RA.fichas_totales(datos):
        f = tk.Frame(fichas, bg=FONDO_FICHA.get(clave, TARJETA), highlightthickness=1,
                     highlightbackground=COLOR.get(clave, LINEA))
        f.pack(side="left", padx=(0, 8))
        _etiqueta(f, f"{ICONO_FICHA.get(clave, '')} {texto}", FONDO_FICHA.get(clave, TARJETA),
                  COLOR.get(clave, TEXTO), fuentes["peque_neg"], padx=10, pady=4).pack()
    tk.Frame(pop, bg=DORADO, height=2).pack(fill="x", padx=26)

    # ── Pie (antes que la lista, para que siempre quede a la vista) ───────────
    pie = tk.Frame(pop, bg=FONDO, padx=26, pady=16)
    pie.pack(side="bottom", fill="x")
    tk.Frame(pop, bg=LINEA, height=1).pack(side="bottom", fill="x", padx=26)
    _boton(pie, "  ✔  Entendido  ", al_cerrar, principal=True, fuente=fuentes["boton"]).pack(side="right")
    _boton(pie, "🌐  Abrir Control Pedidos", lambda: abrir_url(RA.URL_CONTROL_PEDIDOS),
           fuente=fuentes["boton"]).pack(side="right", padx=(0, 10))
    _etiqueta(pie, "Control Pedidos Princess Canarias", FONDO, SUAVE, fuentes["peque"]).pack(side="left")

    # ── Lista con desplazamiento ──────────────────────────────────────────────
    cuerpo = tk.Frame(pop, bg=FONDO)
    cuerpo.pack(fill="both", expand=True, padx=(26, 14), pady=(10, 6))
    canvas = tk.Canvas(cuerpo, bg=FONDO, highlightthickness=0, bd=0)
    barra = tk.Scrollbar(cuerpo, orient="vertical", command=canvas.yview)
    lista = tk.Frame(canvas, bg=FONDO)
    interior = canvas.create_window((0, 0), window=lista, anchor="nw")
    canvas.configure(yscrollcommand=barra.set)
    lista.bind("<Configure>", lambda _e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.bind("<Configure>", lambda e: canvas.itemconfig(interior, width=e.width))
    canvas.pack(side="left", fill="both", expand=True)

    for s in RA.secciones_ordenadas(datos):
        clave = s.get("clave")
        color = COLOR.get(clave, DORADO)
        elems = s.get("elementos") or []
        enc = tk.Frame(lista, bg=FONDO)
        enc.pack(fill="x", pady=(10, 4))
        icono, titulo_sec = RA.SECCIONES.get(clave, ("", s.get("titulo") or ""))
        _etiqueta(enc, f"{s.get('icono') or icono}  {(s.get('titulo') or titulo_sec).upper()}", FONDO, color,
                  fuentes["seccion"]).pack(side="left")
        _etiqueta(enc, f"  {len(elems)}", FONDO, SUAVE, fuentes["seccion"]).pack(side="left")
        tk.Frame(enc, bg=LINEA, height=1).pack(side="left", fill="x", expand=True, padx=(12, 0), pady=(2, 0))
        for e in elems:
            _tarjeta(lista, e, color, fuentes, abrir_url)

    # Rueda del ratón en toda la ventana (enlazada en la propia ventana: pasar por encima de una tarjeta no la quita)
    def _rueda(ev):
        if ev.num == 4 or getattr(ev, "delta", 0) > 0:
            canvas.yview_scroll(-2, "units")
        else:
            canvas.yview_scroll(2, "units")
        return "break"
    pop.bind("<MouseWheel>", _rueda)
    pop.bind("<Button-4>", _rueda)
    pop.bind("<Button-5>", _rueda)
    pop.protocol("WM_DELETE_WINDOW", al_cerrar)
    pop.bind("<Escape>", lambda _e: al_cerrar())

    # ── Tamaño: el de la lista, sin pasar del 80 % de la pantalla ─────────────
    pop.update_idletasks()
    alto_fijo = cab.winfo_reqheight() + pie.winfo_reqheight() + 40
    alto_lista = lista.winfo_reqheight()
    sh, sw = pop.winfo_screenheight(), pop.winfo_screenwidth()
    alto = max(320, min(alto_fijo + alto_lista, int(sh * 0.8)))
    if alto_fijo + alto_lista > alto:
        barra.pack(side="right", fill="y", padx=(6, 0))
    pop.minsize(ANCHO, 320)
    pop.geometry(f"{ANCHO}x{alto}+{(sw - ANCHO) // 2}+{max(0, (sh - alto) // 2)}")
    pop._lista = lista        # para las pruebas
    pop._canvas = canvas
    return pop
