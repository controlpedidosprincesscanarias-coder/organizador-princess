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
> 6. Excepción: un cambio **solo de documentación** (sin código ni
>    pantallas) no sube versión ni lleva `CHANGELOG.md`: basta con la
>    entrada de este historial (componente «Infra»).

---

## 2027-01-02 11:00 — [Catálogo Asignaciones] Revisión completa: código sin uso, seguridad y manuales (v1.22.43)

- **Código sin uso**: fuera importaciones, funciones, estilos y dos direcciones del servidor que no usaba ninguna pantalla. Las rutas públicas pasan de 13 a 11.
- **Seguridad**: contar un envío de EmailJS pide sesión, el PDF de documentación faltante solo se abre con enlace firmado y ya no queda ningún correo de cuentas en el código. Dependencias sin avisos.
- **Migraciones antiguas**: seis fallaban al montar una base nueva desde cero; corregidas. En producción no hay que aplicar nada.
- **Pantallas**: la ficha ya no enseña el título «Fichas» vacío, y textos de ayuda al día en Usuarios y Asignaciones locales.
- **Manuales de hotel y de administración** completados, corregidos y regenerados.
- Los contratos con Control Pedidos, la Consola Registro Info y Activo Operacional no cambian.
- **Probado** en local: 255 pruebas del backend y 85 del frontend, y las pantallas y rutas con datos inventados. **No probado**: envío real por EmailJS, subida real de imágenes y fichas y datos de producción.

## 2027-01-02 10:10 — [Consola Registro Info] Salto de versión a la v10.5.00
La compilación siguiente a la v10.4.98 de la Consola será la v10.5.00 (no la 10.4.100) y después seguirán la 10.5.02, la 10.5.04… Se hace poniendo «v 10.5.00» en `APP_VERSION` de `tarifa_app.py`: como es mayor que todas las Releases, la compilación la usa tal cual. Probado: el cálculo de la versión y el aviso de actualización de la v10.4.98 a la v10.5.00 (701 pruebas). No probado: la compilación de la v10.5.00, que se verá en la próxima.

## 2027-01-02 09:55 — [Consola Registro Info] Auditoría de limpieza: código sin uso y dos errores pequeños (v10.4.98)
Revisión completa de la Consola: código sin uso, orden de las carpetas, documentación y arranque. Errores corregidos, cada uno en su commit: en el RINFO nuevo, el aviso «Hoja2 rellenada» no decía cuántas filas se omitían por duplicado; el icono y las imágenes de las guías de SAP dejaban su archivo abierto después de leerlo. Se quitan cinco funciones que solo usaban las pruebas (entre ellas, restos de la descarga antigua del catálogo) y una decena de variables, parámetros e importaciones sueltas. `docs/FUNCIONAMIENTO.md` citaba funciones ya sustituidas y se pone al día. Comprobado sin cambios: se usan todos los módulos y todas las imágenes, no hay métodos repetidos y las dependencias entre carpetas son las previstas. Sin cambios en pantallas. Probado: 700 pruebas con Xvfb y arranque real sin avisos. No probado: en Windows.

## 2027-01-02 08:20 — [Consola Registro Info] Cabecera «SAP en producción» y ventana nueva de la Acción 1 (v10.4.96)
La cabecera de la Consola lleva a la derecha un sello «SAP EN PRODUCCIÓN» (nuevo sistema de almacén desde el 01/01/2027, S/4HANA Cloud), dibujado sin imágenes. Error encontrado (commit propio): el logo de SAP que había nunca se pudo abrir (el archivo estaba dañado desde que se añadió) y siempre salía un texto de reserva; se quita. La Acción 1 sin un listado nuevo de DALI enseña una ventana con el estilo de la Consola en lugar de los mensajes antiguos: lo que falta, cómo descargarlo de DALI (un solo informe ARTICULOS.htm con 9 columnas en orden: Código, Descripción, Unidad, Familia, Subfamilia, Naturaleza, Impuesto Compra, Proveedor por Defecto y No permitir compra), el listado anterior con su fecha y «Usar el existente y actualizar» o «Abrir RECURSOS»; de paso, la opción de DALI correcta es la 131 (un mensaje decía 331). Manual regenerado con datos inventados. Probado: 701 pruebas en Linux y las capturas del manual. No probado: en Windows. PR: controlpedidosprincesscanarias-coder/consola-registro-info#115.

## 2026-12-31 12:45 — [Catálogo Asignaciones] La columna de los hoteles de visionado se comprueba sola (v1.22.42)
Si falta la columna `usuarios.hoteles_visionado` (migración sin aplicar), el servidor sigue funcionando sin ella y la vuelve a probar cada 5 minutos; en cuanto está, la usa. Antes no volvía a mirar hasta reiniciar el servidor, y una migración aplicada con la web en marcha no se notaba hasta reiniciar el backend en Render. Probado: prueba nueva con base falsa y reloj simulado, y el resto de pruebas. No probado: en Render. PR: controlpedidosprincesscanarias-coder/dali-sap-articulos-app#94.

## 2026-12-31 12:35 — [Catálogo Asignaciones] Selección de artículos para todos y plantillas propias (v1.22.41)
Marcar artículos, «Marcar todo», «Ver solo marcados» y exportar o imprimir lo marcado lo pueden usar ya todos los usuarios, no solo los administradores. Para un usuario de hotel, la exportación de la selección solo saca artículos activos y de proveedores con servicio en sus hoteles, como en pantalla. Nuevo «Mis plantillas»: cada usuario guarda lo que tiene marcado con el nombre que quiera y lo vuelve a cargar, actualizar, renombrar o borrar; solo ve las suyas (tabla nueva `plantillas_usuario`, migración `2026-12-31_plantillas_usuario.sql`, a mano). Manuales de hotel y de administración regenerados con el detalle paso a paso. Probado: pruebas del backend y del frontend y prueba en el navegador como hotel. No probado: con la base real (falta aplicar la migración). PR: controlpedidosprincesscanarias-coder/dali-sap-articulos-app#93 y controlpedidosprincesscanarias-coder/activo-operacional-princess#25.

## 2026-12-31 11:54 — [Catálogo Asignaciones] Hoteles de visionado solo de entre los asignados (v1.22.40)
En «Hoteles: … ✎» cada usuario solo puede elegir entre sus hoteles asignados en Usuarios; el administrador principal, entre los 10. La elección se guarda en una columna nueva (`usuarios.hoteles_visionado`, migración `2026-12-31_hoteles_visionado.sql`, a mano) y ya no cambia los hoteles asignados, que usa también Activo Operacional. Corrige que un administrador pudiera darse hoteles no asignados. El botón sale a quien tiene más de un hotel asignado, también a los usuarios de hotel. Manual de administración regenerado. Probado: pruebas del backend y del frontend. No probado: con la base real (falta aplicar la migración). PR: controlpedidosprincesscanarias-coder/dali-sap-articulos-app#92 y controlpedidosprincesscanarias-coder/activo-operacional-princess#24.

