"""
ui/aviso_reinicio.py — (v4.18.84) Ventana «Fin de la jornada: reinicia el equipo».

La idea y el desarrollo de la aplicación Organizador Princess, incluidas sus pruebas, son de
Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

La abre el Organizador a las 22:00 como un proceso aparte (OrganizadorPrincess.exe --aviso-reinicio 22:00, ver
services/cierre_diario.py), justo antes de cerrarse, para que el aviso siga en pantalla sin el Organizador.
Queda siempre por encima de las demás ventanas hasta que se pulsa «Entendido» o «Reiniciar ahora».
Solo usa tkinter y Pillow: no carga la configuración ni la agenda, ni se conecta a nada.
"""
import subprocess
import sys
import tkinter as tk
from tkinter import messagebox

from services import cierre_diario as cd

# Colores del Organizador (ui/colores.py y la app del móvil)
FONDO = "#0F1F3D"
TARJETA = "#16294A"
DORADO = "#C9A84C"
TEXTO = "#E8EDF2"
SUAVE = "#A9B8C9"
VERDE = "#1F8F63"
VERDE_ACTIVO = "#24A572"
LINEA = "#26406B"


def _fuente(root):
    familias = set(root.tk.call("font", "families"))
    for f in ("Segoe UI", "Segoe UI Variable Text", "Inter", "DejaVu Sans", "Helvetica"):
        if f in familias:
            return f
    return "TkDefaultFont"


def _fuente_emoji(root, base):
    familias = set(root.tk.call("font", "families"))
    for f in ("Segoe UI Emoji", "Noto Color Emoji"):
        if f in familias:
            return f
    return base


def mostrar(hora_txt=None, reiniciar=None):
    """Enseña el aviso y espera a que se cierre. `reiniciar` solo para las pruebas."""
    hora_txt = hora_txt or cd.HORA_POR_DEFECTO
    root = tk.Tk()
    root.withdraw()
    root.title("Organizador Princess · Reiniciar el equipo")
    root.configure(bg=FONDO)
    root.resizable(False, False)
    try:
        from ui.assets import _apply_icon, get_crown_tk
        _apply_icon(root)
        corona = get_crown_tk(54)
    except Exception:  # noqa: BLE001
        corona = None
    letra = _fuente(root)
    emoji = _fuente_emoji(root, letra)

    marco = tk.Frame(root, bg=FONDO, padx=34, pady=26)
    marco.pack(fill="both", expand=True)

    # Cabecera: corona, título y hora
    cab = tk.Frame(marco, bg=FONDO)
    cab.pack(fill="x")
    if corona:
        tk.Label(cab, image=corona, bg=FONDO).pack(side="left", padx=(0, 16))
    titulos = tk.Frame(cab, bg=FONDO)
    titulos.pack(side="left", fill="x", expand=True)
    tk.Label(titulos, text="🌙  " + cd.TITULO, font=(letra, 19, "bold"), fg=TEXTO, bg=FONDO,
             anchor="w").pack(fill="x")
    tk.Label(titulos, text=f"Organizador Princess · cierre automático de las {hora_txt}", font=(letra, 10),
             fg=DORADO, bg=FONDO, anchor="w").pack(fill="x", pady=(2, 0))

    tk.Frame(marco, bg=DORADO, height=2).pack(fill="x", pady=(16, 14))
    tk.Label(marco, text=cd.subtitulo(hora_txt), font=(letra, 11), fg=TEXTO, bg=FONDO, justify="left",
             wraplength=600, anchor="w").pack(fill="x", pady=(0, 14))

    # Motivos, cada uno en su tarjeta
    for icono, titulo, texto in cd.MOTIVOS:
        tarjeta = tk.Frame(marco, bg=TARJETA, highlightthickness=1, highlightbackground=LINEA, padx=14, pady=10)
        tarjeta.pack(fill="x", pady=4)
        tk.Label(tarjeta, text=icono, font=(emoji, 18), fg=TEXTO, bg=TARJETA, width=2).pack(side="left", anchor="n")
        cuerpo = tk.Frame(tarjeta, bg=TARJETA)
        cuerpo.pack(side="left", fill="x", expand=True, padx=(10, 0))
        tk.Label(cuerpo, text=titulo, font=(letra, 11, "bold"), fg=DORADO, bg=TARJETA, anchor="w").pack(fill="x")
        tk.Label(cuerpo, text=texto, font=(letra, 10), fg=SUAVE, bg=TARJETA, justify="left", wraplength=520,
                 anchor="w").pack(fill="x")

    tk.Label(marco, text=cd.PIE, font=(letra, 9, "italic"), fg=SUAVE, bg=FONDO, anchor="w").pack(fill="x",
                                                                                                 pady=(14, 12))

    # Botones
    botones = tk.Frame(marco, bg=FONDO)
    botones.pack(fill="x")

    def _reiniciar():
        root.attributes("-topmost", False)
        if not messagebox.askyesno(
                "Reiniciar el equipo",
                "Windows se reiniciará en 1 minuto y cerrará todos los programas.\n\n"
                "Guarda antes lo que tengas abierto. ¿Reiniciar ahora?", parent=root):
            root.attributes("-topmost", True)
            return
        try:
            if reiniciar:
                reiniciar(cd.orden_reiniciar())
            else:
                flags = getattr(subprocess, "CREATE_NO_WINDOW", 0) if sys.platform.startswith("win") else 0
                subprocess.Popen(cd.orden_reiniciar(), creationflags=flags)
        except Exception as e:  # noqa: BLE001
            messagebox.showerror("Reiniciar el equipo",
                                 f"No se pudo reiniciar: {e}\n\nReinicia desde el menú Inicio → Reiniciar.",
                                 parent=root)
            root.attributes("-topmost", True)
            return
        root.destroy()

    def _boton(texto, orden, fondo, activo, lado):
        b = tk.Button(botones, text=texto, command=orden, font=(letra, 11, "bold"), fg="white", bg=fondo,
                      activebackground=activo, activeforeground="white", relief="flat", bd=0, padx=20, pady=9,
                      cursor="hand2")
        b.pack(side=lado, padx=(10, 0) if lado == "right" else (0, 10))
        return b

    entendido = _boton("Entendido", root.destroy, "#34495E", "#3F5872", "right")
    _boton("🔄  Reiniciar ahora", _reiniciar, VERDE, VERDE_ACTIVO, "right")
    root.bind("<Escape>", lambda _e: root.destroy())

    # Centrado, por encima de todo y vuelve arriba aunque se abra otra ventana encima
    root.update_idletasks()
    ancho, alto = root.winfo_reqwidth(), root.winfo_reqheight()
    x = (root.winfo_screenwidth() - ancho) // 2
    y = max(30, (root.winfo_screenheight() - alto) // 2)
    root.geometry(f"{ancho}x{alto}+{x}+{y}")
    root.deiconify()
    root.attributes("-topmost", True)
    root.lift()
    root.focus_force()
    entendido.focus_set()

    def _arriba():
        try:
            if root.attributes("-topmost"):
                root.lift()
            root.after(3000, _arriba)
        except tk.TclError:
            pass
    root.after(3000, _arriba)
    root.mainloop()
