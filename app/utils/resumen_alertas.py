"""
utils/resumen_alertas.py — (v4.18.86) Resumen de alertas de pedidos de Control Pedidos, sin Tk.

Control Pedidos (v12.34.56) manda, una vez por pasada de su tarea de alertas diarias, UN aviso por persona con
todos sus pedidos en alerta (tipo «alerta_auto», con `datos` = {"tipo": "resumen_alertas", ...}), en vez de una
ventana emergente por pedido. Aquí está lo que no necesita pantalla:
  - `es_resumen(datos)`: si un aviso trae ese resumen;
  - `desde_alertas(alertas)`: el mismo resumen con las alertas de /api/bridge/alertas (las que el Organizador
    pedía cada 15 minutos y enseñaba también una a una);
  - textos de la ventana (`fichas_totales`, `subtitulo`, `linea_pedido`) y el enlace a cada pedido (`url_pedido`).
La ventana está en ui/popup_resumen.py.

La idea y el desarrollo de la aplicación Organizador Princess, incluidas sus pruebas, son de
Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.
"""
from datetime import date, datetime

TIPO = "resumen_alertas"
URL_CONTROL_PEDIDOS = "https://proxy.controlpedidosprincess-canarias.workers.dev"

ESTADO_TITULO = {
    "ENVIADO AL PROVEEDOR":               "Enviado al proveedor",
    "PENDIENTE FIRMA DIRECCION COMPRAS":  "Pendiente firma compras",
    "PENDIENTE DE FIRMA DIRECCION HOTEL": "Pendiente firma hotel",
    "ENTREGA PARCIAL":                    "Entrega parcial",
    "PENDIENTE COTIZACIÓN":               "Pendiente cotización",
}

SECCIONES = {
    "urgente":     ("🔴", "Urgentes"),
    "aviso":       ("🟡", "Avisos"),
    "supervision": ("👁", "Supervisión · urgentes de otros hoteles"),
}
ORDEN = ("urgente", "aviso", "supervision")


def es_resumen(datos) -> bool:
    return (isinstance(datos, dict) and datos.get("tipo") == TIPO
            and isinstance(datos.get("secciones"), list) and int(datos.get("version") or 0) >= 1)


def _plural(n, uno, varios):
    return f"{n} {uno if n == 1 else varios}"


def _fecha(valor):
    if isinstance(valor, (date, datetime)):
        return valor if isinstance(valor, date) else valor.date()
    try:
        return datetime.strptime(str(valor)[:10], "%Y-%m-%d").date()
    except (TypeError, ValueError):
        return None


def _fecha_txt(d) -> str:
    return d.strftime("%d/%m/%Y") if d else ""


def _identificador(a: dict) -> str:
    if a.get("pedido_num"):
        return f"SAP {a['pedido_num']}"
    if a.get("norden"):
        return f"Nº {a['norden']}"
    return f"#{a.get('id')}"


def _causa(a: dict) -> str:
    dias = int(a.get("dias_tramitacion") or 0)
    fep = _fecha(a.get("fecha_entrega_prevista")) if a.get("por_plazo") else None
    if fep:
        exceso = a.get("dias_exceso")
        exceso = int(exceso) if exceso is not None else (date.today() - fep).days
        if exceso > 0:
            return f"Entrega prevista {_fecha_txt(fep)} superada hace {exceso} día(s)"
        if exceso == 0:
            return f"Hoy es la fecha de entrega prevista ({_fecha_txt(fep)})"
        return f"Entrega prevista el {_fecha_txt(fep)} (faltan {-exceso} días)"
    return f"{dias} día{'s' if dias != 1 else ''} sin respuesta"


def elemento_desde_alerta(a: dict) -> dict:
    estado = a.get("estado") or ""
    return {
        "pedido_id": a.get("id"),
        "hotel": (a.get("hotel_codigo") or "?").upper(),
        "hotel_nombre": a.get("hotel_nombre") or "",
        "pedido": _identificador(a),
        "proveedor": (a.get("proveedor_nombre") or "").strip() or "Sin proveedor",
        "estado": ESTADO_TITULO.get(estado, estado.capitalize()),
        "causa": _causa(a),
        "dias": int(a.get("dias_tramitacion") or 0),
        "nivel": "urgente" if a.get("nivel_alerta") == "urgente" else "aviso",
        "reclamado": False,
    }


def desde_alertas(alertas: list, hoy: date = None) -> dict:
    """Resumen (misma forma que el de Control Pedidos) con las alertas de /api/bridge/alertas."""
    elems = [elemento_desde_alerta(a) for a in alertas or []]
    secciones = []
    for clave in ("urgente", "aviso"):
        lista = sorted((e for e in elems if e["nivel"] == clave),
                       key=lambda e: (-e["dias"], e["hotel"], e["proveedor"].lower()))
        if lista:
            icono, titulo = SECCIONES[clave]
            secciones.append({"clave": clave, "icono": icono, "titulo": titulo, "elementos": lista})
    totales = {c: 0 for c in ORDEN}
    for s in secciones:
        totales[s["clave"]] = len(s["elementos"])
    totales["reclamados"] = 0
    return {"tipo": TIPO, "version": 1, "fecha": (hoy or date.today()).isoformat(),
            "totales": totales, "secciones": secciones}


def secciones_ordenadas(datos: dict) -> list:
    """Los apartados con pedidos, en el orden de siempre (los desconocidos, al final)."""
    secs = [s for s in datos.get("secciones") or [] if s.get("elementos")]
    return sorted(secs, key=lambda s: ORDEN.index(s.get("clave")) if s.get("clave") in ORDEN else len(ORDEN))


def total_pedidos(datos: dict) -> int:
    return sum(len(s.get("elementos") or []) for s in datos.get("secciones") or [])


def fichas_totales(datos: dict) -> list:
    """[(clave, texto)] de las pastillas de la cabecera."""
    t = datos.get("totales") or {}
    fichas = []
    if t.get("urgente"):
        fichas.append(("urgente", _plural(t["urgente"], "urgente", "urgentes")))
    if t.get("aviso"):
        fichas.append(("aviso", _plural(t["aviso"], "aviso", "avisos")))
    if t.get("supervision"):
        fichas.append(("supervision", f"{t['supervision']} en supervisión"))
    if t.get("reclamados"):
        fichas.append(("reclamados", _plural(t["reclamados"], "reclamado hoy", "reclamados hoy")))
    return fichas


def subtitulo(datos: dict) -> str:
    d = _fecha(datos.get("fecha"))
    n = total_pedidos(datos)
    return f"{_plural(n, 'pedido necesita', 'pedidos necesitan')} atención · {_fecha_txt(d)}".strip(" ·")


def linea_pedido(e: dict) -> str:
    """Segunda línea de cada tarjeta: hotel, pedido y estado."""
    hotel = e.get("hotel") or "?"
    if e.get("hotel_nombre"):
        hotel = f"{hotel} · {e['hotel_nombre']}"
    return f"🏨 {hotel}   ·   📄 {e.get('pedido', '')}   ·   {e.get('estado', '')}".strip(" ·")


def url_pedido(pedido_id, base: str = URL_CONTROL_PEDIDOS) -> str:
    """Enlace que abre el pedido en Control Pedidos (?pedido=ID, como los avisos de entrega parcial)."""
    try:
        pid = int(pedido_id)
    except (TypeError, ValueError):
        return base
    return f"{base}/?pedido={pid}" if pid > 0 else base


def nivel(datos: dict) -> str:
    t = datos.get("totales") or {}
    return "urgente" if (t.get("urgente") or t.get("supervision")) else "aviso"