## 2026-12-31 11:34 — [Catálogo Asignaciones] El administrador principal también elige sus hoteles de visionado (v1.22.39)
El botón «Hoteles: … ✎» del pie del menú sale también al administrador principal. Con todos los hoteles marcados sigue viendo el catálogo completo; si desmarca alguno, ve lo que ven esos hoteles: los proveedores con servicio en ellos (Rutómetro) y sus asignaciones locales. «Incluir no activos» y la gestión de artículos siguen enseñando todo. Manual de administración regenerado con datos inventados. Probado: pruebas del backend y del frontend. No probado: con la cuenta real en producción. PR: controlpedidosprincesscanarias-coder/dali-sap-articulos-app#91.

## 2026-12-30 19:32 — [Catálogo Asignaciones] Motivos de fiesta en la pantalla principal (v1.22.38)
Franja arriba de la pantalla principal del catálogo, para todos, según el día: fin de año hasta el 31/12/2026 (con «2026», el año que termina), Año Nuevo 2027 del 1 al 4 de enero, Reyes Magos el 5 y el 6, y bienvenida a SAP, el nuevo sistema de almacén, del 7 al 16 de enero; como SAP empieza el 1 de enero, del 1 al 6 sale además una nota pequeña de SAP junto a la felicitación. Se puede ocultar hasta el día siguiente, no sale al imprimir ni en las capturas de los manuales, y solo usa CSS y SVG. Probado: pruebas del frontend y del backend, compilación y vista en el navegador con cada fecha. No probado: en producción ni en el móvil. PR: controlpedidosprincesscanarias-coder/dali-sap-articulos-app#90.

## 2026-12-30 18:26 — [Consola Registro Info] La plantilla de la Acción 6 solo con datos de SAP (v10.4.94)
La plantilla que se envía al proveedor («Generar plantilla Tarifa desde RINFO») ya no lleva el código DALI ni la descripción o el formato de DALI. Lleva código SAP, código del proveedor, descripción y unidad de SAP, precio, Registro Info y, en amarillo, PRECIO NUEVO y FECHA INICIO, con una fila por material; en «Código:» va el código SAP del proveedor. Al crear el RINFO, la Consola lee la tarifa por los títulos de sus columnas, y la TARIFA de la Acción 3 se sigue leyendo igual. Sin código DALI, el precio al catálogo y las asignaciones locales buscan los artículos por el código SAP. Error encontrado (commit propio): la nota de debajo de la tabla de la plantilla se leía como un material y el RINFO intentaba añadirla. Manual regenerado con datos inventados. Probado: 692 pruebas en Linux y las capturas del manual. No probado: en Windows, de ida y vuelta con un Purchasing real. PR: controlpedidosprincesscanarias-coder/consola-registro-info#114.

## 2026-12-30 12:33 — [Consola Registro Info] Aviso de la Acción 3 con tarifas de algunos hoteles y consola segura desde los hilos (v10.4.92)
En la Acción 3, los artículos de otro proveedor de una tarifa con **algunos** hoteles marcados ya no salen como «CASO IRREGULAR». Ahora aparecen como información y dicen que irán como asignación local de esos hoteles al crear el Registro Info. Sin hoteles marcados, el aviso recuerda marcarlos; con los 10, sale como siempre. No cambia qué se escribe en el catálogo ni en la web. Error encontrado al regenerar el manual (commit propio): el hilo de «Buscar» escribía en la consola y movía la barra de progreso desde fuera del hilo principal, y las capturas se cerraban con «Segmentation fault». Ahora el separador, el borrado de la consola y la barra se pasan al hilo principal. Manual regenerado con datos inventados. Probado: 689 pruebas en Linux y las capturas completas. No probado: en Windows con una tarifa real. PR: controlpedidosprincesscanarias-coder/consola-registro-info#113.

## 2026-12-30 11:52 — [Consola Registro Info] Actualizar aunque no llegue directamente a GitHub (v10.4.90)
Si la Consola no llega a GitHub para comprobar o descargar una versión nueva, lo reintenta esperando más y, en Windows, prueba a través de la conexión de Windows (el mismo proxy que el navegador). Lo descargado se sigue comprobando con su SHA-256. Si aun así falla, el aviso dice el motivo exacto y el enlace para descargarla a mano, y el detalle queda en RECURSOS/consola_errores.txt. Se nota a partir de la v10.4.90: el PC que no llega a GitHub tiene que instalarla a mano una vez. PR: controlpedidosprincesscanarias-coder/consola-registro-info#112.

## 2026-12-30 11:15 — [Consola Registro Info] Asignaciones locales desde el RINFO de una tarifa con algunos hoteles (v10.4.88)
Al guardar el RINFO de una tarifa que marca solo algunos hoteles (no los 10), los artículos cuyo proveedor asignado no es el de la tarifa pasan a Catálogo Asignaciones como asignación local de esos hoteles, con las fechas del RINFO. Ya no hace falta cargarla en «Importar asignación local», y no van al catálogo general: el resto de hoteles no ve ese proveedor ni ese precio. Los artículos que ya tienen ese proveedor siguen al precio general como siempre. Necesita Catálogo Asignaciones v1.22.37. PR: controlpedidosprincesscanarias-coder/consola-registro-info#111.

## 2026-12-30 11:15 — [Catálogo Asignaciones] Asignaciones locales enviadas por la Consola (v1.22.37)
Nueva entrada para que la Consola cree las asignaciones locales de una tarifa con algunos hoteles marcados, con las mismas reglas que «Importar asignación local». Si el periodo empieza más adelante, se guardan aparte y se aplican ese día; hasta entonces, los hoteles de la tarifa ven su precio en gris con «desde …» en los artículos que hoy no tienen precio. ⚠️ Migración a mano: `2026-12-30_asignaciones_locales_pendientes.sql` (tabla nueva, no cambia datos). PR: controlpedidosprincesscanarias-coder/dali-sap-articulos-app#89 (y controlpedidosprincesscanarias-coder/activo-operacional-princess#23, la comprobación de migraciones).

## 2026-12-30 10:18 — [Catálogo Asignaciones] Sin precio hoy, se enseña el próximo o el anterior con su fecha (v1.22.36)
Si un artículo no tiene precio hoy pero su proveedor tiene guardada una tarifa u oferta de otras fechas, el catálogo enseña ese precio en gris, con «desde» y la fecha en que empieza (el próximo) o, si no hay próximo, con «hasta» y la fecha en que terminó (el anterior). Lo ven todos los usuarios y sale igual en Exportar Excel, Exportar PDF e Imprimir. Solo se enseña: el precio del catálogo no cambia hasta su fecha. Manual de hotel regenerado. PR: controlpedidosprincesscanarias-coder/dali-sap-articulos-app#88.

## 2026-12-30 09:36 — [Catálogo Asignaciones] Al cambiar de proveedor, se pone el precio guardado del nuevo (v1.22.35)
Cuando la Acción 2 de la Consola cambia el proveedor asignado de un artículo y el nuevo proveedor ya tiene guardada una oferta o una tarifa que vale hoy, se pone ese precio, con sus fechas, en lugar de dejar el artículo sin precio. Sin ninguna en vigor, el precio se vacía como antes. PR: controlpedidosprincesscanarias-coder/dali-sap-articulos-app#87.

