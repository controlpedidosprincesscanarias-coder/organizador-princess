# Historial de Cambios — Ecosistema Princess Compras (unificado)

> **Autoría:** la idea y el desarrollo de la aplicación Control Pedidos Princess Canarias, incluidas sus pruebas, son de **Víctor Alejandro Martín Andrade**, para el Departamento de Central de Compras de Princess Hotels en Canarias. Ver `AUTORIA.md`.

> Documento único de seguimiento. Se actualiza cambio a cambio, entrada
> más reciente arriba. Componentes: **Organizador** (main_agenda,
> desktop), **Control Pedidos** (backend Flask principal), **Chat**
> (backend Flask/SocketIO independiente), **DALI** (catálogo de
> artículos/materiales — repo `dali-sap-articulos-app`, aparte pero
> integrado con Control Pedidos vía SSO desde el 2026-08-14, ver más
> abajo), **Infra** (Render / Cloudflare / GitHub Actions, no es código
> de la app). **Chat móvil** (app Android, repo `chat-movil-princess`, desde el 2026-11-09).

> **Normas de entrega (obligatorias para cualquier cambio, ya lo
> implemente Claude, otra IA o cualquier programador humano):**
> 1. No se entrega el proyecto completo (ni el ZIP entero): solo los
>    archivos individuales modificados o creados, indicando su ruta
>    dentro del proyecto.
> 2. Toda entrega debe registrar una entrada nueva aquí (más reciente
>    arriba) y en `CHANGELOG.md`, describiendo el cambio, causa/hallazgo
>    y corrección aplicada.
> 3. `README.md`: la línea "Versión actual" se actualiza en **todas**
>    las entregas, sin excepción (no solo cuando el cambio es visible) —
>    quedó desincronizada 2 versiones seguidas (v12.30.82 y v12.30.83) por
>    no tratarla como obligatoria, ver entrada de la v12.30.83. Además,
>    el resto del README (funcionalidades, requisitos, secciones como
>    "Rendimiento") se actualiza si el cambio afecta a algo que documenta.
> 4. Subir el número de versión en el badge de `templates/index.html`
>    (formato `V MAJOR.MINOR.PATCH`), coherente con el de `CHANGELOG.md`
>    y esta entrada.
> 5. Revisar en cada entrega si el cambio afecta a algún otro documento
>    de mantenimiento del proyecto — `GUIA_DESPLIEGUE.md`,
>    `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md`,
>    `docs/hallazgo-seguridad-princess.md` — y actualizarlo si es así.
>    Dejar constancia en la entrada de este historial de qué se revisó,
>    aunque la conclusión sea "no aplica" (para que quede claro que se
>    comprobó y no que se olvidó).
>    **Nota sobre `docs/hallazgo-seguridad-princess.md`** (aclarada en
>    v12.32.46, tras una auditoría que señaló la ambigüedad): el archivo
>    no existe en este repo desde antes de v12.30.93 — no hay una entrada
>    previa que registre cuándo ni por qué se quitó de aquí, lo cual es en
>    sí mismo un incumplimiento de esta misma norma 5 que quedó sin
>    detectar hasta ahora. Lo que sí consta, verificado en v12.30.74: el
>    fallo que describía (contraseñas en texto plano sin hash) llevaba
>    corregido desde v12.29.37, mucho antes de esa fecha. Este documento
>    era, en origen, un análisis del proyecto DALI usando este backend
>    como referencia de qué NO hacer — su versión completa (con el
>    recuadro "✅ RESUELTO" añadido) sigue existiendo fuera de este repo.
>    A partir de aquí, las entradas de norma 5 pueden limitarse a "no
>    existe en este repo" sin repetir la explicación completa.

---

## 2026-12-10 10:17 — [Control Pedidos] Orden: importar_pedidos.js repartido por temas, sin cambiar el código (v12.34.70)
- **Origen:** auditoría del 10 dic 2026. El archivo `importar_pedidos.js` tenía 2.486 líneas y solo unas 180 eran de importar.
- **Qué cambia:** se reparte en 9 archivos por temas (importar, techo de gastos, familias y 6 pantallas de administración). Se cargan en el mismo punto y en el mismo orden, así que la aplicación hace exactamente lo mismo. `/api/me` pasa a `rutas/auth.py`, sin cambios.
- **Queda pendiente:** el resto de archivos grandes, que ya no se pueden repartir solo moviendo código (explicado en `PENDIENTES.md`).
- **Probado en local:** están todas las líneas; la prueba de navegador recorre todas las pantallas sin errores; huellas idénticas.
- **No probado:** en Render.

## 2026-12-10 10:08 — [Control Pedidos] Pruebas automáticas en GitHub en cada PR (v12.34.68)
- **Origen:** auditoría del 10 dic 2026. Las pruebas solo se pasaban a mano.
- **Qué cambia:** cada PR y cada fusión a `main` pasan todas las baterías de `tests/` en GitHub, también la del navegador, con una base de datos de prueba vacía. La PR sale en verde o en rojo, con el detalle. No despliega nada.
- **Aplazado:** el candado de las tareas programadas durante un despliegue no es fiable con el *pooler* de Supabase y hoy el riesgo es pequeño. Queda en `PENDIENTES.md`.
- **Probado:** la primera ejecución en GitHub pasó las 19 baterías en menos de 3 minutos.
- **No probado:** una ejecución en rojo provocada a propósito.

## 2026-12-10 09:48 — [Control Pedidos] Limpieza: fuera endpoints, restos de WhatsApp y funciones que nadie usa (v12.34.66)
- **Origen:** auditoría del 10 dic 2026. Antes de retirar nada se comprobó que ninguna de las 7 aplicaciones lo usa.
- **Endpoints:** se retiran 7 direcciones sin ningún cliente, entre ellas el antiguo puente de correos de Catálogo Asignaciones (que ya no lo llamaba).
- **WhatsApp:** se quitan los restos en los avisos por alerta. La tabla de registro, que se usa para no repetir avisos, se queda.
- **Código sin uso:** salen 2 funciones del OCR antiguo y 7 funciones de la web que nadie llamaba.
- **Se mantiene** la consulta a mano `/api/presupuestos/lecturas`.
- **Probado** en local: huellas (de 164 a 157 rutas; solo cambian las retiradas), flujo, navegador y el resto de baterías.
- **No probado:** en Render.

## 2026-12-10 09:41 — [Control Pedidos] Migraciones: los datos vaciados no vuelven y ningún paso falla en silencio (v12.34.64)
- **Origen:** auditoría del 10 dic 2026.
- **Datos de facturación de los hoteles:** se cargan una sola vez, con una marca en la tabla nueva `migraciones_unicas`. Antes, en cada arranque se rellenaba lo que estuviera vacío, así que lo que un admin vaciaba a propósito volvía a aparecer. En producción solo se pone la marca: no cambia ningún dato.
- **Móviles de los compradores:** se retiran del código (eran datos personales). En producción ya están cargados en sus fichas.
- **Pasos antiguos de las migraciones:** 40 pasos usan ahora el registro común (números 134 a 173). Si alguno falla, sale en el resumen del arranque en vez de quedar escondido tras «Auto-migración OK».
- **Probado en local:** `tests/test_migraciones.py` amplía sus comprobaciones (carga única, campo vaciado, base con datos, fallo en un paso antiguo); huellas y el resto de baterías, bien.
- **No probado:** el arranque en Render con la base real.

## 2026-12-10 09:35 — [Control Pedidos] Permisos sueltos y errores HTTP con su código (v12.34.62)
- **Origen:** auditoría del 10 dic 2026.
- **Qué cambia:**
  - «Sugerencias de albarán» comprueba el hotel: un usuario de hotel ya no ve las de otros hoteles.
  - Solicitudes de acceso usa el permiso de administración completo: un admin desactivado ya no puede aprobar altas con la sesión abierta.
  - El `.bat` de verificación solo se genera por POST.
  - Límite de consultas en `/api/bridge/existe`. El Organizador no lo nota.
  - La configuración de EmailJS ya no se da sin sesión.
  - Error que ya existía: los errores HTTP (405, 413…) salían como 500 «Error inesperado»; ahora salen con su código y un mensaje claro.
- **Probado en local:** prueba nueva `tests/test_permisos.py` (29 comprobaciones), huellas y el resto de baterías.
- **No probado:** el aviso de «solicitar acceso» con EmailJS real, la descarga del `.bat` en Windows y nada en Render.

## 2026-12-10 09:28 — [Control Pedidos] Pantallas: ningún dato se pinta como código (v12.34.60)
- **Origen:** auditoría del 10 dic 2026. Muchas pantallas (listado de pedidos, panel, alertas, SAP, techo, administración e impresión) pintaban los datos tal cual; como también llegan de PDF, SAP y Activo Operacional, un texto con código se ejecutaba con la sesión de quien abría la pantalla.
- `esc()` escapa HTML de verdad (antes solo la comilla simple) y se aplica en todas esas pantallas; nueva `jsAttr()` para los botones que pasan un texto. Los avisos de texto plano no cambian.
- Probado en local: la prueba de navegador mete textos «trampa» en los datos y recorre todas las pantallas; con la versión anterior fallaba (24 ejecuciones como admin) y ahora pasa (73 pasos), con los textos visibles tal cual. No probado: las páginas de impresión en el navegador y en Render con datos reales.

## 2026-12-10 09:13 — [Control Pedidos] Adjuntos seguros: un archivo subido nunca se abre como página web (v12.34.58)
- **Origen:** auditoría del 10 dic 2026. Se podía subir una página HTML como «Imagen del artículo» y, al abrirla, se mostraba como página web dentro de la aplicación, con la sesión de quien la abría (comprobado en local).
- **«Imagen del artículo»** solo admite JPG, PNG, WebP o GIF. **Solo el PDF y las imágenes se abren en el navegador**; el resto (correos, Word, Excel…) se descarga, aislado (`nosniff` y `sandbox`): con sesión, por el enlace del correo al proveedor y en la miniatura. El nombre del archivo va bien codificado (una comilla o un «€» ya no rompen la descarga). No se toca ningún dato: lo ya guardado queda protegido por la nueva forma de servirlo.
- Probado en local: prueba nueva `tests/test_adjuntos_seguridad.py` (26 comprobaciones), huellas, flujo, navegador y el resto de baterías. No probado: en Render con archivos reales ni abrir PDF e imágenes en Chrome/Edge de Windows.

## 2026-12-10 12:40 — [Catálogo Asignaciones] Ficha del artículo en Gestión: sus piezas aparte (v1.22.14)
- **Ficha del artículo («Imagen / Fichas»):** sus cuatro piezas (datos SAP, campos de código de proveedor y de marca, tarjeta de imagen y fichas, y marcas) en sus propios archivos. La ficha hace y enseña exactamente lo mismo; el archivo principal baja de 1.071 a 592 líneas.
- Probado en local con la versión anterior y la nueva, con datos inventados: abrir la ficha, guardar la descripción SAP y un código de proveedor, añadir una marca, subir un archivo de tipo equivocado y una ficha técnica, y borrar una imagen, con el mismo resultado y las mismas peticiones. No probado: con el servidor real.

## 2026-12-10 11:40 — [Catálogo Asignaciones] Carga masiva: el reparto de archivos aparte (v1.22.13)
- **Carga masiva de imágenes y fichas:** la parte que reparte los archivos de la carpeta elegida (tipos y límites de tamaño, código de proveedor del nombre, carpetas de proveedor, «SIN IMAGEN» y filas de respaldo) en su propio archivo, con 7 pruebas nuevas. La ventana hace y enseña exactamente lo mismo y baja de 1.120 a 727 líneas.
- Probado en local con la versión anterior y la nueva, con datos y una carpeta inventados: las cargas de imágenes, fichas técnicas y fichas de seguridad (código encontrado y sin encontrar, «SIN IMAGEN», archivos demasiado pesados, carpeta no reconocida), con las mismas filas, avisos y peticiones. No probado: con el servidor real ni con una carpeta real de proveedores.

## 2026-12-10 10:20 — [Catálogo Asignaciones] App.jsx, cuarto paso: los filtros y el listado aparte (v1.22.12)
- **Los filtros del catálogo** (búsqueda, «Incluir no activos», modo DALI/SAP, árbol del menú lateral y página) y **el listado** (pedir la página, lo que se ve, traer todo lo del filtro para «Imprimir» y «Marcar todo») en sus propios archivos. La web hace y enseña exactamente lo mismo; App.jsx baja a 940 líneas y solo le queda el render.
- Probado en local con la versión anterior y la nueva, con datos inventados: un recorrido por todos los filtros en DALI y en SAP y el de la selección, impresión y exportación, con las mismas peticiones y la misma pantalla, y las 36 pantallas de los manuales, iguales salvo las que llevan la hora. No probado: con el servidor real, ni el paso de página en el navegador (lo cubren las pruebas nuevas).

## 2026-12-10 08:50 — [Catálogo Asignaciones] App.jsx, tercer paso: la sesión aparte (v1.22.11)
- **La sesión** (comprobarla al abrir la web, el acceso de un clic desde Control Pedidos, el enlace de acceso de un solo uso, el aviso de espera larga, entrar y salir) en su propio archivo. La web hace y enseña exactamente lo mismo; App.jsx baja a 1.252 líneas.
- Probado en local con la versión anterior y la nueva, con datos inventados: todos esos casos uno a uno (también el acceso de un clic caducado, la conexión cortada y el aviso de espera larga), con el mismo resultado, y las 36 pantallas de los manuales, iguales salvo las que llevan la hora. No probado: con el servidor real ni entrando desde Control Pedidos de verdad.

## 2026-12-10 07:40 — [Catálogo Asignaciones] App.jsx, segundo paso: la selección manual aparte (v1.22.10)
- **Selección manual** de artículos (marcar, «Ver solo marcados», «Marcar todo», «Vaciar selección») en su propio archivo. La web hace y enseña exactamente lo mismo; App.jsx baja a 1.341 líneas.
- **Para comparar versiones de la web:** las capturas de los manuales sin las fuentes de Google, que si no hacen variar el texto entre pasadas aunque la web sea la misma.
- Probado en local con la versión anterior y la nueva: las 36 pantallas de los manuales, iguales salvo las que llevan la hora; y la selección paso a paso en el navegador con datos inventados, con el mismo resultado. No probado: con el servidor real ni en Render.

## 2026-12-10 06:30 — [Catálogo Asignaciones] App.jsx empieza a partirse: impresión y exportaciones aparte (v1.22.9)
- **App.jsx** (el archivo principal de la web, con casi 1.600 líneas) empieza a repartirse en piezas propias: «Imprimir», «Exportar Excel/PDF» y «Exportar catálogo completo» pasan a sus propios archivos. La web hace y enseña exactamente lo mismo.
- Probado en local, comparando la versión anterior y la nueva servidas igual: las 36 pantallas de los manuales, iguales salvo las que llevan la hora; y los cuatro botones pulsados con datos inventados, con las mismas peticiones, los mismos archivos y la misma vista de impresión. No probado: con el servidor real ni en Render.

## 2026-12-10 05:30 — [Catálogo Asignaciones + Activo Operacional] express 5 en los dos servidores (v1.22.8 · AO v1.18.12)
- **express 4 → 5**, el marco de los dos servidores. Las rutas, sus permisos y sus respuestas no cambian. Con ella quedan hechas todas las subidas mayores que tenían pendientes las dos apps.
- Lo único que cambiaba de verdad: en express 5, una petición sin cuerpo dejaba sin definir los datos recibidos (antes, un objeto vacío), y eso habría roto varias pantallas. Las dos apps lo dejan como antes con el mismo ajuste.
- Probado en local: pruebas de las dos apps (en el catálogo, la que repasa todas las rutas y sus permisos sale igual), las 67 rutas de Activo Operacional con el mismo resultado en express 4 y 5, y los servidores arrancados. No probado: con base de datos ni en Render.

## 2026-12-10 04:40 — [Catálogo Asignaciones + Activo Operacional] react 19 en las dos webs (v1.22.7 · AO v1.18.11)
- **react 18 → 19** en las dos webs. Se ven y funcionan igual; el código no cambia.
- Probado en local con los generadores de capturas de los manuales (datos inventados): 36 pantallas del catálogo y 54 de Activo Operacional con react 18 y con 19, idénticas salvo las que llevan la hora del momento; en modo desarrollo, ningún error ni aviso de React. No probado: con el backend real ni en Render.

## 2026-12-10 03:50 — [Catálogo Asignaciones] emailjs 5: la librería de los correos a proveedores al día (v1.22.6)
- **@emailjs/browser 4 → 5**, con la que la web envía los correos de Documentación faltante. No cambia el código ni lo que se envía.
- Probado en local: con datos inventados y sin enviar nada, la versión 5 manda la misma petición que la 4 y los errores llegan igual; la web recorrida en modo demo sale idéntica y sin errores. No probado: un envío real.

## 2026-12-10 03:20 — [Catálogo Asignaciones + Activo Operacional] dotenv 18 y dependencias del servidor de Activo Operacional al día (v1.22.5 · AO v1.18.10)
- **Las dos apps:** dotenv 16 → 18 (la librería que lee el `.env` en local), sin el aviso que ahora escribe en el registro al arrancar. En Render no cambia nada.
- **Activo Operacional:** librería de Supabase, de PDF (pdfkit 0.15 → 0.21) y de imágenes (sharp) al día, de la primera PR de Dependabot. Un PDF de prueba con lo mismo que usan sus PDF (páginas numeradas, logo, miniaturas) sale idéntico con las dos versiones.
- Probado en local: arranque leyendo un `.env`, pruebas de las dos apps y `npm audit`. No probado: los PDF reales de pedidos y comparativas (necesitan base de datos) ni en Render.

## 2026-12-10 02:45 — [Catálogo Asignaciones] vite 8: la web se compila con la versión nueva (v1.22.4)
- **vite 6 → 8**, la herramienta que compila la web (pendiente desde noviembre). La web se ve y funciona igual; compilarla pasa de 1,1 s a 0,15 s. Pide Node 22.12 o posterior, que queda fijado para Render.
- Probado en local: la web recorrida en modo demo con la versión vieja y la nueva (login, catálogo, búsqueda, ficha, Administración, Manual y notas de la versión), con 7 capturas idénticas píxel a píxel y sin errores; servidor de desarrollo, `vite preview` y pruebas. No probado: con el backend real ni en Render.

## 2026-12-10 02:10 — [Activo Operacional] Errores y GitHub, como en Catálogo Asignaciones (v1.18.9)
- **Mensajes internos:** los de la base de datos o de la red (por ejemplo, «…: fetch failed» de Control de Pedidos) ya no salen a la pantalla; el usuario ve «Ha fallado algo en el servidor…» y el detalle queda en el registro de Render. Usa el mismo módulo que Catálogo Asignaciones, copiado igual.
- **Arranque:** en producción no arranca sin `CORS_ORIGIN` (en Render ya está). Un JSON mal formado responde 400 en vez de 500.
- **GitHub:** acciones fijadas por su commit, keep-alive sin permisos y Dependabot (una PR al mes, solo subidas menores en npm; nunca se fusionan solas).
- Probado en local: 20 pruebas sin base de datos (7 nuevas), compilación y el servidor arrancado con la base apagada. No probado: en Render.

## 2026-12-10 01:30 — [Catálogo Asignaciones + Activo Operacional] ⚠️ Quitar las tablas del agente local y comprobación de migraciones al día (v1.22.3 · AO v1.18.8)
- **Migración nueva, a aplicar a mano** (`2026-12-09_quitar_tablas_agente_local.sql`): borra las dos colas del agente local de la oficina, sin uso desde que se quitó el agente (v1.20.94). ⚠️ Borra datos, solo el historial de aquellas peticiones. Se puede aplicar en cualquier momento y repetir sin problema.
- **Activo Operacional:** la consulta que comprueba qué migraciones faltan en la base compartida solo llegaba a las del catálogo de octubre; ahora incluye las de noviembre y diciembre y esta.
- **Activo Operacional, de paso:** sus pruebas de GitHub salían en rojo en cualquier PR por un aviso grave nuevo de `npm audit` en `unzipper` (dentro de la librería de Excel); se sube a la 0.12.5, igual que se hizo en el catálogo (v1.20.99).
- Probado en una base PostgreSQL local con todas las migraciones de las dos apps: borra las tablas, una segunda vez no da error y la comprobación pasa a ✅. No probado: contra la base de producción.

## 2026-12-10 00:50 — [Catálogo Asignaciones] Manuales más ligeros y fuera los CSV de la carga inicial (v1.22.2)
- **Manuales:** las capturas se guardan a 1600 px y 256 colores, y el PDF de cada manual queda solo donde lo usa la web (zona «Manual»). Se ven igual, con las mismas páginas y el mismo índice de búsqueda; en el repositorio pasan de 24,9 MB a 9,2 MB, y regenerar el de administración sumará unos 6,6 MB en vez de 17. El generador lo hace solo a partir de ahora.
- **Datos reales:** fuera del repositorio los CSV de la carga inicial de agosto (el catálogo con datos reales); una instalación nueva carga el catálogo con «Importar Excel». Siguen en el historial de git, así que el repositorio sigue siendo privado.
- Probado en local: páginas e índice iguales, páginas comparadas como imagen, 167 pruebas del backend y 34 del frontend. No probado: regenerar un manual desde las capturas con el paso nuevo; abrir los manuales en la web tras el despliegue.

## 2026-12-10 00:20 — [Catálogo Asignaciones] Dependabot ordenado y dependencias menores al día (v1.22.1)
- **Dependencias:** librería de Supabase y de PDF (pdfkit 0.15 → 0.21) al día, y las acciones de GitHub a su versión 7, fijadas por su commit. El PDF de «Exportar PDF» sale idéntico con la librería nueva (mismas páginas, texto e imagen, salvo la hora).
- **Dependabot:** en npm solo propone subidas menores; las mayores (express 5, react 19, vite 8, dotenv 18, emailjs 5) quedan pendientes para hacerlas a mano, cada una en su entrega. Sus cinco PR se han cerrado.
- Probado en local: 167 pruebas del backend y 34 del frontend tras instalar desde cero; compilación; PDF comparados página a página. No probado: el PDF de documentación faltante con la librería nueva (usa las mismas funciones) ni en Render.

## 2026-12-09 23:55 — [Catálogo Asignaciones] Orden y documentación; las subidas de imágenes y PDF comprueban su contenido (v1.22.0)
- **Numeración:** Catálogo Asignaciones pasa a la serie 1.22 (1.20.99 → 1.22.0 → 1.22.1…).
- **Archivos subidos:** las imágenes y fichas PDF se comprueban por su contenido, no solo por el tipo que manda el navegador. Un archivo que no es imagen o PDF de verdad se rechaza; una foto PNG con extensión «.jpg» se sigue aceptando.
- **Documentación:** historial y CHANGELOG de octubre archivados en `docs/archivo/` sin cambiar su texto (el historial pasa de 1.440 a 785 líneas); comentarios del código que ya no eran verdad, corregidos; `.env.example` con las tres variables opcionales que faltaban; `CLAUDE.md` al día.
- Probado en local: 167 pruebas del backend (4 nuevas) y 34 del frontend; compilación. No probado: en Render ni con archivos reales; conviene subir una imagen y una ficha PDF tras el despliegue.

## 2026-12-09 23:15 — [Catálogo Asignaciones] Dependencias y GitHub: sin avisos graves, acciones fijadas y Dependabot (v1.20.99)
- **Dependencias:** `npm audit` del backend pasa de 8 avisos (2 graves) a 5 moderados, todos de la misma cadena dentro de la librería de Excel (`exceljs` 4.4.0, la última), que solo se arreglaría bajándola a una versión muy antigua; esa parte solo escribe zips en memoria. El frontend sigue sin avisos.
- **GitHub:** las acciones de los workflows van fijadas por su commit, las pruebas se pasan en todas las PR (para poder hacerlas obligatorias), el keep-alive manual no pide permisos y hay Dependabot (una PR al mes, agrupada; nunca se fusiona sola). Una prueba nueva impide volver a usar una acción sin fijar.
- **Pendiente en GitHub (Víctor):** regla para `main` que exija las dos pruebas antes de fusionar, y activar «Dependabot alerts».
- Probado en local: 163 pruebas del backend (3 nuevas) y 34 del frontend tras instalar desde cero; compilación; escribir y leer un Excel con la librería actualizada. No probado: en Render.

## 2026-12-09 22:30 — [Catálogo Asignaciones] Errores: ninguna petición colgada, mensajes internos al registro y arranque seguro (v1.20.98)
- **Peticiones colgadas:** si una parte del servidor fallaba sin recoger su error, el navegador esperaba hasta agotar el tiempo. Ahora todas las rutas van envueltas y el error responde al momento.
- **Mensajes internos:** los de la base de datos, Supabase, la red o JavaScript ya no salen a la pantalla; el usuario ve «Ha fallado algo en el servidor…» y el detalle queda en el registro de Render con la ruta. Los mensajes propios de la aplicación salen igual.
- **Inicio de sesión con la base caída:** ya no dice «Email o contraseña incorrectos» ni lo cuenta como intento fallido; dice que no se ha podido comprobar el acceso.
- **Arranque:** el servidor no arranca sin `SESSION_SECRET` ni, en producción, sin `CORS_ORIGIN` (en Render ya están).
- Los errores que se ignoraban sin dejar rastro (9 en el servidor y 6 en la web) quedan en el registro; en la carga masiva, la fila avisa si no se ha guardado el código de proveedor.
- Probado en local: 160 pruebas del backend (9 nuevas) y 34 del frontend; compilación; servidor arrancado con la base apagada (mensajes y registro como se espera). No probado: en Render; comprobar que llega a «Live» tras el despliegue.

## 2026-12-09 21:30 — [Catálogo Asignaciones] «Exportar Excel/PDF» saca lo mismo que ve cada hotel en pantalla (v1.20.97)
- **Causa** (auditoría del 9 dic: seguridad, código, pruebas y documentación): la exportación tenía su propia copia de la búsqueda y se había quedado sin el filtro por hotel. Un usuario de hotel, o un administrador con hoteles acotados, exportaba también los artículos de proveedores que el Rutómetro no lleva a sus hoteles, y con el proveedor y el precio generales en vez de los de su asignación local vigente. La búsqueda de la exportación tampoco encontraba por código de proveedor ni por proveedor local.
- **Cambio:** la búsqueda y lo que ve cada hotel están ahora en un solo sitio (`controllers/articulos/busquedaVisionado.js`), que usan el listado y la exportación. La selección a mano lleva también el proveedor y el precio local. El administrador principal y «Incluir no activos» siguen exportando el catálogo general, como en pantalla.
- Probado en local: 151 pruebas del backend (7 nuevas, con base de datos falsa y datos inventados: pantalla y exportación coinciden fila a fila; contra la exportación anterior fallan 5 de 7) y 34 del frontend; compilación. No probado: con datos reales; conviene que un hotel con asignaciones locales exporte tras el despliegue y lo compare con la pantalla.

## 2026-12-09 20:15 — [Consola Registro Info] Tareas de las ventanas que se cancelan solas, documentación ordenada y compilación más segura (v10.4.76)
- **Ventanas:** las tareas programadas de una ventana (refrescos, sondeos, calendario…) se cancelan solas al cerrarla. Antes quedaban pendientes y daban avisos «invalid command name» o se ejecutaban sobre una ventana ya cerrada.
- **Documentación:** la parte antigua del historial de la Consola (agosto a octubre de 2026) pasa a `docs/archivo/`; las instrucciones (`CLAUDE.md`) pasan de 78 KB a 31 KB, con el detalle de cada parte en `docs/FUNCIONAMIENTO.md` (con la tabla de numeración antigua y nueva de las acciones) y un apartado de reglas que no hay que romper. Nada se ha perdido.
- **Compilación:** las herramientas de GitHub que usa van fijadas por su versión exacta, y la firma del `.exe` queda preparada: se activará al poner un certificado en los secretos del repositorio.
- Probado en local: 637 pruebas en verde (11 nuevas) y sin avisos; compilación de prueba en GitHub sin Release. No probado: en Windows (ventanas reales) y la firma (falta el certificado).

## 2026-12-09 19:10 — [Consola Registro Info] Los errores que la Consola ignoraba sin decir nada ahora avisan (v10.4.74)
- **Revisados** los 44 sitios del código que ignoraban cualquier error. Siete escondían problemas reales y ahora avisan en la consola:
  - configuración dañada (la Consola olvidaba la carpeta del proyecto; ahora guarda una copia `tarifa_config.dañado.json`) o que no se puede guardar;
  - comprobación de códigos DALI que faltan sin hacer (parecía que no faltaba ninguno);
  - descripciones de una tarifa [INCOMPLETO] sin leer;
  - un RINFO a medias que no se pudo borrar tras un error (quedaba en TARIFAS pareciendo bueno);
  - un paso del RINFO que fallaba sin rastro (ahora va al registro de errores);
  - «Abrir» del RINFO terminado que no hacía nada si fallaba (ahora lo dice, y Excel sale delante).
- Los demás son de verdad sin importancia (colores, iconos, ventanas ya cerradas) y llevan escrito el motivo; una prueba impide añadir otro sin él.
- Probado en local: 626 pruebas en verde (14 nuevas). No probado: en Windows (configuración en la unidad de red sin permiso de escritura, un RINFO abierto en Excel al fallar y «Abrir» sin Excel).

## 2026-12-09 18:30 — [Consola Registro Info] El generador de RINFO desde un Purchasing, repartido por temas sin cambiar el código (v10.4.72)
- **Orden:** `generador_existente.py` (4.441 líneas, una sola clase) se reparte por hojas del Purchasing en cinco módulos: Hoja 1, Hoja 2, Hoja 3, periodos heredados de la Hoja 3 y bajas. En el original quedan el orquestador, la lectura del Purchasing y la tarifa, la preparación del archivo y el resumen (~1.000 líneas). Ninguna parte pasa de ~1.000 líneas.
- **Sin cambios de funcionamiento:** cada método se ha copiado tal cual; la huella del código de los 46 métodos y atributos de la clase es la misma antes y después.
- Probado en local: 612 pruebas en verde (4 nuevas: cada paso en su módulo, sin métodos repetidos entre partes y tamaño máximo de cada parte). No probado: en Windows generar un RINFO completo desde un Purchasing real con la v10.4.72.

## 2026-12-09 18:10 — [Consola Registro Info] Auditoría: registro de errores, limpieza de código, un solo manual y pruebas en cada PR (v10.4.70)
- **Auditoría** de todo el repositorio (seguridad, dependencias, código sin uso, archivos grandes, pruebas y tamaño). Resultado general bueno: dependencias fijas sin fallos conocidos, credenciales cifradas con DPAPI, sin datos reales en git y actualizador con HTTPS verificado y SHA-256 obligatorio.
- **Errores inesperados:** un error sin capturar en una tarea en segundo plano (hay 29) o en una ventana ya no se pierde. Sale en rojo en la consola, completo en `RECURSOS/consola_errores.txt` (fecha, usuario, equipo y versión) y la barra deja de girar con «Error inesperado: ver la consola».
- **Correcciones:** al abrir el Excel de una tarifa ya no se usa la shell (una ruta con «&» rompía el comando); una sola versión de la función que borra filas de los Purchasing (las pruebas comprobaban una copia antigua y no la que usa la aplicación); se quita del historial de la Consola una contraseña antigua de hojas Excel que ya no usaba el código (el repositorio es público).
- **Limpieza:** fuera la descarga antigua del catálogo (~250 líneas sin uso desde el 13 nov 2026) y otras funciones y variables sin uso.
- **Manual:** una sola copia en el repositorio (`assets/`, la que va dentro del `.exe`); el Word y el PDF repetido de `docs/` ya no se suben (sumaban ~17 MB en cada regeneración).
- **Pruebas en cada PR:** nuevo workflow `pruebas.yml` (Windows, mismas dependencias que la compilación).
- Probado en local: 608 pruebas en verde (11 nuevas) y prueba de humo con la ventana real en pantalla virtual. No probado: en Windows con el `.exe` (archivo de errores en la unidad de red con varios PC y abrir un Excel con «&» en la ruta).

## 2026-12-05 22:30 — [Consola Registro Info] El catálogo Excel cambia solo lo necesario y el PRECIO NUEVO de la Acción 6 pasa al catálogo y a la web (v10.4.68)
- **Catálogo Excel:** al regenerar `catalogo-dali-completo.xlsx` (final de la Acción 1 y Acción 2) ya no se vuelve a escribir entero. Si no cambia nada, el archivo no se toca; si cambia algo, solo se escriben las celdas distintas (las demás conservan su valor y su formato), las filas nuevas toman el formato de la primera y las que sobran se quitan. La consola dice cuántas filas cambiaron, cuántas son nuevas y cuántas se quitaron. Un catálogo con columnas antiguas se escribe entero, como antes. Era la única escritura del catálogo que lo reescribía entero. Medido con un catálogo inventado de 30.000 artículos: sin cambios, 1,3 s (antes 5,8 s); con cambios, 12,4 s, porque hay que abrir el archivo para conservar su formato.
- **PRECIO NUEVO:** al guardar el Registro Info hecho con una plantilla de la Acción 6 devuelta por el proveedor, el PRECIO NUEVO pasa también al catálogo y a Catálogo Asignaciones, en los artículos DALI de la tarifa cuyo proveedor asignado es el de la tarifa (igual o parecido al 90 %). Los de otro proveedor o que no están en el catálogo se dicen en la consola y no cambian. Con una tarifa sin PRECIO NUEVO no cambia nada. Manual regenerado.
- Probado en local: 22 pruebas nuevas y las 600 en verde; manual regenerado con capturas de datos inventados. No probado: en Windows con el catálogo real en la unidad de red (tiempos, y que Excel abre el archivo retocado sin avisos) ni con una plantilla real devuelta por un proveedor y el envío real a la web.

## 2026-12-05 21:45 — [Infra] Limpieza de pendientes: lo ya probado en Windows sale de las listas
- `PENDIENTES.md` de Control Pedidos: se retiran la sincronización de la agenda del Organizador (v4.18.66/v4.18.68, probada en Windows en dos PC con el mismo usuario), el aspecto nuevo de Agenda, Calendario, Vacaciones y Festivos (v4.18.72, visto en Windows) y las tres notas ya cerradas (Private Key de EmailJS, proveedor asignado a mano en cotización y auditoría del 9 sep 2026), con un apartado «Cerrado» que remite al CHANGELOG. Siguen pendientes la unión con Catálogo Asignaciones y la migración de Render a Docker.
- `CLAUDE.md` del Organizador, «Pendientes para la próxima versión»: marcados como probados en Windows la agenda sincronizada, el aspecto nuevo del calendario, los sonidos del chat y el «Manual de uso» (queda la parte del móvil) y el cierre diario a las 22:00. Siguen por probar «Mi Usuario» automático, abrir adjuntos con «Vista protegida», «Actualizar ahora» dos veces seguidas y la ventana «Alertas de pedidos».
- Solo documentación: no cambia ninguna aplicación ni su versión.

## 2026-12-05 21:40 — [DALI] Administración › Artículos con DALI / SAP y copiar; descripción SAP de 40 caracteres (v1.20.96)

- **Administración › Artículos:** selector **DALI / SAP**, el mismo de la pantalla principal (en SAP, primero el código SAP, la descripción SAP y su grupo), y **clic derecho para copiar** códigos, artículo y proveedor, como en el catálogo. La búsqueda de esa pantalla corta la anterior al seguir escribiendo; en el servidor ya era la misma que la del catálogo, con sus mejoras.
- **Ficha del artículo:** la descripción SAP admite como mucho **40 caracteres** (el máximo de SAP). El campo no deja escribir más y los cuenta; si una ya guardada pasa de 40, no deja guardar hasta acortarla. El servidor también la rechaza.
- **Corregido (ya estaba):** la casilla «Incluir no activos» se estiraba y su texto se partía en tres líneas.
- Manual de administración regenerado. **Probado:** pruebas del backend (144) y del frontend; en el navegador con datos inventados. **No probado:** con datos reales. Sin migraciones.

---

## 2026-12-05 20:50 — [DALI] Exportación a Excel y búsqueda más rápidas (v1.20.95)

- **Exportar Excel / PDF y «Exportar catálogo completo»:** las páginas de 1.000 artículos y los códigos de proveedor se piden de 4 en 4 a la vez, en vez de uno detrás de otro (el catálogo completo pasa de unos 90 viajes seguidos a Supabase a unas 24 esperas).
- **«Exportar catálogo completo»:** el Excel se genera unas 4 veces más rápido (30.000 artículos: de 4,1 s a 1,1 s en local) con estilos compartidos; el archivo es idéntico.
- **Búsqueda de los hoteles:** la lista de proveedores con su Rutómetro de Control de Pedidos se guarda un minuto en vez de pedirla por internet en cada búsqueda. La ficha del proveedor lo sigue mostrando al momento.
- **Corregido (ya estaba):** al leer por páginas con orden solo por nombre, con nombres repetidos, un artículo podía salir dos veces y otro faltar. Ahora desempata el `id`.
- **Probado:** pruebas del backend (143, dos archivos nuevos con base falsa) y del frontend; compilación; mismo archivo antes y después. **No probado:** con la base real y en Render. Sin migraciones.

---

## 2026-12-05 20:10 — [Organizador] Ventana «Alertas de pedidos»: todos los pedidos en alerta en una sola ventana (v4.18.86)

- Nueva ventana «Alertas de pedidos» (`app/ui/popup_resumen.py`, textos sin Tk en `app/utils/resumen_alertas.py`), con el aspecto del Organizador (azul marino y dorado): cabecera con el número de pedidos, la fecha y pastillas con urgentes, avisos, supervisión y reclamados hoy; lista por apartados (🔴 Urgentes, 🟡 Avisos, 👁 Supervisión) con una tarjeta por pedido (proveedor, días, hotel, pedido, estado, causa y «📧 Reclamado hoy al proveedor») y «Abrir ↗», que abre ese pedido en Control Pedidos (`?pedido=ID`); pie con «Abrir Control Pedidos» y «Entendido».
- La pinta el aviso que Control Pedidos v12.34.56 manda con `datos` (resumen de las alertas diarias). Si `/api/bridge/alertas` trae varias alertas a la vez, también salen en esta ventana; una sola, en la de siempre. Misma cola, sonido y cierre automático a los 10 minutos que los demás avisos de Control Pedidos. Sin `datos` (Control Pedidos anterior), como antes.
- Manual de usuario regenerado con la ventana nueva (datos de ejemplo) y resumen del manual consultable al día.
- Probado en local: `test_resumen_alertas.py` (nuevo: textos, puente y la ventana con pantalla virtual: apartados, tarjetas, «Abrir ↗», Escape, alto máximo y rueda del ratón) y el resto de pruebas del Organizador. No probado: en Windows (aspecto con Segoe UI, emoticonos de un color, escalado, navegador predeterminado).
- PR: https://github.com/controlpedidosprincesscanarias-coder/organizador-princess/pull/171

---

## 2026-12-05 20:00 — [Control Pedidos] Alertas diarias de pedidos: un solo resumen por persona en el chat y en el Organizador (v12.34.56)

- La tarea de alertas diarias mandaba un mensaje al chat y una ventana emergente del Organizador por cada pedido en alerta. Ahora, en cada pasada, cada persona recibe un solo mensaje (partido en varios numerados si es muy largo) y una sola ventana con todos sus pedidos: 🔴 urgentes, 🟡 avisos y 👁 supervisión (urgentes de otros hoteles, sin repetir los propios), cada uno con hotel, pedido, proveedor, estado y la causa (días sin respuesta o fecha de entrega) y «📧 reclamado hoy» si se ha escrito al proveedor (`servicios/resumen_alertas.py`).
- Mismos destinatarios (Configuración de Avisos), regla del hotel PR y silencio total. `whatsapp_log` sigue registrando por pedido y persona: ciclos de reenvío y deduplicación sin cambios. El envío manual desde la pantalla de Alertas sigue siendo de un pedido.
- Columna nueva `bridge_notificaciones.datos` (migración automática, paso 131) que `/api/bridge/notificaciones` devuelve para el Organizador v4.18.86; los anteriores ven un texto llano con los 12 primeros pedidos.
- Corregido (commit propio): la copia de supervisión de pedidos urgentes, cambios de estado urgentes y pedidos nuevos sujetos a techo del hotel PR llegaba a los admins reales; ahora solo a «usuario prueba».
- Probado en local (Postgres): `tests/test_resumen_alertas.py` (nuevo), `test_hotel_pruebas.py`, `test_flujo.py`, `test_migraciones.py`, huellas y pruebas de avisos. No probado: con el servicio del chat real.
- PR: https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-princess/pull/178

---

## 2026-12-05 19:20 — [Infra] Activo Operacional: la revisión de seguridad de las PR solo para avisos graves o críticos (v1.18.7)

- Un aviso moderado nuevo en `glob` (GHSA-c6wh-w8c3-cv3g), al que se llega por `exceljs` → `archiver`, dejaba en rojo todas las PR de Activo Operacional aunque las pruebas pasaran. No afecta a la aplicación, que solo crea Excel en memoria; la corrección que propone npm bajaría `exceljs` a una versión antigua y rompería la exportación a Excel.
- `npm audit` de las PR (backend y frontend) solo deja la PR en rojo con avisos graves o críticos; los moderados se siguen viendo en el registro. La aplicación no cambia.
- Pendiente: volver a la comprobación completa cuando `exceljs` o `archiver` publiquen la corrección.
- Probado en local: pruebas sin base de datos, compilación del frontend y la revisión con el nivel nuevo.
- PR: https://github.com/controlpedidosprincesscanarias-coder/activo-operacional-princess/pull/9

---

## 2026-12-05 19:15 — [Infra] CHANGELOG e historiales: solo la actualización realizada

- Regla nueva en la sección común de los siete `CLAUDE.md`: las entradas de CHANGELOG, historiales y notas de versión describen solo la actualización (qué cambia, la causa si la hay, lo probado y lo no probado), sin «Víctor pide», «Víctor dice», «petición de Víctor» ni citas. Las entradas anteriores no se reescriben.
- En las normas de este historial, «describiendo petición» pasa a «describiendo el cambio».
- PR en los siete repositorios (enlaces en la PR de Control Pedidos).

---

## 2026-12-05 19:10 — [Consola Registro Info] Lectura de los Excel grandes 6-7 veces más rápida, con python-calamine (v10.4.66)

- Revisión de si Rust podía mejorar alguna aplicación: reescribir no compensa en ninguna (lo que iba lento eran algoritmos, red o base de datos, ya resueltos sin cambiar de lenguaje). En la Consola sí ayuda python-calamine, una librería de Python hecha en Rust, para leer los Excel grandes.
- Nuevo lector común (`app/comun/lector_excel.py`) que da exactamente los mismos datos que antes y, si la librería falla, lee como siempre. Lo usan el catálogo, Productos.xlsx, Listas de productos, ARTICULOS_DALI y los Purchasing. Para escribir los Excel no cambia nada.
- Medido con datos inventados del tamaño real: leer catálogo (30.000 artículos), Productos (45.000) y Listas de productos (120.000 filas) pasa de 20,8 s a 3,2 s. Se nota en la Acción 2 y en cada envío a Catálogo Asignaciones.
- Pruebas en local: 9 nuevas (mismos datos que antes, celda a celda, en cada función que lo usa) y las 577 en verde, también sin la librería. Compilado con PyInstaller en Linux. Queda por medir en Windows con los archivos reales en la unidad de red.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/99

---

## 2026-12-05 10:40 — [Control Pedidos] Correos en cola: los envía el servidor si nadie lo ha hecho en 10 minutos (v12.34.54)

Petición de Víctor: «¿Es posible que cuando llega al chat la comunicación de correos en cola, se adjunte un botón en el que se pueda abrir en el móvil la web solo para permitir los envíos? Sin tener que ir a un PC para esto».

- Hasta ahora, los correos automáticos de la cola (envíos y reclamaciones a proveedores, cambios de estado, solicitudes de acceso…) solo salían desde el navegador de alguien de compras o admin con la web abierta. Si nadie la abría, esperaban y el chat avisaba.
- Se le propusieron tres opciones (un enlace para abrir la web en el móvil, un botón en el chat que los envía, o que el servidor los envíe solo) y Víctor eligió la tercera: el servidor ya sabía mandar correos por EmailJS, así salen los códigos de acceso.
- Ahora, de lunes a viernes de 7:00 a 21:00, cada 10 minutos, el servidor envía los correos que llevan más de 10 minutos en cola, igual que lo haría el navegador: mismas copias, mismo «Responder a» y mismas casillas de comunicado en el pedido. Fuera de ese horario todo sigue como antes: no salen correos de madrugada ni en fin de semana.
- El navegador sigue enviando como siempre; el servidor solo coge lo que nadie ha enviado. El aviso del chat queda solo para lo que no haya podido salir, con el motivo (por ejemplo, cupo de EmailJS agotado o una cuenta sin Private Key).
- Manuales de Administrador y Comprador al día (ya no hace falta dejar la web abierta) y regenerados con datos inventados.
- Pruebas en local: prueba nueva de la cola (24 comprobaciones, con EmailJS simulado), las pruebas de flujo, avisos, hotel de pruebas, rotación de EmailJS y migraciones, las huellas y el e2e en navegador. Queda por comprobar en Render que las cuentas de EmailJS tienen la Private Key y que sale un correo real.
- PR: https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-princess/pull/175 (historial en https://github.com/controlpedidosprincesscanarias-coder/organizador-princess/pull/168)

---

## 2026-12-05 10:30 — [Consola Registro Info] La ventana de equivalencias sale al momento (v10.4.64)
Petición de Víctor: que la ventana de equivalencias cargue más rápido. Lo que tardaba era leer el catálogo (unos 7 s), no pintar las filas, así que no se ha puesto paginación. Ahora:
- el catálogo se lee unas cinco veces más rápido, solo con lo que necesita la ventana;
- la ventana sale enseguida con los artículos de la tarifa y se completa en uno o dos segundos;
- con tarifas grandes, las filas se pintan por tandas sin congelar la ventana.

Manual regenerado. Probado: las 568 pruebas de la Consola y la lectura con el catálogo real. Sin probar: en Windows con la unidad de red. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/98

## 2026-12-05 09:00 — [Consola Registro Info] Fórmulas como en Excel en la ventana de equivalencias (v10.4.62)
Petición de Víctor: la casilla de la equivalencia acepta una fórmula sencilla como en Excel (por ejemplo =1000/12). Al pulsar Intro o salir de la casilla queda su resultado (83,333333), que es lo que se guarda en el catálogo y en la web. Solo se admiten números, + - * / y paréntesis; si la fórmula no vale (por ejemplo, divide entre 0), se queda en rojo, abajo se explica el motivo y no se puede guardar. Manual regenerado. Probado: las 562 pruebas de la Consola. Sin probar: en Windows. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/97

## 2026-12-04 21:45 — [Consola Registro Info] Rueda y cursor en la ventana de equivalencias; fecha del Purchasing en «Materiales a reactivar» (v10.4.60)
Petición de Víctor:
- **Rueda del ratón:** en las tablas dejaba de funcionar al pasar por encima de las filas. Ya funciona en toda la ventana; corregido también en Asignar SAP y en la guía de los listados de SAP.
- **Ventana de equivalencias:** ya no aparece primero pequeña en la esquina, y la tabla acompaña al cursor al bajar.
- **Centros marcados para borrado (caso ALCRUZ CANARIAS SL):** la Consola los leía bien. El Purchasing era anterior a desmarcar algunos centros en SAP. Ahora «Materiales a reactivar» dice de qué fecha es el Purchasing.

Probado: las 557 pruebas de la Consola y los dos Purchasing reales. Sin probar: en Windows. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/96

## 2026-12-04 18:50 — [Consola Registro Info] Las equivalencias esperan a los datos SAP y la barra cubre todo el proceso (v10.4.58)
Petición de Víctor, a raíz del caso de CAVAS CATALANAS SL. La ventana «Equivalencias DALI → SAP» salía mientras la Acción 2 seguía completando los datos SAP, así que los códigos recién asignados aparecían sin nombre ni unidad SAP. Ahora espera a que termine y sale con los datos completos. Al cerrarla, las equivalencias se guardan en el Excel y en la web. La barra sigue en marcha durante todo el proceso y no se pone en verde («TARIFA preparada para crear el Registro Info») hasta el final. Manual regenerado. Probado: las 551 pruebas de la Consola y una compilación de prueba en Windows. Sin probar: en Windows con datos reales. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/95

## 2026-12-04 17:25 — [Consola Registro Info] Ventana «Equivalencias DALI → SAP» al terminar cada tarifa (v10.4.56)
Petición y decisión de Víctor. Cuando la tarifa queda lista (sin [INCOMPLETO]) y antes de crear el Registro Info, sale siempre una ventana con cada artículo de la tarifa: código, nombre y unidad en DALI y en SAP, y la equivalencia («Conversión DALI - SAP»), que se puede cambiar. Tiene contadores (con y sin equivalencia), buscador, el filtro de las que faltan y «Poner 1 donde la unidad es la misma». «Guardar y continuar» la escribe en el catálogo y en Catálogo Asignaciones. Si la web no responde, queda pendiente y se envía en el siguiente envío, sin que la web la devuelva al valor antiguo. Manual regenerado. Probado: 547 pruebas de la Consola y una compilación de prueba en Windows. Sin probar: en Windows con datos reales. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/94

## 2026-12-04 17:20 — [DALI] Equivalencias desde la Consola; fuera el agente local y «Pegar equivalencias» (v1.20.94)
Petición y decisión de Víctor. Ruta nueva `POST /admin/catalogo/equivalencias/fijar` para la ventana de equivalencias de la Consola: sustituye la equivalencia de la web, y si se deja vacía, la borra. Se quitan del todo:
- el agente local de la oficina: «Actualización automática», «Guardar automáticamente…» y las equivalencias automáticas;
- «Pegar equivalencias».

Queda «Importar Excel» a mano, que sigue preguntando «Catálogo completo» o «Solo EQUIVALENCIAS». Manual de administración regenerado. Probado: 133 pruebas del backend, 34 del frontend y la compilación. A mano, cuando se quiera: quitar la tarea del agente en el PC de la oficina y la variable `IMPORT_EXCEL_AGENTE_TOKEN` de Render. PR: controlpedidosprincesscanarias-coder/dali-sap-articulos-app#40.

## 2026-12-04 16:42 — [Consola Registro Info] Botón 3 solo con TARIFA.xls (verde) y sin abrir la ventana de renombrar (v10.4.56)
Petición de Víctor: el botón 3 lleva solo un «1» verde cuando está TARIFA.xls, lista para generar. El rojo de las incompletas queda en el botón 4 y los .xls por renombrar, en «Estado de TARIFA.xls». La 3 sale sombreada si no hay TARIFA.xls ni incompletas, y ya no abre la ventana para renombrar .xls: eso solo desde «Estado de TARIFA.xls». Manual regenerado. Probado: las 534 pruebas de la Consola y una compilación de prueba en Windows. Sin probar: en Windows con la unidad de red. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/93

## 2026-12-04 14:13 — [DALI] Búsqueda del catálogo más rápida (v1.20.93)
Petición de Víctor: «La búsqueda cada vez es más lenta». Las búsquedas «que contenga» en el código SAP, los códigos de proveedor (que crecen con cada tarifa) y el nombre del proveedor no tenían índice; la migración `2026-12-04_indices_busqueda.sql` (aplicar a mano, no cambia datos) los crea. Además, el servidor lanza a la vez las consultas previas de la búsqueda, el navegador corta la búsqueda anterior al escribir otra letra, y si una búsqueda tarda más de 1,5 s el registro de Render apunta `[BUSQUEDA LENTA]` con lo que tardó cada paso. PR: controlpedidosprincesscanarias-coder/dali-sap-articulos-app#39.

## 2026-12-04 13:15 — [Consola Registro Info] «Seleccionar proveedor SAP» no respondía; el 100 % se elige solo (v10.4.54)
Petición de Víctor, caso BIMBO DONUTS CANARIAS SLU. La ventana para elegir el proveedor SAP no respondía al pulsar porque una línea que la colocaba en pantalla daba un error (corregido; el error ya estaba). Ahora, si solo un proveedor coincide al 100 %, se elige sin preguntar, y volver a pulsar «Crear Registro Info» con la ventana abierta la trae delante en vez de abrir otra. Manual regenerado. Probado: pruebas nuevas (una pulsando de verdad el primer proveedor) y las 532 de la Consola, más una compilación de prueba en Windows. Sin probar: en Windows con la tarifa real. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/92

## 2026-12-04 13:03 — [Consola Registro Info] Los .xls por renombrar, en «Estado de TARIFA.xls»; en el botón 3, solo las incompletas (v10.4.52)
Petición y decisión de Víctor: el número azul del botón 3 contaba los .xls pendientes de renombrar a TARIFA.xls. Ahora va en el recuadro «Estado de TARIFA.xls» («N por renombrar», y pulsarlo es como Buscar), y en el botón 3 queda solo el rojo de las tarifas [INCOMPLETO], el mismo que en el botón 4. Manual regenerado. Probado: las 527 pruebas de la Consola. Sin probar: en Windows. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/91

## 2026-12-04 12:30 — [Consola Registro Info] RINFO exprés: aviso claro con el antiguo de baja y el nuevo sin Registro Info (v10.4.50)
Pregunta de Víctor: «¿por qué no me da la opción de sustitución?» (10100154 y 10104167). El antiguo ya estaba dado de baja en SAP en sus 10 hoteles, así que no había nada que retirar: basta con «Crear desde cero» para el nuevo. El aviso decía «No se encontró Purchasing» y confundía: ahora dice que el nuevo no tiene Registro Info y que el antiguo ya está de baja. La lista de hoteles bloqueados ya no se corta. Probado: pruebas nuevas, las 526 de la Consola y la búsqueda con sus archivos reales en una carpeta temporal. Sin probar: en Windows. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/90

## 2026-12-04 11:09 — [Consola Registro Info] RINFO exprés: los dados de baja con su Registro Info y la guía para quitar la marca (v10.4.48)
Petición de Víctor, con el caso 10103365 de MILO: en el RINFO exprés, un material dado de baja en SAP sale ahora con su número de Registro Info (se copia con el botón derecho) y los hoteles bloqueados, y el botón «Cómo quitar la marca de borrado en SAP» abre la guía paso a paso. Corregido además un error que ya estaba: un Registro Info marcado entero para borrar salía como «sin Registro Info» y dejaba intentar crearlo desde cero, que SAP rechaza. Manual regenerado. Probado: pruebas nuevas y las 525 de la Consola. Sin probar: en Windows con el Purchasing real. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/88

## 2026-12-04 11:04 — [Consola Registro Info] Acción 3 sombreada sin tarifas que tratar y con dos números (v10.4.46)
Petición de Víctor: la Acción 3 sale sombreada mientras no haya tarifas que tratar. A su derecha lleva, en azul, las tarifas del proveedor por generar (los .xls de TARIFAS) y, en rojo, las [INCOMPLETO]: el mismo número y el mismo rojo que en la Acción 4, para saber cuál es cuál. Si hay un .xls sin renombrar, al pulsar la 3 se abre la ventana para elegirlo. Manual regenerado. Probado: pruebas nuevas y las 522 de la Consola. Sin probar: en Windows. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/87

## 2026-12-04 10:39 — [Consola Registro Info] RINFO exprés: «Sustituir materiales» en un solo RINFO (v10.4.46)
Petición de Víctor, con el caso de AHUMADOS CANARIOS SA: «la idea son 4 materiales, 2 nuevos y 2 a retirar, se sustituyen entre sí». Si el RINFO exprés encuentra unos materiales con Registro Info y otros sin él, ofrece «Sustituir materiales». En una ventana se ponen el precio de los nuevos, el día del cambio y los hoteles, y sale **un solo RINFO** con las bajas de los que salen (desde la víspera) y las altas de los que entran (desde ese día). Lo hace el RINFO completo de siempre; el catálogo y la web quedan con los que salen a 0 y los nuevos con su precio. Manual regenerado con la ventana nueva. Probado: pruebas nuevas, también de punta a punta con el generador real y datos inventados, y las 517 de la Consola. Sin probar: en Windows ni importado en SAP. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/86

## 2026-12-04 10:21 — [Consola Registro Info] Los «distintos de la web» que no lo eran dejan de salir (v10.4.44)
Caso real de Víctor con la v10.4.42: DALI 12588 y 13362 salían en cada envío como distintos (proveedor IPS con el nombre antiguo en la web y el nuevo en el Excel). La web ya tenía el nombre nuevo y contestaba «sin cambios»; era la copia de la web que guarda la Consola en el PC la que se había quedado con el antiguo, porque solo se pone al día con los artículos que cambian. Ahora, tras cada envío, lo que la web ya tenía igual se apunta en esa copia. Nada que corregir en la web ni en DALI. Probado: pruebas nuevas, también de punta a punta con una web falsa (falla sin el arreglo), y las 507 de la Consola. Sin probar: en Windows con la web real. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/85

## 2026-12-04 09:45 — [Consola Registro Info] «Siguen distintos de la web» dice cuáles (v10.4.42)
Petición de Víctor, con el log del día: «Siguen distintos de la web: Datos DALI: 2… ¿CUÁLES?». El aviso solo daba el número. Ahora sale debajo una línea por artículo (hasta 20) con el código DALI, el dato y su valor en la web y en el Excel. Manual regenerado. Probado: pruebas nuevas, también de punta a punta con una web falsa, y las 504 de la Consola. Sin probar: en Windows con la web real. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/84

## 2026-12-04 07:40 — [DALI] Proveedores parecidos: sin lo que va entre paréntesis (v1.20.92)

**Petición de Víctor (4 dic 2026):** que «Buscar proveedores parecidos» junte también los nombres que solo se diferencian por un añadido entre paréntesis, como marca DALI algunos cambios de nombre («BTV SL (PERSEO)» → «BTV SL»). Era el caso de los 12 artículos que la Consola no podía aplicar en la web porque estaban los dos proveedores.

- **Cambiado:** al comparar nombres ya no cuenta lo que va entre paréntesis. Pantalla y manual de administración al día. Las abreviaturas («PROD.» y «PRODUCTOS») siguen sin juntarse.
- **Pruebas:** backend 143 y frontend 35; manual regenerado con datos inventados. Sin probar: con los proveedores reales.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/38

## 2026-12-04 07:19 — [DALI] Duplicidades de proveedores e imágenes sin mirar uno por uno (v1.20.91)

**Petición de Víctor (4 dic 2026):** «¿Se puede saber si existen duplicidades sin tener que mirar uno por uno?» (en Fusionar proveedores). Pidió las dos opciones que se le ofrecieron.

- **Añadido:** en Administración → Fusionar proveedores, «Buscar proveedores parecidos» (nombres iguales sin tildes, signos ni «S.L.»/«S.A.», o con una letra de diferencia, con los artículos de cada uno, y «Preparar» para rellenar origen y destino) y, en «Reparar imágenes antiguas», «Revisar todos los proveedores» (qué proveedores tienen imágenes repetidas, con cuántos grupos y artículos, y «Ver» para abrirlos). Las dos solo buscan: fusionar y borrar siguen pidiendo confirmación como siempre.
- **Pruebas:** backend 143 (5 nuevas con base falsa) y frontend 35; manual de administración regenerado con datos inventados. Sin probar: con los proveedores e imágenes reales.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/37

## 2026-12-04 06:40 — [DALI] La importación del catálogo solo escribe y fecha los artículos que cambian (v1.20.90)

**Petición de Víctor (4 dic 2026):** que «Importar Excel → Catálogo completo» ponga la fecha de actualización solo en los artículos que de verdad cambian, no en todos.

- **Causa:** cada importación fechaba los ~30.000 artículos y reescribía todos los códigos de proveedor. La Consola Registro Info de cada PC volvía a descargarse todo el catálogo al sincronizar (su botón 3 se quedaba sombreado un buen rato) y sus envíos daban choques falsos («editado en la web después de la última sincronización»).
- **Cambiado:** se compara cada fila del Excel con la de la base, por bloques, en todas las columnas (también la equivalencia), sin contar como cambio vacíos, espacios, números escritos como texto ni decimales de más en el precio. Solo se guardan y fechan los artículos nuevos o que cambian; igual con los códigos de proveedor. «Solo EQUIVALENCIAS» también fecha solo las que cambian. El resultado dice cuántos eran nuevos, cuántos cambiaron y cuántos seguían igual. «Última actualización» sigue contando la importación aunque no cambie nada (la hora se guarda aparte).
- **Pruebas:** backend 138 (9 nuevas con base falsa: dos importaciones iguales no marcan nada la segunda vez; un precio, un nombre o una equivalencia marcan solo ese artículo y la Consola solo recibe esos) y frontend 35; manual de administración regenerado. Sin probar: con la base real y la Consola en Windows.
- **Pendiente para Víctor:** aplicar `database/migraciones/2026-12-04_importacion_solo_cambios.sql` en Supabase. Tras desplegar, importar el mismo catálogo dos veces (la segunda debe decir «0 cambiados») y comprobar que la Consola se pone al día en segundos.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/36

## 2026-12-03 20:40 — [Consola Registro Info] Manual regenerado con las capturas al día (v10.4.40)
Petición de Víctor: «regenerar» el manual de la Consola (el texto de la columna «Conversión DALI - SAP» estaba corregido, pero el PDF no se había podido regenerar). Las 32 capturas se han rehecho con datos inventados; se ha revisado el manual frente al código actual y se ha añadido que la ventana principal se queda como estaba al terminar un RINFO; PDF e índice de «Consultar el manual» copiados dentro de la app. Probado: el PDF página a página, la consulta del manual y las 501 pruebas de la Consola. Sin probar: abrirlo desde el `.exe` en Windows (llega con la próxima compilación). PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/83

## 2026-12-03 20:17 — [Control Pedidos] Prueba del hotel de pruebas al día con los datos de prueba del proveedor (v12.34.52)

**Petición de Víctor (3 dic 2026):** `tests/test_hotel_pruebas.py` fallaba en `main` con 2 de 21 comprobaciones: el correo al proveedor y la propuesta de alertas de un pedido del hotel GC iban a `ana@proveedor.invalid, proveedor.real@example.com` en vez de solo al proveedor «real».

- **Causa:** la prueba había quedado desfasada; la aplicación funciona bien. Desde v12.34.46 los datos de prueba comunes (`sembrar_e2e`) dan a «Proveedor Prueba» un contacto principal propio («Ana Contacto», para el botón derecho de la ficha). Como **todos** los contactos principales reciben el correo como «Para:» (`_get_proveedor_emails_principales`, comportamiento de siempre), al añadir la prueba su contacto «Real» salían los dos. No intervienen `_redirigir_correo_pruebas` ni los contactos por hotel.
- **Corregido (solo la prueba):** antes de crear su contacto «Real», quita la marca de principal a los contactos sembrados del proveedor.
- **Pruebas** (Postgres local): `test_hotel_pruebas` 21 de 21, `test_flujo` 85, `huella_app` y `huella_bd` idénticas.
- PR: https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-princess/pull/154

## 2026-12-03 20:45 — [Consola Registro Info] «Códigos SAP faltantes» con DALI repetidos: una casilla y un formato por fila (v10.4.36)
Petición de Víctor: si la tarifa del proveedor trae un DALI repetido, cada fila sale con su propio formato y su propia casilla (antes compartían la casilla y salía el mismo formato en las dos). Se pone el código SAP en la fila que se quiere conservar y las filas de ese DALI que quedan sin código se quitan de la tarifa; si no se pone en ninguna, no se quita ninguna. Manual regenerado. Probado: pruebas nuevas de punta a punta con una tarifa inventada (fallan sin el cambio) y las 493 de la Consola. Sin probar: en Windows con la tarifa real. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/82

---

## 2026-12-03 20:30 — [Control Pedidos / Infra] Scripts del PC de Central en el repositorio, con la copia diaria corregida (v12.34.50)

**Petición de Víctor (3 dic 2026):** «guárdalos en el repositorio».

- **Origen confirmado del «solo lectura» de las 17:10:** `backup_pedidos.py` (copia diaria del PC de Central, 17:00) se conectaba con `set_session(readonly=True, autocommit=True)`. Eso deja **toda la conexión** en solo lectura y, por el puerto 6543 de Supabase (conexiones compartidas), se contagiaba a Control Pedidos.
- **Nueva carpeta `scripts_pc/`** (copia de referencia de lo que se ejecuta en el PC, con su README):
  - `backup_pedidos.py` corregido: el solo lectura es de la propia transacción (`BEGIN READ ONLY`) y no deja nada en la conexión; si falla una tabla, sigue con las demás.
  - `backup_pedidos.bat` y `restore_agent.bat` **sin la contraseña** y por el puerto **5432** (conexión propia mientras dura el script).
  - `restore_agent.py` revisado (no contamina conexiones) e instrucciones de la copia (`INSTRUCCIONES_BACKUP.md`).
- **Pruebas:** nueva `tests/test_scripts_pc.py` (23 comprobaciones, sin BD): sin contraseñas, puerto 5432 y sin solo lectura de toda la conexión; detecta la versión antigua. Comprobado con Postgres local que la línea antigua deja el ajuste en la conexión y la nueva no.
- **Pendiente en el PC de Central:**
  1. Sustituir `backup_pedidos.py`.
  2. Cambiar `:6543/` por `:5432/` en los dos `.bat`.
  3. Cambiar la contraseña de la base (se compartió en una conversación).
- PR: https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-princess/pull/153

## 2026-12-03 18:30 — [Control Pedidos / Infra] Conexiones en solo lectura: protección, limpieza de los avisos del Organizador y errores con detalle (v12.34.48)

**Petición de Víctor (3 dic 2026):** al guardar un proveedor salía «Error inesperado (ref. 6493d1)».

- **Causa (probable, pendiente de confirmar con el script):** desde las 17:10 fallaba todo lo que escribía en Control Pedidos («cannot execute UPDATE in a read-only transaction»), pero la base admitía escrituras (`SHOW default_transaction_read_only` = off; 195 MB de 500). Coincide con la copia diaria de las 17:00 del PC de Central (`backup_pedidos.py`): si un programa deja su conexión compartida de Supabase en solo lectura, la siguiente petición que la recibe no puede escribir. Ya pasó el 12 nov y en v12.32.03.
- **Protección:** si una escritura llega a una conexión en solo lectura por un ajuste de sesión, se repara, se repite y esa conexión no se reutiliza. Si es la base entera la que está en solo lectura (p. ej. disco lleno), no se toca.
- **Corregido:** tras un fallo de escritura, la lectura de los avisos del Organizador ya no falla («current transaction is aborted»); y el registro de un error no capturado lleva el detalle (antes salía vacío).
- **Añadido:** limpieza diaria (04:10) de los avisos del Organizador **ya leídos de hace más de 7 días**, por tandas (`bridge_notificaciones`, 65 MB, no se limpiaba nunca).
- ⚠️ **Borra datos en producción:** la primera noche, los avisos leídos acumulados (hasta 100.000; si hay más, las noches siguientes). Se puede repetir sin problema.
- **Pruebas:** `tests/test_avisos_organizador.py` (13 comprobaciones) y las de siempre con base local, bien. `test_hotel_pruebas` falla 2 comprobaciones igual que en `main` (fallo anterior, aparte). Queda revisar `backup_pedidos.py` en el PC de Central.
- PR: https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-princess/pull/152

## 2026-12-03 16:30 — [Catálogo Asignaciones] La Consola junta las equivalencias de su Excel con las de la web (v1.20.89, Consola v10.4.38)

- Petición de Víctor: la Consola no borra la columna «Conversión DALI - SAP» (la conserva de su Excel al regenerar), pero «como regenera el Excel catálogo completo en cualquier PC cuando se instala la Consola, esta última columna también la debería actualizar, complementando la info existente en la web con la del Excel y al contrario».
- En cada envío a la web, la Consola baja a su Excel las equivalencias de la web y sube las que solo tiene el Excel. Si un artículo tiene un valor distinto en cada lado, manda la web (decisión de Víctor); la web solo rellena las vacías. Un vacío no borra nada.
- Web: dos rutas nuevas para la Consola (`GET /admin/catalogo/equivalencias` y `POST /admin/catalogo/equivalencias/completar`). Consola: `app/comun/equivalencias_web.py`.
- Probado con pruebas automáticas (129 del backend, 491 de la Consola). Queda: probarlo en Windows con la web real y regenerar el PDF del manual de la Consola (el texto ya está cambiado).
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/35 y https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/80

---

## 2026-12-03 15:45 — [Catálogo Asignaciones] «Pegar equivalencias» desde cualquier PC (v1.20.88)

- Petición de Víctor: poder copiar la columna «Conversión DALI - SAP» entera y actualizarla desde cualquier PC, sin depender del de la oficina; «si pego siempre empezaría por el código 1 y terminaría en el último sin saltos; si se pegan menos valores que códigos existentes, daría error».
- Nuevo cuadro «Pegar equivalencias» en Administración → Importar Excel. La columna pegada va en el orden del catálogo completo (por código DALI) y tiene que traer un valor por artículo: si faltan o sobran, error y no se guarda nada. Con dos columnas (código y valor) va por código. Primero «Comprobar» (cuántas cambian y una muestra) y luego «Guardar» (solo las que cambian).
- La Consola no borra esa columna al regenerar el catálogo completo: la conserva del archivo anterior.
- Manual de administración regenerado (datos inventados). 126 pruebas del backend y 35 del frontend; probado en Chromium con el modo demo.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/34

---

## 2026-12-03 15:15 — [Consola Registro Info] Calendario para las fechas del RINFO exprés (v10.4.32)
Petición de Víctor: en el RINFO exprés, las fechas «Desde» y «hasta» se eligen con un calendario, con el botón 📅 o pulsando en la casilla. Se puede seguir escribiéndolas a mano o usar los atajos. Manual regenerado. Probado: pruebas nuevas (fallan sin el cambio) y las 485 de la Consola. Sin probar: en Windows. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/81

---

## 2026-12-03 15:00 — [Catálogo Asignaciones] Equivalencias automáticas al guardar el Excel de la carpeta de red (v1.20.87)

- Petición de Víctor: «¿Podría ser que la última columna del catálogo completo se mantenga también siempre actualizada? Es decir, que cuando hago cambios manuales en el Excel, estos se suban a la web… sin tener que ir a Administración → Importar Excel».
- El agente del PC de la oficina mira cada minuto el `catalogo-dali-completo.xlsx` de la carpeta de red. Cuando se guarda un cambio, en uno o dos minutos sube el archivo y la web actualiza solo la columna «Conversión DALI - SAP» (como «Solo EQUIVALENCIAS»). La primera vez solo apunta cómo está el archivo, y lo que escribe el propio agente no se vuelve a subir.
- «Importar Excel» lo explica y dice cuándo fue la última subida automática. Se apaga en Render con `EQUIVALENCIAS_AUTO=0`.
- Manual de administración regenerado (datos inventados).
- Para que funcione hay que copiar el `importar_excel_agente.py` nuevo en el PC de la oficina. Sin migraciones.
- Probado con pruebas automáticas (118 del backend, 7 del agente, 35 del frontend); queda por probar con la carpeta de red real.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/33

---

## 2026-12-03 11:45 — [Consola Registro Info] Las líneas con precio 0 de origen no pasan a la TARIFA final (v10.4.30)
Petición de Víctor: si la tarifa del proveedor trae una línea con precio 0, ya no pasa a la TARIFA final; la consola las lista en naranja. Las que quedan a 0 por un descuento se mantienen, en rojo como siempre, y un precio vacío no se toca. Manual regenerado. Probado: pruebas de punta a punta con una tarifa inventada (fallan sin el cambio) y las 483 de la Consola. Sin probar: en Windows con una tarifa real. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/79

---

## 2026-12-03 11:30 — [Catálogo Asignaciones] «Asignaciones locales» carga mucho más rápido (v1.20.86)

- Aviso de Víctor: «¿Es normal que tarde mucho esta opción en aparecer la info?» (la pantalla se quedaba en «Cargando…»).
- Causa: las asignaciones se pedían a la base de datos de 1.000 en 1.000 una detrás de otra, tras esperar a la limpieza de caducadas, y la tabla pintaba todas las filas de golpe.
- Ahora se piden de 4 en 4 a la vez, la limpieza se hace como mucho cada 10 minutos y la tabla pinta 200 filas con «Mostrar más» (los filtros buscan en todas). El log de Render dice cuántas filas y cuánto tarda cada carga.
- Probado con 6.000 asignaciones inventadas: la tabla aparece en 0,3 s (antes 1,9 s). Queda por comprobar con los datos reales.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/32

---

## 2026-12-03 11:15 — [Consola Registro Info] La Consola no se oculta al terminar un RINFO (v10.4.28)
Petición de Víctor: al terminar un RINFO, por cualquier camino, la ventana de la Consola se minimizaba. Desde «Purchasing encontrado» el RINFO ocultaba la propia ventana principal al acabar (también al cancelar o fallar). Ahora la Consola sigue como estaba y la ventana de finalización sale encima de ella; si la Consola estaba minimizada, vuelve a verse. Probado: pruebas nuevas (fallan sin el cambio) y las 480 de la Consola. Sin probar: en Windows. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/78

---

## 2026-12-03 11:00 — [Organizador] Cierre automático a las 22:00 con aviso para reiniciar el equipo (v4.18.84)

**Petición de Víctor (3 dic 2026):** «que el Organizador de escritorio se cierre solo todos los días a las 22:00, pero que primero lance un mensaje bonito que quede en la pantalla sobre cualquier otra aplicación indicando que debería reiniciar el equipo».

- **Cómo funciona:** a las 22:00 el Organizador abre el aviso «Fin de la jornada: reinicia el equipo» como un proceso aparte (el mismo programa con `--aviso-reinicio`) y se cierra como con la ✕, guardando la agenda. El aviso queda siempre encima y sigue en pantalla sin el Organizador, con «🔄 Reiniciar ahora» (reinicia Windows en 1 minuto) y «Entendido».
- **El texto del aviso** da motivos reales para reiniciar: memoria y recursos, actualizaciones de Windows y del antivirus pendientes, conexiones y sesiones abiertas, y lo que hace el Organizador al arrancar (versión nueva, sincronizar la agenda, conectarse al chat y a los avisos).
- **Cuándo cierra:** solo si estaba abierto a esa hora; abierto después de las 22:00, sigue hasta el día siguiente. Tras una suspensión, se cierra al despertar como mucho 2 horas después. En `config.json` → `cierre_diario` se puede desactivar o cambiar la hora en un equipo.
- **Archivos:** `app/services/cierre_diario.py`, `app/ui/aviso_reinicio.py`, `main_agenda.py` (la copia del aviso sale antes de cargar nada) y `main.spec`. El manual consultable y la fuente del manual de usuario llevan el apartado nuevo.
- **Pruebas:** `test_cierre_diario.py` (34 comprobaciones, añadida a la compilación) y el resto, todas bien. Además, el Organizador real en Linux con la hora a un minuto vista: se cerró solo y el aviso quedó en pantalla. Queda verlo en Windows.
- Va después de la v4.18.82, en la misma compilación. PR: https://github.com/controlpedidosprincesscanarias-coder/organizador-princess/pull/137

## 2026-12-03 10:00 — [Organizador] «Actualizar ahora» sin el aviso de «no se puede borrar» el anterior (v4.18.82)

**Petición de Víctor (3 dic 2026):** al instalar la versión nueva con «Actualizar ahora» salía que no se podía borrar la anterior.

- **Causa:** el instalador cerraba el Organizador al empezar, pero no comprobaba que Windows hubiera soltado `OrganizadorPrincess.exe` cuando iba a copiar el nuevo (antivirus revisándolo, otra sesión de Windows con el Organizador abierto o un cierre lento).
- **Instalador (`.iss`, se nota ya en esta actualización):** justo antes de copiar (`PrepareToInstall`) comprueba si el programa anterior sigue en uso y lo vuelve a cerrar, hasta ~12 s. Si Windows no lo suelta, lo aparta como `OrganizadorPrincess.exe.anterior1` (un programa abierto se puede renombrar, no borrar) y la versión nueva se copia en su sitio. Lo apartado se borra al terminar o en la siguiente instalación.
- **Organizador (`update_service.py`, se nota a partir de la actualización siguiente):** con el instalador ya lanzado, se cierra solo como con la ✕ (guarda la agenda) en vez de esperar a que lo cierren a la fuerza.
- **Lo demás no cambia:** ni los datos, ni la configuración, ni la copia portátil.
- **Pruebas:** `test_actualizacion.py` (34 comprobaciones, 8 nuevas) y el resto de pruebas del Organizador, todas bien. Queda probar en Windows: compilar el instalador (Inno Setup solo funciona allí) y actualizar con «Actualizar ahora».
- PR: https://github.com/controlpedidosprincesscanarias-coder/organizador-princess/pull/136

## 2026-12-02 22:00 — [Consola Registro Info] La barra se pone en marcha al empezar la Acción 2 (v10.4.26)
Petición de Víctor: después de la guía de los listados de SAP, la Acción 2 empezaba con la barra todavía en verde mientras traía lo cambiado en Catálogo Asignaciones, y parecía trabada. Ahora la barra se pone en amarillo y en marcha antes de empezar, como la Acción 3. Probado: la prueba nueva (falla sin el cambio) y las 476 de la Consola. Sin probar: en Windows. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/77

---

## 2026-12-02 21:45 — [Catálogo Asignaciones] Asignaciones locales: filtros encadenados (v1.20.85)
Petición de Víctor: «que los filtros actúen entre sí». En «Asignaciones locales», con un hotel elegido, «Proveedor local» solo ofrece los proveedores de ese hotel, y con un proveedor, «Hotel» solo ofrece sus hoteles. El estado y la búsqueda también recortan las dos listas; lo ya elegido se conserva para poder quitarlo. Probado: pruebas del frontend y del backend y `vite build`. Sin probar: en la web desplegada con datos reales. PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/31

---

## 2026-12-02 21:30 — [Catálogo Asignaciones] La pantalla de asignaciones locales enseña todas, no solo 1000 (v1.20.84)

Caso real de Víctor: las tarifas de los fruteros de cada isla, cargadas el día anterior, no salían en «Asignaciones locales» (ni filtrando por hotel).

- Causa: la pantalla pedía la lista de una vez y la base de datos devuelve como mucho 1000 filas; al cargar otra tarifa, las anteriores quedaban fuera de la lista. No se perdió nada y los hoteles las seguían viendo.
- Ahora la lista se lee de 1000 en 1000 hasta el final. «Buscar artículo» busca también por código SAP y por proveedor, sin acentos, y cada fila enseña su código SAP.
- 109 pruebas del backend y 31 del frontend. Se despliega solo al fusionar.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/30

---

## 2026-12-02 21:00 — [Consola Registro Info] Los códigos del proveedor, completos y sin «E+12» (v10.4.24)

Caso real de Víctor con la tarifa de UNILEVER: los códigos del proveedor (EAN de 13 cifras) salían en la tarifa nueva como «8,71052E+12».

- La Consola los escribe ahora como texto, con todas sus cifras, en la columna «CODIGO PROVEEDOR» de la TARIFA final y en «Código Proveedor» del catálogo.
- 475 pruebas. Probado con el archivo real en una carpeta temporal. Pendiente: verlo en Excel en Windows.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/76

---

## 2026-12-02 20:00 — [Consola Registro Info] El aviso de versión nueva, siempre por delante (v10.4.22)

Petición de Víctor: que el aviso de actualización prevalezca sobre cualquier otra ventana y que la ventana de elegir tarifa no salga mientras haya una versión nueva.

- El aviso sale siempre delante y no deja usar las demás ventanas hasta elegir. Con «Más tarde» se vuelve a lo que se estaba haciendo.
- La ventana «TARIFA.xls no encontrada» espera a que se cierre el aviso; si ya estaba abierta, se cierra y vuelve a salir después.
- Manual regenerado. 473 pruebas. Pendiente: probarlo en Windows.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/75

---

## 2026-12-02 19:00 — [Consola Registro Info] Varias Consolas a la vez y número de tarifas [INCOMPLETO] en el botón 4 (v10.4.20)

Petición de Víctor: trabajar varios compañeros a la vez con la misma carpeta del proyecto sin pisarse el catálogo, y ver junto a la Acción 4 cuántas tarifas quedan por revisar.

- Mientras una Consola escribe catalogo-dali-completo.xlsx deja una marca en RECURSOS (quién, en qué PC y desde cuándo). Las demás esperan, lo dicen en su consola y siguen solas en cuanto termina. Si una Consola se cierra de golpe, su marca caduca a los 15 minutos.
- El botón 4 muestra en rojo el número de tarifas [INCOMPLETO].
- Manual regenerado. 468 pruebas. Pendiente: probarlo en Windows con dos PCs.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/74

---

## 2026-12-02 18:00 — [Consola Registro Info] «Materiales a reactivar»: guía paso a paso con imágenes y códigos copiables (v10.4.18)

Petición de Víctor: explicar mejor cómo reactivar en SAP un registro info marcado para borrado, con imágenes y también en el manual, y poder copiar los códigos y los registros info con el botón derecho.

- La ventana explica cuatro pasos, con imágenes: buscar «Borrar registro info de compras»; en la primera pantalla, proveedor o registro info, material, org. compras y un centro, e Intro; desmarcar las peticiones de borrado y pulsar Grabar; repetir por cada centro.
- Enseña el proveedor SAP. El código, el registro info y el proveedor se copian con el botón derecho.
- Imágenes dibujadas con datos inventados. Manual regenerado. 460 pruebas. Pendiente: probarlo en Windows.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/73

---

## 2026-12-02 17:00 — [Consola Registro Info] RINFO exprés desde cero: nombre y teléfono del proveedor elegido (v10.4.16)

Caso real de Víctor con la v10.4.14: al cambiar el proveedor SAP propuesto por otro, el RINFO se creaba con el nombre del propuesto (dentro del archivo sí iba el elegido).

- El nombre del archivo es ahora el del proveedor SAP elegido.
- Si el elegido no es el proveedor asignado en DALI, el precio del catálogo no se cambia y la consola lo avisa.
- Al cambiar de proveedor se busca su teléfono (Purchasing de TARIFAS con su código o su última tarifa); si no aparece, el campo queda vacío para escribirlo.
- 458 pruebas. Pendiente: probarlo en Windows.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/72

---

## 2026-12-02 16:00 — [Consola Registro Info] RINFO exprés desde cero: el proveedor SAP también por su código (v10.4.14)

Petición de Víctor: además del proveedor que se propone, poder asignarlo por su código SAP, comprobado en el Excel de Proveedores de RECURSOS.

- Junto a «Proveedor SAP», el campo «o código SAP». Si el código está en Proveedores.xlsx se elige ese proveedor; si no, no queda ninguno elegido y no se genera.
- Manual regenerado. 454 pruebas. Pendiente: probarlo en Windows.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/71

---

## 2026-12-02 14:00 — [Consola Registro Info] RINFO exprés: precio al catálogo y a Catálogo Asignaciones, y precio 0 (v10.4.12)

Peticiones de Víctor sobre la Acción 7: que el precio llegue a Catálogo Asignaciones y que un precio 0 sea válido («puede que lo que se necesite sea marcar el artículo para borrado o desactivar»).

- «Corregir un precio» y «Precio nuevo desde» pasan el precio al catálogo y a Catálogo Asignaciones, solo en los artículos con ese proveedor asignado; la oferta puntual no (al acabar vuelve el precio anterior).
- Precio 0: la ventana pregunta cada vez si es para **marcar el material para borrado en SAP** (como el RINFO completo; en la hoja 1 solo si son todos sus hoteles) o un **precio 0,00 €**. El catálogo y la web quedan a 0.
- Manual regenerado. 452 pruebas. Pendiente: probarlo en Windows e importar en SAP un exprés con borrado.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/70

---

## 2026-12-02 12:30 — [Consola Registro Info] Acción 2 sombreada hasta que los dos listados de SAP sean nuevos (v10.4.12)

Petición de Víctor: que el botón 2 («Actualizar listado materiales SAP») esté sombreado y solo se active cuando los archivos de materiales sean más recientes que los cargados. Decisiones: hacen falta los dos (Productos.xlsx y Listas de productos.xlsx) y solo cuentan los archivos nuevos.

- Al terminar bien la Acción 2 se guardan las fechas de los dos listados en `RECURSOS/consola_listados_cargados.json` (en la carpeta del proyecto, para que todos vean lo mismo).
- El botón se comprueba al cambiar de proyecto y cada 10 s. La guía de los listados (Acciones 4 y 5) sigue lanzando la acción directamente.
- Manual regenerado. 440 pruebas. Pendiente: probarlo en Windows con la carpeta en G:.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/69

---

## 2026-12-02 09:00 — [Consola Registro Info] RINFO exprés: botones legibles y aviso de código fuera del catálogo (v10.4.12)

- Víctor, con una captura de la v10.4.10: «los botones verdes no se leen». En Windows, un botón desactivado pinta el texto gris sobre el verde. Ahora, desactivados, salen grises con el texto oscuro.
- «Crear desde cero» estaba desactivado porque el código (10104161) no está asignado a ningún artículo DALI del catálogo, de donde salen el IGIC y el grupo de compras que pide SAP. El aviso ahora lo explica: asignarlo con la Acción 5 (o en Catálogo Asignaciones) y volver a buscar.
- 434 pruebas. Sale en la v10.4.12.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/68

---

## 2026-12-02 06:45 — [Control Pedidos] Ficha del proveedor: no se cierra al pulsar fuera, y botón derecho para copiar o pegar (v12.34.46)

Petición de Víctor: «que la ventana ficha proveedor no se cierre sola si pulsas fuera de la misma por error; también que los códigos, los nombres de proveedor y toda la info de contactos se puedan copiar solo con pulsar el botón derecho del ratón y, si la celda está vacía, que sea pegar. Como funciona actualmente en Catálogo Asignaciones y en la Consola Registro Info».

- La ficha del proveedor ya no se cierra al pulsar fuera. Se cierra con ✕, «Cancelar», Esc o al guardar.
- Botón derecho en la ficha: sobre un campo con texto (nombre, códigos, contactos, teléfonos, correos, observaciones…) lo copia; sobre un campo vacío, pega lo copiado. En la tabla de Proveedores (todos los roles) copia el código SAP, el código DALI, el nombre y cada dato de los contactos. Aviso «✔ Copiado / Pegado» junto al ratón; con Mayús + botón derecho sale el menú normal del navegador, como en la Consola.
- Errores antiguos corregidos, cada uno en su commit: los contactos de la tabla de Proveedores se pintaban como HTML (un nombre con «<» o «&» se veía mal); un proveedor con comillas dobles en el nombre no se podía elegir en la lista del proveedor de la ficha del pedido; y los datos de demostración de los manuales tenían la fecha fija de noviembre, por lo que en diciembre la captura del techo de gastos salía incompleta.
- Manuales de Comprador y Hotel con el botón derecho explicado; los tres regenerados con datos inventados.
- Pruebas en local: e2e en navegador con los tres roles (70 pasos, con un paso nuevo para la ficha y la tabla de Proveedores) y huellas sin cambios. Queda por comprobar en Render tras desplegar.
- PR: https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-princess/pull/131 (historial en https://github.com/controlpedidosprincesscanarias-coder/organizador-princess/pull/123)

---

## 2026-12-01 23:00 — [Consola Registro Info] RINFO exprés desde cero: proveedor, teléfono y hoteles (v10.4.10)

- Víctor preguntó si, creando desde cero solo con los códigos SAP, la Consola recaba todo y pregunta lo necesario. Faltaba: el proveedor no se preguntaba, el teléfono salía vacío y los hoteles sin marcar.
- Ahora el proveedor SAP se ve en la ventana (si hay varios parecidos en Proveedores.xlsx, se elige; sin elegir no se genera), el teléfono sale de la última TARIFA del proveedor y salen los 10 hoteles marcados, que se pueden desmarcar (decisión de Víctor). El resto, del catálogo y del RINFO de siempre; periodo y precio, en la ventana.
- 433 pruebas; manual al día. Sale en la v10.4.10.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/67

---

## 2026-12-01 22:30 — [Consola Registro Info] Copiar y pegar con el botón derecho en toda la Consola (v10.4.10)

- Petición de Víctor: «copiar los códigos y el texto de los materiales simplemente pulsando el botón derecho del ratón, como ya ocurre en Catálogo Asignaciones; si es una celda vacía, entonces a la inversa».
- En todas las ventanas: sobre una celda o campo con contenido, copia; sobre un campo vacío donde se puede escribir, pega. En la consola de mensajes copia el código pulsado o la línea. Aviso «✔ Copiado / Pegado» junto al ratón; las contraseñas no se copian. En la Acción 5, el menú para copiar la fila entera pasa a Mayús + clic derecho.
- 430 pruebas; manual regenerado. Sale en la v10.4.10.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/66

---

## 2026-12-01 22:00 — [Consola Registro Info] RINFO exprés: se ve el aviso «sin Purchasing» con «Crear desde cero» (v10.4.10)

- Víctor, con una captura de la v10.4.08: sin Purchasing para el material, la ventana no dejaba avanzar.
- El aviso con «Descargar el Purchasing de SAP» y «Crear desde cero» quedaba escondido debajo del pie: la ventana no crecía. Ahora se agranda y se ve; «Crear desde cero» crea el RINFO del material con el catálogo, Proveedores.xlsx y el Purchasing original de RECURSOS, como el RINFO de siempre.
- 422 pruebas. Sale en la v10.4.10.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/65

---

## 2026-12-01 21:30 — [Consola Registro Info] «OC ISLAS CANANARIAS» se queda como estaba (v10.4.08)

- Víctor: «esto no es un error, estaba correcto así como estaba». Se deshace el cambio de la entrada anterior: el RINFO sigue escribiendo «OC ISLAS CANANARIAS» en la descripción de la organización de compras, como siempre. La v10.4.06 ya estaba compilada con el cambio: sale en la v10.4.08.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/64

---

## 2026-12-01 21:00 — [Consola Registro Info] Acción 7: RINFO exprés, ofertas y correcciones de precio (v10.4.06)

- Petición de Víctor: «crear RINFO pero de solo uno o varios materiales de un mismo proveedor, para cargar ofertas puntuales y/o corregir precios mal cargados sin tener que cargar todo el RINFO».
- Botón 7: se escriben los códigos SAP, la Consola los busca en el Purchasing más reciente de TARIFAS y enseña una línea de tiempo por hotel con lo que hay ahora en SAP y cómo quedará. Tres modos (oferta puntual, corregir un precio, precio nuevo desde una fecha); un precio para todos los hoteles o uno distinto en alguno.
- El archivo «RINFO EXPRES <PROVEEDOR> [fecha].xlsx» lleva solo esos materiales, con las fechas explícitas: al acabar la oferta vuelve el precio anterior hasta su fin. Sin Purchasing, se ofrece descargarlo de SAP o crear el Registro Info desde cero.
- Corregido: el RINFO escribía «OC ISLAS CANANARIAS»; SAP la llama «OC ISLAS CANARIAS».
- 422 pruebas; manual regenerado. Queda importar en SAP un exprés de un solo material antes de usarlo de verdad.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/63

---

## 2026-12-01 21:00 — [Catálogo Asignaciones] Las asignaciones locales caducan por fecha y borrado completo por hotel (v1.20.83, Activo Operacional v1.18.6)

- Petición de Víctor: «Necesito que caduquen por fecha; si no se carga una nueva, el usuario volvería a ver lo que corresponde por asignaciones de catálogo y rutómetro», con botón de borrado completo por centro, y que las cargas de la Consola no interfieran con las asignaciones locales.
- Al importar una tarifa local se elige «Válida hasta» (propuesta desde el «Periodo:» del Excel). Desde el día siguiente el hotel vuelve a ver el proveedor general y su Rutómetro; la asignación sale como CADUCADA y a los 30 días se borra sola. Las ya cargadas valen hasta el 31/12/2026 (decisiones de Víctor).
- En «Asignaciones locales»: columna «Válida hasta», filtro de estado y botón «Borrar todas las de {hotel}» (o solo un proveedor en ese hotel).
- Comprobado sin cambios: la Consola solo cambia el proveedor y el precio generales, y en los hoteles con asignación local sigue mandando la local; un artículo inactivo no se ve en ningún hotel.
- Activo Operacional aplica la misma caducidad en el dossier de cada hotel.
- ⚠️ Migración `2026-12-01_asignaciones_locales_caducidad.sql` a aplicar a mano en Supabase antes de fusionar (pone el 31/12/2026 a las asignaciones ya cargadas).
- Manual de administración regenerado (datos inventados). Probado con pruebas automáticas (105 del backend y 29 del frontend en Catálogo, 13 en Activo Operacional) y en Chromium con datos inventados; queda por probar con la base de datos real.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/29 y https://github.com/controlpedidosprincesscanarias-coder/activo-operacional-princess/pull/7

---

## 2026-12-01 13:00 — [Catálogo Asignaciones] Clic derecho para copiar códigos y artículos (v1.20.82)

- Petición de Víctor: «¿Es posible que cuando se pulse con el botón derecho del ratón sobre los códigos o artículos se copie para poder pegar donde sea necesario?».
- En la tabla del catálogo, el clic derecho sobre el código DALI, el código SAP, el código del proveedor o el nombre del artículo lo copia tal como se ve y muestra «Copiado» junto al ratón. En esas casillas no sale el menú del navegador ni se abre la ficha; las casillas con «—» siguen como antes. Para todos los usuarios y en las vistas DALI y SAP.
- Manual de hotel regenerado (datos inventados) con el recuadro «Copiar un código o un artículo».
- Probado en Chromium en modo demo (hotel y administración); 93 pruebas del backend y 26 del frontend. Queda por probar en Windows con Edge o Chrome.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/28

---

## 2026-12-01 12:00 — [Catálogo Asignaciones] Soltar el Excel arrastrándolo en «Importar asignación local» (v1.20.81)

- Petición de Víctor: «Necesito reconfigurar, en el apartado Administración · Importar asignación local, la carga arrastrando archivo, que no funciona».
- Causa: el recuadro «Tarifa del proveedor local» solo se podía pulsar; no recibía archivos arrastrados, así que la tarifa no quedaba cargada y «Importar» seguía en gris. «Importar Excel» tenía el mismo fallo.
- Ahora las dos pantallas usan una pieza común: el archivo soltado queda cargado igual que el elegido, se acepta por la extensión (.xlsx o .xls), el recuadro se marca al pasar por encima y avisa si no es un Excel o si son varios archivos. La zona de imagen y PDF de la ficha avisa también si se sueltan varios.
- Probado en Chromium en modo demo con un Excel inventado; 93 pruebas del backend y 22 del frontend. Queda por probar arrastrando desde el Explorador de Windows.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/27

---

## 2026-12-01 10:00 — [Consola Registro Info] Sin la ventana «Completado con advertencias» (v10.4.06)

- Petición de Víctor: «pienso que este aviso ya no es necesario, las nuevas versiones tienen info y ventanas mucho más informativas».
- Al generar o reprocesar una TARIFA con duplicados o artículos sin descripción ya no sale esa ventana: el resumen va a la consola (lo que hay que revisar, en amarillo), la ventana de SAP faltantes se abre sola y la Acción 4 se enciende.
- 396 pruebas; manual regenerado. Sale en la v10.4.06.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/62

---

## 2026-11-30 08:00 — [Chat] Chat web para iPhone (y cualquier navegador), con notificaciones (v1.10.0)

**Petición de Víctor (30 nov 2026):** «¿sería posible la aplicación móvil para iPhone?». Decisión: en vez de una app de la App Store (habría que hacerla de nuevo, cuesta una cuenta de Apple de unos 99 € al año y Apple revisa cada versión), un chat web que se añade a la pantalla de inicio y funciona como una app.

- **Dirección:** `https://proxy-chat.controlpedidosprincess-canarias.workers.dev/movil/`, por el mismo Worker del chat. En el iPhone: Safari → Compartir → «Añadir a pantalla de inicio». Funciona también en Android y en el ordenador.
- **Qué tiene:**
  - General y Control Pedidos fijos arriba, como en Android;
  - privados y grupos en tiempo real, no leídos;
  - fotos, documentos, vídeos y voz (escuchar); enviar fotos y documentos;
  - responder, copiar y eliminar; conversación nueva;
  - notificaciones con el chat cerrado (iOS 16.4 o posterior).
  - Crear grupos, reenviar, grabar voz y los sonidos se siguen haciendo desde el Organizador o Android.
- **Entrar:** con el usuario y la contraseña de Control de Pedidos. El chat los comprueba con `/api/bridge/login` (el del Organizador y Android) y no guarda la contraseña. «Recordar en este dispositivo» vale 30 días; deja de valer antes si cambia la contraseña o se desactiva el usuario.
- **Notificaciones:** Web Push, solo a los servicios de Apple, Google, Mozilla y Microsoft. Necesitan las claves `CHAT_VAPID_PUBLICA` y `CHAT_VAPID_PRIVADA` en Render (se generan con `herramientas/generar_claves_push.py`); sin ellas, el chat web va sin notificaciones.
- **Lo demás no cambia:** Control Pedidos, el Organizador y la app de Android siguen igual. En el chat solo se añaden rutas, dos tablas (migración automática e idempotente) y un evento.
- **Pruebas:** `tests/test_chat.py` entero (153), nueva `tests/test_web.py` (82, cifrado comprobado con la librería de referencia) y nueva `tests/e2e_web.py` (dos personas en un navegador del tamaño de un iPhone). Queda por probar en un iPhone real y con Control de Pedidos de verdad.
- PR: https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-chat/pull/18

## 2026-11-25 23:58 — [Catálogo Asignaciones] Enlace firmado del PDF de documentación faltante (v1.20.80)

**Petición de Víctor (25 nov 2026):** «¿Catálogo Asignaciones y Activo Operacional están bien?», dentro de la revisión de seguridad de las cuatro web.

- **Hallazgo:** el PDF de documentación faltante que se envía a cada proveedor (`GET /export/documentacion-faltante-pdf/:idProveedor`) se abría sin sesión con solo el número del proveedor, que es correlativo: cualquiera podía descargar los de todos.
- **Arreglo:** el enlace del correo lleva ahora una firma (`?firma=`, HMAC del id con una clave del servidor; `backend/src/utils/enlaceDocumentacion.js`). Sin firma, o con la de otro proveedor, responde 403 con una página que pide que se reenvíe el correo. No caduca: el PDF se recalcula al abrirlo, como antes.
- **Enlaces ya enviados** (decisión de Víctor): los antiguos sin firma siguen valiendo hasta el **15 de diciembre de 2026** incluido (`ENLACES_ANTIGUOS_HASTA`). No hay que añadir nada en Render ni aplicar migraciones.
- **Activo Operacional:** revisado sin cambios (`npm audit` sin fallos, rutas públicas limitadas al inicio y cierre de sesión y a los enlaces firmados).
- **Pruebas:** backend con 93 pruebas OK (7 nuevas en `enlaceDocumentacion.test.mjs`), frontend con 18 pruebas OK y compilación OK. Queda por probar en producción el enlace de un correo nuevo y el de uno antiguo.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/26

## 2026-11-25 23:50 — [Control Pedidos / Infra] Revisión de seguridad de las cuatro web: pypdf al día (v12.34.44)

Petición de Víctor (25 nov 2026): «¿Puedes revisar la seguridad de mis aplicaciones? Son todas web y recientemente se descubrió un agujero serio de seguridad en el código habitual de las web».

- Se revisaron Control Pedidos, el servidor del chat, Catálogo Asignaciones y Activo Operacional. Las librerías se pasaron por los comprobadores oficiales de fallos conocidos (`pip-audit` y `npm audit`) y se repasaron los agujeros típicos: consultas a la base de datos, cabeceras, cookies, CORS y modo depuración.
- No apareció ningún aviso nuevo de Flask, Express o React que les afecte. Los fallos graves publicados este mes son de PHP, Drupal, WordPress, NGINX y Tomcat, que no se usan.
- Único hallazgo, en Control Pedidos: la librería que lee los PDF (pypdf 6.21.2) tenía 7 fallos publicados. Un PDF manipulado podía dejar el servidor bloqueado o sin memoria. Pasa a la 6.21.4.
- El chat, Catálogo Asignaciones y Activo Operacional: sin ninguna librería con fallos conocidos y sin agujeros típicos.
- PR: https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-princess/pull/120

---

## 2026-11-25 23:20 — [Organizador] Chat más seguro: marca de Internet en los adjuntos, y vídeos con el reproductor (v4.18.80)

Petición de Víctor (25 nov 2026): «Con el chat del organizador de escritorio, ¿hay que realizar algún arreglo de seguridad?».

- Se revisó todo lo que hace el chat de escritorio con lo que llega de otros. Lo importante ya estaba bien: solo se abren directamente fotos, PDF, Office, texto, audio y vídeo (un programa solo se enseña en el Explorador, sin ejecutarse), las descargas solo vienen del almacén del chat, los nombres se limpian, los enlaces solo se abren si son páginas web y la contraseña va cifrada con Windows.
- Lo que faltaba: los archivos del chat se guardan ahora con la **marca de Internet**, como los navegadores. Word, Excel y PowerPoint los abren en «Vista protegida» y no ejecutan macros, y Windows avisa antes de ejecutar nada. Antes, un `.doc` o `.xls` con macros recibido por el chat se abría como un archivo de confianza del PC.
- Corregido: los vídeos enviados como archivo se abren con el reproductor de Windows (solo se enseñaban en Descargas). Manual de usuario regenerado.
- PR: https://github.com/controlpedidosprincesscanarias-coder/organizador-princess/pull/111

---

## 2026-11-25 22:40 — [Chat] Sin error de gunicorn al apagar el servidor (v1.9.2)

Petición de Víctor (25 nov 2026): «Arregla el error de gunicorn del servidor del chat».

- Desde gunicorn 25, cada vez que el servidor del chat se apagaba (en cada despliegue de Render) salía en el registro un error `eventlet.timeout.Timeout: 2.0 seconds`. Lo provocaba el «control socket» de gunicorn 25, una interfaz de administración que el chat no usa y que no se lleva bien con eventlet.
- Nuevo `gunicorn.conf.py`, que gunicorn lee solo al arrancar y que lo desactiva. El comando de arranque de Render no cambia.
- No afecta a los mensajes, al Organizador ni a la app móvil. Las pruebas del chat pasan ya enteras.
- PR: https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-chat/pull/17

---

## 2026-11-25 22:00 — [Chat móvil / Chat] Auditoría de seguridad de la app móvil (v1.0.26 / v1.9.1)

Petición de Víctor (25 nov 2026): «¿puedes auditar la seguridad de la apk? Que no exista ningún tipo de puerta por donde alguien o algo pudiera entrar en el móvil».

- **La puerta importante:** una app de Android (`.apk`) enviada por el chat se abría en el móvil con el instalador, y la app del chat tiene permiso para instalar (lo usa para actualizarse). Ahora el servidor del chat (v1.9.1) no deja enviar apps (`.apk`, `.xapk`, `.aab`…, también con doble extensión) y la app móvil (v1.0.26) no las abre, guarda ni comparte aunque lleguen.
- **Actualizaciones del móvil:** solo con su comprobación SHA-256 y descargadas de GitHub por https. Antes, una Release sin `.sha256` se instalaba sin comprobar. Se usa la `.apk` que corresponde a su `.sha256` (la Release trae dos).
- **Avisos:** otra app del móvil ya no puede abrir el chat en una conversación con un título inventado; solo lo hacen los avisos de la propia app, con una clave privada.
- **Cambio de móvil:** ningún dato de la app (sesión, contraseña, ajustes) pasa a otro móvil ni a la copia de Google.
- Revisado y correcto: conexiones solo cifradas, contraseña cifrada en el móvil, ninguna clave en el código, adjuntos solo del almacén del chat, enlaces solo http/https, nada de la app accesible para otras apps.
- Pendiente anotado en el chat: un traceback de gunicorn 25 al apagar el servidor (ya pasaba antes; no afecta a los mensajes).
- PR: https://github.com/controlpedidosprincesscanarias-coder/chat-movil-princess/pull/19 y https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-chat/pull/16

---

## 2026-11-25 17:55 — [Chat móvil] Mensaje claro sin conexión y «Sin conexión a internet» en la cabecera (v1.0.24)

Petición de Víctor (25 nov 2026), con una captura en modo avión: «Revisar el mensaje cuando no existe conexión en el chat móvil». Salía el error técnico de Android en inglés («Unable to resolve host…») y la cabecera se quedaba en «Conectando…».

- Ahora el aviso dice: «Sin conexión a internet. Comprueba los datos móviles o el wifi: el chat se conectará solo en cuanto vuelva». Hay textos claros también cuando el chat tarda en responder o la wifi no deja abrir una conexión segura.
- La cabecera dice «🔴 Sin conexión a internet» y, al volver la conexión, el chat se reconecta solo.
- No cambia el servidor del chat ni el Organizador.
- PR: https://github.com/controlpedidosprincesscanarias-coder/chat-movil-princess/pull/18

---

## 2026-11-23 16:00 — [Consola Registro Info] Acción 3: la barra de progreso se pone en marcha al pulsar (v10.4.04)

- Petición de Víctor: «cuando pulso la Acción 3 tarda mucho en cambiar la barra de progreso y parece que se ha quedado bloqueado».
- La Acción 3 (y la reinscripción de un [INCOMPLETO]) trae primero lo cambiado en Catálogo Asignaciones y lee el catálogo, y mientras tanto la barra seguía en verde. Ahora pasa a amarilla en movimiento en cuanto se pulsa («Trayendo lo cambiado en Catálogo Asignaciones…», «Preparando la TARIFA…» y los pasos de siempre).
- 395 pruebas. Sale en la v10.4.04.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/61

---

## 2026-11-23 15:00 — [Consola Registro Info] La sesión caduca cada día y Categoría valoración distinta solo de los códigos en uso (v10.4.00)

- Petición de Víctor: «la verificación de usuario que realiza la consola al inicio queda grabada en mi PC, ¿no sería conveniente que caduque diariamente?». Ahora la contraseña guardada vale solo ese día: al día siguiente se pide de nuevo (con el email puesto) y, si la Consola sigue abierta al cambiar el día, se pide antes de la siguiente acción («Cancelar» no la cierra; la acción no se hace).
- Petición de Víctor: la «Categoría valoración distinta según el centro» de la Acción 2 solo se avisa para los códigos SAP en uso en el catálogo y la web; los demás no se tienen en cuenta.
- 393 pruebas; manual regenerado. Sale en la v10.4.00.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/60

---

## 2026-11-23 14:00 — [Consola Registro Info] Salto a la v 10.4.00 (v10.4.00)

- Petición de Víctor: «la siguiente versión sumamos dos al del centro y 0 al final, v 10.4.00».
- La próxima compilación de la Consola será la **v10.4.00** (aunque la v10.2.100 siga en borrador), y las siguientes 10.4.02, 10.4.04… El último número va siempre con dos cifras, como en el Organizador. Para otro salto basta con poner la versión nueva en el código.
- Corregido: al pulsar el número de versión, las novedades se pedían con la etiqueta «v10.4.0» y no habrían salido.
- La v10.4.00 incluye lo que iba a salir en la v10.2.102: teléfono del proveedor desde el Purchasing (comprobado con los archivos de AHUMADOS CANARIOS SA: 606717855) y plantilla de la Acción 6 completa.
- 383 pruebas; manual regenerado con «v 10.4.00».
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/59

---

## 2026-11-23 13:30 — [Consola Registro Info] Teléfono del proveedor desde el Purchasing y plantilla completa (v10.2.102)

- Petición de Víctor: «si existe un Purchasing del proveedor, asignar el teléfono que tenga asociado al Excel de la tarifa que se crea e indicar al usuario que lo revise; cuando se crea a la inversa, también rellenar todos los campos correctamente».
- **TARIFA final (Acción 3):** si en TARIFAS hay un Purchasing del proveedor (el mismo que rellena REGISTRO INFO), su teléfono se pone en «Teléfono:» y la consola avisa en amarillo para revisarlo. No pisa un teléfono ya escrito. También al reprocesar un [INCOMPLETO]. Los hoteles no se toman del Purchasing (una tarifa puede ser de solo algunos).
- **Plantilla de la Acción 6:** «Código:» con el código DALI del proveedor (de su última TARIFA final; si no hay, el de SAP) y «Dto.(%)» con «0 línea» / «0 general», como la TARIFA final.
- 379 pruebas; manual regenerado. Saldrá en la v10.2.102 (la v10.2.100 sigue en borrador).
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/58

---

## 2026-11-23 13:00 — [Consola Registro Info] Bajas solo en los hoteles de la tarifa y sigla SU (v10.2.100)

Víctor mandó el log del RINFO de AHUMADOS CANARIOS SA LP: una tarifa de un solo hotel (La Palma) con un Purchasing de todos los hoteles.

- ⚠️ Error grave corregido: los 34 materiales que no venían en la tarifa de LP (son de las tarifas de Gran Canaria-Tenerife y de Fuerteventura) se marcaban para borrar en el Registro Info entero, lo que en SAP los borra en todos los hoteles. Ahora solo se dan de baja en los hoteles de esa tarifa, y los que solo están en otros hoteles no se tocan. No hay que importar el RINFO de AHUMADOS LP generado a las 10:02; si ya se importó, revisar esos materiales en SAP.
- La sigla de Suite Princess pasa a ser SU (antes ST, que se sigue leyendo), y la columna REGISTRO INFO es más ancha.
- 376 pruebas y manual regenerado. Queda por regenerar y probar en Windows el RINFO de AHUMADOS LP.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/57

---

## 2026-11-23 12:00 — [Consola Registro Info] La web espera a la guía de los listados de SAP: un solo envío completo (v10.2.98)

Petición de Víctor, con el log de AHUMADOS CANARIOS SA: al guardar códigos SAP nuevos, la web recibía primero solo los códigos y después, con la Acción 2, sus datos. Quería un único envío con todo completo y quitar la pregunta «Confirmar actualización SAP», que ya sobraba.

- Si los códigos aún no están en Productos.xlsx, no se envía nada hasta contestar a «Faltan los listados de SAP actualizados». Con «Ya están en RECURSOS», la Acción 2 lo completa y lo envía todo de una vez, sin volver a preguntar. Con «Más tarde» se envían ya los códigos, como antes.
- Se mantiene el aviso de duplicados, porque hay que corregirlos antes de crear el RINFO.
- 371 pruebas y manual regenerado. Queda por probar en Windows.
- Junto con el aviso de Purchasing desactualizado, saldrá en la v10.2.98, porque la v10.2.96 ya está publicada.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/56

---

## 2026-11-23 11:00 — [Consola Registro Info] Aviso de Purchasing desactualizado al crear el RINFO (v10.2.98)

Pregunta de Víctor: si la tarifa ya trae todos los Registros Info, ¿hace falta el Purchasing? Sí: de él salen los periodos de precio que ya tiene SAP, los datos de cada hotel, las bajas y el formato que SAP acepta, y tiene que estar descargado después de la última importación. Víctor aceptó que la Consola avise cuando no lo parece.

- Al crear el RINFO, la ventana «Purchasing encontrado» avisa en naranja, y la consola también, en dos casos: si la tarifa lleva Registros Info que el Purchasing no tiene, o si hay un RINFO de ese proveedor guardado después del Purchasing.
- Lleva un botón con los pasos para descargarlo de SAP. No impide seguir: si ese RINFO no se llegó a importar, se continúa.
- Con los archivos reales de COMERCIAL YU FONG SL no sale ningún aviso, como debe.
- 9 pruebas nuevas (369 en total) y manual regenerado. Queda por probar en Windows, en la unidad G:.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/55

---

## 2026-11-23 09:30 — [Consola Registro Info] Revisión con datos reales y corrección en la Acción 6 (v10.2.94)

Víctor mandó el log de la mañana con la tarifa, el Purchasing y el RINFO reales de COMERCIAL YU FONG SL.

- Todo lo nuevo funcionó bien: el recuadro de HOTELES encima de la tabla, la columna REGISTRO INFO (completa salvo en los 2 materiales nuevos, que aún no tienen número en SAP) y el RINFO sin preguntar los centros, «Sin incidencias detectadas».
- Error corregido en la Acción 6: si la plantilla se genera desde un RINFO de la Consola, los materiales nuevos habrían salido con Registro Info «1» y «2», que son números provisionales. Ahora salen vacíos.
- 360 pruebas. Queda por probar en Windows la Acción 6 arrastrando el archivo.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/54

---

## 2026-11-22 22:10 — [Organizador] «Mi Usuario» se rellena solo y Admin pide la contraseña una vez al día (v4.18.78)

Petición de Víctor (22 nov 2026): «si el usuario está registrado en Control Pedidos, que directamente quede cumplimentado este apartado sin necesidad de que se tenga que rellenar, siempre editable», y que para Administración sirva la misma contraseña.

- Al entrar en Admin con la contraseña de Control de Pedidos, «Mi Usuario» guarda sola la cuenta si faltaba, o si cambió la contraseña del mismo usuario. El chat y los avisos se ponen en marcha sin reiniciar.
- Siempre editable: un usuario distinto puesto a mano no se sustituye nunca.
- Decisión de Víctor: con la cuenta guardada, Admin pide la contraseña solo la primera vez de cada día.
- Corregido: los textos de Mi Usuario hablaban todavía de Telegram. Manuales de usuario y de administrador regenerados.
- PR: https://github.com/controlpedidosprincesscanarias-coder/organizador-princess/pull/99

---

## 2026-11-22 21:30 — [Control Pedidos] Botón «📘 Manual»: consultar y descargar el manual sin salir de la aplicación (v12.34.42)

Petición de Víctor: «colocamos también el botón de manual en el menú de la izquierda como hicimos en el de catálogo de asignaciones? Botón, se abre nueva ventana con consultas y posibilidad de descarga».

- Botón nuevo **«📘 Manual»** en el pie fijo del menú, en la misma fila que «⚙ Administración» (decisión de Víctor).
- Abre una ventana con un buscador, «Consultar el manual»: se escribe la duda y salen los apartados del manual que la explican, con su página y una frase del texto. Al pulsar uno se abre el PDF en esa página. Debajo, «Abrir» y «Descargar PDF» de cada manual. Es la misma búsqueda que en Catálogo Asignaciones y en la Consola Registro Info, sin Internet.
- Qué ve cada uno (decisión de Víctor): hotel, el manual de Hotel; compras, el de Comprador y el de Hotel; admin, los tres. Lo comprueba también el servidor.
- El generador de manuales crea ahora, junto a cada PDF, el índice para buscar, con la página de cada apartado.
- Manuales de Hotel, Comprador y Administrador regenerados con datos inventados, con un apartado sobre el botón.
- Pruebas en local: prueba nueva de los manuales (qué ve cada rol, índices completos y la búsqueda), e2e en navegador con los tres roles (67 pasos) y huellas regeneradas por las 3 rutas nuevas. Queda por comprobar en Render tras desplegar.
- PR: https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-princess/pull/106 (historial en https://github.com/controlpedidosprincesscanarias-coder/organizador-princess/pull/98)

---

## 2026-11-22 20:50 — [Control Pedidos] Botón fijo «⚙ Administración» con todos los apartados en una ventana (v12.34.40)

Petición de Víctor: «Necesito reconfigurar el apartado ADMINISTRADOR tal y como hicimos con CATÁLOGO ASIGNACIONES, es decir, un único botón fijo que abre una nueva ventana con todos los apartados».

- Las 10 pantallas de administración salen del menú lateral (antes, 4 bloques «· Admin»). El menú se queda con «Principal» y «Gestión».
- Botón nuevo **«⚙ Administración»**, fijo al pie del menú, encima de la versión. Lleva el aviso rojo de Integridad.
- Al pulsarlo se abre una ventana por encima de la pantalla, con tarjetas agrupadas por temas: Datos maestros, Usuarios y accesos, Alertas y avisos, Listados SAP y Sistema. Cada tarjeta explica en una línea para qué sirve.
- Decisiones de Víctor: el botón se llama «⚙ Administración» y va abajo; compras y hotel también lo ven, atenuado, y la ventana les sale en gris («🔒 Solo administradores»); es una ventana superpuesta; «Cargar listados DALI / SAP» y «Confirmar albaranes sueltos» están en la ventana y siguen también en Pedidos.
- Solo cambia la navegación: las pantallas, los endpoints y los permisos que comprueba el servidor son los mismos.
- Pruebas en local: e2e en navegador con los tres roles (64 pasos, con las pantallas abiertas desde la ventana) y huellas de rutas y de respuestas por rol sin cambios. Manuales de Administrador, Comprador y Hotel regenerados con datos inventados. Queda por comprobar en Render tras desplegar.
- PR: https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-princess/pull/105 (historial en https://github.com/controlpedidosprincesscanarias-coder/organizador-princess/pull/97)

---

## 2026-11-22 15:00 — [Consola Registro Info] Columna REGISTRO INFO y recuadro de HOTELES encima de la tabla (v10.2.94)

Petición de Víctor: añadir a la tarifa una columna con el Registro Info de SAP de cada material, tanto en la que se crea desde cero como en la que se crea desde un RINFO.

- La columna nueva, REGISTRO INFO, va detrás de DESCUENTO, así que no se mueve ninguna columna de antes.
- En la plantilla para el proveedor (Acción 6), el número sale del propio RINFO o Purchasing.
- En la TARIFA final (Acción 3), se copia del Purchasing de ese proveedor que haya en TARIFAS, el mismo que se usa para crear el RINFO. Si no hay ninguno, queda vacía. Al reprocesar una tarifa [INCOMPLETO] se completan los de los códigos SAP nuevos.
- Decisión de Víctor: rellenarla con el Purchasing aunque sea antiguo, porque los Registros Info no cambian.
- El recuadro de HOTELES pasa encima de la tabla (columnas FORMATO a REGISTRO INFO), para que la tarifa no se ensanche tres columnas más. La frase «DESCUENTOS YA APLICADOS EN PRECIO FINAL» pasa debajo de «Dto.(%)». Lo pidió Víctor al ver la captura del manual.
- 4 pruebas nuevas (359 en total) y manual regenerado. Queda por probar en Windows con un Purchasing real.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/53

---

## 2026-11-22 13:00 — [Consola Registro Info] Acción 6: Generar plantilla Tarifa desde RINFO (v10.2.94 / v10.2.96)

Petición de Víctor: un paso nuevo, «Generar plantilla Tarifa desde RINFO», para arrastrar un RINFO o un Purchasing y sacar una tarifa; es el paso «Crear / Actualizar Registro Info SAP» al revés.

- El botón 6, antes en construcción, abre una ventana donde se arrastran uno o varios RINFO o Purchasing (o se eligen con «Examinar…»). Las plantillas salen en TARIFAS sin más preguntas, con el resumen en la consola.
- Sale una tarifa por proveedor, con sus artículos, el precio vigente, el código de proveedor, el teléfono y los hoteles. Si los precios cambian según el hotel, sale una por cada grupo de hoteles con los mismos precios.
- El proveedor rellena en amarillo el periodo, PRECIO NUEVO y FECHA INICIO. Cuando la devuelve, se usa tal cual para crear el RINFO: manda el precio nuevo donde esté y se propone su fecha de inicio.
- No salen los registros marcados para borrar ni los precios caducados. Los escalados llevan el precio base y se avisan en la consola. Nunca se pisa un archivo.
- Decisiones de Víctor: la plantilla es para enviar al proveedor; una por proveedor; los hoteles con los mismos precios juntos; va en el botón 6; lo devuelto entra directo en el RINFO.
- 18 pruebas nuevas (355 en total) y manual regenerado. Queda por probar en Windows: arrastrar desde el Explorador y la ida y vuelta con un Purchasing real.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/52

---

## 2026-11-22 10:00 — [Consola Registro Info] Teléfono del proveedor y hoteles en la TARIFA: el RINFO no los pregunta (v10.2.94)

Petición de Víctor: añadir a la TARIFA un hueco para el teléfono del proveedor y otro con las siglas de los 10 hoteles, marcando con ✔ a los que se aplica, para que la creación del RINFO sea directa, sin paradas, y para que el futuro paso «Generar plantilla Tarifa desde RINFO» pueda rellenarlos; si la tarifa no trae un dato, se sigue preguntando.

- La TARIFA final (Acción 3) lleva **«Teléfono:»** en la fila 4 (antes una fila vacía) y, a la derecha de la cabecera, el recuadro **HOTELES** con GY IT LP TA ST MG GC MT JN FV y una casilla con lista desplegable «✔» (también vale una X). Salen en blanco. La tabla no se mueve.
- **Crear / Actualizar Registro Info SAP:** con un teléfono válido (8 a 10 cifras) y algún hotel marcado, no abre esas dos ventanas y lo dice en la consola; si falta alguno, su ventana de siempre. Las tarifas antiguas funcionan igual que antes.
- Decisiones de Víctor: el recuadro en la cabecera (no en otra hoja), esas siglas, las fechas se siguen preguntando y las casillas salen sin marcar.
- 17 pruebas nuevas (337 en total). Manual regenerado con la cabecera nueva. Queda por probar en Windows con una tarifa real y Excel (la lista desplegable y que se lea lo marcado).
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/51

---

## 2026-11-21 12:30 — [Catálogo Asignaciones] Menú igual para todos y ventana «⚙ Administración» (v1.20.79)

Petición de Víctor: un menú de la izquierda más entendible, igual para todos, con un botón de administración atenuado para quien no es administrador, que abra una ventana con todas las opciones: activas las que cada uno puede usar y el resto visible pero en gris.

- El menú solo lleva las categorías del catálogo. La antigua sección «Gestión», que obligaba a desplazarse, pasa a una ventana.
- Botón **⚙ Administración** en el pie del menú, siempre a la vista: en color para los administradores (con las solicitudes de acceso pendientes) y atenuado para los demás.
- La ventana tiene los 4 grupos de siempre (Catálogo, Proveedores y documentación, Accesos, Sistema). Las opciones que no se pueden usar salen en gris con el motivo: «Solo administradores», «Solo el administrador principal» o «No tienes este permiso».
- Decisiones de Víctor: solo categorías en el menú, el nombre «Administración», un hotel también puede abrir la ventana (todo en gris) y los mismos 4 grupos.
- El servidor sigue comprobando cada permiso. Sin migraciones. Manuales de hotel y de administración regenerados.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/25

---

## 2026-11-20 23:55 — [Chat móvil] Sonidos por chat o grupo; General y Control Pedidos fijos arriba (v1.0.22)

Peticiones de Víctor (20 nov 2026): «que se pueda cambiar el sonido de los mensajes, pudiendo elegir diferentes según el chat o grupo» y «que el grupo general y el de control pedidos queden fijos arriba; justo debajo, los últimos utilizados, el último el primero».

- **Sonidos:** en Ajustes, el sonido general (selector de tonos del móvil). En el menú ⋮ de cada conversación, «🔔 Sonido de este chat»: un tono, «🔕 Silencio» o «Como el general». Cada persona elige los suyos y se guardan solo en ese móvil.
- Android no deja cambiar el sonido de un canal de avisos: cada cambio crea un canal nuevo y borra el anterior.
- **Orden de la lista:** General y «Control Pedidos» fijos arriba. Debajo, la última conversación utilizada primero (un mensaje enviado o recibido, o abrirla en el móvil).
- No cambia el servidor del chat.
- PR: https://github.com/controlpedidosprincesscanarias-coder/chat-movil-princess/pull/17

---

## 2026-11-20 23:50 — [Organizador] Sonidos del chat por conversación y botón Manual consultable (v4.18.76)

Peticiones de Víctor (20 nov 2026): «que desde Herramientas o Administrador se pueda cambiar el sonido de los mensajes, pudiendo elegir diferentes según el chat o grupo» y «que el botón manual del organizador funcione como el del chat móvil, que al pulsar se pueda realizar consultas y también descargar el manual completo».

- **Sonidos del chat:** uno general y otro para cada chat o grupo: 8 tonos, un `.wav` propio o «🔕 Silencio». Se eligen en el ⋮ de la conversación, en el 🔔 de la burbuja y en Administración → «🔔 Sonidos del chat». Sin cambiar nada suena como siempre.
- Decisiones de Víctor: cada persona elige los suyos; se guardan solo en ese equipo; no se sincronizan con el móvil ni tocan el servidor del chat.
- **Botón «Manual»:** abre un manual para consultar, con buscador y apartados, como el del móvil. Abajo, «Abrir el manual completo» y «Guardar una copia…» del PDF.
- Corregido: la compilación automática no se paraba si fallaba la prueba de la sincronización de la agenda. El manual decía que la agenda es «de cada PC».
- Manuales de usuario y de administrador regenerados.
- PR: https://github.com/controlpedidosprincesscanarias-coder/organizador-princess/pull/92

---

## 2026-11-20 23:45 — [Infra] Cada sesión de Claude trabaja sola en los 7 proyectos

Petición de Víctor: que cualquier sesión de Claude, al pedirle algo de cualquiera de los 7 proyectos, trabaje directamente en el que corresponda, abra sola las PR necesarias y solo pida fusionar, como la sesión de hoy.

- Bloque nuevo, igual en los 7 `CLAUDE.md` (sección común «Forma de trabajar con Víctor»). Cada sesión:
  - elige ella sola el repositorio;
  - añade el que le falte, sin esperar a que se lo pidan;
  - abre siempre las PR, también las del historial compartido;
  - nunca fusiona hasta oír «fusionar»;
  - pregunta solo las decisiones de negocio.
- Las sesiones se abren en claude.ai/code (un chat normal de Claude no puede tocar los repositorios), con los 7 repositorios, el entorno «Default» y los permisos en modo automático.

---

## 2026-11-20 23:15 — [Catálogo Asignaciones] Zona «Manual»: consultar y descargar el manual desde la web (v1.20.78)

Petición de Víctor: una zona para consultar y descargar el manual, como en las otras aplicaciones.

- Botón **📘 Manual** en el pie del menú. Escribes la duda y salen los apartados del manual que la explican, con su página; al pulsar uno, se abre el PDF en esa página. También se puede abrir o descargar el manual entero.
- Un usuario de hotel ve su manual; un administrador, el de hotel y el de administración. Solo con la sesión iniciada.
- Usa la misma búsqueda que «Consultar el manual» de la Consola Registro Info. Los dos manuales explican ya la zona nueva.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/23

---

## 2026-11-20 22:45 — [Catálogo Asignaciones / Consola Registro Info] Manuales al día con lo de hoy (v1.20.77 / v10.2.90)

Petición de Víctor: actualizar los manuales de la Consola y de Catálogo Asignaciones con todo lo de hoy.

- **Catálogo Asignaciones:** manual nuevo de **administración** (Gestión), de 24 páginas. Incluye importar el catálogo completo o solo las equivalencias, la columna «Conversión DALI - SAP», el correo automático y su página de descarga con contador, usuarios y permisos, y el resto de pantallas de Gestión. Hasta ahora solo había manual de hotel.
- **Consola:** manual con la v10.2.90. Explica la columna de equivalencias, que la Consola conserva, y el aviso de reactivar a mano en SAP también cuando solo están borrados algunos centros.
- Capturas con datos inventados.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/22 y https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/49

---

## 2026-11-20 22:00 — [Catálogo Asignaciones] Contador y pasos en la página de descarga del correo (v1.20.76)

Petición de Víctor: que quien recibe el correo vea que la descarga no se ha bloqueado.

- Al pulsar «Descargar catálogo completo», la página enseña los segundos que lleva generando el Excel, el % de la descarga y, al final, «✓ Catálogo descargado», o un mensaje claro si algo falla.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/21

---

## 2026-11-20 21:30 — [Catálogo Asignaciones] El enlace del correo abre una página con el botón de descarga (v1.20.75)

Aviso de Víctor: al pulsar el botón del correo automático, la pestaña se quedaba en blanco en `linkprotect.cudasvc.com`.

- Causa: el correo de la empresa pasa los enlaces por Barracuda, que analiza el destino antes de dejar pasar. El enlace generaba directamente el Excel completo, que tarda en crearse.
- Ahora el enlace abre una página ligera con el botón «Descargar catálogo completo», y el Excel se genera al pulsarlo. Los correos ya enviados siguen valiendo.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/20

---

## 2026-11-20 20:45 — [Consola Registro Info] Conserva la columna «Conversión DALI - SAP» al regenerar el catálogo

Petición de Víctor: que la Consola también trabaje con la columna de equivalencias que Catálogo Asignaciones (v1.20.74) añadió al final del catálogo.

- Antes, al regenerar `catalogo-dali-completo.xlsx` (final de la Acción 1 y Acción 2), la Consola lo escribía con 22 columnas y la columna se perdía en ese Excel.
- Ahora la conserva del catálogo anterior por código DALI, también cuando cambia el proveedor. No la envía a la web: las equivalencias solo se cargan en Catálogo Asignaciones con «Importar Excel».
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/47

---

## 2026-11-20 20:00 — [Catálogo Asignaciones] Columna «Conversión DALI - SAP» (equivalencias) (v1.20.74)

Petición de Víctor: una columna nueva al final del catálogo, guardada en Supabase, que por ahora solo se actualiza desde «Importar Excel», preguntando si se importa el catálogo completo o solo las EQUIVALENCIAS, y que salga en el Excel exportado y en el del correo automático.

- Importar Excel pregunta «Catálogo completo» o «Solo EQUIVALENCIAS». La segunda opción solo cambia esa columna en los artículos que existen.
- La exportación completa (Gestión, correo automático, agente local y Consola) lleva al final «Conversión DALI - SAP».
- ⚠️ Hay que aplicar a mano la migración `database/migraciones/2026-11-20_conversion_dali_sap.sql` de Catálogo Asignaciones.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/19

---

## 2026-11-20 19:15 — [Consola Registro Info] Aviso de reactivar en SAP con solo centros borrados y búsqueda doble (v10.2.90)

Al revisar el log de la tarifa OASISFISH que mandó Víctor (20 nov 2026) salieron dos errores:

- Cuando el Purchasing trae borrados en SAP solo los centros de un material (Hoja 2) y no su cabecera, la Consola quitaba la marca pero no avisaba de que hay que reactivarlo a mano en SAP. El log decía «ver aviso siguiente» y no salía nada. Ahora salen el aviso en la consola y la ventana «Materiales a reactivar manualmente en SAP».
- Al elegir un `.xls` para usarlo como TARIFA, la búsqueda se lanzaba dos veces (log duplicado). Ahora se lanza una vez.
- PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/46

---

## 2026-11-20 18:30 — [Catálogo Asignaciones] Correo automático con el catálogo completo (v1.20.73)

Petición de Víctor: un correo automático los miércoles y viernes a las 14:00 a dos cuentas configurables, con texto configurable y un botón para descargar el catálogo completo (como «Exportar catálogo») que pueda usar cualquiera que lo reciba; días y hora también configurables.

- Gestión → Sistema → «Correo del catálogo» (solo el administrador principal): activar, dos destinatarios, asunto, texto, días y hora de Canarias; «Enviar ahora» y «Anular el enlace vigente».
- El servidor de Catálogo Asignaciones mira cada minuto si toca y envía cada turno una sola vez, con su EmailJS.
- El botón del correo descarga el mismo Excel que «Exportar catálogo completo», sin iniciar sesión. Cada correo trae un enlace nuevo y el anterior deja de valer (decisión de Víctor: «hasta el siguiente envío»).
- ⚠️ Hay que aplicar a mano la migración `database/migraciones/2026-11-20_correo_catalogo.sql` de Catálogo Asignaciones. Sin ella no se envía nada.
- PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/18

---

## 2026-11-20 10:30 — [Consola Registro Info] Fuera las ventanas que solo informan (v10.2.88)

> La idea y el desarrollo de la aplicación Consola Registro Info, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (20 nov 2026, con captura de «Categoría valoración ambigua»): «revisar todos los mensajes ya obsoletos y eliminarlos».

**Cambios:**
- **Revisadas las ~55 ventanas de aviso de la Consola.** Se quitan las que solo repetían lo que dice la consola; ese resumen sigue en la consola, en naranja si conviene revisarlo. Entre ellas:
  - «Categoría valoración ambigua»;
  - «Actualización SAP completada con advertencias»;
  - «Procesado correctamente» y «Tarifa completada»;
  - «Caso irregular»;
  - «Códigos proveedor completados»;
  - incidencias de la descarga de DALI;
  - «Web parcialmente actualizada»;
  - «Catálogo Asignaciones sin actualizar».
- **Se quedan** las que piden decidir algo o avisan de algo que impide seguir: archivo abierto en Excel, duplicados que resolver, tarifa que queda [INCOMPLETO], errores al guardar.

**Probado:** 316 pruebas en verde y manual regenerado. **No probado:** en Windows. Sale en la próxima compilación (v10.2.88).

---

## 2026-11-20 09:00 — [Consola Registro Info] Acciones numeradas del 1 al 6; la 4 solo con tarifas [INCOMPLETO] (v10.2.86)

> La idea y el desarrollo de la aplicación Consola Registro Info, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (20 nov 2026): «Opción 3 pasa a la 2, 4 a 3, 5 desaparece (no se usa), 6 a 4 (sombreado y solo se puede utilizar si existen tarifas [INCOMPLETO] en la carpeta TARIFAS), 8 a 5, 7 a 6».

**Cambios:**
- **Botones del 1 al 6:**
  1. Organizar artículos DALI;
  2. Actualizar listado materiales SAP;
  3. Generar TARIFA final;
  4. Actualizar manualmente archivos [INCOMPLETOS];
  5. Asignar SAP pendientes;
  6. Tarifa de proveedor vacía (en preparación).
- Se quita «Abrir archivo última TARIFA procesada».
- **La Acción 4 sale sombreada** mientras no haya tarifas [INCOMPLETO] en TARIFAS, y se activa sola en cuanto aparece una (se comprueba cada 10 s).
- Los mensajes de la consola, las ventanas y el manual usan ya los números nuevos.
- **Corregido** (commit propio): dos avisos remitían a la «Acción 8» y a la «Acción 2» para generar el catálogo, cuando es la Acción 1.

**Probado:** 318 pruebas en verde; manual regenerado con todas las capturas y revisado. **No probado:** en Windows. Sale en la próxima compilación (v10.2.86).

---

## 2026-11-19 15:20 — [Consola Registro Info] RINFO: con varios Purchasing del mismo proveedor se usa el más reciente (v10.2.84)

> La idea y el desarrollo de la aplicación Consola Registro Info, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Revisión del log de SAP** que mandó Víctor (importación del RINFO de GRUPO DISTRIBUIDOR GARAU, 19 nov 2026): 4 errores «Ya existe el registro Info de compras».

- **Causa:** el RINFO se generó con el Purchasing del 18/11, de antes de importar el RINFO de ese día. La Consola, con varios Purchasing del mismo proveedor en TARIFAS, cogía el primero que encontraba, no el más reciente.
- **Arreglo:** ahora usa el más reciente y dice en la consola cuándo se descargó. En el manual, recuadro «Descarga el Purchasing después de cada importación».
- **Comprobado:** con los archivos de Víctor, las 2.450 condiciones importadas ya estaban en SAP con el mismo periodo y precio. No cambió ningún precio.

**Probado:** 311 pruebas en verde, en local. **No probado:** en Windows. Sale en la próxima compilación (v10.2.84).

---

## 2026-11-19 14:45 — [Organizador + Consola Registro Info] Manuales al día y tarjeta del chat que salía cortada (Organizador v4.18.74, Consola v10.2.84)

> La idea y el desarrollo del Organizador Princess y de la Consola Registro Info, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (19 nov 2026): «revisar los manuales del Organizador, chat y consola».

**Cambios:**
- **Organizador, manual de usuario:**
  - captura del chat con un enlace de vídeo y su tarjeta (datos inventados), con marca nueva;
  - apartado «Enlaces y vídeos» en los capítulos del chat y del móvil.
- **Organizador, corregido** (commit propio, antes de publicar la v4.18.74): la conversación no bajaba al llegar la miniatura de la tarjeta, que quedaba cortada abajo.
- **Chat en el móvil:** su manual (Ajustes → Manual de uso) ya tenía todo, con «Enlaces y vídeos» de la v1.0.20. Enlaza al PDF del Organizador, que ya está al día.
- **Consola, manual:**
  - la Acción 1 con ARTICULOS.htm;
  - la ventana de antes de la Acción 3, con captura nueva;
  - cambio de nombre del proveedor en DALI, código de proveedor que no acepta la web y presupuestos de Activo Operacional;
  - ya no salen las ventanas de «completado»;
  - avisos del RINFO en una sola línea.
  - Todas las capturas, con la v 10.2.84.

**Probado:** pruebas del Organizador (20) y de la Consola (308) en verde, y los dos PDF revisados página a página. **No probado:** en Windows.

---

## 2026-11-19 14:15 — [Chat + Chat móvil + Organizador] Enlaces pulsables, tarjeta de los vídeos web y vídeos dentro del chat (chat v1.9.0, móvil v1.0.20, Organizador v4.18.74)

> La idea y el desarrollo de Control Pedidos Princess Canarias (con su chat), del Chat en el móvil y del Organizador Princess, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (19 nov 2026, con un enlace de TikTok de ejemplo): «¿se podría poner reproductor automático de vídeos o vídeos web si se envían?». Decisiones de Víctor:
- los enlaces se abren en su app o en el navegador, con una tarjeta de vista previa en el chat;
- los vídeos enviados se reproducen al pulsarlos, no solos;
- el límite de 10 MB se queda;
- «en el chat de escritorio igual».

**Cambios:**
- **Servidor del chat (v1.9.0):** `GET /api/chat/vista-previa?url=` prepara la tarjeta (miniatura, sitio, título y autor) con el servicio oficial de TikTok y YouTube; de Instagram, solo el nombre. Solo esos sitios y por https: no es un proxy abierto. Solo se añade una ruta.
- **Chat en el móvil (v1.0.20):**
  - los enlaces se pueden pulsar y la tarjeta sale bajo los de vídeo;
  - los vídeos adjuntos se ven con ▶ y se reproducen dentro de la app al pulsarlos;
  - apartado «Enlaces y vídeos» en el manual de la app.
- **Organizador (v4.18.74):** enlaces subrayados que se abren en el navegador y la misma tarjeta, en la ventana del chat y en la burbuja. Los vídeos adjuntos salen con 🎬 y se abren con el reproductor de Windows.

**Probado** (en local, sin datos reales):
- pruebas del servidor sin red y la prueba completa con PostgreSQL local;
- pruebas y compilación de la app Android;
- las 20 pruebas del Organizador, con una burbuja con enlace y tarjeta pintada de verdad.
- Desde aquí, YouTube devolvió título, autor y miniatura; TikTok, solo el autor.

**No probado:** en el móvil real, en Windows ni desde Render (si TikTok da allí la miniatura). Orden de publicación: primero el servidor del chat; luego compilar y publicar la app y el Organizador.

---

## 2026-11-19 13:30 — [Consola Registro Info] Crear Registro Info más rápido y con menos avisos amarillos (v10.2.82)

> La idea y el desarrollo de la aplicación Consola Registro Info, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (19 nov 2026, log del RINFO de PRO A PRO): «¿por qué tarda este proceso RINFO tanto? Mucho log amarillo».

**Cambios:**
- **Velocidad:** al generar un RINFO desde un Purchasing existente, las filas absorbidas de la Hoja 3 se borran de una sola pasada. Con PRO A PRO, 690 filas salteadas tardaban 94 s; ahora 0,2 s, con el mismo resultado celda por celda.
- **Log:** «actualización J omitida (mismo precio)» y «absorción total» no piden hacer nada. Ahora salen en una sola línea informativa con la lista de materiales, en vez de una línea amarilla por material. Lo que hay que revisar sigue en amarillo.

**Probado:** 308 pruebas en verde y el borrado comparado con el Purchasing real, en local. **No probado:** el RINFO completo en Windows. Sale en la próxima compilación (v10.2.82).

---

## 2026-11-19 12:00 — [Consola Registro Info] Sin «Reinscripción completada» si todo va bien y log de la Acción 1 con ARTICULOS.htm (v10.2.80)

> La idea y el desarrollo de la aplicación Consola Registro Info, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (19 nov 2026): «la ventana blanca informativa pienso sobra».

**Cambios:**
- **Acción 4, al completar una tarifa:** «Reinscripción completada» y «Tarifa completada» ya no salen encima de la ventana de envío a la web. El resumen y el nombre del archivo van al log. Si hay duplicados, pendientes o un error al renombrar, el aviso sigue saliendo.
- **Acción 1 con `ARTICULOS.htm`:** el log ya no habla de ARTICULOS1 ni de ARTICULOS2.

**Probado:** 301 pruebas en verde. **No probado:** en Windows. Sale en la próxima compilación (v10.2.80).

---

## 2026-11-19 13:30 — [Consola Registro Info + Catálogo Asignaciones] Cambio de nombre del proveedor en DALI: mismo proveedor (Consola v10.2.78, Catálogo v1.20.72)

> La idea y el desarrollo de las aplicaciones Consola Registro Info y Catálogo Asignaciones, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (19 nov 2026, opción A): reconocer el cambio de nombre del proveedor en DALI. Esta vez arregla él a mano los precios de B Refreshing.

**Causa:** DALI pasó «B REFRESHING COMPANY S.L. ( BEBIDAS REFRESCANTES CANARIAS SL )» a «B REFRESHING COMPANY S.L.». Se comparaba solo el nombre, así que se tomó como un cambio de proveedor:
- en la Consola se vaciaron el código de proveedor y el precio de sus 12 artículos;
- la web dio de alta un proveedor nuevo y vació también sus precios.

**Cambios:**
- **Consola:** reconoce el cambio de nombre cuando todos los artículos de un proveedor pasan a un mismo nombre nuevo y no queda ninguno con el antiguo. Conserva el código y el precio, y manda el cambio de nombre a la web.
- **Catálogo Asignaciones:** renombra el proveedor existente, en vez de crear otro. Se conservan precios, códigos, imágenes, fichas y asignaciones locales.
- Un cambio de proveedor de verdad sigue como siempre.
- **Consola, aparte:** un código de proveedor que la web no acepta (caso del DALI 21905, «COMODIN») ya no se reenvía en cada envío. Se queda el de la web también en el Excel.

**Probado:** Consola, 301 pruebas en verde; Catálogo Asignaciones, 64 pruebas del backend en verde. **No probado:** en Windows con datos reales y la web desplegada.

**Pendiente:** antes de la próxima Acción 1, fusionar en Catálogo Asignaciones los dos proveedores de B Refreshing (Gestión → Proveedores → «Fusionar proveedores»).

---

## 2026-11-19 11:00 — [Consola Registro Info] Fuera las ventanas de resumen que repetían lo que enseña el envío a la web (v10.2.78)

> La idea y el desarrollo de la aplicación Consola Registro Info, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (19 nov 2026): «eliminar los avisos obsoletos ya que en las nuevas actualizaciones ya tenemos las ventanas con la info a publicar en web… revisar todos los puntos parecidos en la Consola».

**Cambios:**
- **Quitadas**, porque lo que dicen ya sale en «Cambios para Catálogo Asignaciones» y en el log:
  - «Actualización completada» de la Acción 1;
  - «Caso irregular — Proveedor Asignado cambió» al regenerar el catálogo;
  - los resúmenes de la Acción 3, de los códigos SAP faltantes (Acción 4) y de la Acción 8 cuando todo ha ido bien.
- **Se quedan** las ventanas que avisan de algo que revisar y no sale en el envío (códigos sin coincidencia, categoría ambigua, DALI no encontrados, códigos fuera de `Productos.xlsx`, avisos de la tarifa) y los errores.

**Probado:** 292 pruebas en verde. **No probado:** en Windows con la app abierta. Sale en la próxima compilación (v10.2.78).

---

## 2026-11-19 09:30 — [Consola Registro Info] Números de versión corregidos en la documentación

> La idea y el desarrollo de la aplicación Consola Registro Info, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (19 nov 2026). La compilación de las 09:22, publicada como **v10.2.74**, ya llevaba la Acción 3 guiada y la Acción 1 con ARTICULOS.htm. La regla de fechas de «Faltan los listados de SAP» sale en la próxima, la **v10.2.76**. Corregido en las dos entradas de abajo (ponían v10.2.76 y v10.2.78) y en README, CLAUDE.md e historial de la Consola. Sin cambios de funcionamiento.

---

## 2026-11-19 09:25 — [Consola Registro Info] «Faltan los listados de SAP»: la misma regla de fechas que antes de la Acción 3 (v10.2.76)

> La idea y el desarrollo de la aplicación Consola Registro Info, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (19 nov 2026): «arreglar para que todo funcione de la misma manera y evitar problemas futuros».

**Causa:** la ventana «Faltan los listados de SAP actualizados» (tras guardar códigos SAP en las Acciones 4 y 8) decía «descargado de nuevo» si la fecha del listado era posterior a la hora del PC. En la unidad G: esa fecha la pone el reloj del servidor; si no coincide con el del PC, un listado recién descargado podía no marcarse ✔. No se ha visto en real.

**Cambios:**
- Ahora, como en la ventana de antes de la Acción 3: se guardan las fechas de los listados al salir el aviso y cuenta como descargado de nuevo si la fecha ha cambiado. Una sola regla para las dos ventanas.
- Revisado el resto de la app: ningún otro sitio compara la fecha de un archivo con la hora del PC para decidir algo.
- Pruebas al día (292 en verde). README, CLAUDE.md e historial de la Consola al día. **Pendiente:** probarlo en Windows con la unidad G:. Para que llegue a los compañeros: compilar y publicar el borrador.

---

## 2026-11-19 08:40 — [Consola Registro Info] La Acción 1 también con ARTICULOS.htm (v10.2.74)

> La idea y el desarrollo de la aplicación Consola Registro Info, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (19 nov 2026): «cuando se pulsa la Acción 1, actualmente la aplicación busca los Excel ARTICULOS1 y 2 para trabajar; necesito que también se pueda realizar la misma operación con ARTICULOS.htm».

**Cambios:**
- La Acción 1 lee `ARTICULOS.htm`: el listado de artículos de DALI exportado como informe, con las 9 columnas de ARTICULOS1 + ARTICULOS2 en un solo archivo. Se pasa con la misma forma que los `.xls`, así que el resto de la Acción 1 no cambia. Comprueba el «Total Líneas» del informe.
- **Qué descarga usar** (decisiones de Víctor): con las dos en RECURSOS, la más reciente; después se borran las tres, como hasta ahora los `.xls`.
- **Hallazgo:** no todas las páginas del informe llevan la marca de salto de página. Las páginas se separan por su recuadro; si no, se perdían 2 artículos.
- **Con los datos reales del 19 nov** (solo lectura): mismo resultado que con los `.xls` en los 30.246 artículos, salvo 146 descripciones que salen sin el espacio que DALI mete al exportar a Excel («PIÑA-PLATANO- MANZANA» → «PIÑA-PLATANO-MANZANA»). La primera vez que se use el `.htm`, esas descripciones se corregirán en el catálogo y en Catálogo Asignaciones.
- 8 pruebas nuevas (292 en verde). README, CLAUDE.md e historial de la Consola al día. **Pendiente:** probar la Acción 1 completa en Windows y añadir `ARTICULOS.htm` al manual. Para que llegue a los compañeros: lanzar «Compilar Consola Registro Info» y publicar el borrador.

---

## 2026-11-19 07:58 — [Consola Registro Info] Acción 3 guiada: la Consola sabe sola si hay que descargar los listados de SAP (v10.2.74)

> La idea y el desarrollo de la aplicación Consola Registro Info, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (13 nov 2026): al pulsar la Acción 3, que salga la guía de descarga de `Productos.xlsx` y `Listas de productos.xlsx` con Sí / No, y el botón para actualizar Catálogo Asignaciones oculto hasta contestar, como al final de la Acción 1. Y su idea: «¿la aplicación podría saber si necesitas actualizar los dos Excel del paso 3?». Umbral de antigüedad de los listados decidido el 19 nov: **7 días**.

**Cambios:**
- **Comprobación antes de la Acción 3** (`app/comun/listados_sap.py`): artículos del catálogo con código SAP y sin descripción, unidad, grupo o categoría de valoración; si esos códigos ya están en los listados de RECURSOS; y si algún listado no está o tiene más de 7 días.
- **Ventana «Acción 3 — Listados de SAP»**: fecha de cada listado y resultado. Si falta algo o un listado es antiguo, sale la guía con imágenes y «¿Necesita descargar de nuevo…?» Sí / No. «Sí» abre RECURSOS, y una línea marca ✔ cuando el listado nuevo ya trae los códigos que faltaban (no basta con que cambie su fecha). El botón «Actualizar Catálogo Asignaciones» está oculto hasta contestar; si no hace falta preguntar, sale directamente. Al pulsarlo se hace la Acción 3 de siempre, que conserva la protección de «Listas de productos» que no casa, y el envío a la web.
- **Error corregido en su commit:** «descargado de nuevo» se comprueba con la fecha del propio archivo, no con la hora del PC (en la unidad G: la pone el servidor).
- Con los datos reales de RECURSOS (solo lectura), los 7.219 artículos con código SAP tienen ya sus datos: hoy la ventana diría «no falta nada» y mostraría el botón directamente.
- 15 pruebas nuevas (284 en verde). README, CLAUDE.md e historial de la Consola al día. **Pendiente:** probar en Windows con la app y datos reales, y regenerar el capítulo 5 del manual. Para que llegue a los compañeros: lanzar «Compilar Consola Registro Info» y publicar el borrador.

---

## 2026-11-18 21:35 — [Organizador] Aspecto nuevo de Agenda, Calendario, Vacaciones y Festivos (v4.18.72)

> La idea y el desarrollo de la aplicación Organizador Princess, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor** (13 nov 2026): «aspecto más moderno y profesional» de Agenda, Calendario, Vacaciones y Festivos. El 18 nov, además: quitar del calendario el botón «Chat», que quedó de versiones antiguas, y dar a la Agenda el mismo aspecto que al calendario.

**Causa de lo que se veía mal:** bloques de color muy saturados que llenaban cada día o cada fila, y un recuadro oscuro detrás de cada texto (los `ttk.Label` dentro de un marco de color pintan el fondo del tema). En el calendario, los avisos eran solo un icono, sin hora ni título.

**Cambios:**
- `app/ui/estilo_calendario.py` (nuevo): colores sobre el tema, tarjeta con franja de color, bloque de fecha («28 / NOV»), separador por año y lista con desplazamiento, que antes estaba copiada en cada ventana. Los textos se dibujan con el fondo de su marco.
- `app/utils/textos_calendario.py` (nuevo, sin Tk): fechas cortas en español, antelación en palabras («Aviso 1 día y 3 h antes»), cuánto falta, estado (pasado, en curso, próximo), resúmenes de cabecera, cuándo salta cada aviso («Cada viernes», «Día 5 de cada mes») y líneas de cada día.
- **Calendario:** celdas oscuras con una línea por festivo, vacaciones y aviso (con su hora y el principio del título; si no caben, «+N más»). Hoy con borde y número dorados, el día elegido en cian y los días del mes anterior y siguiente en gris. Botón «Hoy», leyenda de colores y cabecera en dos filas. En la vista Semana se puede pulsar todo el día, no solo la cabecera. El detalle del día va en tarjetas y con la fecha completa. **Sin botón «Chat».**
- **Agenda:** avisos únicos y repetitivos por separado, cada uno con la hora en grande, su tipo, cuándo salta, cuánto falta y la antelación. Los desactivados o ya pasados salen en gris. Arriba, cuántos hay y el próximo.
- **Vacaciones y Festivos:** tarjetas con bloque de fecha, rango y días, cuánto falta, antelación y etiquetas «En curso», «Hoy» y «Pasado». Arriba, los días de vacaciones del año o los festivos que quedan, y el próximo.
- Se puede ampliar la ventana en vertical en Agenda, Vacaciones y Festivos.
- **Errores corregidos, cada uno en su commit:**
  - el botón «Nuevo Periodo» salía con otra letra (el «＋» de ancho completo);
  - faltaba el separador `---` entre las notas de la v4.18.70 y la v4.18.68 (la Release habría llevado las dos);
  - la captura «Actualización disponible» del manual no salía (la versión simulada era fija y más antigua que la instalada).
- Manual de usuario regenerado (capítulos 4 y 5) con datos inventados. Prueba de uso adaptada (ya no hay botón «Chat» en el calendario). `main.spec`, workflow, README, CLAUDE.md y notas de la versión al día.

**Probado (Linux, pantalla virtual):**
- las 18 pruebas del Organizador y la nueva `test_textos_calendario.py` (35 comprobaciones);
- una prueba de humo con las ventanas reales: reactivar, editar y borrar avisos, editar y borrar vacaciones, editar festivos, navegar con ◀, Hoy y ▶, y comprobar que no hay botón «Chat»;
- las capturas del manual de las cuatro ventanas;
- `preparar_release.py` para la 4.18.72.

**No probado:** el aspecto en Windows (Segoe UI, escalado de pantalla) y la prueba de uso completa con «usuario prueba» (necesita su contraseña). Se ve con el instalador en borrador.

## 2026-11-18 21:15 — [Infra] «Forma de trabajar con Víctor» en los siete CLAUDE.md

> La idea y el desarrollo de las aplicaciones son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor:** que en cualquier hilo nuevo se trabaje exactamente igual que en el hilo de hoy («cada vez que cambio a otro no realizas las operaciones de la misma manera y/o no nos entendemos de la misma»).

**Causa:** cada hilo empieza sin memoria de los anteriores y solo lee el `CLAUDE.md` de los repositorios que tiene adjuntos. Las costumbres acordadas en el hilo (qué significa «fusionar», el orden de fusión, el formato de las PR, cómo se informa, qué se despliega solo y qué no) no estaban escritas en ninguno.

**Cambios:** sección nueva «Forma de trabajar con Víctor», **idéntica** en los `CLAUDE.md` de Control Pedidos, chat, chat móvil, Organizador, Catálogo Asignaciones, Activo Operacional y Consola Registro Info. Recoge:
- las siete aplicaciones y cómo llega cada una a producción;
- qué leer al empezar un hilo;
- los pasos de cada petición (rama, entrega completa, historial compartido, pruebas en local, PR, resumen final);
- qué quieren decir «Sí», «fusionar», «fusionar todo» y «regenerar»;
- lo que nunca se hace sin confirmación;
- qué hacer después de fusionar.

Si cambia, se cambia igual en los siete. Sin cambios de código ni de versión en ninguna aplicación.

**Probado:** la sección es igual byte a byte en los siete archivos.

## 2026-11-18 16:10 — [Chat móvil] Manual de uso dentro de la app (v1.0.18)

**Petición de Víctor:** poder consultar el manual del chat desde la propia app del móvil.

**Cambios:**
- **Ajustes → 📖 Manual de uso:** trece apartados que se abren al tocarlos, desde «Qué es esta app» hasta «Cerrar sesión», pasando por mensajes de voz, vaciar y eliminar chats, avisos de Control Pedidos y ahorro de batería.
- Buscador sin tildes ni mayúsculas.
- Funciona sin conexión.
- Al final, «📄 Manual completo (PDF)» abre el manual de usuario del Organizador (el chat en el móvil es su capítulo 8), desde su repositorio público.
- El texto sigue a ese manual y está en `datos/Manual.kt`. Si cambia una pantalla de la app, hay que cambiarlo también.

**Manual del Organizador:** en el capítulo 8 del manual de usuario, recuadro nuevo «El manual, también en la app» (PDF regenerado; llega a los equipos con la próxima versión del Organizador, y desde el enlace de la app, en cuanto se fusiona).

**Probado:** `testDebugUnitTest` (20 pruebas, 1 nueva: buscador, títulos únicos y enlace) y compilación de la `.apk`. El enlace al PDF responde. **Por probar en un móvil:** la pantalla y que el enlace abra el PDF.

---

## 2026-11-18 15:30 — [Chat + Chat móvil + Organizador] Mensajes de voz (chat v1.8.0, chat móvil v1.0.16, Organizador v4.18.70)

**Petición de Víctor:** mensajes de voz en el chat; se graban en la app del móvil y el Organizador solo los reproduce (decisión de Víctor).

**Chat v1.8.0:**
- `POST /api/chat/mensajes/archivo` acepta `"voz": true` y `"duracion_ms"`. El audio (.m4a, .aac, .ogg, .opus o .mp3) se sube a Supabase Storage como cualquier adjunto; el tipo lo fija la extensión, no el cliente.
- Límites: 3 minutos y 5 MB.
- El mensaje lleva `tipo` «voz», `contenido` «🎤 Mensaje de voz (0:12)» y `adjunto.duracion_ms` (columna nueva `chat_adjuntos.duracion_ms`, migración idempotente). El historial y el reenvío lo conservan.
- Solo se añaden campos: los clientes antiguos lo ven como un adjunto más.
- **Corregido** (commit propio): el límite de tamaño salía como «máximo 0 MB» cuando era menor de 1 MB.

**Chat móvil v1.0.16:**
- Con la caja de escribir vacía sale el 🎤: mantener pulsado graba (.m4a, AAC mono), soltar envía y deslizar a la izquierda cancela. Al llegar a 3 minutos se envía solo.
- Permiso del micrófono (`RECORD_AUDIO`), pedido la primera vez.
- La burbuja tiene ▶/⏸, barra de avance y duración; el audio se descarga una vez a la caché. Solo suena uno a la vez.

**Organizador v4.18.70:**
- `services/voz.py`: un clic en «🎤 Mensaje de voz (0:12)» lo descarga una vez a una carpeta temporal y lo reproduce con el reproductor de Windows integrado (MCI, `winmm.dll`, sin dependencias nuevas); otro clic lo para. Si MCI no puede, se abre con el programa de audio predeterminado.
- Funciona en la ventana del chat y en las burbujas.

**Probado:** `tests/test_chat.py` del chat (144 comprobaciones; sección 15 nueva); `testDebugUnitTest` del móvil (19 pruebas, 2 nuevas) y compilación de la `.apk`; todas las pruebas del Organizador, con `test_chat_fase5.py` nueva (18 comprobaciones, reproductor de Windows simulado), y la ventana del chat en una pantalla virtual con un mensaje de voz simulado. **Por probar:** grabar y escuchar en un móvil real, y escuchar en un PC con Windows.

**Manuales:** manual de usuario y de administrador del Organizador regenerados (v4.18.70): la captura del chat lleva un mensaje de voz de ejemplo, y hay apartados «Mensajes de voz» en el capítulo 7 (escuchar en el Organizador) y en el 8 (grabar y escuchar en el móvil; el chat móvil no tiene manual propio). Fila nueva en la tabla Organizador / móvil.

---

## 2026-11-18 10:15 — [Organizador + Control Pedidos] Decisión: festivos y calendario, de cada usuario

- **Decisión de Víctor:** «los festivos y calendario también son del usuario, así que si un usuario abre sesión en otro PC también debería ver su calendario y festivos además de la agenda».
- Ya funciona así desde el Organizador v4.18.68 (con Control Pedidos v12.34.38): avisos, vacaciones y festivos se guardan con el usuario de Control Pedidos, y el Calendario los muestra a partir de esa misma agenda. No son comunes al departamento.
- Solo documentación (`PENDIENTES.md` y `CLAUDE.md` de los dos repositorios). Sin cambios de código.

---

## 2026-11-18 10:00 — [Organizador + Control Pedidos] La agenda sincronizada ya no pierde cambios por la hora del PC (Organizador v4.18.68, Control Pedidos v12.34.38)

**Petición de Víctor:** «no aparece para compilar la nueva versión del Organizador». Las compilaciones del 14 nov (runs 22 y 23) fallaban en `test_sincro_agenda.py` en el Windows de GitHub: 6 comprobaciones (un cambio y un borrado que no llegaban al otro PC, e «Importar agenda»).

**Causa (fallo real, no solo de la prueba):** el servidor decidía qué cambio gana solo por la hora. En Windows el reloj avanza cada ~15 ms, así que un cambio hecho justo después de recibir la versión guardada tenía la misma hora, se tomaba como empate y se descartaba. Por lo mismo, un PC con la hora atrasada nunca habría podido cambiar lo que había guardado otro, y el cambio se habría perdido sin avisar. En Linux la prueba pasaba porque el reloj es más preciso. No hay datos afectados: el Organizador v4.18.66 no llegó a publicarse y Control Pedidos v12.34.36 está fusionado pero aún no desplegado en Render (producción sigue en v12.34.34).

**Corrección:**
- Control Pedidos (`servicios/agenda_organizador.py`): cada cambio puede traer `base`, la versión sobre la que se hizo; si coincide con la guardada, se acepta sin mirar las horas. Solo en un conflicto real (otro PC lo cambió entretanto) gana el más reciente. La hora guardada nunca retrocede.
- Organizador (`app/services/sincro_agenda.py`): guarda la versión de cada elemento (`_sincro.versiones`) y la envía como `base`. Para saber si algo ya está subido mira el contenido (huella), no la hora.
- `test_sincro_agenda.py` usa ahora un reloj parado (el peor caso de Windows) y prueba un PC con 10 minutos de retraso. Con el código anterior falla; con el nuevo pasa.

**Probado:** Organizador: las 17 pruebas bien; `compilacion/preparar_release.py` correcto para la 4.18.68. Control Pedidos: `test_agenda_organizador.py` (37 comprobaciones), huellas sin cambios y el resto de pruebas bien. Prueba de punta a punta con el bridge real contra Control Pedidos en local y el reloj del PC parado.

**Pendiente:** desplegar Control Pedidos en Render. Desde el 13 nov no despliega lo fusionado: lanzar «Manual Deploy» y, si sale «unable to access your GitHub repository», rehacer la credencial de GitHub de Render (ver la entrada [Infra] del 12 nov). Después, compilar el Organizador v4.18.68.

---

## 2026-11-13 21:45 — [Organizador + Control Pedidos] Agenda y calendario sincronizados con el usuario de Control Pedidos (Organizador v4.18.66, Control Pedidos v12.34.36)

**Petición de Víctor:** «sincronizar agenda y calendario del organizador con usuario registrado de control pedidos, el mismo que da registro al chat etc. La idea es que si pongo el mismo usuario en diferentes pc, siempre tenga mi agenda y calendario sincronizado». Hasta ahora la agenda (avisos, vacaciones y festivos) solo estaba en `agenda.json` de cada PC.

**Control Pedidos (v12.34.36):**
- Tabla nueva `organizador_agenda` (paso de migración 130, con RLS; sin datos existentes que tocar): una fila por elemento y usuario, con `datos` (JSON), `cambiado_en`, `borrado` (marca) y `version` (secuencia).
- `GET /api/bridge/agenda?desde=` (lo cambiado desde la última vez, por páginas) y `POST /api/bridge/agenda`, con la sesión del Organizador. El usuario sale de la sesión: cada uno solo ve lo suyo. Gana el cambio más reciente, el empate no sobrescribe y nunca se guarda una hora futura (un PC con el reloj adelantado no gana siempre). `servicios/agenda_organizador.py`.

**Organizador (v4.18.66):**
- `app/services/sincro_agenda.py` (sin red ni Tk): id estable por elemento, hora del cambio y huella; `save_agenda` anota lo cambiado y lo borrado en cada guardado, venga de la ventana que venga.
- Hilo `PedidosBridge-Agenda` en `pedidos_agenda_bridge.py`: sincroniza al arrancar, a los 3 s de cada cambio y cada 2 min. Sin red sigue con la copia local; con un Control Pedidos anterior (404), también, y vuelve a mirar cada hora.
- Primera vez: se fusionan las agendas de todos los PC (lo idéntico no se duplica). Si en un PC entra otro usuario, se quita la agenda del anterior (sigue guardada en el servidor).
- Agenda, Vacaciones y Festivos editan y borran por id (no por posición) y, con Calendario, se repintan solas al llegar cambios de otro PC. «Importar agenda» reemplaza la agenda también en los otros PC (se avisa en la confirmación). Los avisos de pedidos (`_bridge_gestionado`) no se suben.
- Arreglo aparte (commit propio): faltaba el separador `---` entre las notas de la v4.18.64 y la v4.18.62, y la Release de la 4.18.64 habría llevado las dos.

**Decisión tomada, a confirmar por Víctor:** los festivos siguen siendo de cada usuario (como hasta ahora en cada PC), no comunes al departamento.

**Probado:** Control Pedidos: `tests/test_agenda_organizador.py` (nuevo, 32 comprobaciones), huellas regeneradas (2 rutas nuevas), `test_migraciones`, `test_flujo`, `test_organizador`, `test_avisos_chat` y `test_hotel_pruebas` bien. Organizador: `test_sincro_agenda.py` (nuevo: dos PC y un servidor en memoria con las mismas reglas; fusión, cambios, borrados, conflictos, sin red, paginación, cambio de usuario, importar, guardado real) y el resto de pruebas bien. Prueba de punta a punta con el bridge real del Organizador contra Control Pedidos en local (Postgres local): dos PC con agenda previa se fusionan sin duplicar, y un cambio y un borrado llegan al otro.

**Queda por probar:** en Windows, con dos PC y el mismo usuario (interfaz real, ventanas abiertas mientras llegan cambios), después de desplegar Control Pedidos v12.34.36. Los manuales no cambian de pantalla; si se quiere, añadir un apartado sobre la sincronización.

---

## 2026-11-13 19:10 — [Infra] Control Pedidos y chat despiertos las 24 h (cron-job.org)

- **Motivo:** a las 18:47 la web dio «Verificación de seguridad / No es posible conectarse» (Render respondía 429 `hibernate-rate-limited` mientras despertaba el servicio). Al revisarlo se vio que la tarea «Keep-alive Control Pedidos (servicio)» solo funcionaba de lunes a viernes de 06:00 a 18:50. Fuera de ese horario Render dormía el servicio, así que no se ejecutaban las tareas programadas de madrugada (03:00 adjuntos a Storage, 04:00 purga de correos descartados, 06:00 cupo de EmailJS) ni las de fin de semana.
- **Cambio** (Víctor, en cron-job.org): la tarea pasa a `*/10 * * * *`, todos los días y a todas horas, zona Atlantic/Canary.
- **Chat** (Víctor, en cron-job.org): «Keep-alive chat (servicio)» también cada 10 min a todas horas, y «Keep-alive chat (base de datos)» cada 10 min (antes, a diario a las 9:17). Documentado en `GUIA_DESPLIEGUE.md`, `CLAUDE.md` y `README.md` del chat.
- **Horas de Render:** Control Pedidos y el chat tienen cada uno su propia cuenta; encendido todo el mes son ~744 h y caben en las 750 h gratuitas, siempre que esa cuenta no tenga otro servicio gratuito.
- `GUIA_DESPLIEGUE.md` de Control Pedidos (paso 5) al día. Sin cambios de código.

---

## 2026-11-13 18:40 — [Chat] Conexiones cortadas por la base (v1.7.1)

**Causa:** el log de Render, nada más desplegar la v1.7.0, decía «No se pudo comprobar si el usuario 6 sigue activo: connection already closed». El pool entregaba conexiones que Supabase había cortado por llevar rato sin usarse. En la base de usuarios se dejaba pasar sin comprobar (y no se habría detectado a un usuario desactivado o eliminado); en la del chat, la petición acababa en error 500.

**Cambios** (`chat/db.py`):
- El pool descarta las conexiones cerradas y comprueba con «SELECT 1» las que llevan más de 30 s sin usarse.
- Las consultas de la tabla de usuarios se repiten una vez con otra conexión si la suya se corta.

**Probado:** `tests/test_chat.py`, 133 comprobaciones; la sección 14 corta todas las conexiones del servicio y comprueba que se sigue detectando al desactivado y que el chat responde. Antes del arreglo, esa sección fallaba con un error 500.

---

## 2026-11-13 16:47 — [Organizador] Vaciar y eliminar chats sincronizados con el móvil, y aviso de usuario desactivado o que ya no existe (v4.18.64)

**Petición de Víctor:** que el Organizador tenga también «Vaciar chat» y «Eliminar chat», sincronizados con la app del móvil (hasta ahora «Limpiar chat» solo dejaba de mostrar los mensajes en ese PC).

**Cambios:**
- `chat_client.py`: `vaciar_chat` y `eliminar_chat` (rutas del chat v1.7.0), evento `conversacion_oculta` y `error_chat` con `codigo`, `usuario` y `canal_id` (también cuando el envío va por REST, que antes no avisaba de nada).
- Ventana del chat, menú **⋮** (como en el móvil): **🧹 Vaciar chat** vacía en el servidor, solo para mí, aquí y en el móvil; **🗑 Eliminar chat** en los privados. Las marcas antiguas de «Limpiar chat» de cada PC se siguen respetando.
- Lista y cabecera: ⏸ «Temporalmente desactivado» o ⛔ «Ya no existe» (`otro_estado`).
- Ventana y burbuja: si el mensaje no se envía porque la otra persona está desactivada o ya no existe, se quita la burbuja pintada, el texto vuelve a la caja y se avisa; si ya no existe, se ofrece eliminar el chat.
- `test_chat_fase4.py` (15 comprobaciones), también en la compilación automática.

**Probado:** `py_compile`, todas las pruebas del Organizador y la ventana del chat en una pantalla virtual con un chat simulado (menú ⋮, estado ⛔/⏸, avisos y eliminar). Por probar en Windows: el menú ⋮, las ventanas de aviso y la sincronización con el móvil. Necesita el chat v1.7.0. Manuales de usuario y administrador regenerados (v4.18.64): menú ⋮ en la captura del chat y apartados «Vaciar o eliminar un chat» y «Compañeros desactivados o que ya no existen».

---

## 2026-11-13 15:25 — [Chat móvil] Vaciar y eliminar chats, y aviso de usuario desactivado o que ya no existe (v1.0.14)

**Petición de Víctor** (con captura de la lista del móvil): poder vaciar el contenido de un chat y eliminar el chat completo, que solo vuelva a salir si el otro escribe; al escribir a un usuario desactivado en Usuarios de Control Pedidos, avisar de que está temporalmente desactivado; si ya no existe, decirlo y ofrecer eliminar el chat.

**Cambios:**
- Menú **⋮** de la conversación y pulsación larga en la lista: **🧹 Vaciar chat** y **🗑 Eliminar chat** (solo privados), con confirmación. Solo para mí; mis otros dispositivos se enteran al momento.
- Al enviar a alguien desactivado: ventana «Usuario desactivado» y el texto vuelve a la caja de escribir. Si ya no existe: «Usuario no disponible» con **Eliminar chat**.
- En la lista, «⏸ Desactivado» o «⛔ Ya no existe»; en la conversación, un aviso fijo (con «Eliminar chat» si ya no existe).
- Lógica en `datos/Conversaciones.kt`.

**Probado:** `testDebugUnitTest` (17 pruebas, 2 nuevas) y compilación de la `.apk`. Por probar en un móvil: los menús, las ventanas y la sincronización con el Organizador. Necesita el chat v1.7.0.

---

## 2026-11-13 15:20 — [Chat] Vaciar y eliminar chats por persona, y aviso al escribir a usuarios desactivados o que ya no existen (v1.7.0)

**Cambios:**
- Tabla nueva `chat_ocultos` (por persona y conversación). Rutas `POST /api/chat/canales/<canal_id>/vaciar` (dejo de ver lo que hay ahora; el otro, no) y `/eliminar` (solo privados: además sale de mi lista hasta que llegue un mensaje nuevo). `canales` y `mensajes` respetan lo vaciado. Evento `conversacion_oculta` a mis otros dispositivos.
- Enviar (texto, archivo, socket o reenvío) a un privado cuyo otro usuario está desactivado → 409 `codigo: usuario_desactivado`; si se eliminó de Control Pedidos → 410 `codigo: usuario_no_existe`, con un mensaje claro. `canales` lleva `otro_estado` en los privados.
- Solo se añaden rutas, campos y un evento: el Organizador y las versiones anteriores del móvil siguen igual (muestran el texto del error).
- **Corregido:** la tabla de usuarios se consulta antes que la del chat (`auth.info_usuarios`); en orden contrario, con pocas conexiones, se bloqueaban entre sí.

**Probado:** `tests/test_chat.py` contra PostgreSQL local, 131 comprobaciones (26 nuevas). Al fusionar se despliega en Render; la tabla nueva se crea sola al arrancar.

---

## 2026-11-13 11:30 — [Control Pedidos] Manuales de comprador y administrador: el aviso del Organizador, por equipo (v12.34.34)

**Petición de Víctor:** «TODOS» (regenerar los manuales pendientes, anotado el 12 nov).

**Cambios:** solo documentación. El manual de comprador enseña la ventana «Organizador Princess» con el enlace a la versión portátil, que el aviso sale si no está abierto **en ese PC** y cómo vincular el navegador la primera vez en cada PC (v12.34.32, Organizador 4.18.60 o posterior). El de administrador remite a ello desde la columna 🖥️ Organizador de Usuarios. Capturas regeneradas con datos inventados sobre una base de datos local. El manual de hotel no cambia.

**Probado:** generación de `.docx` y `.pdf` y revisión de las páginas cambiadas; `huella_app.py` idéntica.

---

## 2026-11-13 11:25 — [Organizador] Manuales de usuario y administrador al día (v4.18.62)

**Petición de Víctor:** «TODOS» (los manuales llevaban sin regenerarse desde la v4.18.34).

**Cambios:**
- **Manual de usuario:** capítulo nuevo «10. Versión portátil» (carpeta del primer arranque, arranque con Windows y escritorio, actualización sola); en el chat, avisos de Control Pedidos, copiar/responder/reenviar/eliminar, integrantes de un grupo y que sin cuenta no se abre; el aviso «Abrir el Organizador» de Control Pedidos y la vinculación con el navegador; el saludo con el nombre de Control Pedidos; novedades al pulsar la versión; la primera vez en un PC no pregunta; los datos se conservan al desinstalar.
- **Manual de administrador:** botón «♻ Borrado completo y reinicio limpio» (pasos, qué se borra y qué se conserva), «Desinstalar conserva los datos», `navegadores.json` y `portatil.json`, versión portátil en las Releases, nombre tomado de Control Pedidos en Mi Usuario.
- **Capturas** (`docs/manuales_fuente/`): nuevas `u_chat_avisos`, `u_grupo_info`, `u_notas_version`, `u_portatil` y la marca del botón de reinicio en `a_panel`. La simulación da por guardada la cuenta del chat (v4.18.42) y deja una versión anterior en `version.json` para que salga «Nueva versión detectada» (v4.18.56).

**Probado:** las 37 capturas salen con el Organizador real en Xvfb y datos inventados; revisión del PDF página a página. Llegan a los equipos con el instalador de la v4.18.62.

---

## 2026-11-13 08:12 — [Organizador] Desinstalar ya no borra los datos; «Borrado completo y reinicio limpio» en Administración (v4.18.62)

> La idea y el desarrollo de la aplicación Organizador Princess, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor:** mantener los datos al desinstalar y, en vez de que el usuario busque y borre carpetas a mano, un botón en el menú de Administración para un borrado completo y un reinicio limpio.

**Causa:** el `[UninstallDelete]` del instalador borraba `{userappdata}\OrganizadorPrincess` (configuración, agenda, «Mi Usuario» con las credenciales de Control Pedidos y las copias). Actualizar nunca borraba nada; desinstalar y reinstalar empezaba de cero.

**Cambios:**
- El desinstalador solo borra la carpeta del programa; los datos se quedan.
- Administración → «♻ Borrado completo y reinicio limpio» (abajo a la derecha): explica qué se borra (y que conviene exportar antes), pide escribir **BORRAR**, deja una marca, vuelve a abrir el Organizador y se cierra. La copia nueva cierra la antigua y, antes de cargar la configuración y la agenda, borra la carpeta de datos (reintentando unos segundos lo que aún esté en uso) y avisa al terminar. Se conserva `portatil.json` (dónde está la copia portátil), para que la copia portátil no vuelva a preguntar la carpeta.
- `app/services/reinicio_limpio.py` (sin interfaz) y `test_reinicio_limpio.py` (13 comprobaciones, también en la compilación automática).

**Probado:** las 15 pruebas del Organizador; el arranque real en Linux con pantalla virtual y un perfil inventado con la marca pendiente (borra configuración, agenda y copias, conserva `portatil.json`, no vuelven los datos antiguos y sale el aviso).

**Por probar en Windows:** pulsar el botón (que se cierre y se vuelva a abrir vacío) y desinstalar y reinstalar conservando los datos.

## 2026-11-13 08:02 — [Infra] Compilaciones en GitHub sin el aviso de Node.js 20 (Organizador, Chat móvil y Consola)

> La idea y el desarrollo de las aplicaciones, incluidas sus pruebas, son de Víctor Alejandro Martín Andrade, para el Departamento de Central de Compras de Princess Hotels en Canarias.

**Petición de Víctor:** visto bueno a quitar el aviso «Node.js 20 is deprecated» de las compilaciones a mano desde Actions.

**Cambios** (solo el `compilar.yml` de cada repositorio; las aplicaciones no cambian ni suben de versión):
- `actions/checkout` v4 → v5, `actions/setup-python` v5 → v6 (Organizador y Consola), `actions/setup-java` v4 → v5 (Chat móvil) y `actions/upload-artifact` v4 → v6: la primera versión de cada una que usa Node 24 (comprobado en su `action.yml`; la v5 de `upload-artifact` aún usaba Node 20).
- Las opciones que usan los workflows no cambian.

**Por probar:** la próxima compilación de cada uno desde Actions (debería salir sin el aviso).

## 2026-11-12 19:29 — [Control Pedidos] El aviso del Organizador, por equipo (v12.34.32, con el Organizador v4.18.60)

- **Petición de Víctor:** «estoy en un PC que no tiene instalado el Organizador, abro Control Pedidos pero no me indica ni aconseja instalarlo».
- **Causa:** el aviso (v12.34.26) miraba el usuario: como tenía el Organizador abierto en su PC de siempre, no salía en el otro.
- **Decisión de Víctor:** vincular el navegador, entre tres opciones. Las otras eran preguntar al propio PC (Chrome y Edge pedirían permiso a cada usuario) o dejarlo como estaba.
- **Cómo funciona:**
  - La web guarda en el navegador un código propio y lo manda al preguntar el estado.
  - «Abrir el Organizador» abre `organizadorprincess://abrir?navegador=<código>`. El Organizador (v4.18.60) lo guarda en `navegadores.json` y lo envía en cada consulta (`X-Organizador-Navegadores`), y Control Pedidos lo anota en `organizador_navegadores` (paso de migración 129).
  - Con el navegador vinculado, avisa solo si el Organizador de ESE PC no está abierto.
  - Sin vincular y con un Organizador que ya sabe vincularse, avisa para vincularlo: la primera vez en cada PC.
  - Con un Organizador anterior o sin código en el navegador, como antes (por usuario).
- **Organizador v4.18.60:**
  - el enlace registrado pasa la dirección al programa (`"%1"`, en el `.iss` y en la portátil);
  - `services/vinculo_navegador.py` guarda el código;
  - el bridge lo envía.
  - Al abrirse con el enlace estando ya abierto, se reinicia una vez (instancia única).
- **El aviso ofrece también la versión portátil**, para los PC que no dejan instalar.
- **Pruebas:**
  - Control Pedidos: `test_organizador.py` (32, 13 nuevas), `test_migraciones.py`, huellas regeneradas, `test_flujo.py`, `test_avisos_chat.py`, `test_hotel_pruebas.py` y `e2e_navegador.py`.
  - Organizador: `test_control_pedidos.py` (12 comprobaciones nuevas), `test_portatil.py` y las demás. En Linux, al arrancar con el enlace guarda el código.
- **Queda por probar en Windows:** que el navegador abre el Organizador con el código y que, tras vincular, el aviso no sale en ese PC y sí en otro sin Organizador.
- **Orden de publicación:** primero Control Pedidos (sin el Organizador nuevo funciona como antes) y después el Organizador v4.18.60.

## 2026-11-12 19:19 — [Organizador] Fuera la lista fija de nombres; el saludo usa el nombre de Control Pedidos (v4.18.58)

- **Petición de Víctor** (acordado el 11 nov 2026, y lo preguntó hoy): quitar los nombres metidos en el código.
- **Causa:** `USUARIOS_INICIALES` (`app/db/sqlite.py`) era una lista fija con el usuario de Windows y el nombre real de cada compañero del departamento, solo para el saludo del menú. Se quedaba desfasada (en un equipo nuevo o con otro usuario de Windows saludaba con el usuario) y dejaba datos personales en un repositorio público.
- **Cambios:**
  - Se quita la lista y su `INSERT OR IGNORE`: una base nueva empieza vacía.
  - Al entrar con la cuenta de Control Pedidos (chat, avisos o Administración), se guarda como nombre el que da `/api/bridge/login`, solo si el equipo no tiene uno propio (`guardar_nombre_si_falta`).
  - Sin cuenta, saluda con el usuario de Windows y avisa de configurarlo en Admin → Mi Usuario, como antes.
  - Los equipos que ya tenían su nombre guardado en `usuarios.db` no notan nada.
  - Fuera también los nombres de personas de los comentarios de `chat_client.py` y de una nota antigua de `release_notes.md`.
- **Corregido** (commit propio): cambiar el nombre en *Mi Usuario* borraba el usuario y la contraseña de Control Pedidos guardados (`INSERT OR REPLACE` con solo dos columnas). No se notaba porque esa pantalla los vuelve a guardar justo después.
- **Queda a propósito:** los nombres siguen en commits antiguos del repositorio (público) y en el historial archivado (`docs/archivo/`). Para quitarlos de los commits habría que reescribir la historia, que afecta a las etiquetas de las Releases de las que se actualizan los equipos: no se hace.
- **Pruebas:** `test_bd_y_acceso.py`, con 16 comprobaciones nuevas, y las otras 13 pruebas en verde. Arranque del Organizador en Linux con una base vacía.

## 2026-11-12 19:12 — [Organizador] Sin preguntas la primera vez en un equipo (v4.18.56)

- **Petición de Víctor:** al abrir la versión portátil por primera vez en un PC salían a la vez «Nueva versión detectada — Versión anterior: desconocida» y la ventana «Organizador Princess sin instalar».
- **Corregido:** sin versión anterior guardada (`version.json` no existe o no se lee), es la primera vez en el equipo. Ya no se pregunta cómo instalar: se aplica «Solo actualizar versión», que no borra nada (`es_primera_vez_en_equipo`, `update_service.py`). Con una versión anterior guardada se sigue preguntando como siempre. Pasaba también con el instalador en un PC nuevo.
- **Portátil:** la ventana del primer arranque espera a que no haya otra ventana abierta (saludo, versión nueva, avisos), como mucho 2 minutos (`hay_otra_ventana`, `ui/primer_arranque_portatil.py`).
- **Para Víctor:** esta versión es la primera actualización automática de la copia portátil del PC sin permisos de instalación (4.18.54 → 4.18.56).
- **Pruebas:** `test_actualizacion.py` (5 comprobaciones nuevas) y las demás en verde. En pantalla virtual, la ventana del portátil no sale con otra abierta y sale al cerrarla. Arranque del Organizador en Linux.

## 2026-11-12 18:50 — [Organizador] Versión portátil, sin instalar (v4.18.54)

- **Petición de Víctor:** hay PC que no permiten instalar programas. ¿Puede el Organizador ser un único ejecutable, como la Consola? En uno de esos PC la Consola se abre y se actualiza sola (10.2.46 → 10.2.48) sin problemas.
- **Ya era un solo `.exe`.** El instalador lo copia en Archivos de programa (pide administrador) junto con los manuales, los accesos directos y el enlace `organizadorprincess://`. Suelto ya arrancaba, pero no se podía actualizar (ejecuta el instalador), no encontraba el manual ni las notas, y «Abrir el Organizador» no funcionaba.
- **Copia portátil** (`app/services/portatil.py`):
  - Cada Release lleva también `OrganizadorPrincess_Portatil_v<versión>.zip` y su `.sha256`, generados por el workflow.
  - Se reconoce porque no tiene al lado el desinstalador `unins000.exe`.
  - Se actualiza como la Consola, sin administrador: `.zip` → SHA-256 obligatorio → «.nuevo.exe» → el actual pasa a «.anterior.exe» → se abre. Al arrancar borra los restos (6 reintentos cada 10 s).
  - Registra `organizadorprincess://` para el usuario de Windows (HKCU).
  - **Primer arranque** (petición de Víctor, `ui/primer_arranque_portatil.py`): pregunta en qué carpeta guardarlo (por defecto *Documentos\Organizador Princess*), se copia allí y se vuelve a abrir desde ella, que es la que arranca y se actualiza. Pone un acceso directo en la carpeta de Inicio (arranca al iniciar sesión) y en el escritorio, con PowerShell; si PowerShell está bloqueado, el arranque se registra en `HKCU\…\Run`. Si se abre otra copia, ofrece abrir la guardada (`portatil.json` en `%APPDATA%\OrganizadorPrincess`).
  - El manual y las notas de las versiones van dentro del `.exe`.
  - Usa los mismos datos que la instalada (`%APPDATA%\OrganizadorPrincess`).
- **ANTI-REGRESION:** el portátil va en `.zip`, nunca como `.exe` suelto: los Organizadores instalados hasta la v4.18.52 cogen el primer `.exe` de la Release como instalador. Los equipos instalados siguen igual.
- **Pruebas:** `test_portatil.py`, nueva, con 40 comprobaciones (detección, archivo que coge cada uno, descarga con SHA-256 bueno y malo, sustitución y vuelta atrás, restos, enlace en HKCU, primer arranque y accesos directos, compilación y publicación). Las otras 13 pruebas, en verde; arranque del Organizador y ventana del primer arranque en Linux con pantalla virtual.
- **Queda por probar en Windows:** compilar con el workflow; abrir el portátil en un PC sin permisos de instalación (carpeta, accesos directos de Inicio y escritorio, arranque al iniciar sesión); «Actualizar ahora» desde el portátil; y el botón «Abrir el Organizador» y el manual en el portátil.

## 2026-11-12 18:15 — [Infra] Repositorio de Control Pedidos privado y credencial de GitHub de Render rehecha

- **Petición de Víctor:** pasar a privado el repositorio `control-pedidos-princess` y borrar el bot de Telegram (ya sin uso desde v12.34.28).
- **Antes de cambiarlo se comprobó** que ninguna otra aplicación (Organizador, chat, chat móvil, Consola, Catálogo) descarga nada de este repositorio, y que no tiene workflows, forks ni Pages. Los repositorios del Organizador, la Consola y el chat móvil **siguen públicos**: sus actualizaciones automáticas leen las Releases sin iniciar sesión.
- **Fallo al desplegar** tras el cambio: «We are unable to access to your GitHub repository», con la GitHub App «Render» instalada y con acceso a *All repositories*. Era el mismo caso que el Catálogo en septiembre (`dali-sap-articulos-app`, `docs/archivo/HISTORIAL_hasta_2026-09.md`, v0.40): la credencial de Render se rompe por su cuenta.
- **Solución (repetible):**
  1. En la cuenta de Render del servicio: **Account Settings → Account Security → Git Deployment Credentials**.
  2. En GitHub: **«…» → Disconnect credential → Add credential → GitHub**, y autorizar.
  3. Comprobar el origen en el servicio (**Settings → Build → Source**) y lanzar **Manual Deploy**.
- **No desinstalar** la GitHub App «Render»: la comparten las cuentas de Render de todas las aplicaciones, y el Catálogo y el chat dejarían de desplegarse solos.
- **Resultado:** despliegue de las 18:12 correcto (`d40acd6`, v12.34.30, «Auto-migración OK»). La aplicación no se cortó en ningún momento.
- **Variables de Render** (Control Pedidos): borrada `TELEGRAM_BOT_TOKEN`; `AVISOS_TELEGRAM` no existía. El código tampoco lee `ADMIN_TELEGRAM_CHAT_ID`, `EMAIL_FROM`, `EMAILS_INTERNOS` ni `CHAT_DATABASE_URL`, que se pueden borrar de este servicio. `CHAT_DATABASE_URL` sigue siendo obligatoria en el servicio del chat.

## 2026-11-12 17:21 — [Control Pedidos] Arranque con la base de datos en solo lectura, y el aviso de EmailJS como información (v12.34.30)

- **Petición de Víctor:** en el despliegue de las 17:05 todas las migraciones fallaron con «cannot execute … in a read-only transaction». Supabase, en cambio, daba `default_transaction_read_only = off`: la base de datos admitía escrituras y fue la conexión del arranque la que llegó en solo lectura, como ya pasó en v12.32.03. Además, Integridad marcaba «1 problema» que solo avisaba de que la cuenta EmailJS había cambiado sola («no sé cuál es el error detectado»).
- **Migraciones:**
  - Antes de migrar se comprueba que la conexión admite escrituras. Si no, se descarta y se pide otra, hasta 3 veces con 5 s entre una y otra.
  - Si todas llegan en solo lectura, no se intenta ningún paso y el log lo dice en una sola línea.
  - Si las migraciones fallan, al minuto de arrancar se avisa por el chat a quien tenga el aviso de integridad, sin esperar a la revisión de las 07:05.
- **Integridad:**
  - Comprobación nueva «🗄️ Arranque y migraciones».
  - Los avisos informativos van aparte, en azul, y no cuentan como problema: el cambio automático de cuenta EmailJS (solo las 24 h siguientes) y una conexión en solo lectura que se cambió por otra.
- **Corregido:** el aviso diario de integridad no detallaba los problemas de EmailJS; llegaba «Total problemas: 1» sin decir cuál.
- **Pruebas:** `test_migraciones.py` (nuevos casos de solo lectura y del aviso de 24 h), huellas regeneradas, `test_flujo.py`, `test_avisos_chat.py`, `test_hotel_pruebas.py`, `test_emailjs_rotacion.py` y `e2e_navegador.py`. Pantalla de Integridad revisada en el navegador con datos locales.

## 2026-11-12 14:24 — [Control Pedidos] Manuales de usuario regenerados (v12.34.28)

**Petición de Víctor:** «regenerar catálogos y manuales».

**Cambios** (sin cambiar la aplicación ni su versión; solo `docs/`):
- Los manuales de Hotel, Comprador y Administrador se han regenerado con las pantallas de la v12.34.28. Las capturas son nuevas, con datos inventados en una base local.
- **Telegram:** fuera todas las menciones. Los avisos se explican como avisos al chat (conversación «Control Pedidos»).
- **Administrador:**
  - la ficha de usuario ya no tiene el campo «Telegram Chat ID»;
  - Usuarios tiene la marca 6, la columna «🖥️ Organizador»;
  - «Enviar aviso al chat (admin)» en Integridad;
  - el alta de un comprador incluye instalar el Organizador.
- **Comprador:**
  - sección nueva, «El Organizador de escritorio», con la ventana «abre o instala el Organizador»;
  - la reclamación al proveedor tiene la pestaña «💬 Aviso al chat».
- **Generador** (`docs/manuales_fuente/`):
  - `capturas.py` ajusta las marcas de Usuarios a la tabla sin Telegram y añade la captura del aviso, simulando Windows;
  - `demo_privacidad.sql` pone a un comprador con el Organizador abierto y a otro conectado ayer.

**Revisado:** los tres PDF, página a página en miniatura, y las páginas nuevas a tamaño real. Hotel: 16 páginas; Comprador: 30 (antes 29); Administrador: 23.

## 2026-11-12 13:56 — [Control Pedidos] Avisos internos solo por el chat: Telegram retirado (v12.34.28)

**Petición:** «retira cualquier comentario sobre Telegram». Decisión de Víctor: retirarlo del todo. **No se publica** hasta que todos tengan el Organizador v4.18.50 y el móvil v1.0.12, porque desde esta versión los avisos internos solo llegan al chat.

**Cambios:**
- `_enviar_aviso(texto, usuario)` manda cada aviso solo al chat del usuario.
- Fuera el bot, su token, `AVISOS_TELEGRAM` y la detección de bot bloqueado.
- Fuera las dos comprobaciones de Integridad ligadas a Telegram.
- Fuera el campo y la columna «Telegram Chat ID» de Usuarios.
- Fuera la ruta `enviar-telegram`, que no se usaba.
- La pestaña de la ventana de reclamación pasa a «Aviso al chat».
- Cambian los textos de la interfaz, del registro y de los comentarios.
- ⚠️ El paso de migración 128 (idempotente) cambia «Telegram» por «chat» en los textos guardados en la base de datos (Parámetros de Alertas y Configuración de Avisos).
- Se conservan los nombres internos heredados (columna `telegram` de `notificaciones_config`, tipos `telegram_*` de `whatsapp_log`, columnas de `usuarios`), sin borrar datos.

**Tras publicarla:** se pueden borrar `TELEGRAM_BOT_TOKEN` y `AVISOS_TELEGRAM` de Render.

**Probado:**
- `test_avisos_chat`, `test_migraciones`, `test_hotel_pruebas`, `test_flujo`, `test_techo_gastos`, `test_emailjs_rotacion` y `test_referencias_proveedor`.
- Las dos huellas, regeneradas por los cambios previstos.
- `e2e_navegador`.

## 2026-11-12 13:54 — [Control Pedidos] [Organizador] Aviso para abrir o instalar el Organizador de escritorio (Control Pedidos v12.34.26, Organizador v4.18.52)

**Petición de Víctor:** que al entrar en Control Pedidos sin el Organizador abierto salga un mensaje en pantalla para abrirlo o instalarlo, «para tener todas las garantías y recursos que la Central de Compras pone a su disposición», con botón de descarga o de apertura. Decisiones: solo compras y administradores, y una vez al día.

**Cómo lo sabe Control Pedidos:** el Organizador consulta `/api/bridge/notificaciones` cada pocos segundos, y la web no usa esa ruta. Cada consulta anota `usuarios.organizador_visto_en`, como mucho una vez por minuto, y la versión que envía en la cabecera `X-Organizador-Version` (Organizador v4.18.52 o posterior). Se considera abierto si ha consultado en los últimos 2 minutos.

**Control Pedidos (v12.34.26):**
- Ventana en Windows con:
  - «🖥️ Abrir el Organizador», que usa el enlace `organizadorprincess://`;
  - «⬇️ Descargar e instalar», que baja el instalador de la última Release por la API de GitHub (caché de una hora; si falla, la página de versiones);
  - «Ahora no», que la deja hasta el día siguiente.
- Se cierra sola si el Organizador se conecta.
- Explica qué hacer si ya está abierto sin la cuenta de Control Pedidos, porque así no se conecta.
- Columna «🖥️ Organizador» en Usuarios.
- Migración, paso 127: dos columnas nuevas, sin tocar datos.

**Organizador (v4.18.52):**
- Envía su versión en cada consulta (`pedidos_agenda_bridge.py`).
- El instalador registra el enlace `organizadorprincess://` (`[Registry]` del `.iss`) para todos los usuarios del equipo; se borra al desinstalar.

**Probado:**
- Control Pedidos:
  - `test_organizador.py`, nueva: 20 comprobaciones;
  - `e2e_navegador`: 61 pasos, con uno nuevo que simula Windows;
  - `test_migraciones`, `test_flujo`, `test_hotel_pruebas` y `test_avisos_chat`;
  - las huellas, regeneradas.
- Organizador: `test_control_pedidos.py`, nueva, y las otras 12.

**No probado:** en Windows de verdad.
- Que el instalador registre el enlace y que el navegador abra el Organizador con él. Se ve al instalar la v4.18.52.
- Hasta entonces, «Abrir» no hace nada en los equipos con versiones anteriores, y la ventana lo explica.

## 2026-11-12 11:40 — [Control Pedidos] Los avisos llegan al chat de cada persona, tenga o no Telegram (v12.34.24)

**Comprobado en producción (12 nov):** Víctor puso `CHAT_AVISOS_SECRET` en los dos servicios de Render, el del chat y el de Control Pedidos. Al crear un pedido real, el aviso le llegó a Fran en la conversación «Control Pedidos» del chat, igual que por Telegram.

**Petición:** «prepara los avisos por usuario y retira cualquier comentario sobre Telegram». Decisión de Víctor: retirar Telegram del todo, pero no apagarlo hasta que todos tengan el Organizador v4.18.50 y el móvil v1.0.12. Se hace en dos entregas; esta es la primera.

**Causa:** el aviso del chat iba a quien tenía el `telegram_chat_id` del mensaje. Los once puntos de envío exigían ese ID, así que quien no tenía Telegram no recibía nada, aunque estuviera marcado en Configuración de Avisos.

**Cambios:**
- Cada aviso va al chat del usuario destinatario, tenga o no Telegram (`_send_telegram(..., usuario=…)`, `aviso_chat.enviar_a_usuario`).
- Telegram sigue saliendo por debajo para quien lo tiene, mientras `AVISOS_TELEGRAM` siga activo.
- En Configuración de Avisos, la casilla 📱 «Telegram» pasa a 💬 «Chat» (es la misma, se conserva lo marcado) y desaparece la marca «sin chat_id».

**Probado:** `test_avisos_chat` (6 comprobaciones nuevas), `test_hotel_pruebas` (21), `test_flujo` (86), `huella_bd` y `huella_app`.

**Siguiente:** retirar Telegram de la interfaz y del código. El PR queda preparado y abierto hasta que Víctor confirme que todos tienen el chat nuevo.

## 2026-11-11 20:59 — [Control Pedidos] [Chat] [Organizador] [Chat móvil] Fase 4: los avisos internos llegan al chat («Control Pedidos») (Control Pedidos v12.34.22, chat v1.6.0, Organizador v4.18.50, móvil v1.0.12)

- **Petición de Víctor:** «eliminar los envíos a Telegram internos, utilizar este chat… crear por ejemplo Control Pedidos y que llegue ahí los mensajes que hasta ahora llegaban al Telegram, así no dependemos de terceros». Y confirma que cada usuario reciba únicamente lo que le corresponde.
- **Cómo:**
  - cada aviso que pasa por `_send_telegram` (los 12 envíos: techo, alertas, compradores, cambios de estado, salud…) se manda también al chat, a la **misma persona** (`servicios/aviso_chat.py`): se busca el usuario de ese `telegram_chat_id`;
  - el chat lo deja en su conversación **privada** con la cuenta «Control Pedidos» (`control-pedidos`, `POST /api/chat/avisos`, `tipo` «aviso»);
  - se respetan Configuración de Avisos, el silencio total y la redirección del hotel PR a «usuario prueba»;
  - el envío va en segundo plano y nunca rompe nada (log `[AVISO-CHAT]`).
- **Solo avisos:** en esa conversación no se puede escribir. El servidor responde 403, y las apps quitan la caja de escribir y «Responder». Los avisos se pueden reenviar.
- **Variables nuevas en Render:**
  - `CHAT_AVISOS_SECRET`, el mismo valor en Control Pedidos y en el chat. Sin ella, no se envía nada al chat.
  - `AVISOS_TELEGRAM`, por defecto 1: Telegram sigue en paralelo. Con 0 se apaga Telegram, sin tocar código.
- **Pendiente antes de apagar Telegram:** los envíos solo van a quien tiene `telegram_chat_id` (las llamadas filtran por él). Antes de quitarlo, hacer que vayan por usuario, para que también los reciba quien nunca configuró Telegram.
- **Pruebas:**
  - chat: 110 comprobaciones (sección 12 nueva);
  - Control Pedidos: `test_avisos_chat.py` (13), `test_hotel_pruebas.py` (21), `test_flujo.py` (86) y `huella_app.py` regenerada (solo las funciones nuevas);
  - Organizador: `test_chat_fase3.py` ampliado;
  - móvil: prueba unitaria nueva.

## 2026-11-11 20:49 — [Chat] [Organizador] [Chat móvil] Fase 3: gestión de grupos (chat v1.5.0, Organizador v4.18.48, móvil v1.0.10)

- **Petición de Víctor** (de los compañeros desde el chat):
  - al pulsar en la foto del grupo, ver los integrantes;
  - incluir o excluir participantes;
  - modificar o eliminar grupos, desde el móvil y desde el escritorio.
- **Quién puede** (decisión de Víctor):
  - quien creó el grupo añade y quita, renombra y elimina;
  - cualquier miembro ve los integrantes y puede salirse.
  - Los grupos anteriores no tienen creador guardado: los gestiona cualquier miembro, y el primero que lo hace queda como gestor. En la sesión no viaja el rol, así que los administradores no tienen permisos extra.
- **Servidor del chat v1.5.0** (`chat/grupos.py`):
  - rutas `GET /api/chat/grupos/<canal_id>` y `POST …/miembros`, `…/nombre`, `…/salir` y `…/eliminar`;
  - columna `chat_canales.creado_por`;
  - si sale quien gestiona, pasa a otro miembro; si no queda nadie, el grupo se elimina;
  - al eliminar, se borran sus mensajes, su foto y los archivos que solo usaba él;
  - mensajes de tipo «sistema» y evento `grupo_cambiado` a los miembros de antes y de después;
  - 100 comprobaciones en `tests/test_chat.py`.
- **Organizador v4.18.48:**
  - la foto o el nombre de un grupo en la cabecera abre «Integrantes del grupo» (`ui/grupo_info.py`): Añadir, Quitar, Renombrar, Eliminar grupo y Salir del grupo;
  - los mensajes de sistema salen centrados en gris (`BubbleList.agregar_aviso`);
  - si te quitan o se elimina el grupo, se vuelve al General y la burbuja se cierra;
  - `test_chat_fase3.py`; ventana probada en una pantalla virtual.
- **Móvil v1.0.10:** lo mismo al tocar la cabecera del grupo (diálogos de integrantes, añadir con casillas, renombrar y confirmaciones). Prueba unitaria nueva.
- **Orden de publicación:**
  1. Desplegar el servidor del chat.
  2. Publicar el Organizador y el móvil.
- **Por probar en Windows y en el móvil:** crear un grupo, añadir y quitar a alguien (al quitado debe desaparecerle), renombrarlo, salir y eliminarlo.

## 2026-11-11 20:32 — [Chat] [Organizador] [Chat móvil] Fase 2: responder citando, reenviar y eliminar mensajes (chat v1.4.0, Organizador v4.18.46, móvil v1.0.8)

- **Petición de Víctor** (de los compañeros desde el chat):
  - responder sobre un mensaje concreto «estilo WhatsApp»;
  - pulsar un mensaje o adjunto y poder eliminarlo;
  - compartir (reenviar) mensajes y adjuntos.
- **Servidor del chat v1.4.0:**
  - `responde_a` en el envío (REST y socket), solo de la misma conversación. Cada mensaje trae la cita `{id, remitente, contenido, tipo}` y `reenviado`.
  - `POST /api/chat/mensajes/<id>/eliminar` (solo el autor): «🚫 Mensaje eliminado», sin adjunto; el archivo se borra de Storage si ninguna copia lo usa. Evento `mensaje_eliminado`.
  - `POST /api/chat/mensajes/<id>/reenviar` (`canal_id` o `destinatario`), sin volver a subir el adjunto.
  - Columnas nuevas `responde_a`, `reenviado` y `eliminado_en` (migración automática). Solo se añade: las versiones antiguas siguen funcionando.
  - 81 comprobaciones en `tests/test_chat.py`, 20 de ellas nuevas. Arreglada la tabla de la API del README.
- **Organizador v4.18.46:**
  - clic derecho → «↩ Responder», «↪ Reenviar…» y «🗑 Eliminar» (los propios), en la ventana y en la burbuja (`ui/acciones_chat.py`);
  - barra «Respondiendo a…»; cita con barra, «↪ Reenviado» y eliminados en cursiva en `chat_bubbles.py`;
  - al eliminarse un mensaje, la conversación se recarga;
  - `test_chat_fase2.py` (20 comprobaciones).
- **Móvil v1.0.8:** lo mismo al mantener pulsado, con la barra «Respondiendo a…» y los diálogos «Reenviar a…» y «¿Eliminar?». 2 pruebas unitarias nuevas.
- **Orden de publicación:**
  1. Fusionar y desplegar el servidor del chat (Render).
  2. Publicar el Organizador y el móvil. Con un servidor anterior, las acciones nuevas dan error sin romper nada.
- **Por probar en Windows y en el móvil:** las tres acciones con dos personas conectadas a la vez (el eliminado debe verse al momento en el otro).

## 2026-11-11 18:31 — [Control Pedidos] Novedades de la versión al pulsar «V x.y.z» (v12.34.20)

- **Petición de Víctor:** que en todas las aplicaciones se vean las notas de la versión pulsando sobre ella (ya en el Organizador v4.18.44 y en el móvil v1.0.6).
- **Cambios:**
  - La insignia «V x.y.z» del menú lateral abre la ventana «Novedades de la V…» (`abrirNotasVersion()` y `_apartadoVersionActual()` en `static/js/nueva_version.js`, y `modal-notas-version` en `templates/index.html`).
  - Misma regla que el aviso de nueva versión (3 sep): el administrador ve las notas de la versión actual, y compras y hotel solo el título que ya devuelve `/api/changelog`. Sin cambios en el servidor.
- **Pruebas:**
  - `huella_app.py`: huella idéntica.
  - `e2e_navegador.py`: paso nuevo «notas al pulsar V x.y.z» en los tres roles; 60 pasos sin errores.

## 2026-11-11 18:26 — [Chat móvil] Fase 1: menú al mantener pulsado, miniaturas, guardar y compartir, notas de cada versión y apk con nombre fijo (v1.0.6)

- **Petición de Víctor:** las mismas de la fase 1 del Organizador, en el móvil (copiar texto; ver las imágenes en la conversación; descargar y compartir adjuntos y mensajes; ver las notas de cada versión; que el QR descargue la app directamente).
- **Cambios:**
  - `ui/Pantallas.kt`: al mantener pulsado un mensaje sale un menú (`combinedClickable`): Copiar y Compartir en los de texto; Abrir, «Guardar en…» y Compartir en los adjuntos.
  - **Miniaturas** de las imágenes con Coil, solo si la dirección es del almacén permitido (`Seguridad.urlAdjuntoPermitida`); `Mensaje.esImagen` en `Modelos.kt`.
  - `Archivos.kt`: `guardar` (selector de Android `CreateDocument`, sin permisos), `compartir` y `compartirTexto`.
  - **Novedades de la versión:** en Ajustes, «Versión… · ver novedades» muestra el apartado de esa versión (`datos/Notas.kt`). Sale de `CHANGELOG.md`, que Gradle copia dentro de la .apk en cada compilación (`assets/CHANGELOG.md`).
  - **Workflow:** publica también `ChatPrincess.apk`, copia idéntica con nombre fijo, que es la que descarga el QR del Organizador (v4.18.44). Al ser los mismos bytes vale el mismo .sha256, y da igual cuál de las dos .apk elija el actualizador.
- **Pruebas:** `./gradlew testDebugUnitTest` (3 pruebas nuevas: notas de una versión, que el CHANGELOG tenga la versión actual, y cuándo un mensaje es una imagen), `assembleDebug` y `lintDebug` (los mismos 15 avisos que antes, ninguno nuevo).
- **Por probar en el móvil:**
  - el menú al mantener pulsado;
  - las miniaturas;
  - «Guardar en…» y Compartir;
  - las novedades en Ajustes;
  - el QR, con la Release publicada.
- **Orden de publicación:** primero esta versión del móvil (trae `ChatPrincess.apk`) y después el Organizador v4.18.44, cuyo QR la descarga.

## 2026-11-11 18:19 — [Organizador] Chat, fase 1: copiar, miniaturas, «Guardar como…», historial en la burbuja, QR directo y notas al pulsar la versión (v4.18.44)

- **Petición de Víctor** (peticiones de los compañeros desde el chat): copiar texto en la burbuja y en el chat principal; ver las imágenes en la conversación en vez del nombre; descargar los adjuntos y no solo abrirlos; que la burbuja deje subir para ver los mensajes anteriores; que el QR descargue la app directamente; y, al pulsar la versión, ver sus notas.
- **Plan acordado:** el resto de peticiones necesita cambiar el servidor del chat y va por fases:
  - fase 2: responder citando un mensaje, eliminar un mensaje o adjunto propio, reenviar;
  - fase 3: grupos (ver integrantes, añadir o quitar, renombrar y eliminar);
  - fase 4: avisos internos de Control Pedidos al chat en lugar de Telegram.
- **Cambios** (`app/ui/chat_bubbles.py`, `miniaturas.py` y `notas_version.py`, los dos nuevos, `ventana_chat.py`, `chat_popup.py`, `chat_movil.py` y `services/chat_client.py`):
  - **Copiar:** doble clic sobre un mensaje, con aviso «✓ Copiado». El clic derecho «Copiar mensaje» ya existía, pero nadie lo encontraba.
  - **Miniaturas** de las imágenes encima de su nombre: descargadas en segundo plano con `ChatClient.descargar_bytes` (solo del almacén de adjuntos, sin redirecciones y con tamaño máximo), reducidas a 240×180 y guardadas en memoria.
  - **Menú de los adjuntos:** «Abrir», «Guardar como…» (`guardar_adjunto_como`) y «Copiar nombre del archivo».
  - **Burbuja:** carga el historial completo (antes, los 3 últimos mensajes de hoy).
  - **QR:** apunta a `releases/latest/download/ChatPrincess.apk`, el nombre fijo que publicará la app del móvil desde su próxima versión. Mientras, el botón «Página de versiones» lleva a la de siempre.
  - **Versión:** al pulsarla en el menú principal, en Administración o en Configuración se abren sus notas, sacadas de `release_notes/release_notes.md` (lo instala el `.iss` junto al programa).
- **Pruebas:** `test_chat_fase1.py` nuevo (18 comprobaciones), añadido a la compilación automática. Además, burbujas y ventana de notas probadas con Tkinter real en una pantalla virtual (texto copiado, miniatura, PDF y notas con formato).
- **Por probar en Windows:** miniaturas con imágenes reales, «Guardar como…», historial y desplazamiento en la burbuja, y las notas desde las tres ventanas. El QR, cuando esté publicada la versión del móvil con `ChatPrincess.apk`.

## 2026-11-11 18:05 — [Organizador] El chat avisa si falta la cuenta de Control de Pedidos (v4.18.42)

- **Petición de Víctor:** en el equipo que había perdido la configuración, el chat se abría vacío, sin conversaciones, porque faltaba la cuenta de Control de Pedidos. «El chat no debería permitir abrir si no existe cuenta configurada y lanzar un aviso.»
- **Cambio:**
  - `cuenta_chat_configurada()` (`services/chat_client.py`) comprueba que hay usuario y contraseña guardados (`get_bridge_credentials`).
  - Si no los hay, `_ventana_chat()` muestra «Para usar el chat necesitas tu cuenta de Control de Pedidos… Administración → Mi Usuario» y no abre la ventana. Vale para el menú, el calendario y la burbuja.
  - 3 comprobaciones nuevas en `test_bd_y_acceso.py`.
- **Diagnóstico de ese equipo:** no era la versión nueva. Faltaban todos los datos del Organizador (configuración y Mi Usuario). Al volver a configurar la cuenta, el chat funcionó.
- **Por probar en Windows:** abrir el chat en un equipo sin Mi Usuario configurado (debe salir el aviso) y en uno configurado (debe abrirse como siempre).

## 2026-11-11 16:24 — [Organizador] Se vuelve a abrir bien después de actualizar (v4.18.40)

- **Problema** (lo vio Víctor con la 4.18.38): tras «Actualizar ahora», la instalación terminaba, pero el Organizador nuevo no se abría y mostraba «Failed to load Python DLL …\_MEI…\python312.dll».
- **Causa:**
  - El Organizador es un único `.exe` de PyInstaller: al abrirse descomprime Python en `%TEMP%\_MEI…` y guarda esa ruta en variables internas (`_PYI_*`).
  - El instalador las heredaba y se las pasaba al Organizador nuevo, que buscaba Python en la carpeta del viejo.
  - Hasta la 4.18.36 funcionaba por casualidad: el viejo se cerraba a la fuerza (`taskkill /F`) y su carpeta se quedaba sin borrar.
  - Con el cierre normal de la 4.18.38, el viejo la borra al salir y el nuevo ya no la encuentra.
- **Arreglo:**
  - El `.iss` reabre el Organizador a través de `cmd`, sin `_PYI_*` ni `_MEIPASS2` y con `PYINSTALLER_RESET_ENVIRONMENT=1`. Arregla también la actualización desde la 4.18.38.
  - `_instalar_ya` limpia el entorno antes de lanzar el instalador (`_limpiar_entorno_pyinstaller`), como ya hacía la Consola.
  - 3 comprobaciones nuevas en `test_actualizacion.py`.
- **Por probar en Windows:** de la 4.18.38 a la 4.18.40 con «Actualizar ahora». Debe abrirse solo, sin el error y con la configuración intacta.

## 2026-11-11 16:02 — [Organizador] Configuración y agenda a prueba de cortes (v4.18.38)

- **Motivo:** en un equipo se perdió la configuración tras actualizar. Lo más probable es que se instalara a mano y se eligiera «Instalación desde cero», que hace copia en `config_backup_…json` y se recupera con Administración → Importar config. Con «Actualizar ahora» no se pregunta, y la configuración se conserva desde la v4.18.20. Al revisarlo apareció un fallo real.
- **Fallo:** `save_config` y `save_agenda` escribían encima del archivo: primero lo vaciaban y luego escribían. Si el Organizador se cerraba en medio (el instalador lo cierra con `taskkill /F`), el archivo quedaba vacío. `load_config` y `load_agenda` lo tomaban como vacío sin avisar, y el guardado siguiente sobrescribía la buena.
- **Ahora** (`app/db/sqlite.py`):
  - se escribe en `.tmp` y se sustituye con `os.replace`, guardando antes la versión válida en `.bak`;
  - si al leer el archivo está vacío o dañado, se recupera de `.bak`; la configuración, si no, de la `config_backup_*.json` más reciente con datos;
  - el dañado se guarda aparte y queda en el log «recuperacion».
- **Instalador:** primero cierra el Organizador sin `/F` (guarda la agenda) y, a los 4 s, lo fuerza si sigue abierto.
- 8 comprobaciones nuevas en `test_bd_y_acceso.py`.

## 2026-11-11 15:17 — [Organizador] Borrar el instalador descargado tras actualizar (v4.18.36)

- **Pregunta de Víctor:** ¿se verifica el borrado de la versión anterior al actualizar?
- **Cómo estaba:**
  - el instalador se instala encima, en la misma carpeta y con el mismo AppId, así que el `.exe` antiguo queda sustituido y solo hay una entrada en «Programas instalados»;
  - pero el instalador descargado (~40 MB) se quedaba en `%TEMP%\OrganizadorPrincess_actualizacion` hasta la actualización siguiente, y nada lo comprobaba.
- **Ahora:** `borrar_instaladores_aplicados()` (`app/services/update_service.py`) se lanza en cada arranque y borra los instaladores de esta versión o anteriores, con su `.sha256`.
  - Uno de una versión más nueva, descargado pero sin instalar, se deja.
  - Queda anotado en el log; si no se puede borrar, se reintenta en el próximo arranque.
  - Tras «Actualizar ahora», el aviso «Organizador actualizado» añade «El instalador descargado ya se ha borrado».
  - 5 comprobaciones nuevas en `test_actualizacion.py`.
- **Notas de versión:** la 4.18.30 y la 4.18.32 ya están publicadas, así que las de la 4.18.36 solo incluyen la 4.18.34.
- **Aparte (Consola Registro Info SAP, repo propio):** su nueva actualización automática ya hace lo mismo. Al arrancar borra `TARIFA_Finder.anterior.exe` y lo indica en su consola; si sigue en uso, lo reintenta.

## 2026-11-09 21:06 — [Organizador / Chat móvil] Pasos para instalar la app del móvil pese a los avisos de Android (v4.18.34)

- **Petición** (Víctor): al instalar la APK, Android y Google Play Protect piden análisis y hablan de peligrosidad; explicarlo junto al QR y en el manual.
- **Organizador (v4.18.34):** la ventana «📱 Chat en el móvil» (`app/ui/chat_movil.py`) pasa de 4 a 6 pasos: «Descargar de todas formas» si el navegador avisa, «Instalar apps desconocidas», y con Google Play Protect «Más detalles» → «Instalar de todas formas»; la línea de actualizaciones avisa de que puede volver a salir. Manual de usuario, capítulo 8: los mismos pasos y un recuadro «¿Por qué avisa Android de que puede ser peligrosa?» (la app no viene de Google Play y pide permisos de segundo plano, arranque y autoinstalación; descargarla solo del QR o del enlace oficial). Capturas y manuales regenerados.
- **Chat móvil:** el README explica lo mismo (solo documentación, sin versión nueva de la app).
- **Pendiente de decidir** (Víctor): pedir a Google la revisión de la app con su formulario de Play Protect, quitar el permiso de ahorro de batería o publicarla en Google Play como app privada para que desaparezcan los avisos.

## 2026-11-09 20:20 — [Organizador] «Actualizar ahora» cerraba el Organizador sin instalar la versión nueva (v4.18.32)

- **Síntoma** (Víctor, probando la 4.18.30 en Windows): se descargaba la actualización, se cerraba el Organizador y no se instalaba ni se abría la versión nueva.
- **Causa:** `KillOrganizador()` del instalador (`OrganizadorPrincess_Setup.iss`) usaba `taskkill /F /IM OrganizadorPrincess.exe /T`. Con «Actualizar ahora» (v4.18.20) el instalador lo abre el propio Organizador, y Windows lo cuenta como proceso hijo suyo: `/T` (cerrar también los hijos) cerraba el instalador junto con el Organizador. Al instalar a mano desde el Explorador no pasaba, porque entonces el instalador no es hijo del Organizador.
- **Corrección:** sin `/T`; `/IM` ya cierra todos los `OrganizadorPrincess.exe`. Prueba de regresión en `test_actualizacion.py`.
- **Ojo:** el arreglo está en el instalador **nuevo**, así que vale ya desde la propia actualización a la 4.18.32 (no hace falta una versión intermedia). Los equipos en los que falló siguen con su versión anterior instalada: basta con volver a abrir el Organizador y repetir «Actualizar ahora» cuando esté publicada la 4.18.32.
- **Aparte:** el aviso «Windows protegió su PC» (SmartScreen) sale al abrir a mano un instalador descargado con el navegador, porque no está firmado con un certificado de editor; «Más información → Ejecutar de todas formas». «Actualizar ahora» descarga sin la marca de Internet del navegador y no lo muestra.

## 2026-11-09 20:03 — [Infra] Cuentas de Render y Supabase de cada aplicación; el chat puede quedar despierto 24 h

- **Confirmado por Víctor:** cada aplicación tiene **su propia cuenta de Render**, también el chat. Viene de la migración de julio de 2026 (ver `docs/archivo/HISTORIAL_CAMBIOS_2026-07_a_2026-09.md`, «Migración de `control_pedidos_chat` a cuenta Render nueva»): entonces Control Pedidos y el chat compartían cuenta, agotaron entre los dos las 750 h gratuitas del mes y Render los suspendió.
- **Mapa** (sin correos de las cuentas: por la regla de seguridad no se escriben en el repositorio; los tiene Víctor fuera de GitHub):
  - **Control Pedidos:** su cuenta de Render (servicio `control-pedidos-princess`, Frankfurt), detrás del Worker `proxy`. Su propio proyecto de Supabase: base de datos principal (usuarios, pedidos…) y Storage de adjuntos (`SUPABASE_URL` / `SUPABASE_SERVICE_ROLE_KEY`).
  - **Chat:** su cuenta de Render (servicio `control-pedidos-chat`, Frankfurt), detrás del Worker `proxy-chat`. Su propio proyecto de Supabase (`CHAT_DATABASE_URL`, y Storage de adjuntos y fotos de perfil con `SUPABASE_SERVICE_KEY`, ⚠️ nombre distinto al de Control Pedidos). Lee los usuarios de la base de Control Pedidos (`DATABASE_URL`) y comparte su `SECRET_KEY`.
  - **Las demás aplicaciones** (DALI, Material Operacional, Catálogo Asignaciones…): cada una en su propia cuenta de Render.
  - **Mantener despiertos:** solo desde cron-job.org (cuenta de Víctor).
- **Consecuencia:** cada cuenta tiene sus 750 h gratuitas al mes. El chat encendido todo el mes son ~744 h y **cabe**, así que «Keep-alive chat (servicio)» se puede pasar a `*/10 * * * *` (cada 10 min, todos los días, 24 h, zona Atlantic/Canary) para que el móvil y el Organizador no pierdan la conexión de noche ni en fin de semana. «Keep-alive chat (base de datos)» sigue igual (`/ping/db` a diario a las 9:17). Si alguna vez se juntaran dos servicios gratuitos en la misma cuenta, volvería a no caber.

## 2026-11-09 19:56 — [Organizador] Botones del chat más visibles (v4.18.30)

- «📱 Chat en el móvil» y «🖼 Fotos» pasan de gris (`secondary-outline`) al mismo azul que «Limpiar chat» (`info-outline`): con el tema oscuro parecían desactivados y apenas se veían sin pasar el ratón por encima (aviso de Víctor). Manuales regenerados.

## 2026-11-09 19:44 — [Chat / Chat móvil / Organizador] Fotos de perfil de personas y grupos (Chat v1.3.0, Chat móvil v1.0.4, Organizador v4.18.28)

Petición de Víctor: poder poner imágenes a cada integrante del chat y a los grupos, en el móvil y en el Organizador.

- **Chat (servidor, v1.3.0):** tabla `chat_avatares` (migración idempotente). `GET /api/chat/avatar` (mi foto) y `POST /api/chat/avatar` (`contenido_base64`, `canal_id` para un grupo, `borrar`): solo JPEG/PNG/WebP de hasta 512 KB, 20 cambios por hora; la foto de un grupo solo la cambia un miembro. Campo `avatar` en `/api/chat/usuarios` y `/api/chat/canales`, y evento `avatar_cambiado {clave, avatar}`. Los clientes antiguos ignoran lo nuevo. `tests/test_chat.py`: 61 OK.
- **Chat móvil (v1.0.4):** Ajustes → «Mi foto» (galería, cámara o quitar); la foto del grupo, desde su cabecera. Fotos en la lista, la cabecera, las burbujas de General y grupos y «Nueva conversación»; sin foto, iniciales sobre un círculo de color. Coil 2.7.0; las fotos solo se cargan de `*.supabase.co` por https.
- **Organizador (v4.18.28):** lista de conversaciones con fotos (pasa de `Listbox` a `Treeview`), foto en la cabecera, junto a los mensajes de General y grupos y en la burbuja flotante; botón «🖼 Fotos» para cambiar o quitar la tuya y la del grupo abierto. Las iniciales usan el mismo color que el móvil (hashCode de Java). Prueba nueva `test_avatares.py`; manuales regenerados.
- **Orden de despliegue:** primero el servidor del chat v1.3.0 en Render; después publicar Chat móvil v1.0.4 y Organizador v4.18.28. Sin el servidor nuevo, los clientes nuevos solo muestran iniciales.

## 2026-11-09 19:22 — [Chat móvil] Nuevo nombre: «Chat Dpto. Compras Princess» (app v1.0.2 y Organizador v4.18.26, sin publicar)

- Petición de Víctor: la app Android se llama ahora **Chat Dpto. Compras Princess** (antes «Chat Princess»).
- **App 1.0.2:** el nombre nuevo aparece bajo el icono, en la pantalla de acceso, en la cabecera (con el título algo más pequeño para que quepa junto a la corona), en las notificaciones, en los textos y en los documentos.
  - No cambian el repositorio `chat-movil-princess`, el paquete Android ni el nombre del archivo `ChatPrincess_<versión>.apk`, para que la 1.0.0 se actualice encima.
  - El workflow se sigue llamando «Compilar Chat Princess».
- **Organizador 4.18.26:** la ventana «📱 Chat en el móvil», los manuales (capítulo 8 y publicación) y las notas de la versión usan el nombre nuevo.
- **Pruebas:** la app compila y pasan sus pruebas y lint. En el Organizador pasan las 8 pruebas y los manuales están regenerados.

---

## 2026-11-09 19:17 — [Chat móvil] La corona de Princess como icono y en la cabecera (v1.0.2, sin publicar)

- Petición de Víctor, ya con la v1.0.0 instalada y funcionando en su móvil: usar la corona de Princess como icono de la app y en la parte alta.
- **Dónde aparece la corona** (silueta de `assets/corona.png` del Organizador):
  - en blanco sobre el azul marino de las apps de Compras como icono adaptativo, también en el modo monocromo de Android 13 y posterior;
  - en la cabecera de la lista de conversaciones;
  - en la pantalla de acceso;
  - como icono de las notificaciones.
- **Primera actualización desde la app:** al publicar la 1.0.2, los móviles con la 1.0.0 verán el aviso «Nueva versión 1.0.2» al abrir la app. Sirve para probar el ciclo de actualización.
- **Publicación de la 1.0.0:** se publica con «Release label: None». Una «Pre-release» no cuenta como última versión y ni el QR ni el aviso de la app la encontrarían.
- Compila, y las pruebas y lint pasan. Falta verlo en el móvil.

---

## 2026-11-09 19:04 — [Organizador] El chat en el móvil, enlazado desde el Organizador y en el manual (v4.18.24, sin publicar)

- Petición de Víctor: que el manual explique que existe el chat para Android, cómo descargarlo la primera vez y cómo se actualiza, y que todo quede enlazado.
- **Organizador:** en el chat, botón **«📱 Chat en el móvil»** (`app/ui/chat_movil.py`).
  - Abre una ventana con un código QR a `…/chat-movil-princess/releases/latest` (`app/ui/qr_chat_movil.png`, que se regenera con `compilacion/generar_qr_movil.py`).
  - Muestra los pasos de instalación, el enlace y cómo se actualiza.
- **Manual de usuario:** capítulo nuevo, «8. El chat en el móvil» (24 páginas). Incluye:
  - qué es y en qué se diferencia del Organizador (tabla);
  - la instalación paso a paso con la captura del QR;
  - el aviso fijo «Chat conectado»;
  - cómo se actualiza: aviso al abrir la app, «Descargar e instalar» y confirmar «Actualizar» en Android;
  - cómo cerrar sesión.

  Lo que venía después pasa a ser el capítulo 9 (actualizar) y el 10 (problemas frecuentes, con una fila nueva). Referencia rápida actualizada.
- **Manual de administrador:** cómo se publica Chat Princess (Actions, firma con los secretos `FIRMA_*` y la copia de seguridad de la clave).
- **Chat móvil:**
  - se quita del repositorio `.kotlin/errors` (registro temporal de la compilación) y se añade a `.gitignore`;
  - el README enlaza al QR del Organizador.
- **Compilaciones del 9 nov:** Chat Princess v1.0.0 y Organizador v4.18.22 compiladas, las dos en borrador. Los borradores no aparecen en la portada del repositorio, solo en la página Releases.
- **Pruebas:** las 8 del repositorio pasan y las capturas del manual se han hecho con la app real en Linux. Falta verlo en Windows.

---

## 2026-11-09 18:49 — [Organizador] Emoticonos del chat en color (v4.18.22, sin publicar)

- Petición de Víctor: en Windows los emoticonos del panel 😊 se veían en blanco y costaba distinguirlos. Tk en Windows dibuja los emoticonos de un solo color.
- **Solución:** imágenes PNG en color de los 33 emoticonos (los del panel y los de las respuestas rápidas), en dos tamaños, dentro de `app/ui/emoticonos_color/`.
  - Se generan con `compilacion/generar_emoticonos.py` a partir de la fuente libre Noto Color Emoji (OFL 1.1).
  - Van en el ejecutable dentro de la carpeta `app/ui`, que `main.spec` ya copia entera.
- **Dónde se ven en color:**
  - el panel, las respuestas rápidas y el botón 😊, en la ventana del chat y en la burbuja;
  - los mensajes (`chat_bubbles.py`): los emoticonos del panel se pintan como imagen entre el texto, incluido el ❤️ que llega del móvil con selector de variante;
  - el resto de emoticonos sigue como texto.
- **Sin cambios en lo que se envía:** el mensaje viaja como texto. Lo que se está escribiendo en la caja de texto sigue de un solo color, por la misma limitación de Tk.
- **Compilación de Chat Princess (Android):** la primera llegó a compilar y firmar la APK (los secretos funcionan). Falló solo la comprobación final con apksigner, porque había varias versiones de build-tools. Se corrige en `chat-movil-princess` (PR #1).
- **Pruebas:**
  - `test_emoticonos.py` (nueva, 8 comprobaciones), añadida a la compilación automática;
  - en Linux, con la app real y el chat simulado, 6 de 6 comprobaciones del panel, y la burbuja con un mensaje con 😊 👍 🙏 ❤️ en color.
  - Falta verlo en Windows.
- Incluye la 4.18.20 y las anteriores, sin publicar. Manual de usuario actualizado.

---

## 2026-11-09 18:29 — [Organizador] Actualizar con un solo clic (v4.18.20, sin publicar)

- Petición de Víctor, viendo la ventana de actualización en un equipo con la 4.18.04: que al pulsar se descargue y se instale sola, sin tener que abrir el instalador después.
- **«Actualizar ahora»** (antes «Descargar actualización»):
  - descarga a una carpeta temporal propia, sin preguntar dónde guardar;
  - comprueba el SHA-256 y, si la Release no publica hash, pregunta antes de seguir;
  - lanza el instalador con `/SILENT /SUPPRESSMSGBOXES /NORESTART /SP-` mediante ShellExecute, para que Windows pida el permiso de administrador.
- El instalador ya cerraba el Organizador. Ahora el `.iss` lo vuelve a abrir al terminar (`[Run]` con `Check: WizardSilent` y `runasoriginaluser`, con el usuario normal).
- Al arrancar la versión nueva no aparece «Nueva versión detectada»: se aplica «Solo actualizar versión» y sale el aviso «Organizador actualizado». Lo controla una marca `actualizacion_automatica.json`, válida solo para esa versión y durante un día.
- Si el permiso de Windows se cancela, la ventana ofrece «Instalar» (reintentar) y «Abrir carpeta».
- **Importante:** la ventana de actualización la muestra la versión **instalada**. Por eso el clic único funciona a partir de la actualización que venga después de la 4.18.20. Lo mismo explica lo que vio Víctor: la 4.18.04 todavía no tenía el formato de las novedades (llegó en la 4.18.10) y muestra los `#` y `**` tal cual. Los equipos con 4.18.10 o posterior las ven con formato.
- Prueba nueva, `test_actualizacion.py` (13 comprobaciones), añadida a la compilación automática. En Linux, con la app real, GitHub y la descarga simulados: botón, descarga a la carpeta temporal, hash, lanzamiento del instalador y marca (5 de 5).
- **Falta probar en Windows:** el permiso de Windows, la instalación silenciosa y la reapertura.
- Incluye la 4.18.18, la 4.18.16, la 4.18.14 y la 4.18.12, sin publicar. Manuales actualizados (capítulo 8).

---

## 2026-11-09 18:02 — [Chat móvil] Nueva app Android «Chat Princess» (v1.0.0, sin publicar)

- Petición de Víctor: el chat de Control de Pedidos en el móvil, con usuario y contraseña de Control de Pedidos como el Organizador, y conectado a la vez en escritorio y móvil.
- **Repositorio nuevo y público:** `chat-movil-princess`. Las actualizaciones se buscan en sus Releases sin iniciar sesión, como las del Organizador. Componente nuevo del historial: «Chat móvil».
- **Qué hace la app** (Kotlin + Jetpack Compose, Android 8 o posterior):
  - Login en `/api/bridge/login` a través del Worker; la cookie se reenvía al servicio del chat (mismo contrato que `chat_client.py`).
  - General, privados y grupos; mensajes en tiempo real (Socket.IO); los mismos emoticonos y respuestas rápidas que el Organizador.
  - Fotos de la cámara o de la galería (reducidas a 1600 px) y documentos de hasta 10 MB; un toque en un adjunto lo abre.
  - Servicio en marcha («Chat conectado») que avisa con la app cerrada y vuelve a conectar al encender el móvil.
  - Credenciales cifradas en el móvil (Android Keystore).
  - Actualizaciones desde las Releases, con comprobación SHA-256.
- **Servidor del chat sin cambios.** Ya mete cada conexión en la sala `user:<usuario>`, así que el Organizador y el móvil reciben los mismos mensajes, también los propios.
- **Compilación:** a mano en GitHub Actions («Compilar Chat Princess», «solo-descarga» o «borrador»), firmada con los secretos `FIRMA_*` del repositorio. La clave se generó en esta sesión y Víctor tiene la copia de seguridad.
- **Pruebas:**
  - 7 de lógica y lint, sin errores.
  - Una de punta a punta contra Control Pedidos y el chat **en local**: login, privado de un compañero que llega al móvil y al Organizador del mismo usuario, respuesta desde el móvil que aparece en el escritorio, historial con emoticonos y creación de un grupo.
- **Falta probarla en un móvil de verdad**: interfaz, avisos con la app cerrada, cámara e instalación de actualizaciones. Aquí no hay emulador.

---

## 2026-11-09 15:55 — [Organizador] Chat: emoticonos y respuestas rápidas (v4.18.18, sin publicar)

- Petición de Víctor: poder poner emoticonos en el chat («Ok», «perfecto», «me gusta», cosas así).
- **Botón 😊** en la ventana grande del chat y en la burbuja flotante (`app/ui/emoticonos.py`, nuevo, en `main.spec`). Abre un panel con:
  - 32 emoticonos;
  - 8 respuestas rápidas: «👍 Ok», «👌 Perfecto», «👍 Me gusta», «🙏 Gracias», «✅ Hecho», «👀 Lo miro», «⏰ Ahora voy», «📞 Te llamo».
- Funcionamiento:
  - Un clic añade lo elegido a lo que se está escribiendo. Con Mayús + clic el panel sigue abierto.
  - Esc, hacer clic fuera o volver a pulsar 😊 cierran el panel.
- Los emoticonos son texto normal dentro del mensaje: el servidor del chat no cambia y se ven también en las versiones anteriores. Se han quitado los selectores de variante (❤️ → ❤), que Tk pinta como un recuadro.
- La burbuja pasa de 300 a 330 px de ancho para que quepa el botón sin tapar ➤.
- Probado en Linux con la aplicación real y el chat simulado (6 de 6 comprobaciones): panel desde la ventana grande y desde la burbuja, emoticono y respuesta rápida añadidos, y el panel se cierra al elegir.
- **Falta verlo en Windows**: allí los emoticonos se ven con la fuente Segoe UI Emoji.
- Incluye la 4.18.16, la 4.18.14 y la 4.18.12, todavía sin publicar. Manual de usuario actualizado, con la captura del panel.

---

## 2026-11-09 14:23 — [Organizador] Chat: la conversación sigue en la burbuja, y la burbuja admite arrastrar archivos y Ctrl+V (v4.18.16, sin publicar)

- Petición de Víctor, probando el borrador de la 4.18.14:
  - Si la ventana grande del chat está abierta en una conversación y la otra persona contesta, la ventana grande se cierra y la conversación sigue en la burbuja flotante. Lo que se estuviera escribiendo pasa a la burbuja (`cerrar_para_seguir_en_burbuja()` en `ui/ventana_chat.py`, llamado desde `poll_chat` de `main_agenda.py`).
  - La burbuja (`ui/chat_popup.py`) admite arrastrar y soltar archivos y pegar con Ctrl+V, como la ventana grande. Usa el mismo interruptor (`"chat_arrastrar_soltar"`), pregunta antes de enviar y avisa si un archivo no se puede enviar (antes fallaba en silencio). Los avisos se muestran por encima de la burbuja.
- Corrección (commit propio): al cerrar la ventana grande mientras se cargaban la lista o el historial salía un error interno (`TclError … listbox`).
- La 4.18.14 se queda en borrador sin publicar; esta versión la incluye, junto con la 4.18.12.
- Probado en Linux con la aplicación real y un chat simulado (5 de 5 comprobaciones): la ventana grande se cierra, se abre la burbuja de esa conversación con el texto a medias, y un mensaje de otra conversación abre su propia burbuja.
- **Falta probar en Windows** arrastrar a la burbuja: el arrastre usa la API de Windows y no se puede probar en Linux.
- Manual de usuario actualizado (chat).

---

## 2026-11-09 13:48 — [Organizador] Fechas con calendario 📅 y hora con ruedas en avisos, vacaciones y festivos (v4.18.14, sin publicar)

- Petición de Víctor: elegir las fechas en un calendario y poner las horas sin escribir los dos puntos.
- **Fechas** (aviso nuevo y editar, vacaciones y festivos): junto a cada caja hay un botón **📅** que abre un calendario en español (lunes primero, hoy en dorado, la fecha elegida en azul, botón «Hoy»). Un clic en el día lo elige.
  - Se puede seguir escribiendo: «15112026», «15/11/26» o «5.1.2027» se convierten solos en DD-MM-AAAA, también al guardar.
- **Hora** de los avisos: dos ruedas (horas y minutos) que se mueven con las flechas, con la rueda del ratón o escribiendo el número. En «cada hora» y «cada 30 minutos» la rueda de las horas se desactiva.
- El formato que se guarda en `agenda.json` no cambia (`AAAA-MM-DD` y `HH:MM`): las agendas existentes y las exportadas siguen valiendo.
- Código: `app/ui/selector_fecha_hora.py` (nuevo, en `main.spec`) y `normalizar_fecha` / `normalizar_hora` en `app/utils/fechas.py`. Prueba nueva, `test_fecha_hora.py` (22 comprobaciones), añadida a la compilación automática. La prueba de uso se ha adaptado a las ruedas.
- Probado en Linux con la aplicación real y datos de ejemplo:
  - abrir el calendario, pasar de mes, elegir un día, mover la hora y guardar;
  - desactivación de las horas en «cada hora»;
  - fecha escrita con barras;
  - los dos 📅 de vacaciones (8 de 8 comprobaciones).
- Falta probarlo en Windows. Los manuales se han regenerado con el calendario y las ruedas.

---

## 2026-11-09 13:27 — [Organizador] Manuales renovados con el estilo de Control Pedidos y correcciones encontradas al hacerlos (v4.18.12, sin publicar)

- **Manuales:** el de usuario (el que abre el botón «Manual») y el de administrador, rehechos con la maquetación de los de Control Pedidos: portada, índice, capturas con números de referencia en naranja, leyendas, recuadros y tablas.
  - Capturas reales del Organizador en Linux con pantalla virtual, con un perfil de ejemplo («Ana Demo») y **sin red**: ni Control de Pedidos, ni chat, ni GitHub. El chat y la contraseña de Admin se simulan.
  - Fuentes en `docs/manuales_fuente/` (`capturas.sh`, `generar.sh usuario|admin`, ver su README). Se conservan los nombres de archivo (el botón «Manual» y el instalador los buscan por nombre).
  - Usuario: 22 páginas; administrador: 14.
- **Correcciones** (cada una en su commit):
  - Calendario: el título del mes o de la semana no salía entre ◀ y ▶ sino a la izquierda de la cuadrícula, quitándole ancho; en la vista Semana no se veía el domingo (venía así desde la 4.16.8). Al pasar de «Mes» a «Semana» se abría la semana del día 1; ahora la de hoy o la del día elegido.
  - Agenda: «Luness», «Martess»… en los avisos semanales, y minutos imposibles («:45 / :75») en los de cada 30 minutos.
  - Admin: la ventana de subopciones mostraba una versión fija antigua («v4.4.3B»); los botones sin definir salían como «19 · 19. POR DEFINIR».
- Pruebas: las cinco del repositorio pasan y `preparar_release.py` da la versión por buena. La interfaz se ha visto en Linux (capturas); falta compilar y probar en Windows antes de publicar.

---

## 2026-11-09 12:50 — [Organizador] Publicada la v4.18.10 (primera release con la compilación automática)

- Compilada con «Compilar Organizador» (GitHub Actions, destino borrador) tras corregir `test_bd_y_acceso.py` para Windows.
  - Release con `OrganizadorPrincess_Setup_4.18.10.exe` (34,4 MB) y su `.sha256`.
  - Notas: las de 4.18.10, 4.18.08 y 4.18.06 juntas, porque los equipos venían de la 4.18.04.
- Víctor la instaló y probó en su Windows: menú, configuración conservada, saludo, Agenda, Calendario, Admin y chat (arrastrar archivos incluido). Todo correcto.
- **Publicada a las 12:49.** `api.github.com/.../releases/latest` devuelve `v4.18.10`, sin borrador ni pre-release. El SHA-256 del instalador descargado coincide con el publicado.
- Los equipos la recibirán al arrancar o en la siguiente comprobación (cada 2 h desde esta versión; los que siguen en la 4.18.04 comprueban cada 30 min).

---

## 2026-11-09 12:27 — [Organizador] Prueba test_bd_y_acceso.py compatible con Windows (v4.18.10, sin publicar)

- La primera compilación automática («Compilar Organizador», destino borrador) falló en la fase de pruebas.
  - `test_bd_y_acceso.py` dejaba abierta su conexión SQLite al consultar columnas y luego borraba el archivo: Windows no deja borrar un archivo abierto (`PermissionError: WinError 32`). En Linux pasaba.
  - Ahora la prueba cierra siempre sus conexiones (`columnas()`); el módulo `app/db/sqlite.py` ya las cerraba todas.
  - No cambia la aplicación ni la versión; no se llegó a crear el borrador.

---

## 2026-11-09 09:15 — [Infra] Anti-letargo de Control Pedidos solo desde cron-job.org; fuera el workflow de GitHub (v12.34.18)

- **Petición** (Víctor): limpiar en GitHub lo que sobra para el ping de Control Pedidos, tras crear en cron-job.org la tarea «Keep-alive Control Pedidos (servicio)».
  - Llama a `https://control-pedidos-princess-1k69.onrender.com/ping` con `*/10 6-18 * * 1-5`, zona Atlantic/Canary.
  - Su primera ejecución está prevista a las 9:20; a las 9:14, `/ping` respondía 200 en 0,4 s.
- Retirado `.github/workflows/keep-alive-princess.yml`. Explicado en `GUIA_DESPLIEGUE.md` (paso 5) y en el comentario de `/ping` (`rutas/sistema.py`). Sin cambios de funcionamiento.
- Con esto, los servicios de Render se mantienen despiertos solo desde cron-job.org: Control Pedidos, chat (servicio y base de datos), Material Operacional y Catálogo Asignaciones. Ya no queda ningún workflow programado en los repositorios.

---

## 2026-11-09 09:05 — [Chat] Mantenimiento solo desde cron-job.org; fuera el workflow de GitHub (v1.2.6)

- **Petición** (Víctor): eliminar en GitHub lo que sobra para el ping, ahora que cron-job.org tiene las dos tareas del chat:
  - «Keep-alive chat (servicio)»: `/ping` cada 10 min, L-V 06:00-18:50, hora de Canarias;
  - «Keep-alive chat (base de datos)»: `/ping/db` a diario a las 9:17.
- Retirado `.github/workflows/keep-alive-chat.yml` del repo del chat: duplicaba la llamada diaria a `/ping/db`. `GUIA_DESPLIEGUE.md`, `CLAUDE.md`, README y CHANGELOG lo explican. No cambia el código.
- **No se toca** `.github/workflows/keep-alive-princess.yml` de Control Pedidos: es lo único que mantiene despierto el servicio principal, porque no hay tarea en cron-job.org para él.
- El fallo «HTTP error» de la tarea de `/ping/db` de esta mañana coincide con los despliegues de hoy. A las 08:2x, `/ping` y `/ping/db` respondían 200 en ~0,5 s.

---

## 2026-11-09 08:08 — [Chat] Sin errores 500 cuando varios abren el chat a la vez (v1.2.5)

- **Origen**: log de Render del chat que envió Víctor.
  - Antes del despliegue de la v1.2.4 se ven, a las 06:05 y 06:10, «connection pool exhausted» y un 500 en `/api/chat/usuarios`.
  - La v1.2.4 arrancó bien: «Auto-migración del chat OK».
- **Causa**: psycopg2 falla en el acto si se piden más conexiones que `maxconn` (2 para usuarios, 8 para el chat). Pasa cuando varios Organizadores abren el chat a la vez, con usuarios, canales y mensajes cada uno.
  - Reproducido en local: 60 peticiones simultáneas con 2+3 conexiones, 36 con 500.
  - El servicio no se congela; un primer «congelamiento» resultó ser de la propia prueba, que no leía el registro y llenó la tubería.
- **Arreglo** (commit propio): `_PoolConEspera` (`chat/db.py`) reparte el turno con un semáforo y espera hasta 10 s a que quede una conexión libre. Además, sin el error «connection pool is closed» al apagar.
- **Pruebas**: `tests/test_chat.py`, 45 comprobaciones, con dos ráfagas de 60 peticiones y pocas conexiones (fallan con el código anterior).
- **Anotado**: Gunicorn 26 elimina el worker de eventlet; `requirements.txt` ya fija `gunicorn<26`.
- `PENDIENTES.md` de Control Pedidos: fuera la limpieza de los pedidos de prueba de PR, que Víctor ya hizo. «usuario prueba» queda desactivado por ahora.

---

## 2026-11-09 07:40 — [Control Pedidos] Rol hotel probado en producción; solo registra entregas en pedidos enviados (v12.34.16)

- **Prueba en producción** con «usuario prueba» en rol hotel, v12.34.14, sin modificar datos: **26 de 26**.
  - **API**:
    - solo ve el hotel PR (4 pedidos, todos cancelados);
    - crear o eliminar pedidos y cambiarlos a ENVIADO, cotización o firma → 403, y el pedido no cambia;
    - usuarios, configuración de alertas y avisos, seguimiento, silencio total, techo, cola de correos y eliminados → 401/403.
  - **Interfaz**:
    - menú con Dashboard, Pedidos, Buscar artículo, Alertas y Proveedores, y el resto bloqueado;
    - sin «Nuevo pedido»; en la ficha, solo ENTREGA PARCIAL y ENTREGADO;
    - sin errores de JS ni 5xx.
  - **Excel de faltantes**, por la API y desde el botón: se descarga.
- **Encontrado y corregido** (decisión de Víctor, commit propio): la rama de hotel de `update_pedido()` solo miraba el estado de destino.
  - Un pedido CANCELADO, DENEGADO, en cotización o pendiente de firma se podía pasar a ENTREGADO o ENTREGA PARCIAL, o anotarle albaranes, sin validaciones.
  - Ahora `ESTADOS_ORIGEN_HOTEL` (ENVIADO AL PROVEEDOR, ENTREGA PARCIAL, ENTREGADO): fuera de ellos, 403 y la ficha en solo lectura. Se sigue pudiendo corregir ENTREGADO → ENTREGA PARCIAL.
- **Pruebas**: `test_flujo.py`, 86 comprobaciones; las 5 nuevas fallan con el código anterior, que convertía en ENTREGADO un pedido en cotización y otro cancelado. `e2e_navegador.py`, 57 pasos. Huellas, idénticas.
- `PENDIENTES.md`: cerrada la prueba del rol hotel. Queda la limpieza de los pedidos de prueba de PR (1107–1109, 1198–1201). El manual de hotel ya decía que las entregas se registran en pedidos enviados: no cambia.

---

## 2026-11-09 07:23 — [Control Pedidos] Migración de expediente_exceso que podía cortar todas las demás; arranque medido (v12.34.14)

- **Origen**: log de arranque en Render tras v12.34.12 (commit 3edc96f).
  - Arranque: 12,9 s en total, 8,5 s de migraciones. Antes eran ~49 s y 43,4 s, por el bucle retirado en v12.34.06. Confirmado; anotado en CLAUDE.md.
- **Error corregido** (`core/migraciones.py`, commit propio): la creación de `expediente_exceso` tenía un `try/except` de depuración de v12.29.35.
  - Registraba «CREATE TABLE ejecutado» en cada arranque, aunque es `IF NOT EXISTS` y la tabla ya existía.
  - Si fallaba, hacía `raise` y se saltaban los ~70 pasos siguientes: era el único paso que no seguía la regla de v12.33.60.
  - Ahora es el paso 55b con `_aviso_paso`. Sin cambios de datos.
- `tests/test_migraciones.py`: inyecta también un fallo en ese paso. Con el código anterior la migración se cortaba; ahora pasa. La huella de la app no cambia.

---

## 2026-11-09 06:26 — [Chat] Revisión: mensajes duplicados, lista de conversaciones en una consulta y código ordenado (v1.2.4)

- **Petición** (Víctor): revisar y ordenar la aplicación del chat (repo `control-pedidos-chat`).
- **Error corregido** (commit propio): con una conversación privada o de grupo abierta en el Organizador, cada mensaje llegaba **dos veces** por Socket.IO y sonaba dos veces. Se emitía a la sala del canal y, por separado, a la sala personal de cada participante. Ahora `_difundir_mensaje()` hace una sola emisión a la lista de salas. Lo reproduce la prueba nueva, que falla con el código anterior.
- **`/api/chat/canales` en una sola consulta**, con `LEFT JOIN LATERAL`; antes eran 3-4 por conversación. El Organizador la pide con cada mensaje que llega con la ventana abierta. Respuesta idéntica, comprobada A/B contra la versión anterior: 7 usuarios, 57 canales.
- **Reorganización**: `app.py` queda como punto de entrada (62 líneas). El código pasa al paquete `chat/`: config, aplicacion, db, auth, adjuntos, mensajes, rutas y sockets. El Start command de Render no cambia.
- **Pruebas**: nuevo `tests/test_chat.py`, 43 comprobaciones. Arranca el chat con gunicorn y eventlet contra una PostgreSQL local, con Supabase Storage simulado y cookies firmadas como las de Control de Pedidos. Cubre autenticación, privados, grupos, adjuntos, tiempo real sin duplicados, límites y pings.
- **Comprobado y descartado**: que esperar a la base de datos congele el chat para todos (con eventlet 0.41 y psycopg2 no ocurre).
- **Anotado**: eventlet está obsoleto; conviene planear el paso a otro modo.
- **Documentación nueva**: `README.md`, `CLAUDE.md` y `AUTORIA.md`. CHANGELOG v1.2.4; la guía de despliegue explica el mantenimiento.
- **Pendiente de decidir (Víctor)**: desde el 23 oct el workflow `keep-alive-chat.yml` solo llama a `/ping/db` una vez al día y ya no a `/ping` cada 10 minutos en horario de trabajo. Si Render está en el plan gratuito, que el servicio no se duerma depende de UptimeRobot.

---

## 2026-11-09 06:14 — [Organizador] Novedades con formato en «Nueva versión disponible» (v4.18.10)

- **Petición**: última mejora anotada en la revisión del Organizador (Víctor: «seguir»).
- **Cambio**: el `body` de la Release (Markdown) se mostraba tal cual, con `#` y `**`. Nuevo `app/ui/markdown_texto.py`:
  - `analizar()`, sin Tkinter, y `pintar()` sobre el `tk.Text` de la ventana;
  - entiende títulos, viñetas y listas numeradas, negrita, `código`, citas y separadores;
  - si algo falla, pone el texto tal cual.
- **Pruebas**:
  - `test_markdown_texto.py`, 15 comprobaciones, incluidas las notas reales de `release_notes.md`. Añadido a la compilación automática.
  - Prueba de uso, 31 de 31. La versión simulada pasa a 9.0.0 (con la app en 4.18.08, una «4.18.08» no sería nueva). La versión del primer arranque se lee del programa, y la ventana del chat se distingue de un aviso que salte a la vez.
- Versión **4.18.10** (incluye la 4.18.06 y la 4.18.08, sin publicar). No se ha publicado ninguna Release.

---

## 2026-11-09 02:02 — [Organizador] Reorganización: Agenda, Calendario y Administración salen de main_agenda.py (v4.18.08)

- **Petición**: punto 3 de la revisión del Organizador (Víctor: «Sigue»).
- **Cambio**, por etapas y con la prueba de uso tras cada una:
  - `abrir_agenda` (~470 líneas) → `app/ui/agenda.py`;
  - `abrir_calendario` (~620) → `app/ui/calendario.py`;
  - `_ventana_login_admin`, `_ventana_vista_menu` y `abrir_admin` (~900) → `app/ui/admin.py`.
  - Reciben el `AppContext`, y `main_agenda` deja envoltorios con los mismos nombres. `main_agenda.py` pasa de 2.780 a 1.172 líneas.
  - El código se movió con un script que usa `symtable`: solo renombra referencias globales (`agenda_data` → `ctx.agenda_data`…), nunca locales ni atributos.
- **Nuevos**: `app/ui/disposicion.py` (constantes del menú y `vista_actual`) y `app/ui/colores.py` (GOLD y LIGHT). `AppContext` gana `app_version` y `aplicar_vista`. `main.spec` lleva los módulos nuevos en `hiddenimports`.
- `abrir_manual` se queda en `main_agenda.py` porque busca el PDF a partir de `__file__`.
- **Error corregido**: «Mi Usuario» solo actualizaba la variable global `NOMBRE_USUARIO_ACTUAL` y no `ctx.nombre_usuario`, así que el saludo diario seguía con el nombre antiguo hasta reiniciar.
- **Prueba de uso ampliada** a 30 comprobaciones: agendas imprimibles, botón Chat del calendario, contraseña incorrecta y cambio de nombre. Las ventanas se cierran como con el botón ✕. 30 de 30 bien tras la última etapa; las pruebas unitarias, bien.
- Versión **4.18.08** (incluye la 4.18.06, que no se publicó); notas, README y CLAUDE.md actualizados. No se ha publicado ninguna Release.
- Queda por probar en Windows, con el borrador de «Compilar Organizador»: que el `.exe` encuentre los módulos nuevos.

---

## 2026-11-08 22:55 — [Organizador] Prueba de uso con Claude en Linux y dos correcciones más (v4.18.06, sin publicar)

- **Petición** (Víctor): probar el uso real del Organizador como se hizo con Control Pedidos. Chat de prueba solo con «comprascan».
- **Nueva prueba de uso** (`pruebas_uso/`: `conductor.py`, `pasos_uso.py`, `ejecutar.sh`, README):
  - arranca `main_agenda.py` de verdad con Tkinter y ttkbootstrap en una pantalla virtual (Xvfb); simula lo propio de Windows (instancia única, `winsound`, `os.startfile`; DPAPI no se usa en Linux) y responde solo a los `messagebox`;
  - maneja la aplicación con «usuario prueba» (rol compras) contra Control de Pedidos y el chat reales, en un perfil temporal que se borra al terminar;
  - **23 de 23 comprobaciones bien**: primer arranque, saludo, agenda y su aviso a la hora, calendario, vacaciones, festivos, Admin (contraseña mala y buena), botones web y carpeta, vista reducida y extendida, exportar e importar, chat, aviso emergente de Control de Pedidos, aviso de conexión y «Actualización disponible» simulada.
- **Lo que tocó datos reales**:
  - **chat**: dos mensajes de prueba a comprascan (dos ejecuciones);
  - **Control de Pedidos**: pedidos de prueba 1199, 1200 y 1201 en el hotel PR, creados y cancelados.
  - Las notificaciones de cambio de estado llegaron al Organizador con varios minutos de retraso: la id 101741 se mostró a las 22:42. No es un fallo del Organizador.
  - Por defecto la prueba no envía mensajes ni crea pedidos (`CHAT_DESTINO`, `CREAR_PEDIDO_PR=1`).
- **Errores encontrados y corregidos** (commit propio, `test_bd_y_acceso.py`, 6 comprobaciones; 3 fallan con el código anterior):
  - `admin_auth.existe_en_plataforma`: el usuario de Windows iba sin codificar en la URL. Con un espacio o una «ñ» la petición no salía y la ventana de acceso decía «Sin conexión con Control de Pedidos».
  - `db.sqlite._init_db_usuarios`: el `ALTER TABLE` se repetía en cada lectura y dejaba «duplicate column name» en el log. Ahora solo añade las columnas que falten.
- **Precisión sobre el error del aviso de conexión** (entrada de las 21:53): reproducido con la 4.18.04, `from main_agenda import` volvía a ejecutar el arranque del Organizador dentro del propio programa. En Windows congela la interfaz ~1,5 s por la comprobación de instancia única; luego, con el ttkbootstrap actual, se corta al crear la segunda ventana principal y el aviso sale sin icono, y con versiones antiguas de ttkbootstrap podría llegar a abrirla. Notas de la versión corregidas.
- Visto una vez en Linux en 5 ejecuciones completas, sin repetirse en las siguientes: un fallo de segmentación de Tk. Sin rastro que lo atribuya al Organizador; se sigue vigilando.
- Observación sin cambios: al pulsar «Editar» en el panel Admin, el panel se cierra y no se reabre al cancelar (comportamiento actual).
- `test_bd_y_acceso.py`, añadido a la compilación automática; CLAUDE.md, con la prueba de uso. La versión sigue en **4.18.06** porque aún no se ha publicado.

---

## 2026-11-08 21:53 — [Organizador] Revisión: dos errores corregidos, limpieza y actualizaciones cada 2 horas (v4.18.06)

- **Petición**: punto 2 de la revisión del Organizador (avisos de `pyflakes`, errores reales y frecuencia de las actualizaciones).
- **Errores corregidos** (commit propio):
  - `pedidos_agenda_bridge.py`: el diálogo de aviso de conectividad hacía `from main_agenda import _apply_icon`. `main_agenda` es el script de arranque (`__main__`), así que el import volvía a ejecutar la aplicación entera en el mismo proceso: segunda ventana, segundo bridge y `mainloop` anidado, y el aviso no llegaba a verse. Ahora se toma de `ui.assets`. Se quita también el `import main_agenda` de compatibilidad de `iniciar_bridge_pedidos`.
  - `app/ui/ventana_chat.py`: la lambda del error al descargar un adjunto usaba la variable del `except`, que Python borra al salir del bloque. Daba `NameError` y el aviso no aparecía.
  - Nuevo `test_estructura.py`: nadie importa `main_agenda` y ninguna lambda usa la variable de un `except`. Falla con el código anterior.
- **Limpieza** (sin cambios de funcionamiento):
  - `update_service.py`: ~285 líneas inalcanzables tras el `return` de `_check_version_reset`, una copia antigua de la ventana «Nueva versión». Eran todos los «undefined name» de `pyflakes`.
  - 52 imports sin uso, `global` innecesarios y variables sin uso.
  - Los 24 módulos se importan bien con Tkinter simulado.
- **Actualizaciones** (`update_service.py`):
  - límite de consultas de GitHub (60/h por IP sin sesión; 403/429 con `X-RateLimit-Remaining: 0` o `Retry-After`): ya no saca el diálogo rojo que pedía abrir el firewall ni gasta el reintento de gracia; se espera hasta el `Reset` + 0–5 min al azar (entre 1 min y 2 h);
  - frecuencia (decisión de Víctor; menos de 20 equipos): al arrancar y cada 2 h + 0–10 min al azar, antes 30 min. También baja a ~2 h la repetición del aviso de una actualización pospuesta;
  - `test_limite_github.py`, 11 comprobaciones. Las dos pruebas nuevas se ejecutan en la compilación automática.
- **Manuales**: el de usuario dice «cada 2 horas aproximadamente»; el de administrador explica la publicación con «Compilar Organizador» y la release en borrador. Portadas a v4.18.06; PDF regenerados con LibreOffice, mismas páginas.
- Versión **4.18.06** (`APP_VERSION` y `.iss`) y notas en `release_notes`. **No se ha publicado ninguna Release**: Víctor la compilará en borrador desde Actions cuando lo decida.
- Queda por probar en Windows: el aviso de conectividad con Control de Pedidos caído, el error de descarga de un adjunto del chat y la compilación.

---

## 2026-11-08 21:38 — [Organizador] Compilación automática del instalador en GitHub, con Release en borrador

- **Petición** (Víctor): compilar automáticamente y dejar el `.exe` de actualización en la Release, pero desactivado, para que no les salte la actualización a los usuarios hasta que se decida.
- **Nuevo** `.github/workflows/compilar.yml` («Compilar Organizador»), solo a mano desde Actions, en Windows de GitHub:
  - comprueba versión y notas → compila el código y pasa `test_filtrado_popups.py` → PyInstaller con `main.spec` → Inno Setup con el `.iss` → `.sha256` en el formato que lee `update_service.py`;
  - destino «solo-descarga»: el instalador queda como descarga del workflow, sin Release;
  - destino «borrador»: crea la Release en **borrador**. `/releases/latest` nunca devuelve borradores, así que ningún equipo se actualiza hasta pulsar «Publish release».
- **Nuevo** `compilacion/preparar_release.py`: `APP_VERSION` = `MyAppVersion`, número par, `release_notes.md` empieza por esa versión, y no hay ya una Release con esa versión (comparada como números). Si falla, no se crea nada. Las notas de la Release salen del primer bloque de `release_notes.md`, sin la línea interna «Al publicar».
- **Nuevo** `compilacion/requisitos.txt` (dependencias de compilación).
- README y CLAUDE.md: cómo usarlo. No cambia el código de la aplicación ni su versión, y no se crea ninguna Release.
- Pendiente: primera ejecución en «solo-descarga» con la 4.18.04 para comparar ese instalador con el compilado a mano. Desde esta sesión no se puede lanzar ni ver Actions.

---

## 2026-11-08 21:30 — [Control Pedidos] Limpieza de funciones sin uso de la parte SAP (v12.34.12)

- **Petición**: punto 6 de los pendientes, retirar lo que quedó sin llamadas al quitar en v12.34.00 las rutas antiguas de SAP.
- **Cómo se ha comprobado**: un script recorre con `ast` todos los `.py` (también los tests), el JS y las plantillas. Da por muerta una función de primer nivel cuyo nombre no aparece fuera de su propio cuerpo ni dentro de otras ya descartadas, en cálculo transitivo. Después se ha revisado cada aparición con `grep`: las que quedaban eran comentarios o llamadas desde otras funciones muertas.
- **Retiradas (17 funciones, ~1.500 líneas)**:
  - `servicios/sap_crear_pedidos.py`: `_comparar_listado_albaranes_logica`, `_aplicar_coincidencia_albaran`, `_serializar_entrada_albaran`, `_ejecutar_comparacion_albaranes_bg`;
  - `servicios/sap_listado_detallado.py`: `_ejecutar_actualizacion_departamentos_bg`, `_ejecutar_importacion_albaranes_bg`, `_extraer_albaranes_detallado_completo`, `_importar_albaranes_listado`, y los patrones `_PATRON_PERIODO_ALBARANES` / `_PATRON_LISTADO_ALBARANES`;
  - `servicios/sap_comparar_pdf.py`: `_email_resumen_pdf_sap`, `_ejecutar_comparacion_pdf_bg`;
  - `servicios/sap_albaranes_compra.py`: `_motivo_sin_pedido`, `_email_resumen_comparacion_albaranes`;
  - `servicios/sap_departamentos.py`: `_auditoria_departamento_restaurante_bares_gy_it_mt_ta`;
  - `servicios/sap_carga_unificada.py`: `_extraer_albaranes_resumido`;
  - `servicios/sap_listado_guardado.py`: `_info_listado_sap_guardado`;
  - `servicios/normalizacion.py`: `_match_departamento_prefijo`;
  - `servicios/notificaciones.py`: `_get_usuarios_hotel_rol_telegram`.
- Imports sin uso quitados con autoflake; `pyflakes` sin avisos en `servicios/`. Comentarios que citaban las funciones, actualizados.
- README: fuera de la tabla `rutas/sap_comparar_pdf.py` y `rutas/sap_crear_pedidos.py` (no existen desde v12.34.00). CLAUDE.md: se quita la mejora anotada.
- `tests/huella_app.py` regenerada: solo desaparecen esas 17 funciones del inventario; rutas, tareas y hooks, iguales.
- Revisados `GUIA_DESPLIEGUE.md`, `PENDIENTES.md` e `INSTRUCCIONES_RESTAURACION.md`: no aplica.
- Sin cambios de datos ni de funcionamiento.

---

## 2026-11-08 21:15 — [Control Pedidos] Pruebas en producción con rol compras; pendientes al día (v12.34.10)

- **Rol compras** («usuario prueba»), producción v12.34.06:
  - **API, 24 de 24.** Permitido (200): maestros, pedidos, techo, proveedores, pendientes de entrega, cola de correos, pedidos eliminados y Excel de faltantes. Prohibido (403): usuarios, config de alertas, config de avisos, seguimiento en bloque (GET/PUT), silencio total y eliminar pedido.
  - **Flujo en PR**: alta en cotización con proveedor a mano; crear en ENVIADO → 422; firma, PDF oficial, ENVIADO y ENTREGA PARCIAL; al final, CANCELADO con nota (pedido id 14073, nº 1198).
  - **Interfaz**: sin errores de JS ni 5xx; sin opciones de administración, ni los botones «Cargar listados DALI / SAP» y «Seguimiento en bloque».
- `PENDIENTES.md`:
  - pendiente nuevo: prueba del rol hotel con la versión actual, y limpieza de los pedidos de prueba 1107, 1108, 1109 y 1198 en PR;
  - cerrado: «Proveedor asignado a mano en cotización».

---

## 2026-11-08 21:07 — [Control Pedidos] Pruebas en producción como admin y arreglo al eliminar pedidos (v12.34.08)

- **Pruebas en producción** («usuario prueba» con rol admin), v12.34.06:
  - **API**: 34 de 35 comprobaciones bien. El fallo era del propio script: llamaba a `/api/techo`, y la ruta es `/api/techo/resumen`.
    - Página V 12.34.06 y los 8 JS servidos; las rutas retiradas dan 404.
    - Seguimiento en bloque, Excel de faltantes y evento del recordatorio, correctos.
    - Flujo en PR: proveedor a mano, firma, PDF oficial con coincidencia de proveedor, campo `refs_deducidas`, ENVIADO, ENTREGA PARCIAL y Excel del pedido. El pedido de prueba (id 14072) se eliminó al final.
  - **Interfaz** (Chromium): 17 pantallas y las ventanas de Nuevo pedido, Cargar listados DALI / SAP, Seguimiento en bloque, Faltantes (Excel) y la ficha, sin errores de JS ni 5xx.
  - El silencio total ya estaba desactivado por Víctor.
- **Errores encontrados y corregidos** (`servicios/pedidos.py`, `_guardar_y_borrar_pedido`):
  - `whatsapp_log.pedido_id` referencia a `pedidos` sin `ON DELETE`, así que eliminar un pedido con WhatsApp registrado daba un 500. Ahora `UPDATE whatsapp_log SET pedido_id = NULL` antes del `DELETE`.
  - `emails_sistema_pendientes.pedido_id` no tiene clave ajena: los correos sin enviar de un pedido eliminado se seguían enviando. Ahora se marcan con `descartado_en`.
- **Pruebas**: `test_flujo.py`, sección 18 (de 76 a 79; falla con el código anterior). Huellas, migraciones y hotel de pruebas, OK.
- **Nota**: los 2 correos de la prueba en producción (pedido PR ya eliminado) se encolaron antes del arreglo. Al ser del hotel PR, solo pueden llegar al buzón de «usuario prueba».

---

## 2026-11-08 17:59 — [Control Pedidos] Arranque: fuera la corrección retroactiva de v12.32.13 que corría en cada arranque (v12.34.06)

- **Medición** (log de Render de v12.34.04): aplicación creada en 1,8 s, conexión a la BD en 0,2 s, **migraciones 43,4 s** (40,6 s antes del primer mensaje), listo para atender a los 49,0 s.
- **Causa**: el bloque «Corrección retroactiva: altas automáticas desde SAP con estado mal calculado» (v12.32.13–v12.32.34) de `core/migraciones.py`.
  - Hacía un `SELECT` de todos los pedidos con la nota de alta automática y, por cada uno, de 5 a 8 consultas: autor, estado según el listado, observaciones antiguas, purga de reclamaciones y departamento.
  - Los pedidos automáticos nuevos llevan la misma nota, así que el bucle crecía con cada carga.
- **Errores que también corrige**:
  - el paso «3) purga de `reclamacion_proveedor_auto` sin enviar» borraba reclamaciones legítimas de pedidos nuevos en cada reinicio;
  - el paso «2) estado» podía pasar a ENTREGADO o ENTREGA PARCIAL pedidos nuevos, con la nota «Corrección automática (v12.32.13)…».
- **Cambio**:
  - retirados el bucle, sus funciones auxiliares (`_parse_importe_es_local`, `_entrega_estado_local`) y la importación de `_resolver_departamento_sap`;
  - se conservan la creación de `sap_pedidos_listado` y los departamentos nuevos;
  - estado y departamento siguen completándose en «Cargar listados DALI / SAP» (`servicios/sap_albaranes_compra.py`) y el departamento también al abrir el pedido (`rutas/ocr_pedido.py`);
  - `CLAUDE.md`: regla nueva (en las migraciones, nada de bucles con consultas por fila, ni correcciones de una vez que queden activas) y excepción de `core` reducida a `servicios/sap_comun.py`.
- **Pruebas**:
  - local con 3.000 pedidos automáticos: de 2,2 s a 0,12 s;
  - `test_migraciones.py`, regresión nueva (verificado que falla con el código anterior);
  - huellas, flujo (76), hotel de pruebas (21), techo, rotación, referencias y E2E (57): OK.
- `PENDIENTES.md`: la mejora del arranque se da por resuelta.

---

## 2026-11-08 17:41 — [Control Pedidos] app.js partido por temas y manuales al día (v12.34.04)

- **Petición**: Víctor aprueba partir `static/js/app.js` (punto 13 de los pendientes).
- **Cambio**:
  - `app.js` → `app_nucleo.js` (1–1112), `app_vistas.js`, `app_pedidos.js`, `app_entregas.js`, `app_alertas_proveedores.js`, `app_sap.js`, `app_pedido_simplificado.js` y `app_utilidades.js`.
  - Cortes en las cabeceras de sección existentes, en el mismo orden de `<script>` en `templates/index.html`.
- **Comprobaciones**:
  - con `acorn`: ningún corte parte una sentencia de primer nivel, y ninguna sentencia que se ejecuta al cargar usa una declaración de un archivo posterior;
  - la concatenación de los 8 archivos, sin la cabecera de autoría añadida, es idéntica byte a byte al `app.js` anterior;
  - cada archivo compila por separado;
  - E2E (57 pasos) sin errores de JS;
  - el recorrido completo del script de capturas de los manuales, sin errores de JS.
- Comentarios de `servicios/` y `rutas/` que citaban `static/js/app.js`, actualizados al archivo nuevo. `CLAUDE.md` y `README.md` describen el reparto y la regla de orden.
- **Manuales** regenerados (V 12.34.04), con el Excel de faltantes, la copia al responsable, el seguimiento en bloque (captura nueva) y el recordatorio semanal.

---

## 2026-11-08 17:31 — [Control Pedidos] Mejoras de los pendientes: copia al responsable, Excel de faltantes, recordatorio semanal y seguimiento en bloque (v12.34.02)

- **Petición**: Víctor aprueba los puntos 1, 7, 8, 9, 10, 11 y 12 de la lista de pendientes.
- **Cambios**:
  - `servicios/correos_estado.py`: nueva `_cc_comprador_responsable()`. El correo al proveedor lleva en CC al primer comprador del hotel si firma otra persona. Pasa por la redirección del hotel PR como el resto.
  - `rutas/albaranes_lote.py`:
    - el cálculo de `/api/pedidos/pendientes-entrega` pasa a `_pendientes_entrega_de_la_peticion()`;
    - nueva ruta `GET /api/pedidos/pendientes-entrega/excel` (openpyxl, sin precios);
    - botón «⬇ Faltantes (Excel)» en `templates/index.html` y `exportarFaltantesExcel()` en `app.js`.
  - `jobs/recordatorios.py` (nuevo): `_job_recordatorio_listados_sap`, lunes 08:20 (Atlantic/Canary), por `_notificar_evento`.
    - La última carga sale de `sap_pedidos_listado`, `sap_pedidos_lineas` y `sap_albaranes_cab`; sin el hotel PR.
    - Migración, paso 126 (al final, idempotente): evento `recordatorio_listados_sap` en `eventos_aviso`.
  - `rutas/proveedores.py`: `GET` y `PUT /api/proveedores/seguimiento` (`@admin_required`; el PUT solo cambia los ids indicados, 422 si un id va en las dos listas). Botón y ventana «☑ Seguimiento en bloque» en Proveedores.
  - `app.py`: `_marca_arranque()` con los tiempos por fase. `core/migraciones.py`: tiempo de conexión y duración total.
  - Punto 9: ya implementado desde v12.32.86; se cierra sin código.
- **Pruebas**:
  - `test_flujo.py`, secciones 14 a 17 (de 60 a 76 comprobaciones);
  - `test_hotel_pruebas.py`, copia al responsable (de 19 a 21);
  - huellas regeneradas (3 rutas, 1 tarea programada y 8 funciones nuevas);
  - migraciones, techo, rotación EmailJS, referencias y E2E (57): OK;
  - ventana de seguimiento probada en Chromium.
- **Manuales**: los del Comprador y del Administrador conviene regenerarlos (botones nuevos). Se hará tras partir `app.js`.

---

## 2026-11-08 17:18 — [Control Pedidos] Retirado código sin uso tras revisar todas las aplicaciones (v12.34.00)

- **Petición**: Víctor, al repasar los pendientes: retirar la auditoría puntual de Restaurante/Bares (ya hecha), las ventanas sin botón y, tras revisar Catálogo, Activo Operacional, Organizador y Chat, las rutas que nadie usa.
- **Revisión de las otras aplicaciones** (`dali-sap-articulos-app`, `activo-operacional-princess`, `organizador-princess`, `control-pedidos-chat`), por dirección completa y por palabras sueltas: solo usan `/api/externo/dali-sap/*`, `/api/externo/activo-operacional/*`, `/api/bridge/*`, `/api/login` y `/api/solicitar-usuario/directo`.
- **Retirado**:
  - `templates/index.html`: tarjeta de la auditoría y modales `modal-actualizar-departamentos` y `modal-importar-albaranes`;
  - `static/js/importar_pedidos.js`: `loadAuditoriaRestauranteBares`;
  - `static/js/app.js`: bloques «Actualizar departamentos» e «Importar Albaranes»;
  - 15 rutas: `/api/admin/auditoria-restaurante-bares-gy-it-mt-ta`, `/api/pedidos/comparar-listado-pdf` (×3), `/api/pedidos/comparar-listado-albaranes` (×4), `/api/pedidos/listado-sap-guardado/<id>`, `/api/pedidos/pendientes-crear-sap/<id>`, `/api/pedidos/crear-desde-sap`, `/api/pedidos/actualizar-departamentos-listado` (×2) y `/api/albaranes/importar-listado` (×2);
  - borrados `rutas/sap_comparar_pdf.py` y `rutas/sap_crear_pedidos.py`, que se quedaron vacíos.
- **Arreglo** (commit propio): `servicios/externo.py` importaba `_DALI_BRIDGE_MARGEN_SEGUNDOS` de `rutas/admin_datos.py`. Se mueve la constante a `servicios/externo.py`, que es donde se usa.
- **Anotado en CLAUDE.md**: funciones de `servicios/` que se quedan sin llamadas, para retirarlas en una entrega propia.
- `PENDIENTES.md`: fuera la entrada de la auditoría de Restaurante/Bares.
- **Pruebas**: huellas regeneradas (−15 rutas y sus funciones); flujo (60), migraciones, hotel de pruebas (19), referencias (11) y E2E (57): OK.

---

## 2026-11-08 17:00 — [Control Pedidos / Infra] Logs de arranque revisados; mejora de arranque anotada (v12.33.98)

- **Revisado**: 4 arranques en Render el 8 nov (despliegues de v12.33.86 a v12.33.96). Todos con `Auto-migración OK`, sin `[MIGRACION] Paso … falló`, y con las 11 tareas programadas iniciadas.
- **Anotado en `PENDIENTES.md`** (petición de Víctor): arrancar más rápido sin repetir las migraciones antiguas ya aplicadas. Primero hay que medir dónde se van los ~45 s, porque las migraciones con log tardan ~2 s y el plan Free también apaga el servicio tras un rato sin uso.
- **Cerrado**: Private Key de EmailJS (configurada y funcionando, según Víctor).
- Sin cambios de código.

---

## 2026-11-08 16:53 — [Organizador / Control Pedidos] Retirada de la documentación la antigua contraseña fija de Administración (v12.33.96)

- **Petición**: Víctor: «eliminar la contraseña antigua».
- **Cambio**: el valor de la antigua contraseña fija del panel de Administración del Organizador (eliminada del código en v4.10.6) se sustituye por «contraseña fija, ya retirada» en:
  - `docs/archivo/HISTORIAL_CAMBIOS_2026-07_a_2026-09.md` (en los dos repositorios, que siguen idénticos);
  - `release_notes/release_notes.md` del Organizador.
- **Revisado sin encontrarla**: todos los archivos actuales de los dos repositorios, los manuales (docx y pdf) y las notas de las 40 Releases del Organizador.
- **Límite**: sigue en el historial de commits antiguos de git y en los instaladores publicados de versiones anteriores a la v4.10.6. Borrarla de ahí exigiría reescribir el historial del repositorio y afectaría a las Releases. Como ya no da acceso a nada, basta con no reutilizarla en ninguna cuenta.
- **Organizador**: solo documentación; no cambia `APP_VERSION` ni hace falta una Release nueva.

---

## 2026-11-08 16:48 — [Organizador / Control Pedidos] Código del Organizador en GitHub e historial unificado (v4.18.04 / v12.33.94)

- **Petición**: Víctor sube el código del Organizador para guardarlo en GitHub y que el historial vuelva a ser el mismo en los dos proyectos.
- **Organizador** (repo `organizador-princess`, rama `codigo/v4.18.04`):
  - código de la v4.16.8 y, encima, el de la **v4.18.04** (la publicada en la Release v4.18.4), tal cual;
  - fuera del repositorio: `__pycache__`, `Thumbs.db` y los ZIP del Chat;
  - `.gitignore`: `main.spec` sí se versiona; se ignoran `*.exe`, `*.zip` y `Thumbs.db`;
  - nuevos `CLAUDE.md` (normas, y sobre todo la actualización automática) y `AUTORIA.md`; línea de autoría en el `README.md`;
  - `HISTORIAL_CAMBIOS.md` y `docs/archivo/` iguales a los de Control Pedidos.
- **Revisado en el código del Organizador**:
  - sin contraseñas ni tokens escritos: la del puente es la de cada usuario, cifrada en su equipo;
  - el actualizador solo usa las Releases públicas (`releases/latest` y el `.sha256`), así que el repositorio **debe seguir siendo público**; subir el código no le afecta.
- **Control Pedidos**: el historial recupera 8 entradas del Organizador y del Chat que solo estaban en el del Organizador, cada una en su fecha:
  - Organizador v4.16.6, v4.16.8, v4.16.9, v4.18.00, v4.18.02 y v4.18.04;
  - Chat v1.2.1 y v1.2.2.
- **Nota**: en notas antiguas (Organizador v4.10.6) aparece citada la antigua contraseña fija de Administración, eliminada en esa versión. Ya no la usa nada. No debe reutilizarse en ninguna cuenta.

---

## 2026-11-08 16:24 — [Control Pedidos] Manuales regenerados con «DALI / SAP» (v12.33.92)

- **Petición**: Víctor pide fusionar y regenerar los manuales.
- **Cambio**:
  - Capturas nuevas con `docs/manuales_fuente/` (datos inventados en Postgres local).
  - Textos de los manuales con «DALI / SAP».
  - Nota sobre las referencias deducidas en el manual del Comprador.
  - `docs/Manual_Usuario_*.docx/.pdf` sustituidos (16, 29 y 22 páginas).
- **Fusión**: PR #3 fusionado en `main`. Los PR #4 a #7 van juntos en el #7 (base `main`), pendientes de que Víctor lo fusione desde GitHub.

---

## 2026-11-08 16:16 — [Control Pedidos] Referencias del proveedor en pedidos sin PDF oficial (v12.33.90)

- **Petición**: en la copia del pedido en PDF (pedidos sin PDF oficial subido) faltaba la referencia del proveedor; Víctor propone sacarla de otros PDF ya subidos, porque cada código DALI corresponde a una referencia de cada proveedor.
- **Cambio**:
  - `servicios/formato.py`: nuevas `_completar_refs_proveedor()` y `_norm_codigo_articulo()`.
    - Rellenan `ref_proveedor` vacía con la de las líneas `origen='pdf'` de otros pedidos del mismo `proveedor_id` y el mismo código, comparado sin espacios ni ceros a la izquierda.
    - Prefieren las no leídas por OCR y, después, la más reciente.
    - Solo modifican los diccionarios en memoria; no escriben en la BD.
  - Se usan en `servicios/pdf_pedido._generar_pdf_pedido` (copia en PDF) y en `GET /api/pedidos/<id>/lineas`, que añade el campo `refs_deducidas`.
  - `static/js/app.js`: en la tabla de artículos, la referencia deducida sale en azul con «*» y una nota.
- **Pruebas**:
  - `tests/test_referencias_proveedor.py`, nueva (11 OK);
  - huellas regeneradas (2 funciones nuevas y el campo nuevo en `/lineas`);
  - flujo (60) y E2E (57) OK.

---

## 2026-11-08 16:11 — [Control Pedidos] «DALI / SAP» en textos y trazabilidad automática (v12.33.88)

- **Petición**: Víctor quiere que se lea «DALI / SAP» mientras dure la transición entre ambos sistemas, también en la trazabilidad de los procesos automáticos.
- **Cambio**:
  - Textos visibles en `templates/index.html`, `static/js/app.js` e `importar_pedidos.js`, y mensajes al usuario en `rutas/` y `servicios/` (carga de listados, albaranes, correos, Telegram, copia del pedido en PDF).
  - `servicios/sap_comun.py`: `_AUTOR_SAP_AUTO` pasa a «Carga automática DALI / SAP»; «Carga automática SAP» se añade a `_AUTORES_SAP_AUTO_ANTIGUOS`, que ya se unifican al arrancar. Observaciones y notas del historial en el nuevo formato.
  - JS: `_esAutorCargaAuto()` reconoce el nombre antiguo y el nuevo.
  - Las búsquedas por la nota «Pedido creado automáticamente desde el listado …» admiten los dos formatos.
- ⚠️ **Datos de producción** (`core/migraciones.py`, paso 125, idempotente): renombra en `pedidos.observaciones` y `historial_estados.nota` los textos automáticos con el formato antiguo. El autor lo renombra el paso de unificación ya existente. Probado en BD local con datos simulados, ejecutando la migración dos veces.
- **Sin cambiar**: «Código SAP» del proveedor (dato distinto del código DALI), mensajes internos del log y nombres de funciones.
- **Revisado**: huella sin BD, huella BD, migraciones, flujo (60), hotel de pruebas (19) y E2E (57): todo OK.

---

## 2026-11-08 15:59 — [Control Pedidos] Retirada la ventana «Comparar listado PDF» (v12.33.86)

- **Petición**: Víctor decide retirar la ventana, que quedó sin botón desde la carga unificada de v12.32.97.
- **Cambio**:
  - `templates/index.html`: fuera `modal-comparar-pdf`.
  - `static/js/app.js`: fuera las funciones que solo usaba esa ventana:
    - `abrirModalCompararListado`, `compararListadoPdf`, `_pollCompararListadoPdf`, `_renderCompararPdfResultado`, `enviarResumenComparacionPdf`;
    - el bloque «Pedidos + Albaranes» (`_pollCompararListadoAlbaranes`…);
    - el bloque «Crear pedidos desde SAP» (`_cargarPedidosPendientesCrearSap`…);
    - `_crearPedidoDesdeComparacion`.
  - Ninguna tenía llamadas fuera de la propia ventana.
  - El servidor no cambia: «Cargar listados SAP» (`servicios/sap_carga_unificada.py`) sigue usando `servicios/sap_comparar_pdf.py`.
- **Pendiente anotado en CLAUDE.md**:
  - 5 endpoints que ya nada llama desde la interfaz;
  - otras dos ventanas sin botón: «Actualizar departamentos» e «Importar albaranes».
- **Revisado**: sintaxis JS OK, huella sin BD idéntica, E2E navegador 57 pasos sin errores.

---

## 2026-11-08 13:30 — [Control Pedidos] Manuales de usuario Hotel, Comprador y Administrador (v12.33.84)

- **Petición**: actualizar los manuales (Hotel V 12.33.19 y Comprador V 12.33.25), crear el de Administrador y hacerlos ilustrativos y fáciles de entender, con una mención sencilla al hotel PR.
- **Cambio**:
  - `docs/Manual_Usuario_HOTEL_Control_Pedidos.docx/.pdf` y `docs/Manual_Usuario_COMPRADOR_Control_Pedidos.docx/.pdf`, rehechos.
  - `docs/Manual_Usuario_ADMINISTRADOR_Control_Pedidos.docx/.pdf`, nuevo.
  - Capturas anotadas con datos inventados sobre una Postgres local.
  - `docs/manuales_fuente/`, nueva:
    - `demo_datos.py`, `demo_privacidad.sql`, `capturas.py` (Playwright);
    - `lib.js` y `manual_*.js` (docx de Node), `generar.sh` (LibreOffice) y `README.md`.
    - Las capturas y la salida quedan fuera del repositorio (`.gitignore`).
- **Hallazgo (sin corregir, pendiente de decidir)**: la ventana «Comparar listado PDF» (`modal-comparar-pdf`, `abrirModalCompararListado()` en `static/js/app.js`) no tiene ningún botón que la abra desde v12.32.97, cuando se unificó en «Cargar listados SAP». El manual de Administrador ya no la menciona. Queda decidir si se retira el código o se vuelve a enlazar.
- **Revisado**: los tres PDF, página a página; huella sin BD OK.

---

## 2026-11-08 12:40 — [Control Pedidos] Revisión final: permisos de alertas, fase 2, traza SAP, comentarios y limpieza (v12.33.82)

- **Petición**: dejar la aplicación sin errores y bien documentada.
- **Hallazgos y correcciones**:
  - `rutas/alertas.py`: `alerta_email_preview`, `alerta_enviar_email`, `alerta_log_whatsapp` y `alerta_enviar_telegram` solo comprobaban la sesión. Nuevo `_sin_permiso_alertas()`: 403 si el rol no es admin/compras; 404 si el pedido es del hotel PR y el usuario no puede verlo.
  - `rutas/solicitudes_acceso.py`: `registrar_envio_fase2` pasa a `@admin_required`.
  - `servicios/sap_albaranes_compra.py`: el filtro de la traza buscaba `app.py`. Nuevo `_es_codigo_propio()`, que reconoce cualquier archivo del proyecto (no site-packages); el mensaje incluye la ruta relativa.
  - 83 comentarios con «en app.py» / «templates/index.html» actualizados al módulo o JS real. Verificado: AST idéntico salvo `sap_albaranes_compra`.
  - pyflakes: importaciones y variables sin uso retiradas. Solo quedan las importaciones intencionadas de `app.py`.
- **Pruebas**: `tests/test_flujo.py` secciones 12-13 (cola de correos y avisos por alerta). Huellas regeneradas (función nueva). Huella, huella BD, migraciones, rotación EmailJS, techo, flujo, hotel de pruebas, E2E y las 11 tareas programadas: OK.

---

## 2026-11-08 12:05 — [Control Pedidos] Autoría en toda la documentación y el código (v12.33.80)

- **Petición**: dejar constancia en toda la documentación de que la idea y el desarrollo de la aplicación, incluidas las pruebas, son de Víctor Alejandro Martín Andrade para el Dpto. Central de Compras Princess en Canarias.
- **Cambio**:
  - `AUTORIA.md` nuevo.
  - Línea «Autoría» al principio de `README.md`, `CLAUDE.md`, este historial, `GUIA_DESPLIEGUE.md`, `INSTRUCCIONES_RESTAURACION.md` (junto al «© VAMA 2026» que ya tenía), `PENDIENTES.md`, `tests/CHECKLIST_PRUEBAS_MANUALES_TECHO.md` y los dos archivos de `docs/archivo/`.
  - En `CHANGELOG.md`, al final: `/api/changelog` lee la primera línea como versión.
  - Docstrings de `app.py`, `core/`, `servicios/`, `jobs/` y `rutas/` (`__init__.py`).
  - `<meta name="author">` en `templates/index.html`.
  - `CLAUDE.md`: sección «Autoría» con la regla de conservarla y añadirla en documentos nuevos.
- **Organizador**: este historial es compartido; al copiar las entradas al del Organizador, copiar también la línea de autoría de la cabecera si corresponde a ese proyecto.
- **Revisado**: huella sin BD (comprueba `/api/version` y `/api/changelog`) OK; sin cambios de código funcional.

## 2026-11-08 11:45 — [Control Pedidos] ETag débil para el Worker, caché del id de PR y notas de versión legibles (v12.33.78)

- **Despliegue de v12.33.76 (fusión del PR #1, `774a0c7`)**: Render desplegó solo a las 11:40 UTC y `/api/version` = `9a3eacfe51da` (el esperado). El aviso de nueva versión saltó en el navegador de Víctor (captura).
- **Sonda de admin en producción, antes (v12.33.52) y después (v12.33.76)**:
  - mismos códigos en las 47 rutas y misma forma del JSON;
  - tiempos parecidos (`/api/exportar` de 13,6 a 10,9 s);
  - el CSS y los 7 JS con un año de caché y gzip; logos con 7 días; cabeceras de seguridad iguales.
  - Comparada con la sonda local de v12.33.76, solo difiere `/api/dali/sso` (secreto ausente en local).
- **Hallazgo**: por el Worker, `index` seguía llegando sin ETag aunque ya llevaba comillas (`index_304_con_etag` = 200).
  - Directo a Render: `content-encoding: gzip` y `etag: "9a3eacfe51da"`.
  - Por el Worker: `content-encoding: br` y sin ETag.
  - `app.js` (gzip, sin recomprimir) y `favicon.png` sí conservan el suyo.
  - Cloudflare elimina los ETag fuertes cuando recomprime y conserva los débiles. La explicación de v12.33.74 (comillas) era incompleta: las comillas eran necesarias, pero no suficientes.
- **Corrección**:
  - `index()` envía `ETag: W/"<hash>"`; la comparación ya aceptaba todas las formas.
  - `tests/huella_app.py` exige el ETag débil y el 304.
- **Mejora de consumo**: `_id_hotel_pruebas()` guarda en memoria el id de PR (no se guarda si el hotel no existe). `_hotel_es_de_pruebas(hotel_id)` deja de consultar y `_pedido_es_de_pruebas` hace una consulta sin JOIN. Motivo: `_resolver_notificacion` se llama desde las tareas de cada minuto.
- **Notas de versión**: `_renderChangelog` (`static/js/nueva_version.js`) trata `# v…` como `## v…` y convierte `**negrita**`, `` `código` `` y sublistas con sangría (`  - `). Probado con captura del aviso simulando un despliegue, sin errores de JS.
- **Prueba**: batería completa en verde (huella sin BD regenerada: función nueva `_id_hotel_pruebas`; flujo 51, hotel de pruebas 19, E2E 57).
- **Pendiente**:
  - Tras desplegar, comprobar por el Worker que llega `etag: W/"…"` y que el condicional da 304.
  - Hacer el flujo con escritura en PR (proveedor PRUEBAS, departamento SSTT).
  - Copiar las entradas al historial del Organizador.
- **Revisado**: `CLAUDE.md` (nota del Worker), `README.md`, `CHANGELOG.md` y badge actualizados.

## 2026-11-08 11:35 — [Control Pedidos] Hotel de pruebas: todos sus avisos a «usuario prueba» (v12.33.76)

- **Petición**: que todas las pruebas (departamentos, etc.) vayan siempre al correo del usuario de pruebas.
- **Contexto**: antes de probar con escritura en producción se comprobó a quién avisaría un pedido de PR. PR no tiene compradores ni correo de departamento, pero los 4 contactos adicionales (`notificacion_contacto_reglas`) son globales por departamento («no varía por hotel»). Administrativo A&B, Chef Ejecutivo y Director Alojamiento reciben ENVIADO AL PROVEEDOR en los departamentos 1-5 y 8, y Director Compras recibe el exceso de techo autorizado en los 14. Además, las tareas de alertas no excluían PR (al contrario de lo que decía el comentario de `core/config.py`).
- **Puntos de salida cubiertos**:
  - **Correos**: todos los de pedidos pasan por la cola (`_encolar_email_sistema`, `_encolar_email_pedido_retrasado`; `enviar_emails_estado` ya solo encola). Se redirigen si `pedido_id` es de PR o, con el nuevo parámetro `hotel_id`, si el hotel es PR (resúmenes de comparar listado PDF y de albaranes).
  - **Propuesta manual de alertas**: `alerta_email_preview` → para PR, Para = cuenta de pruebas, sin CC, compradores ni WhatsApp, y con el aviso en el cuerpo.
  - **Telegram y avisos emergentes por hotel**: `_resolver_notificacion(evento, canal, hotel_id)` → para PR devuelve solo `usuario prueba`. Cubre `_enviar_telegram_compradores`, `_telegram_cambio_estado` y las tareas.
  - **Copias de supervisión a admins por hotel**: nuevo `_destinatarios_supervision` en `jobs/techo.py` (techo urgente y pedido sin autorización previa, por pedido) y en `jobs/alertas.py` (familia repetida).
- **Helpers** (`servicios/destinatarios.py`): `_usuario_pruebas`, `_hotel_es_de_pruebas`, `_pedido_es_de_pruebas` y `_redirigir_correo_pruebas`.
  - `_redirigir_correo_pruebas` cambia Para, CC y Responder a por los correos de `usuario prueba`, antepone «[PRUEBAS]» al asunto y un recuadro con los destinatarios originales (HTML y texto).
  - Sin correo de pruebas → `None` y no se encola.
- **No cubierto, a propósito**: correos de solicitudes de acceso, códigos de login y restablecimiento de contraseña (no están ligados a pedidos), y el puente con DALI (`rutas/externo.py`, correos de Catálogo sin pedido de PR).
- **Prueba**:
  - `tests/test_hotel_pruebas.py` (19/19): con proveedor, comprador, contacto de departamento y admin con Telegram «reales», un pedido de PR enviado al proveedor deja sus 2 correos solo a la cuenta de pruebas con el aviso, y uno de GC los deja a los reales. También comprueba el resolutor por hotel, la supervisión, el resumen por `hotel_id`, la propuesta de alertas y que sin correo de pruebas no se encola nada.
  - Las 11 tareas programadas con freezegun OK.
  - Huellas (sin BD regenerada por 6 funciones nuevas; con BD idéntica), flujo 51/51, E2E 57/57, techo, migraciones y EmailJS OK.
- **Revisado**: `CLAUDE.md` (regla del hotel de pruebas y test), `README.md`, `core/config.py` (comentario), `CHANGELOG.md` y badge actualizados.
- **Pendiente**: copiar esta entrada al historial del Organizador.

## 2026-11-08 11:03 — [Control Pedidos] Cola de correos solo admin/compras + ETag de index.html entre comillas (v12.33.74)

- **Contexto**: Víctor pide pruebas reales en Render y da acceso con `usuario prueba` (rol hotel, PR). Producción, por el Worker `proxy.controlpedidosprincess-canarias.workers.dev`, sirve v12.33.52 (`/api/version` = md5 del `index.html` de `main`). Sonda de solo lectura: GET públicos, login, GET sin parámetros y logout. Antes de lanzarla se excluyeron 3 GET que escriben: `/api/bridge/notificaciones`, `/api/emails-sistema-pendientes` y `/api/externo/dali-sap/proveedores`.
- **Hallazgo 1 (seguridad)**: `GET /api/emails-sistema-pendientes` y `POST /api/emails-sistema-pendientes/<id>/marcar-enviado[-no-confirmado]` solo llevaban `@login_required`.
  - El GET devuelve y reserva hasta 20 correos (destinatario, asunto, cuerpo, CC) y les suma `intentos`.
  - Los POST los dan por enviados.
  - El frontend solo arranca el sondeo para admin/compras, pero el servidor no lo exigía.
  - **Corrección**: `_solo_admin_o_compras()` en `rutas/emails_sistema.py` → 403 para cualquier otro rol en las tres rutas.
- **Hallazgo 2 (egress)**: `index()` enviaba `ETag: e22f754850f2` sin comillas (inválido según RFC 7232).
  - Medido: directo a onrender llega el ETag y `If-None-Match` da 304. Por el Worker no llega ningún ETag (aunque un `If-None-Match` enviado a mano sí da 304). En cambio, el ETag de `/static/favicon.png` (Flask, entre comillas) sí atraviesa el Worker.
  - El navegador nunca revalidaba y descargaba `index.html` completo en cada carga. Con la Fase 2 son unas 3.300 líneas en lugar de 17.000, pero sigue siendo innecesario.
  - **Corrección**: `ETag: "<hash>"`; la comparación acepta el hash con o sin comillas, `W/` y listas; el 304 lleva también el ETag.
- **Otros datos de la sonda (v12.33.52 en producción, referencia para comparar tras desplegar)**: favicon y logos con `no-cache` (confirma el fallo de caché de v12.33.64); 10 bloques `<script>` en línea; `index` 1.011.626 bytes; cabeceras de seguridad presentes.
- **Bloqueo de la sonda**: `usuario prueba` tiene `debe_cambiar_password` activo, así que `_exigir_cambio_password` devuelve 403 en casi todas las rutas `/api/` (solo pasan `/api/me`, `/api/version`, `/ping` y `/`). Falta cambiar esa contraseña temporal para completar el resto.
- **Prueba**: `test_flujo.py` 51/51 (apartado 12: hotel → 403 en las 3 rutas; admin → 200). `huella_app` exige ETag entre comillas y 304. `huella_bd` regenerada: único cambio, `hotel GET /api/emails-sistema-pendientes` 200 → 403. E2E 57/57; migraciones, EmailJS y techo OK.
- **Revisado**: `CLAUDE.md` (URL del Worker y nota del ETag), `README.md` (versión), `CHANGELOG.md` y badge actualizados.
- **Pendiente**: copiar esta entrada al historial del Organizador.

## 2026-11-08 00:14 — [Control Pedidos] Rol hotel: solo ENTREGA PARCIAL / ENTREGADO, sin altas (v12.33.72)

- **Petición**: Víctor decide que el usuario de hotel solo pueda poner «entrega parcial y entregado» (pregunta abierta de v12.33.70).
- **Cambio**:
  - `rutas/pedidos.py`: `ESTADOS_PERMITIDOS_HOTEL = ("ENTREGA PARCIAL", "ENTREGADO")`. En la rama de hotel de `update_pedido()`, si el estado cambia y no está en esa lista → 403. Se conservan los mensajes específicos de CANCELADO y ENVIADO AL PROVEEDOR.
  - `create_pedido()`: 403 para el rol hotel.
  - `static/js/app.js` (modo hotel de la ficha): se desactivan todas las opciones del estado salvo esas dos (antes solo CANCELADO).
- **Hallazgos arreglados (ya existían)**:
  1. El bloqueo de ENVIADO AL PROVEEDOR de la rama de hotel (2026-09-09) comparaba el estado pedido, no el cambio. Como la interfaz envía siempre `val('p-estado')`, guardar un pedido ya enviado (p. ej. solo el albarán) daba 403. Detectado por `test_flujo.py`. Ahora los tres bloqueos van con `_cambia_estado_hotel`.
  2. `create_pedido()` no comprobaba el rol: un usuario de hotel podía crear pedidos por la API y para cualquier `hotel_id` (no se validaba contra `hoteles_ids`).
- **Prueba**:
  - `test_flujo.py`, apartado 11 con `usuario prueba` (hotel PR) sobre un pedido enviado: alta → 403; PENDIENTE COTIZACIÓN, firma hotel, Vº Bº DG, DENEGADO y CANCELADO → 403 sin cambiar nada; guardar el albarán sin cambiar de estado → 200; ENTREGA PARCIAL sin base imponible → 422; con ella → 200; ENTREGADO → 200. Total 47/47.
  - `e2e_navegador.py`: `usuario prueba` abre un pedido de PR y solo tiene activas ENTREGA PARCIAL y ENTREGADO (57/57).
  - Huellas, migraciones, EmailJS y techo OK.
- **Revisado**: `CLAUDE.md` (regla del rol HOTEL; quitada la pregunta abierta), `README.md` (versión), `CHANGELOG.md` y badge actualizados.
- **Pendiente**: copiar esta entrada al historial del Organizador.

## 2026-11-08 00:08 — [Control Pedidos] Rechazo de alta en estado de firma + pregunta de duplicado tapada en el simplificado (v12.33.70)

- **Petición**: «que el servidor rechace» (decisión sobre el hallazgo de v12.33.68).
- **Antes de cambiar**: se revisó quién crea pedidos con `POST /api/pedidos`.
  - El formulario «paso a paso» ya bloquea los estados de firma antes de guardar (`_pedirDatosFirma`: «Guarda primero el pedido…»).
  - El **«Pedido simplificado»** (`_spCrear`) creaba el pedido directamente en el estado de firma propuesto (`_spEstadoPropuesto`) y subía el `vb_eml` después: un rechazo a secas lo habría roto.
  - Las altas de Activo Operacional (`rutas/externo.py`) e Importar Excel insertan por su cuenta: no afectadas.
  - Ningún estado de cotización o firma envía correo ni Telegram (`ESTADOS_EMAIL_INTERNO`), así que crear y después cambiar de estado no genera avisos nuevos.
- **Cambio**:
  - `create_pedido`: estado por defecto `PENDIENTE COTIZACIÓN`; si `estado` está en `ESTADOS_PENDIENTE_FIRMA` → 422 con `estado_inicial_sugerido`.
  - `_spCrear` (`static/js/app.js`): con un estado de firma crea en PENDIENTE COTIZACIÓN, sube los archivos y hace `PUT` al estado elegido con `fecha_envio_visto_bueno`; despacha los `emails_pendientes` de las dos respuestas; si el `PUT` falla, muestra «Estado sin cambiar».
- **Hallazgo y arreglo (ya existía)**: `_preguntarPosibleDuplicado` usaba `z-index` 1300 y el asistente (`.cp-bloq`) 3000. La pregunta quedaba debajo, el `await` no terminaba nunca y la pantalla se quedaba en «Creando…». Detectado por la prueba E2E: el `POST` devolvía 409 `requiere_confirmacion` y no se veía ningún diálogo. Ahora `z-index` 3100.
- **Prueba**:
  - `test_flujo.py`: los tres estados de firma y ENVIADO → 422 sin crear nada; sin estado → PENDIENTE COTIZACIÓN; resto del ciclo igual. 34/34.
  - `e2e_navegador.py`, nuevo flujo «pedido simplificado del hotel PR en estado de firma»: justificante como `vb_eml`, respuesta «es otro pedido distinto» a la pregunta de duplicado, y en la BD estado PENDIENTE FIRMA DIRECCION COMPRAS, fecha Vº Bº, adjunto `vb_eml` e historial [PENDIENTE COTIZACIÓN → PENDIENTE FIRMA DIRECCION COMPRAS]. 57/57.
  - Huellas, migraciones, EmailJS y techo OK.
- **Pregunta abierta para Víctor (sin cambiar)**: la rama del rol **hotel** en `update_pedido()` solo bloquea CANCELADO y ENVIADO AL PROVEEDOR; acepta cualquier otro estado sin validar. Y la interfaz le ofrece todos menos CANCELADO, sin el diálogo de firma (`_alCambiarEstadoManual` sale para el rol hotel). Así, un usuario de hotel puede pasar un pedido a un estado de firma sin fecha ni justificante, o a PENDIENTE Vº Bº DIRECCIÓN GENERAL / DENEGADO. Falta decidir qué estados debe poder poner el hotel.
- **Revisado**: `CLAUDE.md` (regla de estados de firma, pregunta abierta), `README.md` (versión), `CHANGELOG.md` y badge actualizados.
- **Pendiente**: copiar esta entrada al historial del Organizador.

## 2026-11-07 23:53 — [Control Pedidos] Tests de techo y de flujo + checklist manual del techo (v12.33.68)

- **Petición**: crear los tests que citaba el `CLAUDE.md` y que no existían («posiblemente nunca se crearon»).
- **`tests/test_techo_gastos.py`**: ejecuta las funciones reales `_check_techo`, `_techo_snapshot`, `_resolver_fecha_entrega_prevista` y `_calcular_fecha_entrega_prevista` contra la Postgres local, con la configuración fijada en la BD (3000/6000/1/0). Cubre:
  - las 4 reglas del techo;
  - las 5 exclusiones (otro mes, otro hotel, no sujeto, el propio pedido, filtro por `mes_consumo_techo` y no por `creado_en`);
  - la foto presupuestaria;
  - 8 casos de fechas (prioridad de la fecha específica; date, datetime y texto; datos que faltan o ilegibles).
  - Resultado: 25/25.
- **`tests/test_flujo.py`**: el cliente de pruebas de Flask como admin recorre:
  - alta en PENDIENTE COTIZACIÓN;
  - a firma (422 sin `vb_eml`/fecha; OK con justificante subido por `/api/pedidos/<id>/adjuntos`);
  - a ENVIADO (422 sin proveedor/PDF; OK con contacto principal con email, `pedido_num`, `total_pedido`, `pedido_doc` y tarifa acordada; `mes_consumo_techo` = mes actual);
  - 2.º pedido de la familia → PENDIENTE Vº Bº DG + `expediente_exceso` pendiente (2000/4000); reintento → 422 con `expediente_pendiente_id`, sin duplicar;
  - aprobar tras consumir otros 1000 → la foto sigue en 2000/4000;
  - denegar sin motivo (rechazado) y con motivo;
  - ENTREGA PARCIAL/ENTREGADO con validación de albarán y base imponible;
  - CANCELADO (libera el techo) e historial.
  - Resultado: 28/28.
- **`tests/CHECKLIST_PRUEBAS_MANUALES_TECHO.md`**: pasos con resultado esperado para Render: arranque (`Auto-migración OK` / `[MIGRACION] Paso N`) y aviso de nueva versión; configuración; dentro del techo; desvío; aprobación con foto congelada e informe; denegación; cancelación; fechas; visibilidad de PR; limpieza.
- **Hallazgo (sin cambiar, pendiente de decisión)**: `create_pedido` usa por defecto el estado «PENDIENTE FIRMA DIRECCION COMPRAS» y acepta crear el pedido en un estado de firma sin fecha de envío ni justificante. La regla de v12.32.83 solo se comprueba en `update_pedido` al cambiar de estado. La interfaz sí lo pide (`_pedirDatosFirma`), así que afecta solo a llamadas directas a la API. No se cambia sin decidir antes cómo debe funcionar: al crear, el pedido aún no puede tener adjuntos. Anotado en `CLAUDE.md` → «Mejoras anotadas».
- **Revisado**: `CLAUDE.md` (sección Tests y mejoras anotadas), `README.md` (versión y tests), `CHANGELOG.md` y badge actualizados. Sin cambios de código de la app: huellas no afectadas.
- **Pendiente**: copiar esta entrada al historial del Organizador.

## 2026-11-07 23:47 — [Control Pedidos] CLAUDE.md actualizado y añadido al repositorio (v12.33.66)

- **Petición**: preparar el `CLAUDE.md` nuevo tras la reorganización.
- **Cambio**: `CLAUDE.md` en la raíz, a partir de la versión que tenía Víctor:
  - Se mantienen todas las reglas de trabajo (versionado +2, historial compartido, ramas, ⚠️ en cambios de datos) y las notas de los módulos delicados, con su ubicación nueva verificada con grep.
  - Se completan las partes marcadas con ⚠️: arranque en local, variables de entorno (solo nombres, sacados del código) y cómo lanzar los tests.
  - Se añaden la estructura por capas, las reglas de dependencia, las trampas al mover código, la regla de las migraciones con `_aviso_paso` y la regla 7 («los errores encontrados se reparan»).
- **Corrección de un dato**: tras releer `PENDIENTES.md`, el servicio de Render está creado con runtime Python nativo, no Docker (el `runtime: docker` de `render.yaml` se ignora y el Dockerfile no se usa). La versión anterior decía «Start Command» (correcto) y el borrador de esta entrega decía Docker (incorrecto, corregido antes del commit).
- **Sin cambios de código**: huellas no afectadas.
- **Pendiente**: copiar esta entrada al historial del Organizador. Los tests que citaba el `CLAUDE.md` anterior (`test_techo_gastos.py`, `test_flujo.py`, checklist manual de techo) siguen sin estar en el repositorio.

## 2026-11-07 23:50 — [Control Pedidos] Fase 3: archivo del CHANGELOG y del historial + caché de /static (v12.33.64)

- **Petición**: fase 3 del plan (archivar el CHANGELOG y el historial antiguos).
- **Archivo**:
  - Un solo corte por documento, sin reordenar: lo que hay desde la primera entrada anterior a 2026-10-01 hasta el final pasa tal cual a `docs/archivo/`. No se agrupa por meses porque hay una entrada fuera de orden en septiembre en cada documento (v12.32.64/65 y 2026-09-16/17) y la sección «Julio 2026 (antes de esta sesión)».
  - `CHANGELOG.md`: líneas 1-1201 en el principal (v12.33.64 a v12.32.70) y 1202-11744 en `docs/archivo/CHANGELOG_2026-06_a_2026-09.md`.
  - Historial: cabecera de normas + octubre y noviembre + «## Convenciones de este historial» en el principal; el resto en `docs/archivo/HISTORIAL_CAMBIOS_2026-07_a_2026-09.md`.
  - Cada archivo lleva una cabecera explicativa y el principal, una nota con el enlace. Verificado que principal + archivo reconstruyen el original exacto.
  - `/api/changelog` sigue leyendo la primera entrada (huella OK). El admin recibe ahora 156 KB en lugar de 1 MB.
- **Hallazgo (caché de /static)**: el arreglo de egress de julio estaba en un `@app.route("/static/<path:filename>")` propio con `max_age=604800`, pero Flask registra su ruta `/static` al crear la app y es la que atiende siempre. Comprobado en el monolito original y en la rama: logos y favicon salían con `no-cache`.
- **Corrección**:
  - Se quita la ruta propia, que no se usaba (huella regenerada: 171 rutas).
  - `_max_age_estaticos()` (`rutas/estaticas.py`) da 7 días al resto de `static/` y un año a `css/` y `js/`.
  - Solo cuando el endpoint es `static` y la ruta real del archivo está dentro de `static/`. Flask le pasa a veces la ruta absoluta: en el 404, que devuelve `templates/index.html`, la primera versión de esta función le daba 7 días; detectado y corregido antes del commit.
  - Comprobado: favicon, logos y ejemplos con 7 días; CSS/JS con un año; `/static/no-existe.png`, `/static/../app.py`, `/no-existe` y `/` con `no-cache`, como antes.
- **Prueba**: huellas (sin BD regenerada por la ruta quitada; con BD idéntica), E2E navegador 56/56, `test_migraciones` y `test_emailjs_rotacion` OK.
- **⚠️ Organizador**: este historial es compartido. Para que los dos sigan iguales hay que aplicar el mismo corte en el `HISTORIAL_CAMBIOS.md` de la raíz del Organizador (mover todo lo anterior a 2026-09-25 inclusive, salvo «## Convenciones de este historial», a un archivo equivalente) y copiar las entradas de hoy. Desde esta sesión no hay acceso de escritura a ese repositorio.
- **Revisado**: `README.md` (versión, estructura, documentos relacionados), `CHANGELOG.md` y badge actualizados. Los manuales de `docs/` (.docx y .pdf, ~15 MB) se dejan como están: son para los usuarios.

## 2026-11-07 23:35 — [Control Pedidos] Fase 2: CSS/JS fuera de index.html + pruebas E2E en navegador (v12.33.62)

- **Petición**: seguir con la fase 2 y hacer comprobaciones de funcionamiento real con el hotel PR.
- **Sobre probar en producción**: no se hizo. La rama no está desplegada (Render despliega `main`). Una segunda instancia contra la BD real ejecutaría migraciones y tareas programadas (correos y Telegram duplicados, ver `PENDIENTES.md`). El login con usuario y contraseña no debe pasar por el chat. En su lugar: navegador real (Chromium + Playwright) contra gunicorn y una Postgres local con datos del hotel PR.
- **`tests/e2e_navegador.py`** (nuevo):
  - Siembra `usuario prueba` (rol hotel, PR) además de los datos de `huella_bd.py`.
  - Recorre las vistas del menú de cada rol según `data-roles`: las permitidas deben mostrarse y las bloqueadas no deben abrirse.
  - Alta por «Nuevo pedido → paso a paso» (hotel PR, departamento, observaciones) y edición a «PENDIENTE DE FIRMA DIRECCION HOTEL». La app pide la fecha y el justificante (`cp-firma-file`) y se sube un PDF generado con reportlab.
  - Comprueba en la BD el estado, las observaciones, el adjunto `vb_eml` y `historial_estados`.
  - Visibilidad del hotel PR: `usuario prueba` lo ve y `hotel prueba` no.
  - Falla con cualquier `pageerror`, `console.error` o respuesta 5xx. Se ignoran solo los errores del CDN de EmailJS y de Google Fonts, bloqueados en el entorno de pruebas.
  - Resultado: 56/56 OK, igual con el monolito 0a0fbb5 que con la rama.
- **Fase 2**:
  - Los 8 bloques `<style>`/`<script>` en línea de `templates/index.html` (salvo el pequeño de configuración de EmailJS en `<head>`) pasan a `static/css/app.css` y a `static/js/` (`app.js`, `importar_pedidos.js`, `avisos_alerta.js`, `impresion_pedidos.js`, `impresion_techo_alertas.js`, `emails_sistema.js`, `nueva_version.js`). Cada uno se sustituye en la misma línea por `<link>`/`<script src>` sin `defer`, así que el orden de ejecución no cambia.
  - Reconstrucción byte a byte del `index.html` original verificada y `node --check` OK en los 7 JS.
  - Un primer intento cortó mal el último bloque (incluía HTML y otros 2 scripts): la prueba E2E lo detectó («Unexpected token '<'», `restoreCargarLista is not defined`) y se rehízo detectando todos los bloques automáticamente.
- **Caché**:
  - `rutas/estaticas.py`: `_versionar_estaticos()` cambia `?v=__V__` por el md5 (10 caracteres) de cada archivo de `static/`, al leer `index.html`, así que `/api/version` (md5 de lo servido) cambia si cambia cualquier CSS/JS.
  - `_max_age_estaticos()` da un año de caché solo a `static/css/` y `static/js/`. Logos y favicon siguen con el comportamiento de Flask.
  - Aviso de nueva versión probado: con la app abierta, al añadir una línea a un JS, `_pollVersion()` muestra el modal; sin cambios, no.
- **Pruebas**:
  - Capturas de las 51 pantallas con el `index.html` anterior y con el nuevo: las diferencias son píxeles sueltos de suavizado de letras (el 0,2 %). Dos ejecuciones del mismo `index.html` anterior ya difieren en 35 capturas por lo mismo.
  - Huellas (ampliadas: cada CSS/JS enlazado debe servirse y su `?v=` debe ser el hash del archivo), `test_emailjs_rotacion`, `test_migraciones` y E2E OK.
- **Pendiente**:
  - Probar en Render con el hotel PR tras fusionar (lo hace Víctor), sobre todo el primer arranque y el aviso de nueva versión.
  - `app.js` sigue teniendo ~8.500 líneas: partirlo por temas exige comprobar qué funciones se usan al cargar cada archivo (orden de declaración), así que se deja para más adelante.
  - Copiar esta entrada al historial del Organizador.
- **Revisado**: `README.md` (stack, estructura, versión en la URL de CSS/JS, tests), `CHANGELOG.md` y badge actualizados; `Dockerfile` (`COPY . .` incluye `static/`) y `GUIA_DESPLIEGUE.md` → no aplica.

## 2026-11-07 23:20 — [Control Pedidos] _auto_migrate: cada paso con su propio try/except (v12.33.60)

- **Petición**: seguir con la reorganización por `_auto_migrate` (pendiente del `CLAUDE.md`: fallo intermitente «Auto-migración omitida»).
- **Hallazgo**: 184 sentencias dentro de `with db.cursor()`, de las que 143 no tenían try/except. La conexión es autocommit (un fallo no arrastra la transacción), pero la excepción salía al `except` general y cortaba el resto de la función. Con el log anterior no se podía saber qué sentencia fallaba en producción. Reproducido inyectando un fallo en el `CREATE INDEX idx_prov_contactos`: «Auto-migración omitida» y, por ejemplo, `sap_albaranes_cab_hotel_albaran_uk` sin crear.
- **Corrección** (herramienta automática, sin reescribir a mano):
  - Cada sentencia se envuelve en `try: … except Exception as _exc_paso: _aviso_paso(N, descripción, _exc_paso)`.
  - Se agrupan en un mismo paso las sentencias inseparables: las que leen el resultado del cursor (`fetchone`/`rowcount`) o usan variables recién asignadas (9 grupos, p. ej. `SELECT COUNT(*)` + `fetchone` + `if`).
  - No se envuelven los 41 bloques que ya tenían try/except, las funciones internas ni las asignaciones triviales.
  - Las líneas de continuación de los textos SQL multilínea no se reindentan.
  - `_aviso_paso` acumula los pasos omitidos y el resumen final sustituye a «Auto-migración OK» cuando hay alguno. El `log.exception` general queda para fallos de conexión.
- **Prueba**: AST de las 184 sentencias idéntico al anterior quitando los try nuevos. BD nueva + segundo arranque: «Auto-migración OK», `pg_dump --schema-only` idéntico y datos iniciales de 7 tablas idénticos. `tests/test_migraciones.py` pasa con el código nuevo y falla con el anterior. Huellas, `test_emailjs_rotacion.py` y pyflakes OK.
- **⚠️ Producción**: no modifica datos. Solo cambia qué pasa cuando una migración falla (se sigue en vez de parar). Tras desplegar, conviene mirar el log de arranque: si aparece algún «[MIGRACION] Paso N», ese es el fallo intermitente que estaba pendiente.
- **Revisado**: `README.md` (regla de migraciones, tests), `CHANGELOG.md` y badge actualizados; `GUIA_DESPLIEGUE.md` → no aplica.
- **Pendiente**: copiar esta entrada al `HISTORIAL_CAMBIOS.md` del Organizador.

## 2026-11-07 23:10 — [Control Pedidos] Reorganización fase 1 completa: app.py → core/ servicios/ jobs/ rutas/ (v12.33.58)

- **Petición**: seguir ordenando el código (continuación de v12.33.54).
- **Método**:
  - Grafo de dependencias de las sentencias de nivel superior de `app.py`: 0 ciclos.
  - Cada función o constante se asigna a un módulo temático según su sección y unas reglas: las rutas van a `rutas/`; los helpers de rutas, a `servicios/`; los helpers genéricos (normalización, destinatarios, firma, config), a módulos propios.
  - Capas `core` < `servicios` < `jobs` < `rutas`. Si algo de capa inferior necesita algo de una superior, eso baja a la capa de quien lo usa. Comprobado: 0 ciclos entre los 69 módulos.
  - Extracción módulo a módulo con una herramienta que copia verbatim (con los comentarios previos de cada bloque) y se niega a mover código que dependa de algo que se queda en `app.py`. `tests/huella_app.py` se pasa tras cada módulo.
- **Cambios no verbatim (necesarios)**:
  - `core/aplicacion.py` crea `Flask("app", root_path=raíz)`: mismo nombre, raíz, plantillas, estáticos y configuración que `Flask(__name__)` en `app.py` (comparado).
  - Las rutas conservan `@app.route` importando ese `app`, así que los endpoints y su orden de registro no cambian (sin Blueprints).
  - `rutas/estaticas.py` usa `_RAIZ_PROYECTO` en lugar de `__file__` para leer `templates/index.html` y `CHANGELOG.md` (con `__file__`, `/api/version` devolvía «unknown»).
  - `app.py` reescrito como punto de entrada de 87 líneas: hooks en el mismo orden (`_cabeceras_seguridad`, `_comprimir_respuesta_gzip`, `_track_egress`; `_exigir_cambio_password`, `_limitar_sesion_puente`), migraciones, bucket, rutas y scheduler.
  - Importaciones de cada módulo agrupadas (biblioteca estándar, externas, proyecto).
- **Prueba**:
  - Las dos huellas idénticas a las generadas con el monolito original. Huella ampliada con el valor de `/api/version`, `GET /` y `/api/changelog`; detecta el fallo de `__file__` si se reintroduce.
  - `tests/test_emailjs_rotacion.py` OK.
  - Las 11 tareas programadas ejecutadas con freezegun (2026-11-04 10:00) y pedidos sembrados en 6 estados, con el código de v12.33.56 (worktree aparte) y con el nuevo: log idéntico (salvo el tamaño físico de la BD) y BD idéntica (salvo `NOW()` y la sal del hash de contraseña).
  - gunicorn con la orden de Render: «Auto-migración OK», login y 8 endpoints con 200, ETag correcto, gzip y cabeceras de seguridad presentes, 0 errores en el log.
  - pyflakes: 0 nombres sin definir.
- **Pendiente para las siguientes fases**: partir `core/migraciones.py` (2.594 líneas, una sola función) en bloques con try/except propio; separar CSS/JS de `templates/index.html`; archivar el CHANGELOG/historial antiguos. Algunos comentarios del código aún dicen «más abajo en app.py» (solo texto).
- **Revisado**: `README.md` (stack, estructura, tabla «Dónde está cada cosa», rutas de `_auto_migrate`/`login_required`/gzip), `GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `render.yaml` y `Dockerfile` (solo comentarios que apuntaban a `app.py`), `CHANGELOG.md` y badge actualizados.
- **Pendiente**: copiar esta entrada al `HISTORIAL_CAMBIOS.md` del Organizador.

## 2026-11-07 22:50 — [Control Pedidos] Arreglos: rotación automática de cuenta EmailJS y orden de migraciones en BD nueva (v12.33.56)

- **Petición**: reparar los fallos encontrados durante la reorganización, aunque ya estuvieran en la aplicación.
- **Hallazgo 1 (EmailJS)**: `_registrar_envio_emailjs_interno` usaba `pytz` sin importarlo, en la rama del cambio automático de cuenta. Reproducido con Postgres local: contador en 194, umbral en 195 y 2 cuentas completas → `NameError`; tras el rollback, el contador sigue en 194 y la cuenta en 1. El contador no podía pasar nunca del umbral − 1 y la rotación no se completaba.
- **Corrección 1**: `import pytz` local, como en el resto de `app.py`. Mismo escenario → cuenta 2, contador 0 y `emailjs_cambio_automatico_en` rellenado. Test de regresión `tests/test_emailjs_rotacion.py` (falla sin el arreglo y pasa con él).
- **Hallazgo 2 (migraciones)**: en una BD nueva, `_auto_migrate` hacía `ALTER TABLE sap_pedidos_listado` y `_SQL_FECHA_SOLICITUD_AUTO_SAP` antes del `CREATE TABLE sap_pedidos_listado`, y `idx_prov_codigo_dali_trgm` antes de `ADD COLUMN codigo_dali`. La conexión es autocommit, así que no arrastraba a otras sentencias, pero dejaba 3 avisos y el índice sin crear en el primer arranque.
- **Corrección 2**: el `CREATE TABLE`/`CREATE UNIQUE INDEX` de `sap_pedidos_listado` pasa justo antes de su primer uso, con try/except propio (antes no lo tenía), y el `ADD COLUMN codigo_dali` pasa antes del bucle de índices trigram. Se deja una nota en la posición antigua. Todo idempotente: en producción no hace nada.
- **Prueba**: arranque sobre BD nueva y segundo arranque sobre la misma → «Auto-migración OK» sin ningún aviso en los dos, 45 tablas, ambos índices creados. `tests/huella_app.py` y `tests/huella_bd.py` idénticas. pyflakes: ningún nombre sin definir en `app.py`.
- **Revisado**: `README.md` (versión y test nuevo), `CHANGELOG.md` y badge actualizados; `GUIA_DESPLIEGUE.md`, `PENDIENTES.md` → no aplica.

## 2026-11-07 22:45 — [Control Pedidos] Reorganización fase 1, paso 1: `core/config.py`, `core/db.py`, `core/storage.py` + huellas de seguridad (v12.33.54)

- **Petición**: ordenar el código porque ha crecido demasiado (`app.py` 30.123 líneas, `templates/index.html` 17.385).
- **Plan acordado**: fase 0, red de seguridad; fase 1, partir `app.py` en módulos con Blueprints sin cambiar URLs; fase 2, separar CSS y JS de `index.html`; fase 3, archivar el CHANGELOG y el historial antiguos. Rama `refactor/modulos`; `main` no se toca sin confirmación.
- **Fase 0**: `tests/huella_app.py` importa la app sin BD y fija rutas, jobs, orden de hooks, errorhandlers, respuesta anónima de cada endpoint e inventario de funciones. `tests/huella_bd.py` monta un esquema limpio en una Postgres LOCAL (rechaza cualquier host que no sea localhost porque borra el esquema), ejecuta `_auto_migrate`, siembra admin/compras/hotel (PR), un proveedor y un pedido, y recorre los 79 GET con cada rol.
- **Cambio**: movidos verbatim a `core/` los bloques de configuración (15 nombres), base de datos (14) y Storage (5), con una herramienta que se niega a mover código que dependa de algo que se queda en `app.py`. Los hooks `teardown_appcontext(close_db)` y `after_request(_track_egress)` se registran en `app.py` en la misma posición. `_db_pool` no se importa en `app.py`: el reintento de `/api/emails-sistema-pendientes` lo lee de `core.db`. Logger `"app"` en los módulos nuevos para que el log salga igual.
- **Prueba**: las dos huellas, generadas con el `app.py` original, salen idénticas tras el cambio (172 rutas, 11 jobs, 171 respuestas anónimas, 532 funciones; 240 respuestas con BD, 108 con 200 y ninguna 500). pyflakes sin nombres sin definir en `core/`.
- **Hallazgos (sin corregir en esta entrega)**:
  - `_registrar_envio_emailjs_interno` usa `pytz` sin importarlo: el cambio automático de cuenta EmailJS al llegar al tope lanza `NameError`. Ya estaba antes de este cambio.
  - En una BD vacía, `_auto_migrate` toca `sap_pedidos_listado` antes de que exista (2 avisos) y crea `idx_prov_codigo_dali_trgm` antes de la columna `codigo_dali`. No afecta a producción (las tablas ya existen), pero es un problema de orden a resolver al partir `_auto_migrate`.
  - El `CLAUDE.md` menciona `tests/test_techo_gastos.py` y `test_flujo.py`, que no están en el repositorio.
- **Pendiente**: este historial es compartido con el Organizador (`HISTORIAL_CAMBIOS.md` en su raíz). Copiar esta entrada allí; desde esta sesión no hay acceso de escritura a ese repositorio.
- **Revisado**: `README.md` (versión, estructura, cómo pasar las huellas), `CHANGELOG.md` y badge actualizados; `GUIA_DESPLIEGUE.md`, `Dockerfile`, `render.yaml` → no aplica (mismo comando de arranque, `COPY . .` incluye `core/`).

## 2026-11-07 17:45 — [Control Pedidos] Copia del pedido en PDF con diseño oficial + Admin → Datos de hoteles (v12.33.52)

- **Petición**: que los pedidos sin PDF subido (altas automáticas) tengan siempre su pedido en PDF para ver y descargar, generado con el diseño oficial a partir del listado detallado. Los datos de sociedad y hotel se introducen desde un apartado de Admin, precargado con «Datos de facturación y entrega» y con los teléfonos de los compradores.
- **Hallazgo**: `_generar_pdf_pedido` (v12.33.50) solo se usaba en los correos y con diseño propio. No conviene guardarla como `pedido_doc`, porque ese tipo es la «verdad absoluta» del pedido: manda sobre el Total Pedido, hace que `_volcar_lineas_sap_hotel` se salte el pedido y se lee para el proveedor y el almacén. La caja Sociedad y la dirección del hotel no estaban en la BD.
- **Corrección**:
  - `_generar_pdf_pedido` reescrita con reportlab imitando `static/ejemplos/pedido_pdf_ejemplo.jpg`. Almacén de cabecera = el único almacén de las líneas (sin código) o, si hay varios, el departamento. La columna Almacén de la línea solo se rellena si es distinta de la cabecera. Cantidad con 4 decimales y precio con 2, como el oficial.
  - `_CAMPOS_DATOS_HOTEL` / `_DATOS_HOTEL_INICIALES` + `ALTER TABLE hoteles` y precarga «solo vacíos» en `_auto_migrate`.
  - `GET/PUT /api/admin/hoteles-datos`, vista `view-hoteles-datos` (Datos maestros · Admin).
  - (17:45, a petición de Víctor) **Teléfono = móvil del comprador asignado**: no se guarda en `hoteles`. `_SQL_MOVIL_COMPRADOR_HOTEL` lo saca de `usuarios.movil` vía `usuario_comprador_hoteles` (índice único: un comprador por hotel, solo usuarios activos), tanto en el PDF como en Admin, donde se ve como campo `readonly` con el nombre del comprador. El PUT lo ignora. `_MOVIL_COMPRADORES_INICIAL` carga al arrancar el móvil de centralcompras1-6 (por `email`/`email2`, sin distinguir mayúsculas) solo si la ficha lo tiene vacío.
  - `GET /api/pedidos/<id>/pdf-generado` (con login y acceso al hotel) y `copia_generada` en `GET /api/pedidos/<id>/adjuntos` (sin PDF subido y con líneas). `cargarAdjuntos()` añade el elemento en `adj-pedido-list`.
- **Discrepancias en los PDF de origen (se usó «Datos de facturación y entrega»)**: Jandía C/ Gran Canaria **13** (en «Contactos» pone 11); razón social de Mogán «MOGAN RESORTS, S.L.» (en «Contactos», «MOGAN RESORT, S.L.»); «MASPALONAS» corregido a MASPALOMAS. Se pueden cambiar en Admin.
- **Prueba**: Postgres local con los pedidos reales de La Palma. PDF de 1 y de 2 páginas revisados visualmente; ruta inline y ruta de descarga; pedido sin líneas → sin copia y 404; sin login → 401; guardado en Admin y rearranque sin pisar lo editado. Teléfono: móvil vacío cargado por correo y móvil existente no pisado; cambiar el móvil del comprador cambia el PDF; hotel sin comprador → sin teléfono; el PUT no admite teléfono.
- **Revisado**: `GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md` → no aplica; `docs/hallazgo-seguridad-princess.md` no existe en el repo (ver nota de la norma 5) → no aplica. `README.md` (versión y funcionalidades), `CHANGELOG.md` y badge de `templates/index.html` actualizados.

## 2026-11-07 14:00 — [Control Pedidos] Cargar listados SAP: solo Pedidos resumido, Pedidos detallado y Albaranes por proveedor (v12.33.51)

- **Petición**: dejar el apartado de listados para automatización con solo tres tipos (pedidos resumido, pedidos detallado y albaranes por proveedor «COMPRA»), que se puedan subir juntos o por separado, y que todo lo cargado se guarde para actualizar control_pedidos siempre que se pueda.
- **Hallazgo**: con esos tres basta. Los listados antiguos de albaranes no aportan nada que no traiga el «COMPRA». El resumido sí hace falta: es la única fuente de `estado_sap` (Abierto/Cerrado) e importes exactos. Además, el resultado dependía del orden: con el detallado antes que el resumido, las altas nacían «Enviado al proveedor» con `importe` 0 y no se corregían al llegar el resumido.
- **Corrección**:
  - `_TIPOS_LISTADO_SAP` / `_ORDEN_CARGA_LISTADOS_SAP` solo con `pedidos_resumido`, `pedidos_detallado` y `albaranes_pedido`. Nuevo `_TIPOS_LISTADO_SAP_RETIRADOS` para rechazar con mensaje los antiguos. `_MAX_PDF_CARGA_SAP` = 20.
  - Nueva `_completar_estado_altas_con_resumido()` (paso 1a de `_cargar_listados_sap_logica`): altas automáticas sin intervención manual → estado por `_entrega_estado()` (solo hacia delante) e `importe` desde la base del resumido. Se muestra en el resultado («estado completado por el listado resumido»).
  - Aviso de listados que el hotel aún no tiene guardados.
  - `POST /api/albaranes/importar-listado` y `POST /api/pedidos/comparar-listado-albaranes` → 410.
  - `templates/index.html`: texto del modal, máximo 20, sin «Cargas por separado (avanzado)»; se conserva el botón de revisión de entregas pendientes.
- **Prueba**: Postgres local con los PDF reales de La Palma (resumido, detallado, PILSA y DELFIN): junto, por separado (albaranes → detallado → resumido, y resumido → DELFIN → detallado → PILSA) y carga repetida → los 151 pedidos idénticos (estado, entradas, total e importe). Rechazo de un listado de albaranes antiguo y de un PDF desconocido verificado.
- **Añadido (14:05) — fecha de solicitud de los pedidos automáticos**: `_SQL_FECHA_SOLICITUD_AUTO_SAP` = LEAST(tramitación, creación en SAP `fecha_hora_fecha`) − 1 día, solo con `fecha_solicitud` vacía y pedido automático (`creado_por_nombre` = autor SAP o nota de alta). Se aplica en `_crear_pedidos_sap_lote` (alta), en `_completar_estado_altas_con_resumido` (cada carga/regularización) y en `_auto_migrate` (relleno de los ya creados). Hallazgo: los avisos de Enviado/Entrega parcial usan `fecha_tramitacion`; la solicitud vacía afectaba al filtro por fechas de la lista, a la agrupación por mes y al Excel. Prueba: 152 altas → 121 con tramitación − 1 y 31 con creación − 1; relleno al arrancar idéntico; fecha manual y pedido manual intactos.
- **Añadido (14:38) — trazabilidad**: Víctor veía «duplicada» la trazabilidad de los pedidos recién creados (creación y última modificación con el mismo autor y hora, porque el alta rellena las dos). `_renderTrazabilidadPedido()` muestra una sola línea «Sin cambios desde la creación» cuando coinciden autor y hora (±60 s). Solo pantalla.
- **Revisado**: `GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md` → no aplica; `docs/hallazgo-seguridad-princess.md` no existe en el repo (ver nota de la norma 5) → no aplica. `README.md` (versión y funcionalidades), `CHANGELOG.md` y badge de `templates/index.html` actualizados.

## 2026-10-28 — [Control Pedidos] Copia del pedido en PDF para pedidos sin PDF oficial (v12.33.50)

- **Petición**: la reclamación del Pedido Nº 16756 llegó sin documento. Víctor pide generar un PDF con lo leído del Listado de Pedidos detallado y, si son pocas líneas, ponerlas en el cuerpo del correo.
- **Corrección**:
  - `_generar_pdf_pedido()` (reportlab) crea la copia a partir de `pedidos` + `pedido_lineas`.
  - Ruta pública `/descargas/pedido/<token>`: token itsdangerous firmado con SECRET_KEY, sal `pedido-pdf-generado`, 180 días, sin tabla.
  - `_enlaces_descarga_pedido_doc()` añade ese enlace (`generado=True`) cuando no hay PDF subido y sí hay líneas.
  - En `_email_template_enviado_proveedor`, sin PDF oficial y con hasta `_MAX_LINEAS_EN_CUERPO`=15 líneas, también van en el cuerpo.
- `requirements.txt`: `reportlab==4.4.10`.
- Prueba: `t_v50.py` (1 línea → botón + cuerpo; 32 líneas → solo botón, PDF de 2 páginas; PDF oficial → como antes; token alterado → 404).

## 2026-10-28 — [Control Pedidos] Reclamación al proveedor: referencias pendientes y botón de descarga del pedido (v12.33.49)

- **Petición**: en los avisos automáticos al proveedor, si es entrega parcial, indicar las referencias y cantidades aún no entregadas; si es enviado al proveedor, un botón con la descarga del pedido.
- **Hallazgo**: `_JOB_PEDIDO_SQL` y `PEDIDO_SELECT_ALERTA` no traían `entrada_albaran_num` ni `total_pedido`. La reclamación (automática y manual) salía sin el bloque de entregas ni el total, y `_datos_pendientes` no veía las entradas sin detalle.
- **Corrección**:
  - Se añaden las dos columnas a las dos consultas.
  - `_html_botones_descarga_pedido()` (reutiliza `_enlaces_descarga_pedido_doc`) va en `_email_template_enviado_proveedor`; sin PDF, va `_html_referencias_pedido()`.
  - En `_email_template_entrega_parcial`, si no hay tabla de pendientes fiable, se ponen las referencias del pedido y se pide confirmación.
  - `_obtener_o_crear_token_adjunto` solo reutiliza tokens con más de 30 días de vigencia.
- Prueba: `t_v49.py` con los pedidos de GY cargados desde los listados SAP reales.

## 2026-10-27 20:15 — [Control Pedidos] Cargar listados SAP con solo dos PDF: Pedidos detallado + Albaranes con su pedido (v12.33.48)

- **Petición**: automatizar pedidos y albaranes con dos listados en lugar de cuatro: el Listado de Pedidos detallado y el documento «COMPRA» de albaranes en bloque (un albarán por página, con «Pedido/s»). Regla de Víctor para las líneas: si coinciden el nº de pedido y la descripción, se dan por buenas aunque el código cambie.
- **Hallazgo**: el documento COMPRA es el mismo formato que la confirmación de un albarán suelto (`_extraer_albaran_confirmacion_individual`), pero con muchos albaranes; un albarán que no cabe sigue en la página siguiente repitiendo la cabecera («Página 2 de 1»). En los PDF reales de GY los códigos de artículo del albarán y del pedido no coinciden en 249 líneas (el pedido usa otro código interno), pero la descripción sí; y `_cruce_lineas_sap_hotel` no usaba `pedido_num_sap_confirmado`.
- **Corrección**:
  - `_detectar_tipo_listado_sap`: tipo `albaranes_pedido` (comprobado el primero; si no, se tomaba por Pedidos detallado). `_ORDEN_CARGA_LISTADOS_SAP` lo procesa antes que los listados antiguos de albaranes.
  - `_extraer_albaranes_con_pedido` (pdfplumber, agrupa por «Código», total: «Total (con Dtos.)» con decimales → «Total:» → suma de líneas) e `_importar_albaranes_con_pedido` (sustituye las líneas de cada albarán en `sap_albaranes_lineas` con `pedido_num_sap_confirmado` y hace upsert de la cabecera en `sap_albaranes_cab`; en albaranes de varios pedidos reparte cada línea por código/descripción y, si no puede, la deja sin pedido).
  - `_clave_desc_sap`, `_clave_cod_sap`, `_casar_linea_con_pedido_sap`: casado por código (sin ceros a la izquierda), descripción exacta o descripción que empieza por la otra (≥ 12 caracteres); solo si sale un único código del pedido.
  - `_cruce_lineas_sap_hotel`: primero asigna las líneas con pedido confirmado (con el código del pedido); lo recibido que falte se busca como antes entre las líneas sin pedido. Motivos nuevos para revisar: línea que no casa, albaranes que suman más de lo recibido, albaranes de un pedido sin nada recibido en SAP. Solo las asignaciones por proveedor+artículo entran en el desempate por fecha.
  - `_cargar_listados_sap_logica`: varios PDF del mismo tipo; aviso «sin fecha» por albarán sin cabecera. `_importar_albaranes_listado` ya no pisa albaranes con pedido. `/api/sap/cargar-listados` y la pantalla: hasta 10 PDF (`_MAX_PDF_CARGA_SAP`) y texto nuevo del modal.
- **Verificación** (Postgres local, PDF reales de GY): 33 creados, 31 aplicados, 0 para revisar, 2 sin recepción; base de entradas = recibido en SAP al céntimo en los 33; segunda pasada sin cambios. `t_v48.py`: 11 comprobaciones (casado por código/descripción/partida/ambigua, reparto de albarán con dos pedidos, el listado antiguo no pisa un albarán con pedido, listado de pedidos desactualizado → revisar y se aplica al actualizarlo). No probado: la pantalla en un navegador con la app desplegada.
- **Norma 5**: no aplica (sin tablas ni variables nuevas).
- **Documentos revisados**: `README.md` (versión y apartado «Cargar listados SAP»), `CHANGELOG.md`; `GUIA_DESPLIEGUE.md`, `PENDIENTES.md` e `INSTRUCCIONES_RESTAURACION.md` — no aplica.

## 2026-10-26 — [Control Pedidos] Los avisos diarios de pedidos ya no se repiten cada minuto (v12.33.46)

- **Petición**: el popup de alerta urgente del Pedido SAP 40861 (GY, Casa Delfín, 77 días) salía cada pocos minutos. Debe salir una vez el día que toca y, si ese día el Organizador está cerrado, perderse.
- **Causa**: `_job_alertas_diarias_inner` solo escribía el dedup `telegram_auto` con los resultados de Telegram. Si el hotel tiene destinatarios de popup y ninguno de Telegram, no se escribía nada y se encolaba un popup nuevo en cada pasada (cada 60 s). Lo mismo pasaba en `_job_techo_urgente_admins_inner` con un admin sin `telegram_chat_id`.
- **Corrección**:
  - `_log_alerta_solo_popup()` apunta `solo-popup` (enviado=1) o `sin-destinatarios` (enviado=0) en los dos caminos del job. `_enviar_telegram_compradores(..., info)` devuelve cuántos popups ha encolado.
  - En el techo urgente se apunta `solo-popup|usuario|hotel`.
  - `_encolar_bridge_notificacion` no encola un popup idéntico ya encolado hoy (hora de Canarias); se excluye `solicitud_acceso*`.
  - `GET /api/bridge/notificaciones` marca como leídos, sin devolverlos, los `alerta_auto`/`techo`/`familia_repetida`/`supervision` de días anteriores.
- Prueba: `t_v46.py` (5 pasadas del job → 1 popup; dedup; caducidad).

## 2026-10-24 — [Organizador] v4.18.04 — Los avisos de Control de Pedidos recibidos con la app cerrada se pierden, y los popups se cierran solos a los 10 minutos

- **Petición (Víctor):** «los envíos realizados los días que no se abre main agenda deberían desaparecer y no mostrarse el siguiente día que se abre, solo mostrar aquello que se programa directamente en el calendario, eventos propios y vacaciones y festivos»; y «cuando llegan popup de Control de Pedidos y main agenda está abierto, a los 10 minutos de mostrar en pantalla si no se pulsa cerrar se debería cerrar automáticamente».
- **Causa:** Control de Pedidos guarda lo pendiente de cada usuario (alertas por estado/plazo en `bridge_popup_visto`, notificaciones inmediatas en `bridge_notificaciones`) y lo entrega, marcándolo como entregado, en la primera consulta con sesión; todo lo acumulado con la app cerrada salía de golpe al abrirla.
- **`pedidos_agenda_bridge.py`:** la primera respuesta de `/api/bridge/alertas` y la primera de `/api/bridge/notificaciones` tras cada arranque se consultan (así el servidor las da por entregadas y no vuelven) pero **no se muestran** (`_descartar_alertas_acumuladas`, `_descartar_push_acumulado`; se rearman en `iniciar_bridge_pedidos`). Lo que llega después, con la app abierta, se muestra como siempre. El recuento del saludo (total/urgentes) sigue saliendo del servidor y no cambia. No se toca la agenda local: avisos programados, eventos, vacaciones y festivos funcionan igual.
- **`app/negocio/alertas.py`:** `_AUTOCIERRE_BRIDGE_MIN` 30 → 10. El plazo cuenta desde que el popup aparece en pantalla; solo afecta a los popups de Control de Pedidos (los avisos del calendario siguen con su regla).
- **Verificación:** `py_compile`; prueba con sesión simulada: la primera consulta de alertas y de notificaciones no muestra nada, las siguientes sí, y si la primera venía vacía la siguiente ya se muestra. Pendiente probar con el Control de Pedidos real en Windows. Matiz: si la primera consulta con éxito tarda (sin red al arrancar), lo que llegara entre medias con la app abierta también se descarta.
- `APP_VERSION` → "v4.18.04"; `MyAppVersion` → "4.18.04".

---

## 2026-10-24 — [Control Pedidos] Proveedor sin ficha: enlace a «Nuevo proveedor» en lugar de correo (v12.33.45)

**Petición de Víctor:** «Mejor, ¿por qué no se da un aviso en pantalla para que se cree el proveedor para poder crear el nuevo pedido? Con un enlace de apertura directa del apartado Proveedores en Control de Pedidos; enviar el correo no lo veo funcional.»

**Cambios:** fuera `_avisar_proveedores_sin_ficha_ao()` y `aviso_sin_ficha` de la respuesta de `_ao_vb_dividir()`. `templates/index.html`: `_enlaceProveedorInit` lee `?nuevo_proveedor=<nombre>` (máx. 200) y `_abrirProveedorEnlace` abre Proveedores, `openNuevoProveedorModal()` y rellena `pv-nombre-input` (si no es admin, toast de que solo un administrador puede crearlo). El aviso y el bloqueo del envío están en Activo Operacional v1.18.2.

**Verificación:** `t_v44` (14 comprobaciones; la del correo cambia a «no se encola ningún correo»); `vistoBueno.test.mjs` de Activo Operacional contra este Flask: TODO OK (36), incluidos aviso con enlace `?nuevo_proveedor=`, envío bloqueado con 409 y, tras crear los proveedores con otra escritura del nombre («CASA DELFIN, S.A.» frente a «CASA DELFIN SA»), «Volver a comprobar» ya no avisa. Los bloques `<script>` de `index.html` siguen compilando igual que antes. No probado: el enlace en un navegador con la app desplegada.

**Norma 5:** no aplica (sin tablas ni variables nuevas).

**Documentos revisados:** `README.md` (versión), `CHANGELOG.md`; `GUIA_DESPLIEGUE.md`, `PENDIENTES.md` e `INSTRUCCIONES_RESTAURACION.md` — no aplica.

## 2026-10-24 — [Control Pedidos] V.º B.º dividido: presupuesto adjunto en cada pedido y aviso de proveedor sin ficha (v12.33.44)

**Petición de Víctor** (sobre los criterios por defecto de la v12.33.39): original con el proveedor de mayor importe — OK; las copias mantienen pedido original, fecha de solicitud y fecha de envío a V.º B.º, cada una con su documento filtrado por sus referencias — OK (ya era así); importe sin rellenar — OK; «adjuntar cada presupuesto y Nº presupuesto a su correspondiente pedido en el apartado presupuesto»; proveedor sin ficha: «sí, pero notificarlo para crearlo».

**Cambios:**
- `_ao_vb_dividir()`: acepta `documentos[].presupuestos[].{nombre, pdf_base64}` (PDF, ≤ 5 MB, 400 si no lo es) y los inserta como `pedido_adjuntos.tipo='presupuesto_doc'` en el pedido de su proveedor, salvo si ya hay uno con el mismo contenido (`md5(datos)`). La respuesta añade `pedidos[].presupuestos_adjuntos` y `aviso_sin_ficha`.
- `_avisar_proveedores_sin_ficha_ao()` (nuevo): tras el commit, encola un correo de sistema (`ao_proveedor_sin_ficha`) a los compradores del hotel (`_get_compradores_cc` + email2) o, si no hay, al usuario del envío, con cada proveedor sin ficha y el enlace a su pedido.

**Verificación:** `t_v44` (Postgres 16 + Flask, 14 comprobaciones): dos documentos (proveedor con ficha y sin ella) → 2 pedidos con las mismas fechas, cada uno con su presupuesto (y no el del otro), su documento de V.º B.º, Nº y fecha de presupuesto; correo encolado a los compradores con el Nº del pedido; reenvío sin duplicar el PDF y añadiendo el documento nuevo; versión nueva del presupuesto sí se añade; un «presupuesto» que no es PDF → 400. Contrato con Activo Operacional v1.18.1 (`divisionPorProveedor.test.mjs` con `CP_TEST_URL`): 5/5. `t_v43` sigue en verde. No probado: despliegue real en Render.

**Norma 5:** no aplica (sin tablas, columnas ni variables nuevas).

**Documentos revisados:** `README.md` (versión), `CHANGELOG.md`; `GUIA_DESPLIEGUE.md`, `PENDIENTES.md` e `INSTRUCCIONES_RESTAURACION.md` — no aplica.

## 2026-10-24 — [Control Pedidos] El Nº de orden de un pedido eliminado no se reutiliza (v12.33.43)

**Petición de Víctor:** «¿Puedes revisarlo en la aplicación?» — en Pedidos Eliminados había dos «Nº 1006» (Maspalomas, eliminado a mano a las 15:20, y Guayarmina, creado a las 15:21 desde Activo Operacional).

**Causa:** `_next_norden()` = `MAX(norden)` de `pedidos` del año + 1; el pedido eliminado ya no está en `pedidos`, así que su número quedaba libre. Igual en la importación por Excel (`base_norden`).

**Cambios:**
- `_max_norden_anio(cur, year)`: `GREATEST` de `pedidos` (año de `creado_en`) y `pedidos_eliminados` (año de `COALESCE(pedido_creado_en, eliminado_en)`), tras `pg_advisory_xact_lock(724113)` (se suelta en el commit/rollback de la petición). Lo usan `_next_norden()` (alta manual, SAP, Activo Operacional, copias del V.º B.º) y la importación por Excel.
- `_auto_migrate()`: `ALTER TABLE pedidos_eliminados ADD COLUMN IF NOT EXISTS pedido_creado_en TIMESTAMPTZ`. `_guardar_y_borrar_pedido()` la rellena con `pedido.creado_en`.

**Verificación:** `t_v43` (Postgres 16 + Flask, 10 comprobaciones): alta → Nº 4, se elimina, la siguiente → Nº 5 (antes 4); un eliminado antiguo sin fecha de alta borrado este año cuenta; uno de otro año no; 4 altas simultáneas → 4 números distintos; `_next_norden` coincide. No probado: despliegue real en Render.

**Límite conocido:** los eliminados anteriores a esta versión no tienen fecha de alta y cuentan por el año en que se borraron; si alguno de 2025 con un Nº alto se borró en 2026, la numeración de 2026 saltaría por encima de él (salto, nunca repetición).

**Norma 5:** no aplica a `GUIA_DESPLIEGUE.md` ni a `PENDIENTES.md` (sin variables nuevas; la columna `pedidos_eliminados.pedido_creado_en` la crea `_auto_migrate()`). Restauración: si `restore_agent.py` (en el PC, fuera de este repo) copia `pedidos_eliminados` con una lista fija de columnas, la columna nueva queda vacía al restaurar, que equivale a un registro anterior a esta versión; no rompe nada.

**Documentos revisados:** `README.md` (versión), `CHANGELOG.md`; `GUIA_DESPLIEGUE.md`, `PENDIENTES.md` e `INSTRUCCIONES_RESTAURACION.md` — no aplica.

## 2026-10-24 — [Control Pedidos] Borrado de pedidos de prueba de Activo Operacional (v12.33.42)

**Petición de Víctor:** «Necesito poder eliminar los pedidos que estamos realizando de prueba en material operacional y poner contador a cero.» Elegido: los pedidos de Control de Pedidos vinculados van a «Pedidos Eliminados», con un botón en Activo Operacional.

**Cambios:**
- `_guardar_y_borrar_pedido(pedido, pid, motivo, uid, nombre)`: `INSERT pedidos_eliminados` + `DELETE pedidos`, sin `commit`. Lo usan `delete_pedido` y la ruta nueva.
- `api_externo_ao_eliminar_pedidos` → `POST /api/externo/activo-operacional/pedidos/eliminar`: firma `AO_BRIDGE_SECRET` (`_dali_bridge_firma_valida`, un solo uso), `refs` con `^AO-\d{1,9}$` (máx. 200), busca `ref = r OR ref LIKE r || '/%'` con `FOR UPDATE`, borra y hace un único `commit`; devuelve `eliminados` y `no_encontradas`.
- README: secciones «Seguridad» y «Copias de seguridad y restauración»; tabla de variables completa. `render.yaml`: variables del puente declaradas (`sync: false`).

**Verificación:** con Postgres 16 + Flask real (puerto 4301) y Activo Operacional v1.18.0 en local, `pedidosPrueba.test.mjs` (16 comprobaciones): borra `AO-175` y su copia `AO-175/2`, las dos quedan en `pedidos_eliminados` con el motivo, la referencia queda libre y repetir el borrado desde Activo Operacional da 404 (ya no existe). `python -W error -c "import ast; ast.parse(open('app.py').read())"` sin avisos. No probado: despliegue real en Render.

**Norma 5:** no aplica (sin tablas ni variables nuevas; las variables que ahora declara `render.yaml` ya existían en producción desde v12.33.36).

**Documentos revisados:** `README.md` (versión, variables, seguridad, copias), `CHANGELOG.md`, `render.yaml`; `GUIA_DESPLIEGUE.md`, `PENDIENTES.md` e `INSTRUCCIONES_RESTAURACION.md` — no aplica.

## 2026-10-24 — [Control Pedidos] Las peticiones firmadas del puente no se pueden reenviar (v12.33.41)

**Origen:** hallazgo N-2 de la revisión completa: dentro de la ventana de 5 minutos una firma capturada se podía repetir.

**Cambios:**
- `_bridge_firma_ya_usada()` + `_BRIDGE_FIRMAS_USADAS` (diccionario en memoria con candado, TTL = 2 × margen + 60 s, tope 20.000): `_dali_bridge_firma_valida()` registra cada firma válida de las peticiones que no son `GET`/`HEAD`/`OPTIONS` y rechaza (401 + `logging.warning`) la segunda vez. Solo se guardan firmas válidas, y las lecturas quedan fuera porque AO y Catálogo consultan con cuerpo vacío y dos llamadas del mismo segundo comparten firma sin ser un reenvío.
- Sin tablas ni variables nuevas. Límite: memoria por proceso (un worker en Render).

**Verificación:** `t_v41` (Postgres 16 + Flask, 12 comprobaciones): la misma petición dos veces → 200 y 401 (un solo correo encolado); otra petición en el mismo segundo y la misma con otra marca de tiempo → 200; firma con secreto equivocado y caducada → 401; `GET` repetido con la misma firma → pasa; `POST` de AO reenviado → 401; purga de entradas caducadas. `t_v35`, `t_v37`, `t_v38`, `t_v39` y `t_v40` siguen en verde (20, 33, 18, 41 y 9 comprobaciones). No probado: despliegue real en Render ni varios workers.

**Documentos revisados:** `README.md` (versión), `CHANGELOG.md`; `GUIA_DESPLIEGUE.md` (sin variables nuevas), `PENDIENTES.md` e `INSTRUCCIONES_RESTAURACION.md` — no aplica.

## 2026-10-24 — [Control Pedidos] IP del cliente fiable y errores internos sin detalle (v12.33.40)

**Origen:** revisión completa de las actualizaciones (N-1, CP-09 residual, N-4).

**Cambios:**
- `_ip_cliente()`: ya no toma el primer valor de `X-Forwarded-For` (lo controla el cliente); toma el N-ésimo por la derecha, con N = `IP_PROXIES_CONFIABLES` (por defecto 1; 0 usa `remote_addr`; si la cabecera trae menos valores, el primero). El límite por IP del login (`_RL_*`) y la IP de trazabilidad de las solicitudes de acceso dependen de ella.
- Nuevo `_error_interno(exc, contexto)`: referencia aleatoria de 6 hex, log con traceback y texto genérico al cliente. Sustituye a `str(exc)`/`str(e)` en 32 respuestas 500 de `api_*`; `server_error` y `unhandled_exception` ya no devuelven el texto de excepciones que no sean HTTP (las HTTP conservan el suyo). Se dejan los 400 con mensaje pensado para el usuario.
- Cadena de documentación con `\\` escapada (sin `SyntaxWarning`).

**Verificación:** `t_v40` (Postgres 16 + Flask): 1 y 2 proxies, cabecera corta, 0 y valor no numérico; 12 intentos con la cabecera cambiando → 8×401 y bloqueo desde el 9.º (antes 30); otra IP real entra; un fallo forzado de `query()` no devuelve su texto. `t_v35`, `t_v37`, `t_v38`, `t_v39` siguen en OK.

**Documentos revisados:** `README.md` (versión), `GUIA_DESPLIEGUE.md` (variable nueva en la tabla), `PENDIENTES.md` e `INSTRUCCIONES_RESTAURACION.md` — no aplica.

## 2026-10-24 — [Control Pedidos] Un pedido por proveedor al enviar a V.º B.º desde Activo Operacional (v12.33.39)

**Origen:** petición de Víctor: «cuando pulsemos enviar para visto bueno a dirección ... mantendríamos el ya creado y se realizarían 3 copias más con la misma info hasta ahora pero con la diferencia que ya tenemos nombre de proveedor ... y en cada una colocaremos el presupuesto correspondiente enviado para firma».

**Cambios:**
- `_auto_migrate` y `models.py`: columna `pedidos.proveedor_ao TEXT` (nombre del proveedor tal como lo manda Activo Operacional).
- `api_externo_ao_visto_bueno`: lee también `proveedor`, `presupuestos` y `total` de cada documento; con `dividir: true` delega en la nueva `_ao_vb_dividir()`; sin él, todo igual que en la v12.33.33.
- `_ao_vb_dividir`: bloquea (`FOR UPDATE`) el original y su grupo (`AO-<n>/%`); ordena los documentos por importe; empareja cada documento con un pedido del grupo (1.º por `proveedor_ao`, 2.º por ficha de proveedor, 3.º el original si aún no tiene proveedor) o crea una copia (`_next_norden`, solicitud_doc copiado, historial); rellena `proveedor_id` (si hay ficha), `proveedor_ao`, `presupuesto_num` (varios separados por coma), `fecha_presupuesto`, `fecha_envio_visto_bueno`, adjunta el documento (`vb_eml`) y aplica la misma transición de estado; devuelve `pedidos[]` (id, Nº, ref, creado, estado) y `huerfanos[]`. Todo en una transacción; los avisos de cambio de estado salen después del `commit`.
- No se rellena `importe` ni se adjunta el presupuesto original del proveedor (decisión por defecto, pendiente de confirmar con Víctor).

**Verificación:** `t_v39` (Postgres 16 + Flask, firma HMAC real): firma incorrecta → 401; ref con `/` → 400; ref inexistente → 404; 4 proveedores → 4 pedidos (original con el de mayor importe, 3 copias, Nº de orden distintos, estado, hotel/departamento/fecha/observaciones copiados, 1 solicitud_doc y 1 vb_eml cada uno, importe sin tocar); proveedor con ficha, sin ficha y sin presupuesto; reenvío idéntico → mismos pedidos y 2 vb_eml; reenvío con orden/importes distintos, proveedor nuevo y uno que desaparece (huérfano intacto); un solo proveedor → sin copias; modo antiguo (sin `dividir`) intacto; fallo simulado a mitad → 500 sin cambios. `t_v37` y `t_v38` siguen en OK.

**Documentos revisados:** `README.md` (versión), `GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md` — no aplica más allá de lo anotado (sin variables nuevas).

## 2026-10-23 — [Organizador] v4.18.02 — Corrección: al soltar un archivo en el chat se cerraba la aplicación

- **Síntoma (Víctor, Windows):** al arrastrar un archivo (PDF de 4,6 MB) sobre la ventana del chat se cerraba el Organizador entero. Con 📎 y con Ctrl+V no ocurría.
- **Causa probable (no reproducible fuera de Windows):** `app/ui/dnd_windows.py` v1.0 cambiaba el procedimiento de ventana con `SetWindowLongPtrW` en todas las ventanas del chat (unas 40) y, al cerrar el chat, liberaba los callbacks de `ctypes` mientras esas ventanas seguían apuntando a ellos; además tocaba tkinter desde dentro del callback nativo. Cualquiera de las dos cosas puede tumbar el proceso sin dejar mensaje (la app va sin consola).
- **Corrección (`dnd_windows.py` v2.0):** `SetWindowSubclass` / `DefSubclassProc` de comctl32 (la API documentada para esto, que encadena bien y se desengancha sola al destruir la ventana) solo sobre la ventana de nivel superior (marco de Tk y su área cliente; Windows busca el destino subiendo por las ventanas padre); los callbacks no se liberan nunca; el callback nativo solo lee las rutas con `DragQueryFileW` y las deja en una `queue.Queue` — nunca llama a tkinter — y un `after` de 150 ms las recoge en el hilo normal y llama a `_confirmar_y_enviar`; cualquier excepción dentro del callback se traga y devuelve 0.
- **Interruptor:** `"chat_arrastrar_soltar": false` en `%APPDATA%\OrganizadorPrincess\config.json` desactiva el arrastre sin tocar nada más (queda 📎 y Ctrl+V).
- **Verificación:** prueba de la lógica con la API nativa simulada (Tk 8.6, Xvfb): el callback responde 0 a `WM_DROPFILES`, reenvía el resto a `DefSubclassProc`, no llama a la función del chat dentro del callback, las rutas con ñ y espacios llegan enteras, una excepción en la función del chat no rompe el sondeo. **Sin probar: el arrastre real en Windows** — si volviera a cerrarse, usar el interruptor y avisar.
- `APP_VERSION` → "v4.18.02"; `MyAppVersion` → "4.18.02" (numeración par); manuales con la versión nueva.

---

## 2026-10-23 — [Organizador] v4.18.00 — Vista reducida del menú principal y chat con arrastrar/pegar archivos

- **Vista reducida/extendida (`main_agenda.py`).** Clave nueva en `config.json`: `vista_menu = {"modo": "extendida"|"reducida", "reducida_opciones": [n…]}` (sin ella, extendida; si faltan opciones, las 10 primeras). `_vista_actual()` valida y normaliza (1–30, sin repetidos, máx. 10). `_aplicar_vista()` reorganiza sin reiniciar: en reducida muestra los 4 primeros accesos dorados en 2×2 (`grid_remove` de los 5 y 6), los botones azules elegidos en 2×5 y ajusta tamaño y `wraplength`; la ventana se calcula con el tamaño real de la cabecera (`winfo_reqwidth/height`) y queda en la misma esquina (`WIN_X`, `WIN_Y`). En extendida restaura todo (6 columnas × 5 filas). Las celdas azules se guardan en `btn_cells`/`btn_lbls` y se colocan con `_colocar_celda()`. `_ventana_vista_menu()` + botón «Vista» en la cabecera del panel Admin: selector de modo, casillas de los 30 botones con contador «n de 10» y «Guardar y aplicar».
- **Chat: arrastrar y soltar y Ctrl+V.** `app/ui/dnd_windows.py` (nuevo): `hook_dropfiles(ventana, func)` activa `WM_DROPFILES` con `ctypes` (sin dependencias nuevas) en la ventana y en todos sus widgets con ventana propia, con tipos explícitos para 32 y 64 bits y `DragQueryFileW` (Unicode); fuera de Windows o ante cualquier error no hace nada. `app/ui/ventana_chat.py`: `_enviar_rutas()`, `_confirmar_y_enviar()` (solo archivos, máx. 5, pregunta «¿Enviar a …?»), `_pegar()` en `Ctrl+V` (`PIL.ImageGrab.grabclipboard()`: imagen → PNG temporal `captura_chat_*.png` que se borra tras enviar o cancelar; lista de rutas → archivos copiados; `None` → pegado de texto normal). El botón 📎 usa ahora `_enviar_rutas`. Los límites los sigue aplicando `chat_client.enviar_archivo` y el servidor (10 MB, extensiones prohibidas).
- `main.spec`: `ui.dnd_windows` en `hiddenimports`. `APP_VERSION` → "v4.18.00"; `MyAppVersion` → "4.18.00" (se salta la 4.16.10 y la 4.17.x: numeración par a petición de Víctor).
- **Verificación:** arranque real de `main_agenda.py` con Tk 8.6 y pantalla virtual (Xvfb): extendida 6 dorados + 30 azules; reducida 4 + 10 en 2×5, con ventana de 1518×411 frente a 1817×946; cambio en caliente en los dos sentidos; diálogo con 30 casillas, límite de 10 con aviso, guardado en memoria y en disco. Lectura de rutas de `DragQueryFileW` con ñ y espacios (simulada). **Sin probar aquí:** el arrastre real, `Ctrl+V` con imagen y archivos, y el aspecto con las fuentes de Windows.
- **Manuales nuevos (Usuario y Administrador).** `docs/Manual_Usuario_OrganizadorPrincess.(docx|pdf)` (14 págs.) y `docs/Manual_Administrador_OrganizadorPrincess.(docx|pdf)` (11 págs.), con el mismo estilo que los de Activo Operacional (portada, capítulos numerados, capturas con marcas rojas, avisos). El manual de usuario anterior (v4.12.6, con secciones de Telegram y alertas que ya no existen) se sustituye: el PDF nuevo ocupa su sitio en la raíz (`Manual_Usuario_OrganizadorPrincess.pdf`, el que abre el botón «Manual» y copia el instalador). El instalador copia además el manual de administrador (`docs\Manual_Administrador_OrganizadorPrincess.pdf`, `skipifsourcedoesntexist`) y crea el acceso «Manual de Administrador» en el menú Inicio. Las capturas son de la propia app con datos de ejemplo, generadas con Tk 8.6 en pantalla virtual (Linux): las fuentes y el aspecto exacto en Windows pueden variar algo.

---

## 2026-10-23 — [Organizador] v4.16.9 — Seguridad: adjuntos del chat, contraseña cifrada, actualizador (auditoría de octubre, anexo main_agenda)

- **MA-01 · `app/services/chat_client.py`.** Antes `descargar_adjunto` hacía `os.path.join(Descargas, nombre_archivo)` con el nombre que mandaba el remitente y `abrir_archivo` ejecutaba `os.startfile` sobre el resultado. Con `..\` o una ruta absoluta el archivo se escribía fuera de Descargas, y un `.bat`/`.exe`/`.lnk` se ejecutaba al pulsar la burbuja. Ahora: `nombre_adjunto_seguro()` (nombre base, sin caracteres de ruta/control, sin nombres reservados de Windows, máx. 120), `url_adjunto_permitida()` (https y host `*.supabase.co`, más los de `config.json` → `chat_hosts_adjuntos`), descarga en streaming con tope de 12 MB y sin seguir redirecciones, creación exclusiva (`"xb"`) comprobando que queda dentro de Descargas, y `abrir_archivo` solo abre con el programa por defecto una lista corta de extensiones (`EXT_ABRIR_DIRECTO`); el resto → `explorer /select,`.
- **MA-02 · `app/db/dpapi.py` (nuevo), `app/db/sqlite.py`, `pedidos_agenda_bridge.py`.** `config_usuarios.bridge_password` se guarda como `dpapi1:` + base64 del blob de `CryptProtectData` (solo el mismo usuario de Windows en el mismo equipo lo descifra). Una contraseña antigua en claro se migra al leerla y se hace `VACUUM` para no dejar restos. Si DPAPI falla al cifrar se guarda como antes; si falla al descifrar (otro equipo/usuario) devuelve vacío y hay que reescribirla en Admin → Mi Usuario. El puente (`_cargar_credenciales_desde_db`) ya no lee la columna por su cuenta: usa `get_bridge_credentials()`. `main.spec`: `db.dpapi` en `hiddenimports`.
- **MA-03 · `app/services/update_service.py`.** `_ssl_ctx()` ya no cae a un contexto sin verificación. Si el release publica `<instalador>.sha256` o `SHA256SUMS(.txt)` se calcula el SHA-256 durante la descarga y, si no coincide, se borra el archivo y se avisa; si no publica hash, se dice en pantalla que la integridad no está verificada. El hash del mismo release no protege frente a quien controle el release: lo que sí lo haría es firmar el `.exe` (pendiente).
- **MA-05 · `main_agenda.py`.** `_esc()` (`html.escape`) en el HTML de impresión (títulos, horas, usuario).
- **Extra · `app/services/admin_auth.py`.** `secrets.compare_digest` sobre bytes: con `str` lanzaba `TypeError` si la contraseña guardada o escrita llevaba ñ/tildes.
- **No se toca (decisión pendiente):** MA-04 (rama «1-bis» del panel Admin: es el flujo de «Crear acceso» mientras se aprueba el alta) y MA-06 (el desinstalador borra `%APPDATA%\OrganizadorPrincess`; `taskkill /IM` cierra la app de todas las sesiones; dependencias sin versión fijada; sin firma de código).
- **Verificación:** `t_ma` (Python 3.13 en Linux; el cifrado DPAPI se simuló porque la llamada real a Windows no se puede ejecutar aquí), 35 comprobaciones: nombres con `..\`, ruta absoluta, UNC, `:` y nombres reservados; URL con `http`, host ajeno, `supabase.co.evil.example` y `@`; descarga dentro de Descargas, colisión → `evil (1).pdf`, archivo grande con y sin `Content-Length` rechazado y sin restos; PDF → `startfile`, `.exe`/`.bat` → Explorador; migración de la contraseña antigua sin restos en el fichero, ida y vuelta con ñ, fallo de DPAPI → vacío sin excepción. `ast.parse` de todos los módulos modificados. **Pendiente de probar en un PC con Windows:** la llamada real a DPAPI, la descarga de un adjunto y el hash del instalador.
- `APP_VERSION` → "v4.16.9"; `MyAppVersion` → "4.16.9"; `release_notes.md` y `release_notes_actual.txt` actualizados. Al publicar el release hay que subir también el `.sha256` (comando en `release_notes.md`).

---

## 2026-10-23 — [Chat] v1.2.2 (`app.py`, `requirements.txt`, `.github/workflows/keep-alive-chat.yml`) — Seguridad: adjuntos, usuario activo, límites

- **CH-01.** `_sanear_nombre_archivo()` en `POST /api/chat/mensajes/archivo`: nombre base, sin caracteres de ruta/control/inversión de texto, máx. 120; rechaza (400) las extensiones de `EXTENSIONES_PROHIBIDAS` en cualquier segmento (`a.exe.pdf` y `a.pdf.exe`). `_mime_seguro()` deduce el tipo de la extensión. Ruta en Storage codificada y `x-upsert: false`.
- **CH-02.** `_error_sesion()` (REST y socket): comprueba `activo` en `usuarios` con caché de 60 s (fail-open si falla la consulta o no hay `DATABASE_URL`) y rechaza con 403 las sesiones con `debe_cambiar_password`.
- **CH-03.** `MAX_CONTENT_LENGTH`, límite de ritmo en memoria (60 mensajes/min, 10 archivos/min, 10 grupos/h), destinatario y miembros de grupo validados contra `usuarios` (máx. 50), 413 con mensaje claro.
- **CH-04.** Error 500 sin detalle, `CHAT_CORS_ORIGINS` opcional (por defecto `*`), `requirements.txt` con tope, cron del keep-alive válido en verano e invierno.
- **Verificación:** `t_chat` (Postgres 16 + cliente de Flask + cliente de Socket.IO), 47 comprobaciones.

---

## 2026-10-23 — [Control Pedidos] Solicitud de acceso: sin correos duplicados y con cuenta atrás (v12.33.38)

**Origen:** aviso de Víctor, dos correos idénticos de "Verificación de acceso" en una sola solicitud de prueba.

**Cambios:**
- `solicitar_usuario_fase1`: `pg_advisory_xact_lock` por correo + comprobación de solicitud abierta del mismo correo en los últimos `SOLICITUD_VENTANA_DUPLICADA_MIN` (10) minutos; si existe devuelve `{"duplicada": true, "sol_id": …}` sin insertar ni encolar nada.
- `admin_enviar_fase2`: espera `FASE2_REENVIO_ESPERA_S` (60 s) calculada desde `token_expira - 72 h` y desde `emails_sistema_pendientes.enviado_en`; 429 con `retry_after` si no ha pasado o si la fila de la cola está reservada (`en_proceso_desde` < 2 min). Al regenerar el token marca `descartado_en` la fila de cola `solicitud_acceso_fase2` pendiente (llevaba el token anterior).
- `admin_listar_solicitudes`: el LEFT JOIN ignora filas descartadas.
- `templates/index.html`: helper genérico de cuenta atrás (`_cdIniciar/_cdRestante/_cdPintar`, atributos `data-cd-key`/`data-cd-texto`, persistido en `localStorage` con try/catch) aplicado al botón del formulario público (60 s tras enviar, 5 s tras error, guarda contra doble clic) y al botón "Enviar/reenviar Fase 2" del panel; aviso `sol-f1-dup` cuando el servidor devuelve `duplicada`.
- No hay cambios de esquema ni de variables.

## 2026-10-23 — [Control Pedidos] Seguridad: sesión del puente limitada (v12.33.37)

**Origen:** hallazgo CP-10 de la auditoría de main_agenda (anexo de la auditoría de octubre).

**Cambios:**
- `_completar_login` marca `session["via_bridge"] = True` cuando `metodo == "bridge"`.
- `@app.before_request _limitar_sesion_puente`: con esa marca, en rutas `/api/` solo pasan `/api/bridge/*`, `/api/login*`, `/api/logout`, `/api/version` y `/ping`; el resto devuelve 403 y deja un aviso en el log.
- `bridge_login`: se elimina el aviso por no definir `BRIDGE_USUARIOS` (la variable opcional se mantiene). Corrige la recomendación de la v12.33.35.

**Verificación:** `t_v37` (Postgres 16 + Flask), con una cuenta de compras y una de administrador: tras `bridge/login`, `/api/bridge/alertas` y `/api/bridge/notificaciones` → 200; `/api/me`, `/api/pedidos`, `/api/usuarios`, `/api/maestros`, `/api/admin/solicitudes-acceso`, `/api/config-avisos/resolver` y `POST /api/cambiar-password` → 403; `logout` → 200 y después 401; el login normal no queda limitado y, tras una sesión de puente, entrar con `/api/login` en el mismo cliente quita la marca; `/ping` y `/` siguen respondiendo. `t_v34`, `t_v35` y `t_v36` siguen en TODO OK (en `t_v36` la comprobación de `bridge/login` ahora exige 403 en `/api/pedidos` y 200 en las alertas).

## 2026-10-23 — [Control Pedidos] Seguridad: cambio obligatorio de contraseña temporal y secretos por canal (v12.33.36)

**Origen:** pendientes de la v12.33.35, «cambio forzado de la contraseña temporal» (CP-04) y hallazgo X-01 (un solo `DALI_SSO_SECRET` para tres canales).

**Cambios:**
- **Columna.** `_auto_migrate`: `usuarios.debe_cambiar_password BOOLEAN NOT NULL DEFAULT FALSE` junto a `ultima_verificacion_login`.
- **Marca.** `admin_aprobar_solicitud`, `create_usuario` y `update_usuario` (solo si el administrador cambia la contraseña de OTRO usuario) ponen la columna a TRUE. `cambiar_password_con_token` y el nuevo endpoint la ponen a FALSE.
- **Sesión.** `_completar_login` guarda `session["debe_cambiar_password"]` (salvo `metodo="bridge"`) y lo devuelve en la respuesta; `/api/me` también lo informa.
- **Bloqueo.** `@app.before_request _exigir_cambio_password`: con la marca en sesión, solo pasan `/api/me`, `/api/logout`, `/api/cambiar-password`, `/api/login*`, `/api/password-reset/*`, `/api/version` y `/ping`; el resto devuelve 403 con `debe_cambiar_password`.
- **Endpoint.** `POST /api/cambiar-password` (`login_required`): comprueba la actual con `_verifica_y_migra_password`, valida la nueva con `_validar_password_nueva` (8–128 caracteres, letras y números, distinta de la actual y del usuario), límite de 5 fallos/15 min con el limitador de la v12.33.35, traza `password_cambiada`.
- **Pantalla.** `templates/index.html`: `_forzarCambioPassword()` (superposición con contraseña actual, nueva y repetición) llamada desde `_entrarEnApp()` y desde el arranque con sesión; botón para cerrar sesión.
- **X-01.** `_secretos_puente_ruta()` y `_dali_bridge_firma_valida()`: según la ruta (`/api/externo/activo-operacional/*` o `/api/externo/dali-sap/*`, y método para la lectura de AO) se admiten `AO_BRIDGE_SECRET` o `DALI_BRIDGE_SECRET`, más `DALI_SSO_SECRET` si `BRIDGE_ACEPTA_SSO_SECRET != "0"`. La comparación recorre todos los secretos sin cortocircuito.
- Correo de bienvenida (HTML y texto) y `GUIA_DESPLIEGUE.md` (variables).

**Verificación:** `t_v36` (Postgres 16 + Flask + Chromium), 42 comprobaciones: alta manual y aprobada marcadas; con la marca `/api/pedidos`, `/api/maestros` y `/api/usuarios` → 403 y `/api/me` → 200; actual errónea, nueva corta, igual a la actual, solo números, solo letras o igual al usuario → 400 y sigue marcada; cambio correcto → 200, marca fuera y la API vuelve; la temporal deja de entrar; 6.º intento con la actual errónea → 429; el administrador que fija la clave de otro lo marca y la suya no; restablecer por enlace quita la marca; `bridge/login` no queda bloqueado; por canal: el secreto de Catálogo no vale en Activo Operacional, el de Activo Operacional no vale para encolar correos, y con `BRIDGE_ACEPTA_SSO_SECRET=0` el `DALI_SSO_SECRET` deja de valer; en el navegador aparece la pantalla, avisa si no coinciden, desaparece al guardar y no reaparece al recargar. `t_v34` y `t_v35` siguen en TODO OK; `init_db.py` + dos arranques en base vacía correctos.

**Pendiente:** retirar el `DALI_SSO_SECRET` de los servicios que ya no lo necesitan y poner `BRIDGE_ACEPTA_SSO_SECRET=0` cuando Catálogo y Activo Operacional estén desplegados con los suyos; un tiempo máximo de vida para la contraseña temporal (hoy no caduca).

## 2026-10-22 — [Control Pedidos] Seguridad: límite de intentos, contraseñas temporales y dependencias (v12.33.35)

**Origen:** segunda parte de la auditoría de Control Pedidos. Hallazgos CP-04, CP-05, CP-08, CP-09 (parte) y vulnerabilidades de dependencias.

**Cambios:**
- **CP-04, sin límite de intentos.** Nuevo limitador en memoria (`_rl_segundos_bloqueo`, `_rl_registrar`, `_rl_limpiar`, `_rl_golpe`, `_rl_respuesta_429`, `_reglas_login`) junto a `_ip_cliente()`. `login`: 8 fallos/15 min por cuenta+IP, 30 por cuenta, 60 por IP. `verificar_codigo_login`: 5 fallos/10 min por cuenta (y 40 por IP); al excederse se marcan como usados los códigos vigentes. `solicitar_reset_password`: 3/h por usuario, 20/h por IP, con respuesta genérica. `cambiar_password_con_token`: 20 fallos/h por IP. Solicitudes públicas (`solicitar_usuario_fase1`, `_directo`, `_fase2`): 15/h por IP. Las claves combinan cuenta e IP para que un tercero no pueda bloquear a un usuario desde otra IP.
- **CP-04, contraseña temporal.** `admin_aprobar_solicitud` usa `secrets.choice` sobre un alfabeto sin ambiguos, 12 caracteres (antes `Princess` + `randint(1000, 9999)`).
- **CP-05, `bridge_login`.** Mismo límite de intentos; variable opcional `BRIDGE_USUARIOS` (lista de usernames) que restringe quién puede saltarse la verificación por email. Sin ella, igual que antes con aviso en el log. Documentada en `GUIA_DESPLIEGUE.md`.
- **CP-08, base vacía.** CREATE TABLE IF NOT EXISTS de `emails_sistema_pendientes` antes de sus primeros ALTER en `_auto_migrate`.
- **CP-09 (parte).** `login`, `verificar_codigo_login`, `bridge_login`, `solicitar_reset_password` y `cambiar_password_con_token` aplican `str()` a los campos recibidos.
- **Dependencias** (`requirements.txt`): Pillow 12.3.0→13.0.0, pypdf 6.16.2→6.21.2, cryptography 46.0.7→50.0.2, certifi→2026.10.19, urllib3 2.7.0→2.8.0, werkzeug 3.1.8→3.1.9.

**Verificación:** `t_v35` (Postgres 16 + cliente de Flask), 21 comprobaciones: 8 fallos → 401 y el noveno, con la clave correcta, → 429 con `Retry-After`; la misma cuenta desde otra IP entra; rotar `X-Forwarded-For` acaba bloqueado por cuenta; 5 códigos malos → 401 y el sexto, con el código correcto, → 429 y el código queda invalidado; 5 solicitudes de reset generan 3 tokens; solicitudes públicas 15 → 200, después 429; bridge: cuenta fuera de `BRIDGE_USUARIOS` → 401, dentro → 200, sin variable → 200, y 429 tras 8 fallos. `t_v34` sigue en TODO OK. En un entorno virtual limpio con las dependencias nuevas: pypdf, pdfplumber, miniaturas de Pillow y `pip check` correctos; `pip-audit` sin vulnerabilidades. Base nueva: `init_db.py` + dos arranques sin errores.

**Limitaciones conocidas:** el limitador se pierde al reiniciar y asume 1 worker; la IP sale de `X-Forwarded-For` (primer elemento), por eso hay también un umbral solo por cuenta. Los mensajes `str(exc)` de endpoints autenticados no se han tocado. Falta el cambio forzado de la contraseña temporal en el primer acceso (requiere pantalla).

## 2026-10-22 — [Control Pedidos] Seguridad: correcciones de la auditoría (v12.33.34)

**Origen:** auditoría completa de Control Pedidos, Catálogo Asignaciones y Activo Operacional pedida por Víctor («auditoría completa, si hay alguna vulnerabilidad»). Informe: «Auditoría de las tres aplicaciones Princess (octubre 2026)». Hallazgos CP-01, CP-02, CP-03, CP-06 y CP-07, más una parte de CP-09.

**Cambios:**
- **CP-01, XSS almacenado sin autenticación.** `adminCargarSolicitudes()` y unos 80 puntos más de `templates/index.html` pintaban datos de usuario con `innerHTML` sin escapar; ahora usan `_escHtmlCp()` (nombres, apellidos, correo, hoteles, usuario Windows, usuarios, adjuntos, historial, notas, observaciones, hoteles y proveedores). Los atributos `value="${esc(...)}"` pasan a `_escHtmlCp()` porque `esc()` solo escapa la comilla simple.
  - Segunda barrera en `app.py`: `_con_marcado()` rechaza `<`, `>`, `"` y caracteres de control en `solicitar_usuario_fase1`, `solicitar_usuario_directo`, `solicitar_usuario_fase2`, `bridge_solicitar_alta`, `create_usuario` y el cambio de nombre de usuario, con tope de 300 caracteres en las solicitudes.
  - `upload_adjunto` sustituye esos caracteres en el nombre del archivo.
- **CP-02, adjuntos sin control de hotel.** Nuevos `_hotel_accesible()`, `_sin_acceso_pedido()` y `_adjunto_hotel_id()`; los cinco endpoints (`get_adjuntos`, `upload_adjunto`, `download_adjunto`, `download_adjunto_thumb`, `delete_adjunto`) devuelven 403 si un usuario de rol hotel no tiene ese hotel. La descarga pública por token no se toca.
- **CP-03, `aprobar_expediente` y `denegar_expediente`** devuelven 403 si el rol no es admin ni compras.
- **CP-06, cabeceras y cookie.** Nuevo `after_request` `_cabeceras_seguridad`; `SESSION_COOKIE_SECURE` (variable `COOKIE_SECURE`, por defecto sí), `SESSION_COOKIE_SAMESITE=Lax`, `MAX_CONTENT_LENGTH` de 80 MB.
- **CP-07.** `solicitar_reset_password` ya no escribe el enlace en el log.
- **CP-09 (parte).** Observaciones escapadas con `_html_escape` en los correos HTML de estado y de alertas.

**Verificación:** contra Postgres 16 y el cliente de pruebas de Flask, con Chromium (Playwright):
- usuario hotel A: listar, descargar, miniatura, subir y borrar adjuntos del hotel B → 403 (antes 200/201); con su propio pedido → 200/201;
- usuario hotel: aprobar y denegar expediente → 403 y el expediente sigue pendiente; compras: denegar → 200 y aprobar pasa el control de rol;
- cookie con `Secure; SameSite=Lax; HttpOnly` y cinco cabeceras de seguridad presentes;
- solicitud pública con `<img onerror>` → 400; solicitud normal con apóstrofo → 200; admin que crea un usuario con HTML → 400;
- con datos ya envenenados en la base (solicitud, nombre de usuario, observaciones, historial, nombre de adjunto) la versión anterior ejecutaba 7 scripts; esta, ninguno, y la solicitud se ve como texto;
- `py_compile` correcto y sin errores de JavaScript en la página.

**Pendiente (otra versión):** límite de intentos de login, código y restablecimiento; contraseñas temporales con `secrets` y cambio forzado; `bridge/login`; actualizar Pillow, pypdf y cryptography; arranque en base vacía.

**Norma 5:** no aplica (sin variables obligatorias ni tablas nuevas; `COOKIE_SECURE=0` es opcional y solo para desarrollo local sin HTTPS).

## 2026-10-21 — [Control Pedidos] V.º B.º desde Activo Operacional: estado de firma y correo de Dirección (v12.33.33)

**Petición de Víctor:**
- «Si al enviar a Vº Bº se cambiara el ESTADO en control pedidos a PENDIENTE FIRMA DIRECCION HOTEL, se incluye la firma y se incluyen los PDF asociados a la firma pendiente.»
- «El correo de la dirección de los hoteles se encuentra en el apartado departamentos, cada uno en su hotel.»

**Cambios:**
- **`api_externo_ao_visto_bueno()`** acepta `cambiar_estado` (por defecto, sí).
  - Si el pedido está en `_AO_VB_ESTADOS_PREVIOS` (PENDIENTE COTIZACIÓN, PENDIENTE FIRMA DIRECCION COMPRAS), pasa a `_AO_VB_ESTADO_FIRMA` (PENDIENTE DE FIRMA DIRECCION HOTEL) en la misma transacción en que se ponen la fecha y los PDF `vb_eml`, que es lo que exige `_faltan_datos_envio_firma()`.
  - La fila de `historial_estados` recoge el cambio con la nota.
  - Después se llama a `_notificar_cambio_estado()`, como en un cambio a mano; si falla, solo se registra en el log.
  - Respuesta con `estado_antes`, `estado`, `estado_cambiado` y `estado_motivo` (cuando no se cambia porque el pedido ya va más adelante).
- **Nueva ruta `api_externo_ao_departamentos_hotel()`** → `GET /api/externo/activo-operacional/departamentos-hotel?hotel=<código>`.
  - Firma HMAC con cuerpo vacío, como el resto de GET del puente.
  - Lee `departamento_hotel_email` del hotel.
  - Devuelve `departamentos: [{nombre, emails}]` y `direccion` (los de la fila DIRECCION, sin tildes ni mayúsculas en la comparación).

**Verificación:** prueba de punta a punta desde Activo Operacional (`test/vistoBueno.test.mjs`) contra este Flask en local:
- sin fila DIRECCION en GY, Activo Operacional lo avisa; con ella, la usa;
- el pedido pasa de PENDIENTE COTIZACIÓN a PENDIENTE DE FIRMA DIRECCION HOTEL;
- al reenviar ya no cambia;
- en ENVIADO AL PROVEEDOR no se toca y se explica;
- hotel inexistente → 404 y firma incorrecta → 401.

**Norma 5:** no aplica (sin variables ni tablas nuevas).

## 2026-10-21 — [Control Pedidos] Envío a V.º B.º de Dirección desde Activo Operacional (v12.33.32)

**Petición de Víctor:** desde la comparativa de presupuestos de Activo Operacional, «enviar presupuestos para visto bueno de dirección» con un documento por proveedor; en Control de Pedidos, que quede la «Fecha de envío para V.º B.º» con los documentos adjuntos.

**Cambios:**
- Nueva ruta `api_externo_ao_visto_bueno()` → `POST /api/externo/activo-operacional/pedidos/visto-bueno`.
  - Comprueba la firma (`_dali_bridge_firma_valida`), `ref`, `fecha` y los PDF (hasta 30, cada uno ≤ `MAX_BYTES_DOCUMENTO`).
  - Busca el pedido por `ref_activo_operacional` (404 si no existe).
  - Pone `fecha_envio_visto_bueno` y `modificado_por`; inserta cada PDF en `pedido_adjuntos` con tipo `vb_eml` (`es_correo` falso).
  - Añade una fila en `historial_estados` con el mismo estado y la nota recibida. No cambia el estado.

**Verificación:** prueba de punta a punta desde Activo Operacional (`test/vistoBueno.test.mjs`) contra este Flask en local: fecha de hoy, los 2 PDF en el apartado «Envío para Vº Bº / firma», nota en el historial y estado sin tocar; pedido inexistente → 404; firma incorrecta → 401.

**Norma 5:** no aplica (sin variables ni tablas nuevas; usa columnas y tipos de adjunto que ya existían).

## 2026-10-20 — [Control Pedidos] Enlace directo a la ficha de un proveedor (v12.33.31)

**Petición de Víctor:** «cuando se va a solicitar presupuesto, si el proveedor no tiene correo electrónico asignado, se deberá dar la opción de abrir la ficha del proveedor directamente para cumplimentar la info».

**Cambios:**
- `api_externo_dali_proveedores` añade `id` a cada proveedor (campo nuevo; Catálogo Asignaciones no lo lee).
- `get_proveedores` acepta `?id=<id>`.
- **Frontend:**
  - `_enlaceProveedorInit()` guarda `?proveedor=<id>` al cargar la página y limpia la URL;
  - `_abrirProveedorEnlace()`, después del login o al restaurar la sesión, va a Proveedores, trae ese proveedor (`/api/proveedores?id=`), lo mete en `_provCache` y abre `openProveedorModal()` con el aviso «Completa los contactos (correo) del proveedor y guarda».

**Verificación:**
- Con el cliente de pruebas de Flask:
  - el puente devuelve el `id`;
  - `?id=` devuelve solo ese proveedor.
- En el navegador: `/?proveedor=<id>` → login → código de verificación → se abre «Editar proveedor» con su nombre, sin errores.

**Norma 5:** no aplica (sin variables ni tablas nuevas).

## 2026-10-20 — [Control Pedidos] Pedidos desde Activo Operacional en PENDIENTE COTIZACIÓN (v12.33.30)

Petición de Víctor: «desde que el comprador pulsa en crear en control de pedido, pase el estado a tramitación en activo operacional y el nuevo que se crea en control-pedidos el estado deberá ser pendiente de cotización».

Cambio: `api_externo_ao_crear_pedido()` crea el pedido con el estado `PENDIENTE COTIZACIÓN` en vez del estado inicial por defecto. El historial y `enviar_emails_estado()` usan ese estado. Si el pedido se vincula a uno existente (`vincular_a`), su estado no se toca. Activo Operacional v1.10.3 pasa a la vez su propio pedido a «En trámite».

Verificación: cliente de pruebas de Flask y prueba de punta a punta desde Activo Operacional. El pedido nace en PENDIENTE COTIZACIÓN y el resto de comprobaciones de la v12.33.28/29 siguen OK.

Norma 5: no aplica (sin variables ni tablas nuevas).

## 2026-10-20 — [Control Pedidos] Aviso de posible pedido duplicado al dar de alta (v12.33.29)

**Petición de Víctor:** «para evitar duplicidades en control-pedidos, cuando se vaya a crear un nuevo pedido tanto manual como automático, al introducir hotel y departamento, la aplicación debe verificar que no exista ningún pedido abierto con esta configuración y sin número de pedido aún adjudicado. Si existe, preguntar al usuario que compruebe que no es el mismo inicio de pedido nuevamente».

**Backend:**
- `_pedidos_abiertos_sin_numero(hotel_id, departamento_id)` busca los pedidos que cumplen todo esto (como mucho 20, los más recientes primero):
  - mismo hotel y departamento;
  - `pedido_num` vacío;
  - estado distinto de ENTREGADO, CANCELADO y DENEGADO POR DIRECCION GENERAL.
- Endpoint nuevo `GET /api/pedidos/abiertos-sin-numero`, que usa el formulario.
- `create_pedido()` devuelve 409 con `requiere_confirmacion`, `tipo: "posible_duplicado"` y la lista, salvo que llegue `confirmar_duplicado`. `api()` del frontend ya trata ese 409 como respuesta normal, así que no hace falta tocar nada más para que pase.
- `api_externo_ao_crear_pedido()`, con la misma comprobación y dos salidas:
  - `confirmar_duplicado` crea el pedido igualmente;
  - `vincular_a=<id de la lista>` enlaza ese pedido: pone `ref_activo_operacional`, adjunta el PDF como `solicitud_doc` y lo apunta en el historial. No crea otro pedido. Se niega si ese pedido ya está vinculado a otro del Activo Operacional.

**Frontend:**
- Aviso `#p-aviso-duplicados` en el modal al cambiar hotel o departamento, solo en altas.
- `_preguntarPosibleDuplicado()`, la pregunta en un modal propio, en `savePedido()` y `_spCrear()`. Si la respuesta es «es otro», se repite la petición con `confirmar_duplicado`.

**Verificación:**
- Cliente de pruebas de Flask:
  - el 1.º pedido GY·COCINA no pregunta;
  - el aviso lo encuentra;
  - el 2.º igual → 409;
  - confirmado → se crea;
  - otro departamento → no pregunta;
  - si los abiertos ya tienen Nº → no pregunta.
- Desde Activo Operacional:
  - 409;
  - vincular (referencia + PDF);
  - no se puede vincular a uno ya vinculado;
  - «es otro» → se crea.
- Navegador con la app levantada:
  - el aviso aparece al elegir GY + COCINA;
  - Guardar → la pregunta;
  - «Cancelar y revisarlo» no crea nada;
  - «Es otro pedido distinto» crea y abre el pedido;
  - con PISOS no hay aviso.

**Encontrado de paso** (sin tocar): en una base de datos vacía, `_auto_migrate()` hace `ALTER TABLE emails_sistema_pendientes` antes del `CREATE TABLE` de esa tabla y se detiene. No afecta a producción, donde la tabla ya existe; solo a una instalación nueva desde cero.

**Norma 5:** sin variables ni tablas nuevas. `GUIA_DESPLIEGUE.md`, `PENDIENTES.md` e `INSTRUCCIONES_RESTAURACION.md` no aplican.

## 2026-10-20 — [Control Pedidos] Pedidos iniciados desde Activo Operacional (v12.33.28)

**Petición de Víctor:** «una vez recibida la propuesta de pedido, el comprador/administrador deberá en caso de comenzar el proceso, añadir nuevo pedido a la aplicación control de pedidos, con la fecha de la solicitud y acceso al PDF del pedido en el apartado de solicitud, debería existir un botón que antes incluso de solicitar los presupuestos indique el comienzo y creación del pedido, se cumplimentan los campos hotel, departamento, fecha solicitud y se agrega el acceso al pdf del pedido en este punto, todo esto automáticamente».

**Cambio:** endpoint nuevo `POST /api/externo/activo-operacional/pedidos` (`api_externo_ao_crear_pedido`). Usa la firma HMAC de `_dali_bridge_firma_valida` sobre el cuerpo crudo.

Recibe:
- `ref` (AO-<nº>) y el nº del pedido;
- el código del hotel y el nombre del departamento;
- `fecha_solicitud` (la del envío del hotel);
- observaciones;
- el PDF en base64;
- el email y el nombre de quien lo inicia.

Hace lo mismo que `create_pedido()`:
- `_next_norden`, el estado inicial por defecto e `historial_estados` con la nota «Pedido creado desde Activo Operacional (pedido X)»;
- `enviar_emails_estado()`, es decir, los mismos correos internos que al crear un pedido;
- el PDF va a `pedido_adjuntos` con tipo `solicitud_doc`: el apartado de Fecha solicitud, «Solicitud del hotel»;
- «Creado por» es el usuario con ese email o email2; si no hay ninguno, solo el nombre.

Validaciones:
- el hotel tiene que existir y estar activo;
- el departamento se busca por nombre normalizado (`_normalizar_texto_generico`), así que «Temáticos» = TEMATICOS y «Restaurante & Bares» = RESTAURANTE & BARES; si no existe, devuelve 422 con instrucciones (crearlo en Administración → Departamentos);
- el PDF tiene que empezar por %PDF y no pasar de `MAX_BYTES_DOCUMENTO`.

**Idempotencia:** columna `pedidos.ref_activo_operacional` con índice único parcial (`_auto_migrate` y models.py). Repetir la llamada, aunque sea a la vez (UniqueViolation), devuelve el pedido existente con `ya_existia: true`.

**Verificación** con el cliente de pruebas de Flask y con la app levantada (Activo Operacional → este Flask, de punta a punta):
- firma mala → 401;
- se crea el pedido con GY · COCINA · fecha de solicitud · estado inicial;
- «Creado por» sale del usuario con ese email;
- el PDF real del pedido (21 KB) queda en solicitud_doc;
- el historial lo registra;
- repetir la llamada no duplica;
- TEMÁTICOS inexistente → 422 legible;
- «Restaurante & Bares» casa con su departamento;
- un PDF no válido → 400.

**Norma 5:**
- `GUIA_DESPLIEGUE.md`: sin variables nuevas (usa `DALI_SSO_SECRET`);
- `INSTRUCCIONES_RESTAURACION.md`: la columna nueva se crea sola al arrancar;
- `PENDIENTES.md`: no aplica.

## 2026-10-19 — [Control Pedidos] Contactos de proveedor por hotel para Activo Operacional (v12.33.27)

Pregunta de Víctor: «en control pedidos, ya se indican las cuentas de correo de cada proveedor por hotel, ¿se utiliza esto?». No: `GET /api/externo/dali-sap/proveedores` quitaba de cada contacto sus hoteles (`proveedor_contacto_hoteles`).

Cambio: cada contacto del endpoint lleva `hoteles` (códigos de hotel, todos los hoteles incluido el de pruebas; lista vacía = contacto general). Activo Operacional v1.7.1 elige con eso los destinatarios de las solicitudes de presupuesto con la misma regla que `_get_proveedor_emails_principales()`: los principales de ese hotel; si no hay ninguno, los principales sin hotel asignado. Campo nuevo y opcional: Catálogo Asignaciones no lo lee y sigue igual.

Verificación: probado con el cliente de pruebas de Flask contra la base de datos local: un proveedor con un contacto principal de GY, uno principal general y uno no principal devuelve `hoteles` = `['GY']`, `[]` y `[]`. Firma igual que antes.

Norma 5: `GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md`: no aplica (sin variables ni tablas nuevas); `docs/hallazgo-seguridad-princess.md`: no existe en este repo.

## 2026-10-18 — [Control Pedidos] Compradores por hotel para Activo Operacional (v12.33.26)

Petición de Víctor: «en mi aplicación control pedidos, los compradores tienen los hoteles seleccionados, ¿podríamos utilizar esta configuración? la idea es que si se cambia en control pedido la asignación de los compradores, también se cambie en [Activo Operacional], los correos se envían a los compradores asignados, pero la visualización de pedidos, al igual que pasa en catálogo de asignaciones, puede ser visualizada por todos los compradores y administradores».

Cambio: endpoint nuevo `GET /api/externo/dali-sap/compradores-hoteles` (servidor a servidor, misma firma HMAC con `DALI_SSO_SECRET` que el resto del puente con DALI). Devuelve cada hotel activo con su(s) comprador(es) de `usuario_comprador_hoteles` (rol compras o admin, activos, con email): nombre, email, email2 y móvil. Mismo criterio que `_get_todos_usuarios_hotel()`. Activo Operacional lo consulta en vivo al pasar cada pedido para avisar por correo al comprador del hotel, así que cambiar la asignación aquí se aplica al pedido siguiente. No cambia nada de lo existente.

Verificación: probado con el cliente de pruebas de Flask contra una base de datos local creada con `init_db.py`: sin firma → 401, firma mala → 401, firma buena → hoteles con su comprador (incluido un admin con hotel asignado y el email2), un comprador inactivo no sale, hoteles sin comprador con lista vacía.

Norma 5: `GUIA_DESPLIEGUE.md` actualizado (la fila de `DALI_SSO_SECRET` menciona Activo Operacional); `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md`: no aplica; `docs/hallazgo-seguridad-princess.md`: no existe en este repo.

---

## 2026-10-13 — [Control Pedidos] Manual de usuario del rol COMPRADOR (v12.33.25)

Petición de Víctor: manual del rol comprador igual que los del rol hotel (alcance completo, PDF + Word). Solo documentación: `docs/Manual_Usuario_COMPRADOR_Control_Pedidos.pdf` y `.docx` (15 capítulos con capturas numeradas hechas sobre datos de demostración, no reales). Contenido contrastado con el código: un comprador ve los pedidos de todos los hoteles (los hoteles asignados determinan a quién llegan los avisos); aprobar/denegar un expediente de techo está abierto al comprador y al aprobar el pedido se envía solo al proveedor; la nota solo es obligatoria al reabrir un CANCELADO o al denegar; ENTREGADO no queda en solo lectura para Compras. Cambio de código: solo la insignia `V 12.33.25` en `templates/index.html`.

---

## 2026-10-13 — [Control Pedidos] Administrador con hoteles asignados (v12.33.24)

Petición de Víctor: que un admin pueda tener hoteles asignados, sin obligación. Decisión (confirmada con él): el admin con hoteles actúa como comprador de ellos. `app.py`: las consultas que resuelven el comprador de un hotel (`_get_compradores_hotel`, `_get_todos_usuarios_hotel`, `/api/compradores-por-hotel`, comprobaciones de Integridad «hotel sin comprador» y duplicados, protecciones de huérfanos al reasignar/desactivar/eliminar) pasan de `rol='compras'` a `rol IN ('compras','admin')` — seguro porque un admin solo aparece en `usuario_comprador_hoteles` si se le han asignado hoteles; `_validar_cambio_activo` y `delete_usuario` aplican la protección también a admins; `/api/admin/config-avisos` devuelve `es_comprador`. `templates/index.html`: bloque de hoteles de compras visible para admin (opcional, con nota), guardado y columna Hoteles de la tabla, y pestaña «Compradores y Hoteles» de Config. Avisos con los admins que tengan hoteles. Sin hoteles asignados, el comportamiento del admin no cambia (sigue viendo todo; no se cuenta como «comprador sin hoteles»). Probado con Postgres real, API y Playwright. Documentos de norma 5 revisados: no aplica.


---

## 2026-10-13 — [Control Pedidos] Usuarios: trazabilidad de conexiones y activar/desactivar (v12.33.23)

Petición de Víctor: saber cuándo se conectó cada usuario por última vez y desde dónde, y que el admin pueda siempre activar/desactivar un usuario (ya existía algo equivalente en DALI: `conexiones_usuarios`, `TrazabilidadUsuarioModal`). Cambios: tabla `usuarios_trazabilidad` (en `_auto_migrate` y `models.py`) alimentada desde `_completar_login` (métodos `login`, `login_verificado`, `bridge`) con IP (`X-Forwarded-For`), país (`CF-IPCountry`) y dispositivo derivado del User-Agent; endpoint `GET /api/usuarios/<id>/trazabilidad`; `GET /api/usuarios` devuelve `ultimo_login` y último IP/dispositivo; `PUT /api/usuarios/<id>/activo` y la validación común `_validar_cambio_activo` (se elimina el bloqueo duro por hoteles huérfanos, que pasa a aviso con `forzar`; no autodesactivarse; debe quedar un admin activo); eventos «activado/desactivado» con el admin autor. `login_required`, `admin_required` y `/api/me` cortan la sesión de una cuenta desactivada (cache de 20 s, 1 worker); mensaje específico al intentar entrar con contraseña correcta. Interfaz: columna «Último acceso», botones 🔍 y Desactivar/Activar, modal de trazabilidad. Probado con Postgres real, API y Playwright. Documentos revisados (`GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md`, `docs/hallazgo-seguridad-princess.md`): no aplica, salvo que la tabla nueva se crea sola en el arranque.


---

## 2026-10-12 — [Control Pedidos] Pedido simplificado, Fase 3 y trazabilidad fuera de los correos al proveedor (v12.33.22)

Problema reportado por Víctor (captura de un correo de reclamación, pedido 16080 de La Palma Princess): en los pedidos creados automáticamente desde SAP, el campo Observaciones lleva una línea de trazabilidad interna («Alta automática · Carga automática SAP · fecha · Nº SAP … · Datos y artículos tomados de los listados de SAP…») y las plantillas de correo la mostraban al proveedor. Corrección en `app.py`: `_obs_para_proveedor` elimina las líneas que empiezan por «Alta automática ·» y `_pedido_para_proveedor` entrega una copia depurada; se aplica en `_email_template_enviado_proveedor`, `_email_template_entrega_parcial`, `_email_template_pendiente_cotizacion` y en el «motivo» de cancelación de `enviar_emails_estado`. Las observaciones escritas a mano se conservan; los correos internos (comprador/directores) mantienen la trazabilidad.

Fase 3 del pedido simplificado: `_extraer_datos_presupuesto_archivo` lee PDF, .docx (zip/XML, sin dependencias nuevas), .xlsx (openpyxl, ya en requirements) y .eml (asunto, cuerpo y adjuntos; fecha de cabecera como respaldo con confianza baja). `_pres_proveedor_sugerido` busca en el texto el nombre de un proveedor del catálogo (el más largo, solo si es único) o el dominio del remitente entre los correos de contacto. `simplificado_analizar` clasifica correos con presupuesto adjunto y Word/Excel por contenido. Nueva tabla `presupuesto_lecturas` (creada en `_auto_migrate` y en models.py) y endpoints `POST /api/pedidos/simplificado/lectura` y `GET /api/presupuestos/lecturas` (admin). `templates/index.html`: origen del documento, proveedor propuesto, aviso de proveedor distinto, registro de la lectura al crear y aviso de proveedor probable en el paso a paso.

Pruebas: Word, Excel, .eml con PDF adjunto y .eml con presupuesto en el cuerpo correctos; plantillas de correo comprobadas con una observación automática (no aparece) y con una manual añadida (se conserva).

---

## 2026-10-12 — [Control Pedidos] Pedido simplificado, Fase 2: lectura de presupuestos y fecha del presupuesto (v12.33.21)

Víctor envió 13 presupuestos reales (Casa Delfín, Pilsa, Mabecan, Ditenerife, Crisol, Dihova, Servicios Electrónicos, Lormacan, Vamac Sport —uno con texto y otro escaneado y girado—, TM Leader, Reverón y Aliseo —escaneado y firmado—). Formatos muy dispares: números sin etiqueta (justo antes de la fecha, o pegados a «Nº PROFORMA»), importes «1.234,56» y «1,234.56», cifras de totales pegadas («0,9713,89») y un proveedor con IVA mixto y sin base impresa.

Corrección/implementación (`app.py`): `_extraer_datos_presupuesto` (+ `_pres_*`): Nº por etiquetas habituales con respaldo «código antes de la fecha»; fecha tras «Fecha» ignorando validez/vencimiento/entrega; importe sin IGIC por **triple coherente base + impuesto = total** del propio documento (descartado si no cuadra con la cifra etiquetada como base) y, si no, por etiquetas (Base imponible, Importe neto, Subtotal…). Escaneados: OCR con Tesseract a 150 ppp con corrección de orientación (OSD), una sola pasada. Resultado: 13/13 correctos. Columna nueva `pedidos.fecha_presupuesto` (TEXT 'YYYY-MM-DD', como el resto de fechas; la primera prueba con DATE reproducía el problema de JSON de `_normalizar_fecha_entrega_especifica`). `create_pedido`/`update_pedido` la guardan; `upload_adjunto` (presupuesto_doc PDF) devuelve la propuesta sin escribirla; `simplificado_analizar` reutiliza una única lectura OCR para clasificar y leer.

`templates/index.html`: campo «Fecha del presupuesto» (ficha), autorrelleno de campos vacíos al adjuntar el presupuesto, y en el asistente simplificado bloque Presupuesto (Nº, fecha, importe editables, marca «compruebe»), techo de gasto con importe del presupuesto y aviso si no coincide con el total del PDF del pedido.

Limitaciones conocidas: presupuestos en Word/Excel/correo no se leen aún (Fase 3); el OCR puede equivocar una cifra (se avisa «compruebe»); la fecha del presupuesto aún no se incluye en exportaciones ni correos.

---

## 2026-10-12 — [Control Pedidos] Pedido simplificado, Fase 1: alta de pedido subiendo todos los archivos de una vez (v12.33.20)

Petición de Víctor: simplificar la creación manual de pedidos para no subir los archivos paso a paso. «Nuevo pedido» (solo comprador/admin) ofrece **Simplificado** o **Paso a paso** (sin cambios). Acordado con Víctor: fechas de solicitud y Vº Bº al inicio; todos los archivos de una vez; análisis sin escribir en BD; tabla editable de destino con «¿Dónde lo coloco?» solo para lo dudoso; con PDF oficial se dan por buenos hotel, departamento, proveedor y fecha de tramitación (= Fecha Pedido) y se pregunta la fecha de entrega, y el estado se elige en la ventana «Pedido cargado correctamente»; sin PDF se pregunta hotel → departamento y se propone estado según la documentación (cotización / firma de Dirección / Vº Bº DG si supera techo). Defaults de Fase 1: presupuesto sin Vº Bº → se pide fecha y documento de envío en la propia pantalla; techo con importe tecleado a mano.

Implementación: `app.py` — `simplificado_analizar` (clasifica PDF oficial reutilizando `_parsear_pdf_pedido_oficial`, presupuestos por palabras clave, correos por asunto, imágenes; máx. 12 archivos; OCR limitado a 2 PDF escaneados por análisis; detecta el pedido existente con `_detectar_pedido_num_duplicado`) y `simplificado_techo` (`_check_techo`, solo consulta). El alta es `POST /api/pedidos` + subida de cada archivo con su tipo por `/api/pedidos/<id>/adjuntos` (mismas validaciones del paso a paso); con PDF oficial el pedido nace en PENDIENTE COTIZACIÓN y se abre la ficha con la ventana de estado. `templates/index.html` — `nuevoPedido()`, asistente `_sp*`, estilos `.sp-*`. Sin migraciones.

Fase 2 (necesita presupuestos de ejemplo de los proveedores más frecuentes): nº de presupuesto y nueva fecha de presupuesto (columna + migración), importe → techo, comparación con el total del pedido. Fase 3: aprendizaje del formato por proveedor, fechas desde correos.

---

## 2026-10-11 — [Control Pedidos] Rol Hotel: se oculta el texto de «adjuntar PDF del pedido oficial» (v12.33.19)

Detectado al actualizar el manual del rol Hotel: el hotel no puede adjuntar el PDF del pedido pero veía sus instrucciones y el enlace «Ver ejemplo» (v12.33.18). Se oculta `#nota-pedido-doc` en la rama de rol Hotel, junto al botón. Comprobado con Playwright como usuario Hotel (el texto ya no aparece; el PDF adjunto sigue visible para consulta). Sin migraciones. Documentos de mantenimiento: no aplica. Manual del rol Hotel actualizado a esta versión.

---

## 2026-10-11 — [Control Pedidos] Imagen de ejemplo del PDF de albarán y de pedido antes de subirlo (v12.33.18)

Petición de Víctor: que cualquier usuario vea cuál es el documento exacto que se espera al subir un albarán (DALI «Compras» → Imprimir → PDF) o el PDF oficial del pedido. Se añaden dos imágenes de ejemplo (`static/ejemplos/`, generadas a partir de PDF reales con usuario y datos de contacto del proveedor tapados y los datos clave numerados) y la ventana `abrirAyudaPdf()` que se muestra antes del selector de archivo, con «No volver a mostrar» (localStorage, en try/catch) y enlaces «Ver ejemplo». Probado con Playwright: ventana del albarán y del pedido (imagen cargada, abre el selector con «Elegir el PDF…», sin ayuda tras marcar «No volver a mostrar», enlace «Ver ejemplo» solo informativo) y la subida del albarán sigue funcionando. Sin migraciones. Documentos de mantenimiento: no aplica. Pendiente opcional: añadir la imagen al manual del rol Hotel / comprador.

---

## 2026-10-11 — [Control Pedidos] Albaranes PDF: cantidades partidas en la celda leídas como 0 (v12.33.17)

Problema reportado por Víctor (pedido 00042523, albarán 81988): llegaban 1.008 copas y no se registraba ninguna, seguía figurando que faltaban 1.002; había que registrar las 1.008 e indicar el sobrante. Causa: la cantidad salía en dos líneas dentro de la celda del PDF («1.008,» / «0000»), no se convertía en número, valía 0 y la línea se ignoraba. Corrección: se quitan espacios/saltos de línea de cantidad, precio e importe al leer el albarán, y una cantidad ilegible rechaza el albarán con mensaje en lugar de ignorarse. Probado con el PDF real 81988 y Postgres real + Playwright (1.008 registradas, +6 de sobrante, 10 saleros pendientes, ENTREGA PARCIAL, guardado con detalle en BD); regresión de las pruebas anteriores sin cambios. Sin migraciones. Documentos de mantenimiento: no aplica.

---

## 2026-10-11 — [Control Pedidos] Completar las referencias de un albarán ya registrado sin ellas (v12.33.16)

Problema reportado por Víctor: el albarán 86886 del pedido 00015173 ya estaba guardado sin referencias y al volver a subir el PDF solo decía «ya registrado», sin dejar recargarlo. Corrección: `_entrada_sin_referencias()`; si la entrada está en este pedido pero sin detalle de referencias, el botón del pedido y la carga en lote la completan (sin duplicar la entrada y recalculando el estado); si ya tiene referencias o está en otro pedido, se mantiene el aviso de ya registrado / conflicto. Probado con Postgres real (botón y lote simulado/aplicado, segunda subida → ya registrado) y con Playwright (una sola fila, «1 ref. ✔», guardado con detalle en BD). Sin migraciones. Documentos de mantenimiento: no aplica.

---

## 2026-10-11 — [Control Pedidos] Albaranes PDF: referencias emparejadas por descripción cuando el código no coincide (v12.33.15)

Problema reportado por Víctor (pedido 00015173, albarán 86886): al subir el PDF se rellenaba la entrada pero las referencias no se registraban. Causa: el albarán trae el código interno de DALI (00010049) y el pedido lleva como código la referencia del proveedor (1900658); solo se comparaba el código. Corrección: `_emparejar_linea_albaran()` (código/ref. proveedor → misma descripción normalizada → descripción ≥ 90 % parecida con mismo precio ±0,01), usado en el botón del pedido, en la carga en lote y en la localización del pedido sin «Pedido/s»; las líneas emparejadas por descripción se avisan. Probado con el PDF real 86886 y Postgres real (descripción igual con otro caso/acentos, parecida con mismo precio, parecida con precio distinto → no empareja, sin coincidencia, lote simulado/aplicado, lote sin «Pedido/s» por proveedor) y con Playwright (botón «1 ref. ✔», ENTREGA PARCIAL, guardado y detalle en BD); regresión de las pruebas de v12.33.12–.14 sin cambios. Sin migraciones. Documentos de mantenimiento: no aplica.

---

## 2026-10-11 — [Control Pedidos] Carga de albaranes PDF en lote y ciclo completo desde el pedido (v12.33.14)

Petición de Víctor: desde «Confirmar albaranes sueltos» (admin) cargar varios albaranes a la vez, completando todo el ciclo (pedido, entrada, referencias, estado, historial, avisos, cruce con SAP); desde el pedido lo mismo para compras/hotel (admin en todos); un albarán ya registrado no se duplica y, si está en un pedido erróneo, se avisa para que el usuario decida. Nuevo `POST /api/albaranes/cargar-lote` (simula o aplica), `POST /api/pedidos/<id>/registrar-albaran-sap`, detección de albarán ya registrado (`_pedidos_con_albaran`) en el lote y en el botón del pedido, y nueva ventana de revisión/aplicación. Probado con el PDF real del albarán 87343 y Postgres real: simulación sin escribir, aplicación, re-subida (ya registrado), pedido completo (ENTREGADO), hotel equivocado, albarán en pedido erróneo, sin «Pedido/s» (único/ambiguo/conflicto), dos albaranes del mismo pedido en una carga y ficheros no PDF; y con Playwright (ventana de lote, botón del pedido, guardado y confirmación en el cruce con SAP). Sin migraciones. Documentos de mantenimiento: no aplica.

---

## 2026-10-11 — [Control Pedidos] Hoteles duplicados en el filtro de Pedidos (v12.33.13)

Hallazgo de Víctor: cada hotel salía dos veces en el desplegable de filtro de Pedidos. `loadMaestros()` añadía opciones a `f-hotel`/`f-estado`/`f-depto` sin vaciarlos, y se ejecuta de nuevo al volver a entrar sin recargar la página. Ahora se vacían antes de rellenarlos. Probado con Playwright (3 cargas seguidas, mismo número de opciones). Solo frontend; sin migraciones. Documentos de mantenimiento: no aplica.

---

## 2026-10-11 — [Control Pedidos] Subir el PDF de un albarán y rellenar la entrada solo (v12.33.12)

Petición de Víctor: botón para subir el PDF del albarán que la aplicación interprete y rellene Nº de entrada, fecha, base imponible y referencias; que verifique que corresponde al pedido (por «Pedido/s» o, si no lo trae, por las referencias) y marque ENTREGADO si completa el pedido o ENTREGA PARCIAL si no, manteniendo el modo manual. Nuevo endpoint de solo lectura `POST /api/pedidos/<id>/leer-albaran-pdf` (reutiliza el lector de «Confirmar un albarán suelto») y botón «📎 Subir albarán PDF» en la ficha: aplica el resultado sobre el formulario con el mismo tratamiento que una entrada manual (detalle de referencias, «Entrada final», avisos de faltantes/sobrantes y de diferencia de importe); no guarda hasta «Guardar». Probado con el PDF real del albarán 87343 y con Postgres real (pedido coincidente, pedido distinto, sin pedido en el PDF con y sin referencias incluidas, pedido completo y parcial). Documentos revisados (`GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md`): no aplica; sin migraciones.

---

## 2026-10-10 — [Control Pedidos] Los pedidos eliminados no se recrean con las altas automáticas (v12.33.11)

Petición de Víctor: la carga automática de listados SAP volvía a dar de alta pedidos que ya se habían eliminado (ej. 00041455). Ahora `pedidos_eliminados` guarda también `hotel_id` (rellenado en los registros antiguos), el detector `_pedidos_sap_no_registrados()` excluye los eliminados del hotel, `_crear_pedidos_sap_lote()` los omite con el motivo y la carga unificada avisa de cuáles se han saltado. Alta manual e importación Excel sin cambios. Archivos: `app.py`, `templates/index.html` (solo insignia), `CHANGELOG.md`, este historial, `README.md`. Revisado: `GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md`, `docs/hallazgo-seguridad-princess.md` — no aplica.

---

## 2026-10-10 — [Control Pedidos] Ordenar «Referencias de la entrada» por columnas (v12.33.10)

Petición de Víctor: al pulsar el título de una columna de la ventana de referencias de una entrada se ordena (texto A→Z / Z→A, números mayor→menor / menor→mayor, ☑ marcadas primero). Solo reordena las filas en pantalla, sin tocar cantidades ni lo guardado; vacíos («—») siempre al final y orden original a igualdad. Archivos: `templates/index.html`, `CHANGELOG.md`, este historial, `README.md`. Revisado: `GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md`, `docs/hallazgo-seguridad-princess.md` — no aplica.

---

## 2026-10-10 — [Control Pedidos] Silencio total de avisos durante la actualización de la base de datos (v12.33.09)

Petición de Víctor: la pausa del job diario no frenaba los avisos de cambio de estado (correo/Telegram/popup), que salían al instante durante las cargas masivas. Nueva casilla «SILENCIO TOTAL» (`silencio_total_avisos`, Parámetros de Alertas) que corta todos los canales en sus puntos únicos de salida y en el despacho de la cola, detiene los jobs de alertas, descarta al activarla lo ya encolado y muestra un aviso rojo fijo a los administradores. Excepciones: solicitudes de acceso, resúmenes enviados a mano, códigos/restablecimiento de contraseña y alertas del propio sistema (consumo, salud). Archivos: `app.py`, `templates/index.html`, `CHANGELOG.md`, este historial, `README.md`. Revisado: `GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md`, `docs/hallazgo-seguridad-princess.md` — no aplica.

---

## 2026-10-10 — [Control Pedidos] Departamento distinto al del PDF oficial: se pregunta cuál dejar (v12.33.08)

Pregunta «PDF o indicado a mano» al subir el PDF y al enviar al proveedor; columna `departamento_pdf_aceptado_id` y endpoint `/api/pedidos/<id>/departamento-pdf`; la validación del backend respeta la decisión. Detalle y pruebas en `CHANGELOG.md` (v12.33.08). Documentos revisados: `GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md` — no aplica (la columna se crea sola al arrancar).

---

## 2026-10-09 — [Control Pedidos] Candado anti-duplicados de Nº de pedido en la base de datos (v12.33.07)

Índice único (hotel, Nº de pedido normalizado) creado al arrancar si no hay duplicados; comprobación previa en la creación automática y en la importación Excel; manejador global 409. Detalle y pruebas en `CHANGELOG.md` (v12.33.07). Documentos revisados: `GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md` — no aplica (no cambia despliegue ni restauración; el índice se crea solo).

---

## 2026-10-09 — [Control Pedidos] Departamento de los pedidos automáticos desde SAP (v12.33.06)

- **Corrección**: `_completar_departamentos_sap_hotel` asigna el departamento (código del listado o de las líneas del detallado) a los pedidos automáticos que lo tengan vacío; se llama en alta, carga, regularización y apertura; avisos de lo que quede sin departamento.

---

## 2026-10-09 — [Control Pedidos] Corrección datetime/float en tareas de carga SAP (v12.33.05)

- **Corrección**: `regularizar_sap` guardaba `creado_en` como `datetime`; ahora `time.time()` y purga de tareas antiguas, como el resto de cargas.

---

## 2026-10-09 — [Control Pedidos] Regularizar con lo ya guardado en la base de datos, sin PDF (v12.33.04)

- **Novedad**: `POST /api/sap/regularizar` + botón en «Cargar listados SAP»; `_cargar_listados_sap_logica` admite `archivos=[]`; `_cruce_lineas_sap_hotel(solo_detalle=True)` y `_aplicar_cruce_lineas_pedido(solo_detalle=True)` completan el detalle de entradas de pedidos ya registrados; relleno de líneas al abrir un pedido antiguo.

---

## 2026-10-09 — [Control Pedidos] Líneas de SAP en los pedidos creados solos; PDF oficial opcional (v12.33.03)

- **Novedad**: `_volcar_lineas_sap_hotel` copia a `pedido_lineas` (origen='sap') las líneas del listado detallado en pedidos sin PDF; panel de líneas y nota «PDF opcional» en la ficha; `_validar_pedido_envio_proveedor` y `savePedido` no exigen el PDF a pedidos creados por «Carga automática SAP».

---

## 2026-10-09 — [Control Pedidos] Avisos de error del formulario de pedidos: persistentes y con detalle (v12.33.02)

- **Novedad**: `showFormAlert` se mantiene hasta pulsar una tecla / clic (salvo ✅ éxito o `persistente:false`); `_detalleGuardadoPedido` añade operación, hotel, estado, proveedor, importe, hora y error técnico al fallar `savePedido`. Solo front.

---

## 2026-10-09 — [Control Pedidos] Alertas: tiempo contado desde la fecha de entrega cuando existe (v12.33.01)

- **Corrección**: `_clasificar_alertas` expone `por_plazo` / `dias_exceso` y ordena por retraso sobre la fecha de entrega; la UI (Alertas, impresión, Dashboard) muestra «N días de retraso», «Vence hoy» o «Faltan N días» (`_alertaTiempo`) en vez de los días desde tramitación. La lógica de cuándo avisar no cambia.

---

## 2026-10-09 — [Control Pedidos] Trazabilidad de lo automático al estilo SAP (v12.33.00)

- **Novedad**: autor único «Carga automática SAP» (`_AUTOR_SAP_AUTO`) para altas y cambios de la carga de listados, con renombrado de los autores antiguos al arrancar; observación de alta automática en formato de trazabilidad (`_obs_alta_automatica_sap`, con migración de las antiguas); bloque «Trazabilidad» en Editar pedido (`_renderTrazabilidadPedido`) con autor y fecha de creación y de última modificación en formato SAP.

---

## 2026-10-09 — [Control Pedidos] Corrección «tuple index out of range» en Cargar listados SAP + errores concretos y persistentes (v12.32.99)

- **Corrección**: `%` sin escapar (`c % 2`) en la consulta de albaranes duplicados de `_cargar_listados_sap_logica` → `%%`; la comprobación pasa a ser opcional (no detiene la carga).
- **Novedad**: error de la carga con paso, tipo y función/línea (`_csl_paso`); caja roja en el modal y `toast(…, 0)` persistente hasta pulsar una tecla.

---

## 2026-10-09 — [Control Pedidos] Contador de tiempo en «Cargar listados SAP» (v12.32.98)

- **Novedad**: contador `mm:ss` junto al spinner de la carga (`_cslTimerStart`/`_cslTimerStop`, basado en `Date.now()`). Solo front (`templates/index.html`).

---

## 2026-10-09 — [Control Pedidos] Carga única de listados SAP con cruce por líneas (v12.32.97)

- **Petición**: simplificar la carga de listados (Comparar, Departamentos y líneas, Importar albaranes, Sugerencias) y que al cargar se actualicen solos estado, nº de albarán, fecha y base imponible, y se creen los pedidos de proveedores «Sujeto a seguimiento».
- **Corrección/novedad**: botón «Cargar listados SAP» (`/api/sap/cargar-listados`), detección del tipo de PDF por contenido, lector del listado de albaranes resumido (`sap_albaranes_cab`), cruce por líneas `_cruce_lineas_sap_hotel` y aplicación segura `_aplicar_cruce_lineas_pedido`; resto en «Para revisar» (ver CHANGELOG v12.32.97).

## 2026-10-09 — [Control Pedidos] Material recibido en exceso en correos y listados de pendientes (v12.32.96)

- **Origen**: Víctor: cuando llega más cantidad de la pedida (pedido 16134, +10/+5) debe constar en la reclamación al proveedor, en los correos internos y en los listados de faltantes, como sobrante / material entregado en exceso.
- **Hallazgo**: el cálculo solo contemplaba lo pendiente; las líneas con recibido > pedido se ignoraban.
- **Corrección**: `sobrantes` en `_datos_pendientes` y `_calcular_faltantes_pedido`; bloque «Material recibido en exceso» en correo a proveedor, internos (parcial y entregado) y en el listado/PDF de pendientes, con filtro `solo_exceso` (ver CHANGELOG v12.32.96).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL de migración; resto: no aplica.
- **Pendiente / ideas**: opción de registrar la decisión sobre el exceso (devolución / abono / quedárselo) y exportar a Excel.

---

## 2026-10-09 — [Control Pedidos] Líneas con el mismo código en un pedido: cada una por separado (v12.32.95)

- **Origen**: Víctor: en el listado de pendientes, el pedido 28289 mostraba una sola referencia («DUNI», 6 uds.) en vez de las tres líneas del PDF; las referencias sin precio no salían como faltantes.
- **Hallazgo**: el proveedor usa el mismo código en todas sus líneas y la app agrupaba por código (4+1+1 = 6).
- **Corrección**: `_claves_lineas()` (código, o `CODIGO#n` si se repite en el pedido) aplicada a pendientes, entregas por referencia, líneas del pedido, buscador y correos de reclamación (ver CHANGELOG v12.32.95).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL de migración; resto: no aplica.
- **Pendiente / ideas**: revisar si algún pedido existente con códigos repetidos tenía detalle de entregas guardado (se asigna a la primera línea del código).

---

## 2026-10-09 — [Control Pedidos] Buscar artículo: pedidos con entregas pendientes, listado y detallado en PDF (v12.32.94)

- **Origen**: Víctor: listar en pantalla y PDF los pedidos enviados al proveedor con entregas pendientes (totales o parciales) y poder imprimir el detalle de los faltantes de cada uno.
- **Hallazgo**: las referencias pendientes ya se calculaban para los correos de reclamación (`_datos_pendientes`), pero solo pedido a pedido y sin vista de conjunto.
- **Corrección**: endpoint `/api/pedidos/pendientes-entrega` con cálculo en bloque + modo nuevo en «Buscar artículo» con tabla desplegable e impresión (listado / detallado) — ver CHANGELOG v12.32.94.
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL; resto: no aplica.
- **Pendiente / ideas**: exportar a Excel; enviar este informe por correo a compras; sustituir el cálculo por el del Listado de Pedidos detallado de SAP cuando se automatice la entrega (ver conversación del 09/10).

---

## 2026-10-09 — [Control Pedidos] Ficha del pedido: tabla de líneas a todo el ancho (v12.32.93)

- **Origen**: Víctor: aprovechar el espacio libre a la derecha en la ficha y ocuparlo con el contenido del pedido.
- **Hallazgo**: la tabla de líneas estaba dentro de la columna izquierda (media anchura) y la derecha quedaba vacía bajo «Total Pedido».
- **Corrección**: tabla en fila propia a todo el ancho; «Nº Pedido» a la izquierda a doble altura con «Nº Presupuesto» y «Total Pedido» apilados a la derecha; rol hotel con «Nº Pedido» a fila completa (ver CHANGELOG v12.32.93).
- **Ficheros editados en este repo**: `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL; resto: no aplica.
- **Pendiente / ideas**: ensanchar el modal cuando el pedido tiene muchas líneas; comparar líneas del PDF con los listados SAP (ver conversación sobre automatización de entregas).

---

## 2026-10-08 — [Control Pedidos] Líneas del PDF oficial: cantidad y precio pegados (v12.32.92)

- **Origen**: Víctor: el PDF del pedido 16756 (Cube Root Cards) no leía las líneas (aviso de fiabilidad).
- **Hallazgo**: cantidad grande + precio corto salen sin hueco (`10.000,00000,26`) y el lector por posiciones no reconocía la palabra como número.
- **Corrección**: `_RE_NUM_ES_PEGADO` separa Cantidad y Precio antes de leer la fila; la comprobación de suma contra los importes del texto sigue siendo la garantía (ver CHANGELOG v12.32.92).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html` (badge), `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL; resto: no aplica.
- **Pendiente / ideas**: valorar guardar el precio exacto (Importe ÷ Cantidad) cuando el PDF lo imprime redondeado; reintento en bloque de PDF con 0 líneas.

---

## 2026-10-08 — [Control Pedidos] Alertas: pedidos con entrega vencida siempre visibles (v12.32.91)

- **Origen**: Víctor: el pedido 41152 (entrega prevista 25/09) no aparecía en Alertas; pidió que, vencido el plazo, la información quede siempre visible independientemente de que toque avisar.
- **Hallazgo**: la lista usaba `_alertas_plazo_entrega()`, que solo devuelve resultado los días de aviso (ciclo de 2 días tras el vencimiento); el resto de días el pedido vencido se ocultaba.
- **Corrección**: `_plazo_entrega_vencido()` + parámetro `solo_dias_de_aviso` en `_clasificar_alertas()`; pantalla, badge, dashboard y rol hotel muestran siempre los vencidos (urgente); el puente de popups y todos los avisos automáticos mantienen su ciclo (ver CHANGELOG v12.32.91).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html` (badge), `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL; resto: no aplica.
- **Pendiente / ideas**: mostrar en la fila el texto «vencido hace N días»; valorar el mismo criterio para el puente de popups si se prefiere.

---

## 2026-10-08 — [Control Pedidos] Techo de Gastos: apuntes pendientes de meses anteriores resolubles (v12.32.90)

- **Origen**: Víctor: el pedido 41699 (GY, ECUS SLEEP) se envió al proveedor el 28/09 sin cambiar el estado en la app; al intentarlo, el sistema exigía aceptar el techo de gastos, pero la pantalla solo mostraba octubre.
- **Hallazgo**: `techo_resumen` filtraba expedientes por el mes actual; `update_pedido` bloquea mientras haya un apunte `pendiente` de cualquier mes → apunte de septiembre invisible e irresoluble.
- **Corrección**: pendientes de cualquier mes visibles (con etiqueta de mes); al aprobar uno antiguo se puede marcar «ya enviado al proveedor» (no reenvía el correo al proveedor, imputa el consumo al mes del apunte y anota la regularización) (ver CHANGELOG v12.32.90).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL; resto: no aplica.
- **Pendiente / ideas**: valorar un aviso automático a Dirección General cuando un apunte lleva más de N días pendiente.

---

## 2026-10-08 — [Control Pedidos] Líneas del PDF oficial: códigos alfanuméricos (v12.32.89)

- **Origen**: Víctor: el PDF del pedido 41862 (Redican) no leía las líneas (aviso de fiabilidad).
- **Hallazgo**: `_RE_CODIGO_LINEA` exigía números de 8 (luego 7) cifras; Redican usa códigos como `4487B` o `39-0000010B`.
- **Corrección**: la regla acepta palabras de 3-20 caracteres alfanuméricos con `- / . _`; filas sin terna de importes pasan a ser descripción; la comprobación de suma contra los importes sigue siendo la garantía (ver CHANGELOG v12.32.89).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html` (badge), `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL; resto: no aplica.
- **Pendiente / ideas**: los PDF que quedaron sin líneas por este motivo se recuperan pedido a pedido con «Reintentar la lectura»; valorar un reintento en bloque para todos los que tengan PDF oficial y 0 líneas.

---

## 2026-10-08 — [Control Pedidos] Reclamación manual al proveedor firmada por quien la realiza (v12.32.88)

- **Origen**: Víctor (pedido 40907, GY): la reclamación salía firmada como «Vacante»; debe firmar quien la realiza, sea admin o usuario de hotel, tenga o no el hotel asignado.
- **Hallazgo**: `_build_alerta_email` usaba siempre el primer comprador del hotel (firma y Reply-To); sin comprador con email la reclamación manual no se podía preparar.
- **Corrección**: `_firmante_usuario_sesion()` + parámetro `firmante` (vista previa manual); Reply-To del envío manual = firmante; automáticas sin cambios (ver CHANGELOG v12.32.88).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL; resto: no aplica.
- **Pendiente / ideas**: revisar el puesto «Vacante» del hotel (a quién debe firmar la reclamación automática cuando el comprador asignado es un puesto vacante).

---

## 2026-10-08 — [Control Pedidos] Aviso interno de entrega parcial: enlace al pedido en la app y referencias pendientes (v12.32.87)

- **Origen**: Víctor: que el aviso interno a los departamentos por entrega parcial lleve el enlace al pedido y qué referencias y cantidades quedan pendientes.
- **Hallazgo**: el aviso ya tenía el botón de descarga del PDF y (v12.32.86) la tabla de pendientes solo con detalle completo y sin versión de texto; no existía ningún enlace que abriera un pedido en la app.
- **Corrección**: enlace `/?pedido=<id>` (captura en la página, apertura tras la sesión), tabla de pendientes también con detalle parcial y aviso (solo interno), y versión de texto; ver CHANGELOG v12.32.87.
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL; el enlace usa la variable `APP_URL` ya existente (debe apuntar a la URL real del servicio en Render).
- **Pendiente / ideas**: extender el enlace al resto de avisos internos; exportar a Excel los faltantes.

---

## 2026-10-08 — [Control Pedidos] Reclamación de entrega parcial con referencias y cantidades pendientes (v12.32.86)

- **Origen**: Víctor preguntó si la reclamación del pendiente al proveedor indica las referencias y cantidades que faltan (pedido con dos entradas parciales detalladas).
- **Hallazgo**: no; `_email_template_entrega_parcial` solo mostraba entradas e importes. El detalle por referencia (v12.32.82) ya estaba en `pedido_lineas_entregas`.
- **Corrección**: `_html_bloque_pendientes(pedido)` añade la tabla al correo de ENTREGA PARCIAL al proveedor (auto y manual) y al aviso interno; solo si todas las entradas tienen detalle (ver CHANGELOG v12.32.86).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html` (badge), `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL; resto: no aplica.
- **Pendiente / ideas**: exportar a Excel los faltantes; versión en texto plano de la tabla en el aviso interno.

---

## 2026-10-08 — [Control Pedidos] Ventana de referencias de la entrada: cantidad editable sin marcar la referencia (v12.32.85)

- **Origen**: Víctor: en la entrada parcial 101417 no podía cambiar 10 por 5 uds en la primera referencia.
- **Hallazgo**: el input de cantidad (`.mel-cant`) estaba `disabled` mientras la casilla no estuviera marcada (v12.32.82).
- **Corrección**: input siempre editable (salvo solo lectura); escribir una cantidad > 0 marca la referencia; desmarcar conserva el valor (ver CHANGELOG v12.32.85). Solo `templates/index.html`.
- **Ficheros editados en este repo**: `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL; resto: no aplica.
- **Pendiente / ideas**: ninguna nueva.

---

## 2026-10-08 — [Control Pedidos] Líneas del PDF oficial: códigos de artículo de 7 cifras (v12.32.84)

- **Origen**: Víctor adjuntó el PDF del pedido 41866 (Guayarmina, Dorta): Nº y Total bien, pero aviso de que las líneas no se podían leer con fiabilidad.
- **Hallazgo**: `_RE_CODIGO_LINEA` exigía 8 cifras exactas; el artículo `2060205` tiene 7 en el PDF, así que su línea se perdía y la comprobación cruzada con los importes (5 vs 4) descartaba todas.
- **Corrección**: la regla acepta 7 u 8 cifras (código guardado tal como se imprime). Reintentar la lectura en el pedido ya cargado. Ver CHANGELOG v12.32.84.
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL manual; resto: no aplica.
- **Pendiente / ideas**: la búsqueda de artículos distingue `2060205` de `02060205` si alguien escribe el código con un cero delante (valorar búsqueda tolerante a ceros iniciales).

---

## 2026-10-07 — [Control Pedidos] Revisión obligatoria del estado tras leer el PDF oficial y fecha + archivo en los estados de firma (v12.32.83)

- **Origen**: Víctor: al cargarse bien el PDF oficial, ventana que confirme la carga y obligue a revisar el estado antes de guardar (¿ENVIADO AL PROVEEDOR u otro?); si se marca pendiente de firma (Compras, Hotel o Dirección General), debe haber fecha y archivo en «enviado para firma», y lo mismo si el estado se cambia a mano.
- **Hallazgo**: la sección «enviado para firma» es «Fecha de envío para Vº Bº» (`fecha_envio_visto_bueno`) + adjuntos `vb_eml`; hasta ahora no era obligatoria para ningún estado. Nuevo problema detectado de paso: los ZIP de v12.32.81 y v12.32.82 llevaban `README.md` vacío (0 bytes).
- **Corrección**: ventana bloqueante (no usa `.modal-overlay`, para que Escape/clic fuera no la cierren) con elección obligatoria de estado; ventana «Envío para firma» que pide y sube fecha + archivo; comprobación en `savePedido`; validación 422 en `update_pedido` solo al cambiar de estado; README restaurado desde v12.32.80 (ver CHANGELOG v12.32.83).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md` (restaurado), `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL manual; resto de documentos de mantenimiento: no aplica.
- **Pendiente / ideas**: copiar al comprador responsable en los correos cuando firma otra persona; mostrar lo pendiente en el correo de entrega parcial; exportar a Excel los faltantes.

---

## 2026-10-07 — [Control Pedidos] Detalle opcional de referencias entregadas por entrada y dónde está la diferencia de importe (v12.32.82)

- **Origen**: Víctor: poder marcar, de forma opcional, las referencias y unidades entregadas en una entrada parcial (confirmando en pantalla y cambiando la cantidad) para ajustar y diagnosticar faltantes; y, en la entrega total con importe distinto del pedido, poder indicar dónde está la diferencia.
- **Hallazgo**: las entradas (`entrada_albaran_num`) solo guardan Nº, fecha e importe; desde v12.32.75 el pedido tiene líneas (`pedido_lineas`) sobre las que apoyarlo.
- **Corrección**: tabla `pedido_lineas_entregas` (por pedido + albarán + código), `GET /api/pedidos/<id>/entregas-lineas`, clave `entregas_lineas` en `PUT /api/pedidos/<id>` (misma transacción que el resto del formulario), botón 📋 Referencias por entrada, aviso/ventana de diferencia con comparación de importes (no hotel), columnas Entreg./Pend. en panel de líneas y buscador (ver CHANGELOG v12.32.82).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL manual (tabla por `_auto_migrate`); resto de documentos de mantenimiento: no aplica.
- **Pendiente / ideas**: mostrar lo pendiente en el correo de entrega parcial; exportar a Excel los faltantes.

---

## 2026-10-07 — [Control Pedidos] OCR de pedidos escaneados: motivo del rechazo visible y respaldo de idioma (v12.32.81)

- **Origen**: Víctor, captura con el error de "16885.pdf" tras entregar la v12.32.80.
- **Hallazgo**: en pruebas se lee bien; sin detalle en el mensaje no se puede saber si es versión sin desplegar o diferencia del OCR del servidor.
- **Corrección**: detalle técnico del OCR en el error y en el log; respaldo a inglés si falla `spa` (ver CHANGELOG v12.32.81).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html` (badge), `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL; no aplica.

---

## 2026-10-07 — [Control Pedidos] PDF de pedido escaneado/firmado (16886): OCR por consenso + líneas verificadas (v12.32.80)

- **Origen**: Víctor, captura del error al subir el 16886 firmado (+ PDFs 16885, 16886 y 16886 original).
- **Hallazgo**: una sola pasada de OCR: Nº de pedido mal leído (16836) y totales sumados de líneas mal reconocidas (16885 → 1,07 €) — rechazo o dato equivocado sin aviso.
- **Corrección**: OCR en grises con hasta 3 pasadas; Nº y Total impreso por coincidencia entre pasadas (sin mayoría → rechazo); líneas reconstruidas con cantidad × precio = importe y aceptadas solo si suman el Total impreso; columna `pedido_adjuntos.lineas_ocr` + avisos en pantalla; lotes de lectura masiva de 4 (ver CHANGELOG v12.32.80).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL manual (columna nueva por `_auto_migrate`). Tesseract + paquete `spa` ya estaban en el Dockerfile.
- **Pendiente / ideas**: mejorar la lectura de descripciones/referencias de escaneados con detección de la cuadrícula de la tabla.

---

## 2026-10-07 — [Control Pedidos] Correo al proveedor por cambio de estado firmado por quien gestiona el pedido (v12.32.79)

- **Origen**: Víctor: los correos de cambio de estado siempre salían firmados por el comprador responsable; si gestiona otro comprador o un administrador deben salir firmados por quien hace la gestión, para trazabilidad.
- **Hallazgo**: `enviar_emails_estado` usaba `compradores[0]` del hotel como firma y Reply-To del correo al proveedor (único correo de cambio de estado con firma de comprador; el interno ya incluye "Realizado por").
- **Corrección**: `_resolver_firmante_cambio_estado` — firma/Reply-To = usuario que hace el cambio manual si es comprador/admin activo con email; si no (automático, rol hotel, sin email) el comprador responsable. Los recordatorios automáticos a proveedores no cambian (ver CHANGELOG v12.32.79).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html` (badge), `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables ni SQL; no aplica.
- **Pendiente / ideas**: si se quiere, copiar al comprador responsable cuando firme otra persona.

---

## 2026-10-07 — [Control Pedidos] Total Pedido: las etiquetas aproximado/real se veían a la vez (v12.32.78)

- **Origen**: Víctor, captura del pedido 41827 PILSA: "sale tanto aproximado como real ¿por qué?".
- **Hallazgo**: `display:inline-block` en línea anulaba el atributo `hidden` de ambas etiquetas; "≈ APROXIMADO" estaba siempre visible desde antes de v12.32.77 (el valor del total sí era correcto).
- **Corrección**: regla CSS que respeta `hidden` en las dos etiquetas (ver CHANGELOG v12.32.78).
- **Ficheros editados en este repo**: `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin cambios de backend, variables ni SQL; no aplica.

---

## 2026-10-07 — [Control Pedidos] Total Pedido del PDF oficial: "REAL · SIN IGIC" en lugar de "≈ aproximado" (v12.32.77)

- **Origen**: Víctor: "detalle, si la lectura es del pedido real, ya el total no es aproximado, es real sin igic" (captura con 9196,44 € marcado ≈ APROXIMADO).
- **Hallazgo**: la marca `total_pedido_aproximado` solo se limpiaba al subir el PDF o al comparar el listado resumido; con el PDF ya cargado (o líneas leídas después, v12.32.75) quedaba visible aunque el total fuera el del PDF.
- **Corrección**: `get_lineas_pedido` fija total real (suma de líneas = base sin IGIC) y limpia la marca cuando hay PDF oficial con líneas cuadradas; etiqueta verde "✔ REAL · SIN IGIC" en el formulario (ver CHANGELOG v12.32.77).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables nuevas ni SQL manual; resto de documentos de mantenimiento: no aplica.

---

## 2026-10-07 — [Control Pedidos] Buscador de artículos en pedidos: hotel + referencia → nº pedido, cantidad y estado (v12.32.76)

- **Origen**: Víctor: "seria interezante un buscador en el que podamos buscar por hotel y referencia, nos indique nuemero de pedido, cantidad y estado".
- **Hallazgo**: con las líneas guardadas desde v12.32.75 (`pedido_lineas`) el buscador es una consulta directa; los pedidos con PDF anterior a esa versión no tienen líneas hasta que se abren o se lanza la lectura masiva.
- **Corrección**: `GET /api/pedidos/lineas/buscar` + `POST /api/pedidos/lineas/leer-pendientes` (admin, lotes de 10) + vista "🔎 Buscar artículo" (ver CHANGELOG v12.32.76). Rol hotel acotado a sus hoteles y sin precios; hotel `PR` oculto a quien no corresponde; límite 300 filas con aviso; aviso de cobertura (pedidos con PDF sin líneas leídas).
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables de entorno nuevas ni SQL manual; revisados `GUIA_DESPLIEGUE.md`, `PENDIENTES.md`, `INSTRUCCIONES_RESTAURACION.md`: no aplica.
- **Pendiente / ideas**: contrastar cantidades pedidas con las recibidas; exportar resultados a Excel.

---

## 2026-10-07 — [Control Pedidos] PDF de pedido oficial: se leen y guardan las líneas (referencias, cantidades, precios) (v12.32.75)

- **Origen**: Víctor: "cuando se carga un pedido PDF, el sistema deberá leer el contenido del pedido, deberemos saber siempre referencias, cantidades etc; actualmente solo lee nombre proveedor almacén número pedido etc".
- **Hallazgo**: las líneas de artículo solo se leían para sumar su importe (Total Pedido) y se descartaban; `pypdf` desordena las columnas y pega la referencia del proveedor al importe ("298,801000664"), por lo que no es válido para extraerlas. Con `pdfplumber` (posición real de cada palabra) la tabla sale limpia: la línea con el código y los números va en el centro y su descripción se reparte en 1-4 líneas arriba y abajo, así que cada línea de solo texto se asigna al artículo más cercano en vertical.
- **Corrección**: lector de líneas + tabla `pedido_lineas` + endpoint `GET /api/pedidos/<id>/lineas` + panel en el formulario del pedido (ver CHANGELOG v12.32.75). Salvaguardas: las líneas solo se guardan si sus importes coinciden con los del lector antiguo; PDF escaneado (OCR) sin líneas; lectura retroactiva perezosa para pedidos ya cargados; rol hotel sin precios.
- **Ficheros editados en este repo**: `app.py`, `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin variables de entorno nuevas ni SQL manual (la tabla se crea sola al arrancar). `pdfplumber` ya estaba en `requirements.txt`.
- **Pendiente / ideas**: buscar un artículo por código o referencia en todos los pedidos; contrastar cantidades con las entradas de mercancía.

---

## 2026-10-07 — [Control Pedidos] Excel de proveedores: código DALI, hoteles de cada contacto, servicio por hotel y rutómetro (v12.32.74)

- **Origen**: Víctor: "en control de pedidos, ficha proveedores, este es el excel que exporta actualmente, necesito incluir columna código DALI y también rutómetro, se debe poder identificar también los correos electrónicos por hoteles según esté configurada la ficha".
- **Hallazgo**: el Excel (`exportar_proveedores`) también sirve de plantilla de importación, y `_parse_excel_proveedores` lee por NOMBRE de cabecera, por lo que se pueden añadir columnas sin romperla. Los hoteles de cada contacto (`proveedor_contacto_hoteles`): sin filas = contacto "general"; con filas = solo esos hoteles; la ficha los crea todos marcados por defecto.
- **Corrección**: columnas CODIGO DALI, HOTELES DEL CONTACTO, SERVICIO EN HOTELES (v12.32.73) y RUTOMETRO (una línea por ciclo), más filtro automático. El hotel PR no se muestra en el texto de hoteles.
- **Limitación conocida (anterior a este cambio)**: la importación de proveedores sustituye los contactos y no lee asignaciones de hotel por contacto, ni las lee ahora tampoco; las columnas nuevas son informativas.
- **Ficheros editados en este repo**: `app.py`, `templates/index.html` (badge), `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: sin cambios de despliegue ni de base de datos.

---

## 2026-10-07 — [Control Pedidos / DALI] Rutómetro: servicio por hotel activo por defecto en los 10 hoteles (v12.32.73)

- **Origen**: Víctor, verbatim: "necesito que en la ficha de proveedores el rutómetro se active por defecto a los 10 hoteles y que solo el admin o comprador desmarque aquel o aquellos hoteles que el proveedor no tenga servicio, de esta manera automáticamente se realiza el filtro de materiales en la aplicación Catálogo Asignaciones según proveedores con rutómetro activo".
- **Hallazgo**: hasta v12.32.72 "tiene rutómetro" equivalía a "tiene filas en `proveedor_rutas`", así que para que DALI filtrara había que crear una ruta por hotel, y un proveedor nuevo no filtraba por omisión. Los días de pedido/reparto y el servicio por hotel son cosas distintas.
- **Corrección**: tabla `proveedor_hoteles_sin_servicio` (exclusiones: sin filas = todos los hoteles, y los hoteles nuevos nacen cubiertos); bloque "Servicio por hotel" en la ficha con todo marcado por defecto; guardado en `create_proveedor`/`update_proveedor` (si el formulario no manda la clave, se conserva lo guardado, para no borrar datos desde una página en caché); rutas de hoteles sin servicio rechazadas en formulario y backend; el puente DALI devuelve `hoteles_sin_servicio`/`hoteles_con_servicio`. El hotel `PR` queda fuera. Migración y carga inicial automáticas en `_auto_migrate()` (una sola vez, conserva las restricciones actuales: hoteles activos sin ruta de proveedores con rutómetro).
- **Ficheros editados en este repo**: `app.py`, `models.py` (solo nota), `templates/index.html`, `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md`.
- **Otros documentos (norma 5)**: `GUIA_DESPLIEGUE.md` y similares no existen/no afectan: sin variables de entorno nuevas ni SQL manual.
- **Despliegue**: primero esta app, después DALI v1.20.36.

---

## 2026-10-02 — [Control Pedidos / DALI] El Rutómetro decide qué artículos ve activos cada usuario según su hotel (v12.32.72)

- **Origen**: Víctor, verbatim: "necesito que cada usuario solo vea activo
  los articulos de los proveedores que tienen servicio en su hotel, por
  ejemplo, Fran y Chemi (1001411) solo tiene reparto en la isla de
  Fuerteventura (FV y JN); el sistema deberá verificar en la ficha del
  proveedor el rutómetro y si no tiene reparto en un hotel, los artículos
  asignados a este proveedor pasan a no activos automáticamente (...) si
  no tiene rutómetro activo, entonces no hay variación". También pidió
  una ficha lateral con el rutómetro al pulsar el nombre de un proveedor
  en el catálogo DALI — lo preparó dejando asignar un hotel a cada
  usuario de DALI (`usuarios.hoteles_ids`, 2026-10-02, entrega anterior
  ese mismo día) sin decir todavía para qué, "luego indicaré que función
  puede tener esto".
- **Dónde vive cada cosa**: el Rutómetro es un dato de Control Pedidos
  (`proveedor_rutas`); los artículos y los usuarios con hotel asignado
  son de DALI. Se cruzan por NOMBRE exacto de proveedor, por el puente ya
  existente entre las dos apps (`GET /api/externo/dali-sap/proveedores`,
  v12.30.26 y siguientes) — bastaba con que ese endpoint devolviera
  también el rutómetro de cada proveedor, sin crear uno nuevo.
- **Decisión de arquitectura**: se preguntó a Víctor si prefería que DALI
  guardara una copia sincronizada (botón manual o refresco automático) o
  consultara Control Pedidos en vivo en cada petición. Eligió **consulta
  en vivo**, explícitamente, porque además quiere la ficha lateral de
  detalle al pulsar el proveedor con el dato real del momento. Asumido a
  propósito: el catálogo de DALI pasa a depender de que Control Pedidos
  responda a tiempo; si no responde, DALI falla "abierto" (sin
  restricción, como si el proveedor no tuviera rutómetro) en vez de
  romper la carga del catálogo — ver el HISTORIAL.md de DALI.
- **Cambio en este repo**: `GET /api/externo/dali-sap/proveedores`
  (`app.py`) añade `rutas` a cada proveedor de la respuesta (uno por fila
  de `proveedor_rutas`: hotel, días de pedido, días de reparto,
  observaciones), reutilizando `_prov_with_contactos()` tal cual —
  `rutas: []` significa "sin rutómetro configurado" (Víctor: "si no tiene
  rutómetro activo, entonces no hay variación"), nunca "cubre cero
  hoteles". Sin cambios de base de datos ni de permisos aquí.
- **Cambio en DALI** (repo aparte, `dali-sap-articulos-app` — resumen,
  ver su propio HISTORIAL.md/CHANGELOG.md para el detalle): la sesión de
  cada usuario pasa a incluir `hoteles_ids`; el listado principal del
  catálogo (`GET /articulos`), para usuarios con rol 'hotel' (nunca para
  admin), excluye los artículos de un proveedor cuando ese proveedor SÍ
  tiene rutómetro en Control Pedidos pero ninguna de sus rutas cubre los
  hoteles del usuario — consulta en vivo al puente en cada petición, sin
  copia propia. Nueva ficha lateral (`ProveedorRutometroDetail.jsx`,
  consulta en vivo también) al pulsar el nombre de un proveedor, tanto en
  la tabla principal como en el detalle de artículo.
- **Revisión norma 5**: no aplica a `GUIA_DESPLIEGUE.md` /
  `INSTRUCCIONES_RESTAURACION.md` / `PENDIENTES.md` en este repo — el
  endpoint ya existía, solo se amplía su respuesta.
- **Verificación**: `python3 -m py_compile app.py` limpio en este repo.
  Comprobado a mano que `rutas` sale vacío para un proveedor sin ninguna
  fila en `proveedor_rutas` y con sus filas reales, agrupadas por hotel,
  para uno que sí tiene rutómetro. Lado DALI: `node --check` en los
  archivos backend tocados, `vite build` real (con y sin `VITE_API_URL`)
  y un script aparte verificando la lógica de intersección de hoteles —
  ver su propio HISTORIAL.md/CHANGELOG.md para el detalle completo.
- **Ficheros**: en este repo — `app.py`, `templates/index.html`,
  `README.md`, `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md` (este). En
  DALI — ver su propio HISTORIAL.md/CHANGELOG.md.

---

## 2026-10-02 — [Control Pedidos] Rutómetro: un hotel puede tener varios repartos distintos la misma semana (v12.32.71)

- **Origen**: corrección de Víctor sobre la v12.32.70 entregada unas horas
  antes el mismo día, verbatim: "un proveedor puede tener varios repartos
  en la misma semana y hotel".
- **Problema**: la v12.32.70 original diseñó el rutómetro como "una fila =
  el horario completo de un hotel" (`UNIQUE(proveedor_id, hotel_id)`), con
  un conjunto de días de pedido y otro de días de reparto sin relación
  entre sí. No permite expresar dos ciclos reales distintos en el mismo
  hotel la misma semana (p.ej. pedido L → reparto X, y también pedido J →
  reparto V) sin perder qué pedido corresponde a qué reparto — y el UNIQUE
  ni siquiera dejaba intentarlo con dos filas.
- **Corrección**: se quita la restricción de una fila por hotel. Cada fila
  pasa a ser un ciclo pedido→reparto independiente; el mismo hotel puede
  repetirse en tantas filas como ciclos reales tenga.
- **Cambio**: `models.py` (tabla `proveedor_rutas` sin el `UNIQUE` en
  instalaciones nuevas); `_auto_migrate()` en `app.py` (nuevo bloque
  protegido, `ALTER TABLE ... DROP CONSTRAINT IF EXISTS
  proveedor_rutas_proveedor_id_hotel_id_key`, por si alguna base de datos
  llegó a desplegar la v12.32.70 tal cual); `_guardar_rutas_proveedor()`
  ya no rechaza hoteles repetidos en el payload; `_prov_with_contactos()`
  reordena el rutómetro por hotel primero para que las filas de un mismo
  hotel salgan agrupadas; `templates/index.html` quita la lógica que
  deshabilitaba hoteles ya elegidos en otras filas (ya no aplica) y
  actualiza el texto de ayuda del apartado.
- **Revisión norma 5**: igual que la entrada anterior (v12.32.70) — no
  aplica a `GUIA_DESPLIEGUE.md`/`INSTRUCCIONES_RESTAURACION.md`/
  `PENDIENTES.md`.
- **Verificación**: `python3 -m py_compile app.py models.py init_db.py`
  limpio. Lógica de guardado reproducida aparte con el caso real de
  Víctor (mismo hotel, dos ciclos pedido→reparto) — las filas se
  conservan sin mezclar días entre ciclos. `node --check` limpio sobre
  los 7 `<script>` reales de `templates/index.html`. Sigue pendiente de
  probarse contra Postgres real.
- **Ficheros**: `models.py`, `app.py`, `templates/index.html`, `README.md`,
  `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md` (este).

---

## 2026-10-02 — [Control Pedidos] Rutómetro en la ficha de proveedor: días de pedido y reparto por hotel (v12.32.70)

- **Origen**: Víctor, verbatim: "Necesito que añadas a la ficha del
  proveedor un apartado para rutometro, de manera profesional y clara, la
  idea es que se pueda indicar dias de pedido y reparto correspondiente
  por hotel", con dos capturas del modal "Editar proveedor" (ficha de
  EMICELA SA) como referencia del sitio donde debía ir.
- **Diseño**: una fila por hotel (nunca dos para el mismo hotel — el
  select del hotel deshabilita en las demás filas el que ya está elegido
  en una, y el servidor aplica la misma regla por si acaso), con chips de
  días de la semana (L-M-X-J-V-S-D) independientes para "días de pedido"
  y "días de reparto", más una observación libre opcional por fila. Mismo
  patrón visual y de interacción que "Contactos", en la misma ficha, para
  que resulte familiar. Puramente informativo: no dispara avisos, no
  bloquea ni modifica ningún pedido, no interviene en "Comparar listado
  PDF" ni en ninguna otra lógica existente.
- **Cambio**:
  - Tabla nueva `proveedor_rutas` (`models.py` para instalaciones desde
    cero, `_auto_migrate()` en `app.py` para las ya desplegadas, puesta en
    el bloque protegido con su propio try/except — misma norma que
    `codigo_dali`/`sujeto_seguimiento`/`total_pedido`, ver esas entradas
    anteriores). `UNIQUE(proveedor_id, hotel_id)`: un proveedor no puede
    tener dos horarios distintos para el mismo hotel.
  - `_normalizar_dias_semana()`, `_guardar_rutas_proveedor()` (`app.py`,
    nuevas) — normalizan y guardan el rutómetro al crear/editar un
    proveedor, comprobando ANTES de tocar la base de datos que ningún
    hotel se repita en el payload (para no dejar la transacción abortada
    a mitad de guardar el resto de la ficha).
  - `_prov_with_contactos()` (`app.py`) ahora también adjunta `rutas` a
    cada proveedor — usada por los 4 endpoints que devuelven fichas
    completas, así que el rutómetro queda disponible en todos sin tocarlos
    uno por uno.
  - Permisos: admin y compras pueden editar el rutómetro (igual que
    contactos/observaciones), no solo admin — es logística operativa, no
    un dato de identidad del proveedor como nombre/código SAP/DALI.
  - `templates/index.html`: apartado nuevo "🚚 Rutómetro" en el modal
    "Editar proveedor" (entre Contactos y Observaciones), funciones `rt*`.
- **Revisión norma 5**: `GUIA_DESPLIEGUE.md` e
  `INSTRUCCIONES_RESTAURACION.md` solo refieren el schema de forma
  genérica ("ejecuta `models.py`"/`SQL_STATEMENTS`), sin listar tablas
  concretas — no aplica ningún cambio. `PENDIENTES.md` no aplica (no era
  una tarea ahí registrada, se implementa directamente en la misma
  petición).
- **Verificación**: `python3 -m py_compile app.py models.py init_db.py`
  limpio. `_normalizar_dias_semana()` y la detección de hotel duplicado
  extraídas a un script aparte, probadas con 9 casos (orden, mayúsculas/
  minúsculas, códigos inválidos, vacíos, duplicado real) — todos
  correctos. Los 7 `<script>` reales de `templates/index.html`
  (descartando coincidencias falsas de la palabra "script" dentro de
  comentarios HTML) extraídos y comprobados con `node --check`, limpio.
  No se ha podido probar contra una base de datos Postgres real — falta
  que Víctor pruebe en producción (crear/editar un proveedor con 2-3
  hoteles y días distintos, comprobar que persisten, que un hotel ya
  elegido no se puede repetir, y que compras puede editarlo).
- **Ficheros**: `models.py`, `app.py`, `templates/index.html`, `README.md`,
  `CHANGELOG.md`, `docs/HISTORIAL_CAMBIOS.md` (este).

---

> 📦 **Entradas anteriores** (julio a septiembre de 2026): ver
> `docs/archivo/HISTORIAL_CAMBIOS_2026-07_a_2026-09.md`.

---

## Convenciones de este historial
- Versionado de Organizador Princess: 3er dígito +2 (0,2,4,6,8) →
  al pasar de 8, 2º dígito +2 y 3º vuelve a 0 (4.10.8→4.12.0) → al
  llegar el 2º a 98, 1er dígito +1 y los otros dos a 0 (4.98.8→5.0.0).
- Cada release de Organizador actualiza `APP_VERSION` en
  `main_agenda.py`, `release_notes_actual.txt` (usuario) y
  `release_notes.md` (técnico) — ver esos ficheros para el detalle
  línea a línea; este historial es el resumen unificado entre
  proyectos.