## 2026-12-30 07:55 — [Catálogo Asignaciones] La ficha del artículo muestra los datos SAP (v1.22.34)
Con código SAP, la ficha del artículo muestra el código SAP, la descripción SAP, la unidad y el grupo de productos SAP; los datos DALI (código, descripción, naturaleza, familia, subfamilia y unidad) salen aparte, en «Datos DALI», solo si el artículo está activo en DALI. Sin código SAP, la ficha sigue como antes. Manual de hotel regenerado. PR: controlpedidosprincesscanarias-coder/dali-sap-articulos-app#86.

## 2026-12-29 15:00 — [Catálogo Asignaciones] El código SAP de un artículo tiene que ser un número (v1.22.33)
La ficha del artículo y las rutas que cambian el código SAP ya no aceptan un código con letras; si la descripción es un número, el aviso dice que parecen cambiados de sitio. Causa: un artículo quedó con la descripción en el código SAP y el código en la descripción, y la Consola lo bajó así a su catálogo. Los que ya estén así se corrigen en su ficha. Probado: pruebas del backend y del frontend y `vite build`. Sin probar: en la web desplegada. PR: https://github.com/controlpedidosprincesscanarias-coder/dali-sap-articulos-app/pull/85

---

## 2026-12-29 15:00 — [Consola Registro Info] Aviso de un código SAP que no es un número al traerlo de la web (v10.4.86)
Al traer los cambios de Catálogo Asignaciones, la consola avisa de cada código SAP que no es un número, y si la descripción sí lo es, dice que parecen cambiados de sitio y que se corrija en la ficha de la web. No bloquea nada. Probado: prueba nueva y las 660 de la Consola. Sin probar: en Windows. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/110

---

## 2026-12-28 09:53 — [Catálogo Asignaciones] Pedidos SAP: Excel con todo lo pendiente de entrega (v1.22.32)

**Causa:** para sacar lo pendiente había que buscar por fechas, y las líneas sin código SAP salían sin artículo ni cantidad.

**Qué cambia:**

- Botón «Excel: todo lo pendiente de entrega», junto a «Buscar»: todo lo que falta por recibir, de cualquier fecha, sin buscar antes. Los demás filtros (hotel, proveedor…) sí cuentan.
- En el Excel detallado de pendientes, un artículo sin código SAP sale con el código, la descripción, la unidad, las cantidades y el precio de DALI, y con «SIN CÓDIGO SAP» en la última columna, «Observaciones».
- A los usuarios de hotel y en las demás descargas siguen sin salir datos de DALI.
- Lo pendiente es lo que dice el último listado detallado cargado en Control Pedidos. Sin migraciones.

**Probado:** pruebas de backend (231) y frontend (70), y la pantalla en Chromium con datos inventados. Manuales de administración y de hotel regenerados. **No probado:** con todos los pedidos reales (cuánto tarda).

---

## 2026-12-28 09:06 — [Catálogo Asignaciones] Pedidos SAP: equivalencia propia de una línea elegida a mano (v1.22.31)

**Causa:** un código SAP solo puede estar en un artículo del catálogo. Otro código DALI del mismo producto se enlaza en «Por revisar», pero usaba siempre la equivalencia del artículo elegido: una bolsa de 1 kilo salía como un saco de 5.

**Qué cambia:**

- Al elegir el artículo se puede poner cuántas unidades SAP es una unidad del código DALI de la línea. Vacía, se usa la del artículo elegido, como hasta ahora.
- Se recuerda en todos los pedidos, también en las cantidades de Control Pedidos, y no cambia el catálogo.
- Si el artículo de la línea cambia de unidad, deja de valer y la línea vuelve a «Por revisar».
- Corregido: el código DALI de una línea elegida a mano salía como código del proveedor en el pedido estándar y en Control Pedidos.

**⚠️ Migración:** `database/migraciones/2026-12-28_pedidos_sap_equivalencia_propia.sql` (tres columnas vacías; no cambia ningún dato). Sin ella todo sigue igual, pero no se puede guardar una equivalencia propia. Activo Operacional la comprueba en `verificar_migraciones.sql`.

**Probado:** pruebas de backend (230) y frontend (70), la migración en PostgreSQL local y la pantalla en Chromium con datos inventados. Manual de administración regenerado. **No probado:** con pedidos reales ni en el Supabase de producción.

---

## 2026-12-28 07:50 — [Catálogo Asignaciones] Pedidos SAP: asignar el código SAP desde «Por revisar» (v1.22.30)

**Causa:** a un artículo reconocido pero sin código SAP no se le podía poner desde esa lista, y el buscador solo respondía a Intro, sin ningún botón que lo indicara.

**Qué cambia:**

- «Asignar código SAP»: se escribe el código y su descripción de SAP, se marcan varios y se guardan de una vez, con «Deshacer». Es el mismo dato y el mismo permiso que en la ficha del artículo.
- Si el código ya es de otro artículo, lo enseña para elegirlo: un código no puede estar en dos.
- El buscador busca mientras se escribe, y un código recién puesto se ve en la siguiente búsqueda.
- Sin migraciones. La Consola lo recibe como cualquier código SAP cambiado en la web.

**Probado:** pruebas de backend (227) y frontend (69), y la pantalla en Chromium con datos inventados. Manual de administración regenerado. **No probado:** con artículos reales ni la bajada del código al Excel en Windows.

---

## 2026-12-27 10:50 — [Control Pedidos] El administrador puede dar un pedido por entregado sin más datos y sin avisos (v12.34.88)

- Botón «✅ Entregado» en cada fila de Alertas y «✅ Dar por entregado» en la ficha del pedido. Solo lo ve el administrador, solo en pedidos ENVIADO AL PROVEEDOR o en ENTREGA PARCIAL, y pide confirmación.
- El pedido pasa a ENTREGADO en su totalidad sin pedir fecha de tramitación, albarán ni base imponible, y sin avisar a nadie: ni correo interno, ni al proveedor, ni chat, ni ventanas emergentes. Las reclamaciones de ese pedido que seguían en cola sin enviar se descartan.
- Queda en el historial de estados con su nota y el nombre de quien lo hizo, y sale de Alertas, de las entregas pendientes y de las reclamaciones. No se tocan líneas, entradas ni techo de gastos.
- El servidor comprueba que es administrador; desde otro estado no hace nada.
- Manual de Administrador con la tarea nueva; los tres manuales regenerados con datos inventados.
- Pruebas en local: prueba nueva por la API (20 comprobaciones: permisos, estados, historial, sin avisos, descarte de la cola y que sale de alertas y entregas pendientes), un paso nuevo en la e2e para los tres roles, y las pruebas de permisos, flujo, migraciones y las huellas. Queda por comprobar en Render.
- PR: https://github.com/controlpedidosprincesscanarias-coder/control-pedidos-princess/pull/235 (historial en https://github.com/controlpedidosprincesscanarias-coder/organizador-princess/pull/227)

---

## 2026-12-27 09:00 — [Catálogo Asignaciones] Pedidos SAP: marcar que el precio del pedido está mal (v1.22.29)

**Causa:** en «Importes que no coinciden» solo se podía dar por bueno el precio del pedido; si el equivocado era el pedido, la fila seguía saliendo. Además, al cambiar una tarifa, los pedidos de antes salían como diferencia porque el precio anterior no quedaba guardado.

**Qué cambia:**

- Casilla «El precio del pedido está mal: vale el del catálogo». Esos pedidos salen con el precio y el importe del catálogo en la pantalla, el PDF y el Excel, aunque después cambie la tarifa. El catálogo y DALI no cambian. Con repaso, «Deshacer» y una lista al pie para quitarlo.
- Al cambiar una tarifa, desde la Consola o desde esta pantalla, el precio anterior queda guardado para los pedidos de antes.
- En los cambios de tarifa anteriores a esta versión, la fila lo avisa y propone «Hasta» el día anterior a la tarifa de hoy.

**Migración a mano:** `database/migraciones/2026-12-27_pedidos_sap_precios_mal.sql` (tabla nueva; no cambia datos). Sin ella solo falta esa casilla. La consulta `verificar_migraciones.sql` de Activo Operacional ya la incluye.

**Probado:** pruebas de backend (226) y frontend (68), la migración en un PostgreSQL local y la pantalla en Chromium con datos inventados. Manual de administración regenerado. **No probado:** con pedidos reales.

---

## 2026-12-27 08:25 — [Catálogo Asignaciones] Pedidos SAP: guardar el precio del pedido con sus fechas (v1.22.28)

**Causa:** muchos importes no coinciden porque la tarifa ha cambiado y el catálogo aún tiene el precio anterior, o porque el pedido es de antes del cambio. Solo se arreglaba cargando la tarifa desde la Consola.

**Qué cambia:** en «Importes que no coinciden» se puede marcar que el precio bueno es el del pedido, con «Desde» y «Hasta». Se guarda en el catálogo como los precios con fechas de la Consola, varios a la vez y con «Deshacer».

- Antes de guardar, un repaso dice si pasa a ser el precio de hoy o si solo vale para los pedidos de esos días. Un periodo ya terminado no toca el precio de hoy.
- No sustituye a una tarifa que empiece el mismo día ni quita las futuras de la Consola.
- El importe se compara con el precio de hoy y con el que valía el día del pedido.
- Corregido: una tarifa ya terminada impedía que se aplicara otra que empezó antes y sigue en vigor.
- Sin migraciones. La Consola y Control Pedidos no cambian; el precio nuevo baja al Excel como cualquier precio cambiado en la web. El Registro Info de SAP no se toca.

**Probado:** pruebas de backend (223) y frontend (67), y la pantalla en Chromium con datos inventados. Manual de administración regenerado. **No probado:** con pedidos reales ni la bajada del precio al Excel en Windows.

---

## 2026-12-25 13:27 — [Catálogo Asignaciones] Pedidos SAP: guardar las correcciones de una vez (v1.22.27)

**Causa:** en «Pedidos con código SAP», cada corrección tenía su botón y cada una repetía la búsqueda entera.

**Qué cambia:** casillas y un solo botón por lista: artículos sin código SAP, unidades por revisar, equivalencias y descuentos de proveedor. La búsqueda se repite una sola vez.

- Ninguna casilla viene marcada. Al elegir un artículo o escribir un valor, su fila se marca sola.
- Las equivalencias enseñan un repaso antes de cambiarse, y «Deshacer» devuelve toda la tanda.
- Si una fila no se puede guardar, las demás sí, y se dice cuál y por qué.
- Las equivalencias bajan al Excel con el siguiente envío de la Consola, como hasta ahora. Sin migraciones; la Consola y Control Pedidos no cambian.

**Probado:** pruebas de backend (219) y frontend (66), y las cuatro listas en Chromium con datos inventados. Manual de administración regenerado. **No probado:** con pedidos reales.

---

## 2026-12-24 13:04 — [Consola Registro Info] Precios con fechas de validez (v10.4.84)

**Causa:** el precio de una tarifa pasaba al catálogo en cuanto se completaba, aunque empezara más adelante. Las fechas del Registro Info no se guardaban y las ofertas puntuales no llegaban a la web.

**Qué cambia:** cada precio va a Catálogo Asignaciones con sus fechas. Al catálogo de Excel solo pasa el que vale hoy.

- Acción 3: las fechas del periodo de la tarifa. Al guardar el Registro Info: las confirmadas en su ventana, para todos los precios de la tarifa.
- RINFO exprés: la oferta puntual sale en la web solo durante sus fechas (no, si es de solo algunos hoteles). «Sustituir materiales» cambia los precios el día del cambio.
- Si el periodo no se entiende, el precio pasa al momento, como antes.
- Necesita Catálogo Asignaciones v1.22.26 y su migración. Hasta entonces, los precios con fechas quedan pendientes en RECURSOS y salen en el siguiente envío.

**Probado:** 658 pruebas en Linux. Manual regenerado. **No probado:** en Windows, con tarifas reales y contra la web real.

---

## 2026-12-24 13:03 — [Catálogo Asignaciones] Precios con fechas de validez y ofertas puntuales (v1.22.26)

**Causa:** el catálogo guardaba un solo precio por artículo, sin fechas. El precio de una tarifa de enero cargada en diciembre salía ya en diciembre.

**Qué cambia:** el catálogo enseña solo el precio del periodo actual y lo cambia el día que empieza el siguiente.

- Una oferta puntual sale durante sus fechas con «OFERTA» y después vuelve el precio anterior.
- Si una tarifa acaba y no hay otra, sigue el último precio con «CADUCADO».
- La ficha enseña las fechas y, a los administradores, el próximo precio.
- Un precio cambiado después por otra vía (un presupuesto de Activo Operacional, «Importar Excel») se respeta.
- Migración a mano: `2026-12-24_precios_por_periodo.sql`. No cambia datos. Añadida a la consulta de comprobación de Activo Operacional.
- Los precios de hoy siguen igual, sin fechas, hasta que la Consola v10.4.84 las mande.

**Probado:** pruebas de backend (218) y frontend (65), la migración y su función en PostgreSQL local y las pantallas con datos inventados. Manuales de hotel y de administración regenerados. **No probado:** en la base real, ni un cambio de día en Render.

---

## 2026-12-24 12:50 — [Catálogo Asignaciones] Pedidos SAP: PDF y Excel con el descuento del proveedor (v1.22.25)

**Causa:** el descuento anotado de un proveedor solo servía para comprobar importes. Las descargas seguían con el importe del listado, más alto que el del pedido de DALI.

**Qué cambia:** en «Pedidos con código SAP», las líneas que cuadran con un descuento anotado salen ya descontadas en la pantalla, el PDF y el Excel (detallado, pedido estándar y solo pendientes), también para los hoteles autorizados.

- El pedido estándar añade la columna «Dto. %» solo en los pedidos que tienen algún descuento.
- Las líneas que no cuadran con el catálogo siguen con el importe de DALI.
- Control Pedidos no cambia. Sin migraciones.

**Probado:** pruebas de backend (210) y frontend (63) y los documentos con datos inventados. Manual de administración regenerado. **No probado:** con pedidos reales.

---

## 2026-12-24 12:42 — [Catálogo Asignaciones] Descuentos de proveedor al comprobar los importes (v1.22.24)

**Causa:** el catálogo guarda el precio con el descuento ya aplicado, y el listado de pedidos de DALI trae el importe sin él (el descuento solo se ve al abrir el pedido). Esos artículos salían en «Importes que no coinciden» sin estar mal.

**Qué cambia:** en «Pedidos con código SAP» se anota el descuento de cada proveedor una sola vez y la comprobación lo tiene en cuenta en todos sus pedidos.

- La aplicación propone el porcentaje cuando explica al menos dos artículos y la mitad de los que no cuadran de ese proveedor. Se puede escribir otro, y un proveedor puede tener varios.
- El detalle del pedido dice «CON 2 % DTO.» con el importe neto. El importe del pedido, las descargas y Control Pedidos no cambian.
- La equivalencia propuesta tiene en cuenta el descuento anotado.
- **Migración a mano:** `2026-12-24_pedidos_sap_descuentos.sql` en Supabase (tabla nueva, no cambia datos). Sin ella la pantalla funciona, con un aviso. Añadida a `verificar_migraciones.sql` de Activo Operacional, que no cambia de versión.

**Probado:** pruebas de backend (210) y frontend (63), la pantalla en Chromium con datos inventados y la migración dos veces en PostgreSQL local. Manual de administración regenerado. **No probado:** contra la base real ni en Render.

---

## 2026-12-24 12:35 — [Catálogo Asignaciones] Cambiar la equivalencia desde «Importes que no coinciden» (v1.22.23)

**Qué cambia:** en «Pedidos con código SAP», cada artículo cuya diferencia apunta a la equivalencia lleva el botón «Cambiar la equivalencia a…», que la guarda en el catálogo. Pide confirmación, enseña cómo quedaría la cantidad de un pedido y después se puede deshacer.

- La fila enseña las dos explicaciones posibles, la equivalencia o el precio del catálogo guardado por otra unidad, porque el importe solo no las distingue. Por eso va de una en una, sin «aceptar todas».
- La equivalencia propuesta es la exacta cuando el redondeo del precio lo permite: 0,041667 (1/24) en lugar de 0,041656.
- Pide dos permisos: el de la pantalla y «Escribir desde la Consola Registro Info». Si la equivalencia ha cambiado mientras tanto, no se pisa.
- Control Pedidos usa la nueva en la siguiente consulta y la Consola la baja a su Excel en el siguiente envío. Ninguna de las dos cambia de versión.
- ⚠️ Cada aceptación modifica la equivalencia del artículo en producción, siempre por una acción de quien pulsa el botón. Sin migraciones.

**Probado:** pruebas de backend (208) y frontend (62), y el botón, la confirmación, «Deshacer», sin permiso y con error en Chromium con datos inventados. Manual de administración regenerado. **No probado:** contra la base real ni en Render.

---

## 2026-12-23 23:13 — [Catálogo Asignaciones] «Pedidos con código SAP» comprueba los importes con el precio del catálogo (v1.22.22)

**Cambios:**
- En cada línea se comprueba que el total de DALI es la cantidad SAP por el precio del catálogo. El resumen dice cuántas coinciden, cuántas no y cuántas no se pueden comprobar.
- Lista nueva «Importes que no coinciden», con hotel, número de pedido, los dos importes y qué revisar: equivalencia (y con qué valor cuadraría), precio o descuento.
- Se admite el redondeo del precio a céntimos. Se usa el precio del proveedor del pedido, también el de su asignación local vigente.
- Solo para administradores. El importe que se enseña y se descarga sigue siendo el de DALI.
- Manual de administración regenerado.

**Probado:** pruebas de backend y frontend, y la pantalla en el navegador con datos inventados. **No probado:** con los precios y equivalencias reales del catálogo. Sin migraciones.

---

## 2026-12-23 22:46 — [Catálogo Asignaciones] «Pedidos con código SAP» en el menú lateral, también para hoteles autorizados (v1.22.21)

**Cambios:**
- «Pedidos con código SAP» sale en el menú lateral, encima de las categorías, a quien lo tenga autorizado. Sigue también en «⚙ Administración».
- En «Usuarios», el administrador principal puede autorizar a una cuenta de hotel. Ve y descarga solo los pedidos de los hoteles de su ficha, con precios, y no corrige nada. Lo comprueba el servidor.
- Manuales de hotel y de administración regenerados.

**Errores corregidos:**
- Un administrador que no es el principal no podía abrir «Importar asignación local» ni «Asignaciones locales» aunque tuviera el permiso.
- Al editar un administrador sin ningún permiso, el formulario los enseñaba todos marcados y al guardar se los concedía.

**Probado:** pruebas de backend y frontend, y las pantallas en el navegador con datos inventados. **No probado:** en Render ni con una cuenta de hotel real. Sin migraciones.

---

## 2026-12-23 22:45 — [Catálogo Asignaciones] «Pedidos con código SAP»: lista de unidades por revisar (v1.22.20)

**Causa:** la pantalla decía cuántas unidades estaban por revisar, pero no en qué pedidos, ni se podían resolver. Si DALI escribe «GARRAF» y el artículo va por litros, el listado no dice cuánto lleva.

**Cambios:**
- Lista «Unidades por revisar»: el artículo SAP, la unidad y los pedidos en los que sale (hotel, número, fecha, proveedor y lo pedido).
- Casilla para poner el contenido («1 GARRAFA = 5 litros»). Se recuerda para ese artículo y esa unidad, y la cantidad sale calculada también en Control Pedidos.
- «Contenidos puestos a mano», al pie, para quitarlos.
- En el Excel detallado quedan fijas las columnas Hotel y Nº pedido.

**Migración:** `2026-12-23_pedidos_sap_contenidos.sql` en Catálogo Asignaciones (tabla nueva, no cambia datos); añadida a `verificar_migraciones.sql` de Activo Operacional.

**Probado:** pruebas de backend y frontend, la pantalla en el navegador con datos inventados y cuatro listados reales leídos en local (8.443 líneas: «GARRAF» es la única unidad que no se entiende). **No probado:** en Render.

---

## 2026-12-23 22:10 — [Control Pedidos] «Cargar listados DALI / SAP» explica por qué se ha parado una carga (v12.34.86)

**Causa:** las cargas se hacen en la memoria del servidor. Si Render publica una versión nueva a mitad, el trabajo se pierde y salía «El job no existe o ha caducado».

**Cambio:** el mensaje dice si el servidor se ha reiniciado o si el resultado ha caducado (30 minutos), y qué hay que repetir. Lo ya guardado se conserva. La carga no continúa sola: hay que repetirla.

**Probado:** prueba nueva sin base de datos y la e2e del navegador, en local. **No probado:** un reinicio real en Render durante una carga.

---

## 2026-12-23 23:45 — [Catálogo Asignaciones] [Control Pedidos] Pedidos con código SAP: PDF, pedido estándar y solo pendientes de recibir (v1.22.19 y v12.34.84)

**Cambio:** «Pedidos con código SAP» se descarga en PDF o en Excel, y como «Listado detallado» o como «Pedido estándar», con el diseño de la copia de Control Pedidos (una página por pedido en PDF, una hoja por pedido en Excel). «Solo pendientes de recibir» deja en pantalla y en la descarga los pedidos y artículos que faltan por recibir, con el importe de lo que falta; un exceso no cuenta. Control Pedidos manda, cuando se le pide, los datos de cada hotel y las observaciones para la cabecera. Topes: 500 pedidos en estándar y 15.000 líneas en PDF. Manual de administración regenerado.

**Probado:** pruebas de las dos aplicaciones, las dos juntas en local y los documentos revisados con datos inventados. **No probado:** en Render ni con pedidos reales.

---

## 2026-12-23 23:00 — [Control Pedidos] [Catálogo Asignaciones] Los pedidos salen en SAP, con las cantidades bien calculadas en todas las pantallas (v12.34.82 y v1.22.18)

**Causa:** la copia que genera Control Pedidos cuando un pedido no tiene el PDF oficial, la ficha, «Buscar artículo» y las entregas pendientes repetían el listado de DALI: su código, su descripción y los envases sin contar su contenido.

**Cambio:** código, descripción, unidad y cantidades de SAP en la copia en PDF (con el código del proveedor en la segunda columna), la ficha, «Buscar artículo», «Pedidos con entregas pendientes» (con su impresión y su Excel) y los correos. Lo pedido, lo entregado y lo pendiente se calculan igual (contenido × cantidad × equivalencia); el importe no cambia. Sin código SAP o sin equivalencia, sale lo que se pidió, marcado. Los correos al proveedor de un pedido con PDF oficial siguen como ese PDF. En «Referencias de la entrada» se escribe la cantidad del albarán y debajo sale la de SAP. El factor lo da Catálogo Asignaciones por una llamada firmada; si no responde, la copia no se genera y las pantallas lo avisan. Las líneas guardadas y el cruce con los albaranes no cambian. Manuales de Hotel y Comprador regenerados.

**Probado:** todas las baterías de Control Pedidos (42 comprobaciones nuevas), las de Catálogo (7 nuevas) y las dos aplicaciones juntas en local. **No probado:** en Render ni con pedidos reales.

---

## 2026-12-23 21:30 — [Catálogo Asignaciones] Pedidos con código SAP: cantidades bien calculadas cuando se pide por cajas (v1.22.17)

**Causa:** el listado pide a menudo por envase («CAJA 2400UD») y la equivalencia va por la unidad base del catálogo. Se multiplicaba la cantidad por la equivalencia sin contar el contenido del envase: 16 cajas de 2.400 contaban como 16 unidades.

**Cambio:** cantidad SAP = contenido de la unidad × cantidad × equivalencia; con una medida estándar (unidad, kilogramo, litro, metro), solo cantidad × equivalencia. El precio se corrige igual y el importe no cambia. El redondeo de la equivalencia ya no deja decimales (16 cajas, no 16,0128). Aviso nuevo «REVISAR UNIDAD», sin cantidad, cuando la unidad no dice su contenido o no es la medida del catálogo.

**Probado:** pruebas de backend (3 nuevas) y frontend; pantalla con datos inventados; manual de administración regenerado. **No probado:** con todas las unidades del listado real.

---

## 2026-12-23 20:20 — [Catálogo Asignaciones] Pedidos con código SAP: buscar y descargar en Excel los pedidos de DALI con código, descripción y cantidades SAP (v1.22.16)

**Cambio:** opción nueva «Pedidos con código SAP» en «⚙ Administración» → Catálogo. Los listados detallados se siguen cargando solo en Control Pedidos; Catálogo los consulta allí y los cruza con su catálogo en cada búsqueda.
- **Filtros:** fechas, hotel, número de pedido (uno o varios), proveedor, departamento y artículo SAP. Se descargan todos los pedidos encontrados o solo los marcados.
- **Cruce:** por código DALI y, si no casa, por el código de ese proveedor; siempre comprobando la descripción. Si solo casa la descripción, vale si es exacta y de un único artículo. Lo dudoso va a «Por revisar»: se elige el artículo una vez y se recuerda.
- **Cantidades:** cantidad SAP = cantidad DALI × equivalencia; el precio por unidad se divide por ella y el importe no cambia.
- **Avisos en la línea:** «SIN CÓDIGO SAP», «NO ACTIVO», «SIN EQUIVALENCIA» (sin cantidad) y «CANTIDAD NO LEGIBLE». El Excel no lleva ningún dato DALI.
- **Permiso nuevo** «Pedidos con código SAP»: al principio solo lo tiene el administrador principal.

**Base de datos:** migración `2026-12-23_pedidos_sap_equivalencias.sql` (tabla nueva, no cambia datos), a mano. Añadida a `verificar_migraciones.sql` de Activo Operacional.

**Probado:** pruebas de backend (15 nuevas) y frontend (3 nuevas); migración dos veces en PostgreSQL local; las dos aplicaciones juntas en local con 39.000 líneas inventadas; pantalla en Chromium con datos inventados. Manual de administración regenerado. **No probado:** con listados y catálogo reales, ni en Render.

---

## 2026-12-23 20:15 — [Control Pedidos] Catálogo Asignaciones puede consultar los pedidos del listado detallado (v12.34.80)

**Cambio:** ruta nueva del puente firmado, `POST /api/externo/dali-sap/listado-pedidos`, que devuelve las líneas del Listado de Pedidos detallado ya cargado, con filtros por hotel, pedidos, proveedor y fechas. Solo lectura; el hotel de pruebas no sale nunca. No cambia ninguna pantalla ni la carga de los listados.

**Probado:** prueba nueva `tests/test_listado_pedidos_externo.py` (20 comprobaciones), huella de base de datos idéntica y consulta desde Catálogo en local. **No probado:** en Render ni con listados reales.

---

## 2026-12-22 20:15 — [Infra] Los siete `CLAUDE.md`, revisados: sin contradicciones ni datos obsoletos y un 20 % más cortos

- **Sección común «Forma de trabajar con Víctor»**, igual en los siete (comprobado con `diff`): las mismas reglas sin fechas, citas ni repeticiones (7.118 → 6.465 bytes). Novedades: si cambia una pantalla de un manual, se **regenera** (cinco `CLAUDE.md` decían «avisar»); un cambio **solo de documentación** no sube versión ni lleva CHANGELOG, solo esta entrada; la petición va solo en el cuerpo de la PR, no en CHANGELOG ni historiales; lista completa de componentes de este historial; «fusionar una PR» entre lo que nunca se hace sin confirmación. El párrafo sobre cómo abrir las sesiones pasa al `README.md` de Control Pedidos. Con esa misma regla, se añade al principio de este historial la norma 6 (excepción de los cambios solo de documentación).
- **Contradicciones corregidas:** Organizador, Consola y chat móvil decían «no se borran ni se renombran Releases» y la sección común «solo con confirmación»: ahora los tres dicen «sin que Víctor lo confirme».
- **Datos obsoletos corregidos** (comprobados contra el código): Control Pedidos (`app.py` ~120 líneas, componentes del historial); Organizador (`APP_VERSION` sin número de línea); Consola (Asignar SAP es la Acción 5, no la 8; sin «abrir resultado», también en el comentario de `interfaz.py`; `tarifa_app.py` ~240 líneas; de `HISTORIAL_REORGANIZACION_RINFO.md`, de más de 200 KB, se leen solo dos secciones); Catálogo Asignaciones (sin `requiereAgenteToken`, que ya no existe; rutas `descarga` y `manuales`; pruebas del frontend; enlaces antiguos ya caducados); Activo Operacional (fecha de los enlaces antiguos ya pasada; ruta `docs/HISTORIAL.md` en el README); chat (regla de numeración que ya se seguía); chat móvil (todos los eventos del contrato y regla de `versionCode`). En Control Pedidos, el README ya no dice «no hay suite de tests».
- **Detalle histórico fuera de `CLAUDE.md`, sin cambiar el texto:** a `docs/FUNCIONAMIENTO.md` (nuevo en Control Pedidos, Organizador, Catálogo Asignaciones y chat; ampliado en la Consola) y, en el Organizador, sus pendientes a `PENDIENTES.md` (nuevo). En `CLAUDE.md` quedan las reglas. Comprobado con un script que ninguna línea antigua se ha perdido (cada una está en el `CLAUDE.md` nuevo o en el documento de destino, salvo las corregidas a propósito, listadas en cada PR).
- **Tamaño** (bytes, antes → después): Control Pedidos 40.150 → 31.221; Organizador 33.968 → 21.675; Consola 31.813 → 26.865; Catálogo Asignaciones 29.608 → 24.163; Activo Operacional 15.314 → 14.655; chat 14.584 → 11.965; chat móvil 10.064 → 9.574. Total 175.501 → 140.118 (−20 %).
- Solo documentación (y un comentario de la Consola): no cambia ninguna aplicación ni su versión. **Probado:** el script de líneas, `diff` de la sección común y de este historial, y las pruebas que leen documentación o tocan lo cambiado (Organizador `test_estructura.py`, Consola `test_renumeracion_acciones`). **No probado:** nada que dependa de Windows ni de producción (no aplica). Norma 5: `GUIA_DESPLIEGUE.md`, `PENDIENTES.md` e `INSTRUCCIONES_RESTAURACION.md` de Control Pedidos revisados, no aplica.

---

## 2026-12-21 12:01 — [Consola Registro Info] La ventana de equivalencias, siempre delante de la Consola (v10.4.82)
Con una tarifa real, la ventana «Equivalencias DALI → SAP» se quedó detrás de la Consola maximizada. Como es modal, la Consola parecía colgada hasta cambiarla de tamaño. Ahora la ventana es hija de la Consola desde que sale y se pone delante al completarse. Mientras está abierta, vuelve delante al activar, restaurar o pulsar la Consola. Probado: 646 pruebas en Linux. No probado: en Windows con la Consola maximizada. PR: controlpedidosprincesscanarias-coder/consola-registro-info#107.

## 2026-12-18 08:47 — [DALI] «Actualizado» con fecha y hora (v1.22.15)
La barra de datos del catálogo muestra la fecha y la hora de la última actualización («17/12/2026 14:35»), en hora de Canarias; antes solo salía la fecha. Manual de hotel regenerado. PR: controlpedidosprincesscanarias-coder/dali-sap-articulos-app#69.

## 2026-12-16 20:40 — [Organizador] Después de escribir, la conversación sigue en la burbuja (v4.18.90)
- **Qué cambia:**
  - Al enviar un mensaje o un archivo desde la ventana grande del chat, la ventana se cierra y la conversación sigue en la burbuja, como en el equipo de quien lo recibe. La ventana grande queda para buscar contactos y empezar o retomar conversaciones.
  - Vale para chats privados, grupos y el General, también en una conversación nueva.
  - Con un archivo, la ventana se cierra cuando el servidor confirma el envío. Lo que se estuviera escribiendo pasa a la burbuja. Un error de envío con la ventana ya cerrada sale en un aviso.
  - Si el mensaje no se puede enviar porque la otra persona está desactivada, el texto vuelve a la caja de la burbuja.
  - Se desactiva para un equipo con `"chat_seguir_en_burbuja": false` en `config.json`.
  - Error corregido: un mensaje que llegaba mientras la burbuja cargaba la conversación se pintaba por encima de los anteriores. Ahora sale debajo.
  - Manual de usuario regenerado (texto de «La burbuja flotante»; las capturas no cambian).
- **Probado en local:** prueba nueva `test_chat_seguir_burbuja.py`, con la ventana del chat y las burbujas reales en una pantalla virtual y el servidor del chat simulado: mensaje en un grupo (también con el eco del servidor), conversación nueva con una persona, mensaje a una persona desactivada, archivo con texto a medio escribir, error del archivo con la ventana cerrada, interruptor desactivado y mensaje recibido durante la carga. Resto de pruebas del Organizador, bien.
- **No probado:** en Windows (arrastrar y soltar y pegar con Ctrl+V, que usan el mismo envío de archivos).

## 2026-12-16 20:10 — [Organizador] El chat vuelve a conectarse solo y recupera los mensajes del corte (v4.18.88)
- **Origen:** algunos equipos dejaban de recibir los mensajes del chat y los avisos de Control Pedidos (conversación «Control Pedidos») hasta cerrar y abrir el Organizador. Probado con un servidor de chat local, el Organizador anterior no volvía a conectarse en estos casos:
  - Tras un corte con el día ya cambiado (PC suspendido por la noche): reintentaba siempre con la sesión del día anterior, que el chat rechaza (solo acepta sesiones del día).
  - Cuando el servidor cerraba la conexión: no lo volvía a intentar.
  - Si al arrancar no había red o fallaba el primer intento: no se conectaba en todo el día (salvo abriendo la ventana del chat).
  - Además, cada reintento esperaba solo 1 segundo la respuesta del servidor, que a través del Worker y Render suele tardar más.
  - Los mensajes enviados durante un corte no avisaban al volver.
- **Qué cambia:**
  - El Organizador vigila la conexión en segundo plano: al cortarse, vuelve a conectar enseguida y después cada vez más espaciado (como mucho, cada minuto).
  - Si la sesión es de otro día o el servidor la rechaza, entra de nuevo con «Mi Usuario» antes de reintentar. Con una contraseña que Control Pedidos rechaza no insiste (8 fallos en 15 minutos bloquearían la cuenta también para las alertas de pedidos) hasta que se cambie en «Mi Usuario».
  - Al volver, los mensajes sin leer enviados durante el corte salen con su burbuja y su sonido, una sola vez.
  - Un error al procesar un mensaje del chat queda en el registro en vez de perderse en silencio.
  - No cambia el servidor del chat ni la app del móvil.
- **Probado en local:** prueba nueva `test_chat_reconexion.py`, con un servidor de chat en el propio equipo: arranque sin servidor, caída brusca y reinicio del servidor con un mensaje enviado durante el corte, cambio de día, rechazo de la sesión por el servidor y contraseña rechazada. Con el código anterior, los mismos casos no volvían a conectar. Pruebas del chat (fases 1 a 7), avatares, acceso y estructura, bien.
- **No probado:** en Windows con el servidor real (a través del Worker y con WebSocket): conviene suspender un PC por la noche y comprobar por la mañana que llegan los mensajes sin reiniciar el Organizador.

## 2026-12-16 09:00 — [Consola Registro Info] RINFO exprés: «Crear desde cero» con un artículo sin proveedor en DALI (v10.4.80)
Caso real de Víctor (10101644): no dejaba crear el Registro Info desde cero porque el artículo no tiene proveedor asignado en DALI. Ahora sí se puede: la ventana pide el código SAP del proveedor y, cuando se elige, busca su teléfono. En ese caso el precio del catálogo no cambia. Manual regenerado. Probado: las 641 pruebas de la Consola. Sin probar: en Windows con el material real. PR: https://github.com/controlpedidosprincesscanarias-coder/consola-registro-info/pull/106

## 2026-12-10 14:34 — [Control Pedidos] Fecha de tramitación obligatoria para enviar o entregar un pedido (v12.34.78)
- **Origen:** el pedido 13571 estaba en entrega parcial sin fecha de tramitación y por eso nunca recibía alertas ni reclamaciones. Nada exigía esa fecha.
- **Qué cambia:**
  - Para pasar un pedido a Enviado al proveedor, Entrega parcial o Entregado hace falta la fecha de tramitación. La pantalla avisa antes de guardar y el servidor lo comprueba igual.
  - El rol hotel no la necesita para registrar entregas.
  - Las fechas vacías se guardan como nulas, no como texto vacío.
  - Integridad, y su aviso diario, listan los pedidos que ya están sin ella, para completarlos a mano.
  - Manuales de Comprador y Administrador regenerados.
  - No se cambia ningún dato.
- **Probado en local:** apartado nuevo en la prueba de flujo de pedidos (95 comprobaciones), manuales, huellas y el resto de baterías.
- **No probado:** en Render.

## 2026-12-10 14:30 — [Consola Registro Info] Fecha de la cabecera en español (v10.4.78)
- **Origen:** en la v10.4.76 ya publicada, la fecha de la cabecera (debajo de la hora) salía en inglés en Windows: «THURSDAY, 10 DEC 2026». Se escribía con el formato del sistema, que depende del idioma de Windows.
- **Qué cambia:** la fecha sale siempre en español, sea cual sea el idioma del PC: «JUEVES, 10 DIC 2026». No cambia nada más.
- **Probado en local:** 2 pruebas nuevas (días con tilde, ceros a la izquierda y que la cabecera no dependa del idioma); las 639 pruebas, bien.
- **No probado:** en Windows (se verá en la cabecera al abrir la v10.4.78).

---

## 2026-12-10 14:11 — [Control Pedidos] La tarea de alertas deja de llenar el log de depuración (v12.34.76)
- **Origen:** log del despliegue de v12.34.72. La tarea de alertas, que corre cada minuto, escribía miles de líneas de depuración al día.
- **Qué cambia:** se quita el marcador y las líneas de depuración dejan de salir en el log de Render. Siguen saliendo el inicio y el fin de cada pasada y cada reclamación al proveedor. La lógica no cambia.
- **Pendiente de decisión:** el pedido 13571 no tiene fecha de tramitación y por eso nunca recibe alertas: nada la exige al enviar un pedido. Las opciones están en `PENDIENTES.md`. No se cambia ningún dato.
- **Probado en local:** la prueba de alertas comprueba que no sale depuración en el log (con la versión anterior fallaba); huellas y el resto de baterías, bien.
- **No probado:** en Render.

## 2026-12-10 14:05 — [Control Pedidos] Paso a Docker preparado: guía, interruptor de las tareas programadas y OCR más rápido (v12.34.74)
- **Causa**: Render ejecuta Control Pedidos con Python sin Tesseract, así que no se leen los pedidos oficiales firmados y vueltos a escanear ni los presupuestos escaneados. Render no deja cambiar a Docker un servicio que ya existe: hay que crear otro, y mientras conviven no pueden ejecutar los dos las tareas programadas.
- **Cambios**:
  - Variable `TAREAS_PROGRAMADAS`: con `0`, el servidor no arranca las tareas programadas; por defecto, `1`, como siempre.
  - `Dockerfile` con `OMP_THREAD_LIMIT=1`: un pedido escaneado pasa de 35 a 13 segundos con la CPU del plan gratuito.
  - Guía paso a paso `docs/GUIA_MIGRACION_DOCKER.md`: servicio nuevo con `0`, prueba con el hotel PR, Worker apuntando al nuevo, suspender el antiguo y poner `1`, y la tarea de cron-job.org. Incluye la vuelta atrás.
- **Probado** en local con la imagen Docker limitada como Render (0,1 CPU y 512 MB) y documentos inventados:
  - pedido escaneado: número, total y líneas bien leídos, en 13 s y con unos 150 MB;
  - presupuesto escaneado y girado: fecha e importes bien leídos;
  - la aplicación arranca en la imagen y pasan sus pruebas, más `tests/test_tareas_programadas.py`.
- **No probado**: en Render ni con PDF reales; se hará al seguir la guía. No cambia nada en producción hasta crear el servicio nuevo.

## 2026-12-10 10:26 — [Control Pedidos] Documentación al día, errores con traza y EmailJS fijado (v12.34.72)
- **Origen:** auditoría del 10 dic 2026, última entrega técnica.
- **Archivo:** las entradas de octubre y noviembre de este historial pasan tal cual a `docs/archivo/HISTORIAL_CAMBIOS_2026-10_a_2026-11.md`, el mismo archivo en Control Pedidos y en el Organizador. El CHANGELOG de Control Pedidos hace lo mismo con las suyas.
- **README:** ya dice cómo está producción de verdad (runtime Python nativo, sin Docker ni OCR). `render.yaml` y el `Dockerfile` avisan de que Render no los usa.
- **Registros de error:** 75 registros de error guardan ahora la traza completa.
- **EmailJS:** la librería se carga en versión exacta y con huella de integridad.
- **Probado en local:** no se pierde ninguna entrada al archivar; huellas idénticas y el resto de baterías, bien.
- **No probado:** en Render.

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

---

> 📦 **Entradas anteriores**: octubre y noviembre de 2026 en
> `docs/archivo/HISTORIAL_CAMBIOS_2026-10_a_2026-11.md`; julio a septiembre en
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
