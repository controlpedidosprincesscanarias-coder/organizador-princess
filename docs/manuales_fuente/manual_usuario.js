// Manual de usuario del Organizador Princess. Idea y desarrollo de la aplicación: Víctor Alejandro Martín Andrade.
const L = require("./lib");
const { p, vineta, pasos, h1, h2, imagen, leyenda, recuadro, tabla, portada, indice } = L;
const V = process.env.VERSION || "v4.18.90";

const s = [];
s.push(portada({ rol: "Uso diario", subtitulo: "Abre tus accesos, apunta avisos, consulta el calendario y chatea con tus compañeros",
  version: V, fecha: "Diciembre 2026", publico: "Para todas las personas de la Central de Compras que usan el Organizador en su PC con Windows" }));
s.push(indice([["1. El Organizador de un vistazo", "Qué puedes hacer y qué no"], ["2. Conoce la pantalla", "Menú principal, accesos y submenús"],
  ["3. Vista extendida y reducida", ""], ["4. Agenda de avisos", "Crear, editar, pausar y borrar avisos"],
  ["5. Calendario, vacaciones y festivos", "Mes, semana, detalle del día e impresión"], ["6. Avisos emergentes", "Agenda, vacaciones y festivos, pedidos y saludo del día"],
  ["7. Chat", "Conversaciones, grupos, adjuntos, enlaces y vídeos, y burbuja flotante"], ["8. El chat en el móvil", "Chat Dpto. Compras Princess para Android: instalarla y actualizarla"],
  ["9. Actualizar la aplicación", "Novedades de cada versión y tus datos"], ["10. Versión portátil", "Para los PC donde no se puede instalar"],
  ["11. Problemas frecuentes", "Y referencia rápida"]]));

// 1
s.push(h1("1. El Organizador de un vistazo"));
s.push(p("**Organizador Princess** es el escritorio de trabajo de la Central de Compras: un menú de botones para abrir con un clic las carpetas, webs y programas que usas cada día, una **agenda de avisos**, un **calendario** con vacaciones y festivos y un **chat interno** con tus compañeros. Se instala en tu PC con Windows y te reconoce por tu usuario de Windows."));
s.push(p("Los botones son **de cada PC**. La **agenda**, las vacaciones y los festivos van con tu **usuario de Control de Pedidos**: los ves tú, en cualquier PC donde entres con él, y no los ven los demás. El **chat** y los **avisos de pedidos** vienen de Control de Pedidos, por eso necesitan tu cuenta (capítulos 6 y 7)."));
s.push(h2("Qué puedes hacer"));
for (const t of ["Abrir con un clic **carpetas de red, páginas web, programas y documentos**.",
  "Apuntar **avisos** únicos o repetidos (cada 30 minutos, cada hora, a diario, cada semana, cada mes o cada año), con aviso previo si quieres.",
  "Consultar el **calendario** con tus avisos, vacaciones y festivos, e **imprimir** la agenda del día, la semana o el mes.",
  "Preparar el **correo de aviso** de vacaciones o de cierre por festivo.",
  "Recibir los **avisos de tus pedidos** de Control de Pedidos.",
  "**Chatear** con compañeros, crear grupos y enviar imágenes y documentos, también desde el **móvil** con Chat Dpto. Compras Princess (capítulo 8).",
  "Recibir en el chat, en la conversación **«Control Pedidos»**, los avisos internos de Control de Pedidos (capítulo 7)."]) s.push(vineta(t));
s.push(h2("Qué no se hace aquí"));
for (const t of ["Cambiar los botones, su orden o la vista del menú: se hace en el panel **Admin** (Manual de administrador).",
  "Ver la agenda de otro compañero: cada agenda es de su usuario.",
  "Borrar mensajes del chat para los demás: «Vaciar chat» y «Eliminar chat» solo los quitan para ti (en el PC y en el móvil).",
  "Usarlo en el móvil o en un Mac: el Organizador es una aplicación de Windows. En un PC donde no se pueden instalar programas, usa la **versión portátil** (capítulo 10)."]) s.push(vineta(t));
s.push(...recuadro("nota", "Si algo no cuadra", ["Si un botón no abre lo que debería, la ruta puede estar mal o no tienes acceso a esa carpeta: avisa a quien administra el Organizador de tu equipo (capítulo 9)."]));

// 2
s.push(h1("2. Conoce la pantalla"));
s.push(p("Al abrir el Organizador ves el **Menú Principal**. Así es la vista completa (la extendida, capítulo 3). Los nombres de los botones son un ejemplo: en tu PC pueden ser otros."));
s.push(...imagen("u_menu", 17, "Menú Principal, vista extendida (datos de ejemplo)."));
s.push(...leyenda([[1, "**Cabecera**: «Menú Principal», el nombre del centro y un saludo con tu nombre. Si no lo has puesto, el Organizador usa el de tu **cuenta de Control de Pedidos** en cuanto entra con ella; puedes cambiarlo cuando quieras en Admin → Mi Usuario."],
  [2, "**Admin**: panel de administración del menú (botones, vista, tu usuario y copias). Pide tu contraseña de Control de Pedidos (con tu cuenta ya guardada, solo la primera vez de cada día) y, al entrar, deja guardada tu cuenta en Mi Usuario si faltaba; lo explica el Manual de administrador."],
  [3, "**Manual**: el manual para consultar, con buscador, y el manual completo en PDF (apartado «El botón Manual»)."],
  [4, "**Accesos rápidos** (dorados): seis botones para lo que más usas. Los nombres largos se cortan, así que conviene ponerles nombres cortos."],
  [5, "**Agenda**, **Calendario** y **Chat**: los tres botones de trabajo diario (capítulos 4, 5 y 7)."],
  [6, "**Botones del menú** (azules): hasta 30 accesos en 6 columnas. Al pasar el ratón por encima cambian de color."],
  [7, "**Versión** instalada. Al pulsarla se ven sus **novedades** (capítulo 9)."]]));
s.push(h2("El botón Manual"));
s.push(...imagen("u_manual", 12, "Manual de uso con una búsqueda («silencio»)."));
s.push(...leyenda([[1, "**Buscador**: escribe una o varias palabras (no importan tildes ni mayúsculas). Salen solo los apartados que las contienen, ya abiertos. ✕ borra la búsqueda."],
  [2, "**Apartados**: un clic los abre o los cierra."],
  [3, "**Abrir el manual completo**: este manual en PDF, con todas las pantallas, en el lector de PDF del equipo."],
  [4, "**Guardar una copia…** del PDF donde elijas (por ejemplo, para enviarlo o imprimirlo)."]]));
s.push(p("Funciona sin conexión, igual que **Ajustes → 📖 Manual de uso** de la app del móvil."));
s.push(h2("Abrir un acceso"));
s.push(p("Pulsa el botón. Según cómo esté configurado, se abre una **carpeta de red** en el Explorador, una **página web** en tu navegador, o un **programa o documento** (un Excel, un PDF, un .exe…)."));
s.push(...imagen("u_submenu", 13, "Un botón con submenú abre una ventana con sus subopciones."));
for (const t of ["Si el botón tiene **submenú**, se abre una ventana pequeña con sus subopciones (hasta 10): pulsa la que necesites y se abre igual que un botón normal.",
  "Si el botón está sin configurar (**«POR DEFINIR»**), al pulsarlo se abre la ventana para configurarlo (nombre, tipo de enlace y ruta)."]) s.push(vineta(t));

// 3
s.push(h1("3. Vista extendida y reducida"));
s.push(p("El menú tiene dos vistas. La **extendida** es la de siempre; la **reducida** es una ventana más pequeña con lo imprescindible, pensada para dejarla a un lado de la pantalla. Se cambia en **Admin → Vista** (Manual de administrador) y se aplica al guardar, sin reiniciar."));
s.push(...imagen("u_vista_reducida", 17, "Vista reducida con 10 botones azules marcados."));
s.push(...tabla(["", "Extendida", "Reducida"], [["Cabecera", "Completa", "Logo y cabecera"], ["Accesos dorados", "Los 6", "Los 4 primeros"],
  ["Agenda / Calendario / Chat", "Sí", "Sí"], ["Botones azules", "Los 30", "Hasta 10, en 2 filas de 5, en su orden numérico"], ["Tamaño de la ventana", "Grande", "Más pequeña"]], [3200, 3200, 3238]));
s.push(...recuadro("consejo", "Los botones que no ves no desaparecen", ["En la vista reducida solo se ocultan: siguen configurados y vuelven a aparecer al pasar a la vista extendida."]));

// 4
s.push(h1("4. Agenda de avisos"));
s.push(p("La **Agenda** («Mis Recordatorios») es tu lista de avisos, separada en **Avisos únicos** y **Repetitivos**. Arriba, un resumen con cuántos hay y cuál es el próximo. Cada aviso es una tarjeta con la hora en grande y su tipo debajo, el título, cuándo salta (la fecha, «Cada viernes», «Todos los días»…), cuánto falta y la antelación (⏰). La franja de la izquierda es azul en los avisos únicos, cian en los repetitivos y gris en los desactivados o ya pasados."));
s.push(...imagen("u_agenda", 16, "Agenda de avisos (datos de ejemplo)."));
s.push(...leyenda([[1, "✏ **Editar** el aviso: abre el formulario con sus datos."], [2, "🗑 **Borrar** el aviso definitivamente."],
  [3, "▶ **Reactivar** un aviso desactivado."], [4, "**Desactivado**: el aviso está en pausa; aparece tachado y en gris, y no saltará hasta que lo reactives."],
  [5, "**Tipo** del aviso, debajo de la hora: Único, Diario, Semanal, Mensual, Anual, Cada hora o Cada 30 min."], [6, "**+ Añadir Aviso** abre el formulario de un aviso nuevo."]]));
s.push(h2("Pausar un aviso sin perderlo"));
s.push(p("Se hace desde la propia ventana emergente del aviso, con **Desactivar evento** (capítulo 6). El aviso queda en la lista, tachado y marcado como DESACTIVADO, hasta que pulses ▶. Es la forma más cómoda de pausar un aviso repetitivo."));
s.push(h2("Crear un aviso"));
s.push(...imagen("u_aviso_nuevo", 9, "Formulario «Nuevo Aviso»."));
s.push(...leyenda([[1, "**Título** del aviso: es lo que verás en la ventana emergente."], [2, "**Repetición**: cuándo se repite (tabla siguiente)."],
  [3, "**Fecha de inicio**. Por defecto, hoy. Se puede escribir (DD-MM-AAAA; también vale 15112026 o 15/11/26)…"],
  [4, "…o elegir en el **calendario 📅** (siguiente imagen)."],
  [5, "**Hora**: dos ruedas, horas y minutos, sin escribir los dos puntos. Se cambian con las flechas, con la rueda del ratón o escribiendo el número. Las flechas de los minutos van de 5 en 5, pero se puede escribir cualquier minuto."],
  [6, "**Mensaje** (opcional): un texto de apoyo que sale en el aviso."],
  [7, "**Avisar con antelación**: días, horas y minutos antes de la hora del aviso."], [8, "**Guardar** crea el aviso; **Cancelar** descarta los cambios."]]));
s.push(...imagen("u_selector_fecha", 6, "Calendario para elegir la fecha."));
s.push(...leyenda([[1, "**◀** mes anterior."], [2, "**▶** mes siguiente (también con Re Pág / Av Pág)."],
  [3, "**Hoy**, en dorado; la fecha que ya estaba elegida, en azul. Un clic en un día lo elige y cierra el calendario."],
  [4, "**Hoy** elige la fecha de hoy. **Cancelar** (o Esc) cierra sin cambiar nada."]]));
s.push(...tabla(["Repetición", "Cuándo salta"], [["Sin repetición", "Una sola vez, en la fecha y hora indicadas."],
  ["Cada 30 minutos / Cada hora", "Desde la fecha de inicio, en el minuto indicado: con :15, a las :15 y a las :45, o a las :15 de cada hora (la rueda de las horas se desactiva)."],
  ["Diariamente", "Todos los días a esa hora, desde la fecha de inicio."], ["Semanalmente", "El mismo día de la semana que la fecha de inicio."],
  ["Mensualmente", "El mismo día del mes."], ["Anualmente", "El mismo día y mes cada año."]], [2800, 6838]));
s.push(...recuadro("consejo", "Ejemplo de antelación", ["Un aviso «Llamar a Suministros Atlántico» el 11-11-2026 a las 11:30 con 1 hora de antelación te avisa ese día a las 10:30. En la lista se ve como «⏰-1h»."]));
s.push(...recuadro("importante", "Deja el Organizador abierto", ["Un aviso sin antelación salta justo a su hora, así que el Organizador tiene que estar abierto en ese momento.",
  "Los avisos con antelación son más permisivos: si abres el Organizador más tarde ese mismo día, el aviso aparece al abrirlo."]));

// 5
s.push(h1("5. Calendario, vacaciones y festivos"));
s.push(p("El **Calendario** muestra el mes (o la semana) con todo lo que tienes apuntado. Dentro de cada día sale una línea por festivo, vacaciones y aviso (con su hora y el principio del título); si no caben, «+N más». La franja de cada línea dice qué es:"));
s.push(...tabla(["Color", "Significado"], [["Dorado", "Hoy (borde y número)."], ["Azul", "Aviso único."], ["Cian", "Aviso repetitivo (y borde del día que has pulsado)."], ["Verde", "Vacaciones."],
  ["Rojo", "Festivo."], ["Gris", "Días del mes anterior o del siguiente."]], [2200, 7438]));
s.push(...imagen("u_calendario_mes", 16, "Calendario del mes (datos de ejemplo)."));
s.push(...leyenda([[1, "**◀ ▶**: mes (o semana) anterior y siguiente. El periodo que estás viendo sale arriba, en grande."], [2, "**Mes / Semana**: cambia la forma de ver el calendario. «Semana» abre la semana de hoy o la del día que hayas elegido."],
  [3, "**Hoy**: vuelve al mes (o a la semana) de hoy."], [4, "**Festivos**: la lista de festivos, donde se añaden y editan."], [5, "**Vacaciones**: la lista de periodos de vacaciones."],
  [6, "**Leyenda** de colores: aviso único, repetitivo, vacaciones, festivo y hoy."], [7, "**Hoy**, en dorado. Pulsa cualquier día para ver su detalle."],
  [8, "**Imprimir**: Agenda del Día, Semanal o Mensual (se abre una página lista para imprimir en tu navegador)."], [9, "La Agenda Mensual imprime el mes que estás viendo."]]));
s.push(...imagen("u_calendario_semana", 16, "Vista Semana: cada día con sus avisos, vacaciones y festivos."));
s.push(h2("Detalle de un día"));
s.push(...imagen("u_detalle_dia", 6, "Detalle del día."));
s.push(p("Al pulsar un día se abre un panel con todo lo de esa fecha: primero los festivos (rojo) y las vacaciones (verde), con el botón **Enviar correo sobre este aviso**, y debajo los avisos de la agenda con su hora. La **Agenda del Día** que se imprime es la del día que hayas elegido (o la de hoy)."));
s.push(h2("Vacaciones y festivos"));
s.push(p("Desde los botones **Vacaciones** y **Festivos** del calendario se gestionan las dos listas. Arriba, un resumen (días de vacaciones del año, festivos que quedan y el próximo). Cada periodo o festivo es una tarjeta con la fecha como la hoja de un calendario, el título, las fechas, cuánto falta y la antelación del aviso. Se agrupan por año; los ya pasados salen en gris y los que están en curso, con la etiqueta «En curso» (o «Hoy»)."));
s.push(...imagen("u_vacaciones", 12, "Periodos de vacaciones."));
s.push(...leyenda([[1, "✏ **Editar** el periodo."], [2, "🗑 **Borrar** el periodo."], [3, "**+ Nuevo Periodo**: título (por ejemplo «Vacaciones de verano»), fechas de inicio y fin (escritas o con el calendario 📅) y, si quieres, con cuánta antelación te avisa el Organizador."]]));
s.push(...imagen("u_festivos", 12, "Días festivos."));
s.push(...leyenda([[1, "**+ Nuevo Festivo**: título, fecha (escrita o con el calendario 📅) y antelación del aviso. Cada fila tiene también ✏ editar y 🗑 borrar."]]));

// 6
s.push(h1("6. Avisos emergentes"));
s.push(p("Cuando llega la hora de un aviso se abre una **ventana emergente** en el centro de la pantalla, con un sonido. Si coinciden varios, salen de uno en uno."));
s.push(h2("Aviso de la agenda"));
s.push(...imagen("u_popup_aviso", 10, "Aviso de la agenda (repetitivo y con antelación)."));
s.push(...leyenda([[1, "**Silenciar hoy** (avisos repetitivos) o **No recordar hoy** (avisos con antelación): lo calla hasta mañana. Los avisos únicos sin antelación no tienen este botón."],
  [2, "**Desactivar evento**: lo pone en pausa en la Agenda; no saltará más hasta que lo reactives con ▶."],
  [3, "**Entendido** cierra la ventana. Si el aviso se repite, volverá a saltar en su próxima ocurrencia."]]));
s.push(h2("Vacaciones y festivos: correo de aviso"));
s.push(...imagen("u_popup_vacaciones", 10, "Aviso de unas vacaciones próximas."));
s.push(...leyenda([[1, "**Enviar correo** abre un borrador con el asunto y el texto ya redactados."], [2, "**Entendido** cierra el aviso."]]));
s.push(...imagen("u_correo", 12, "Borrador de correo de ausencia por vacaciones."));
s.push(...leyenda([[1, "**Asunto**, ya escrito."], [2, "**Cuerpo del correo**: puedes cambiar lo que quieras antes de enviarlo."],
  [3, "**Abrir en cliente de correo**: lo pasa a tu programa de correo, listo para elegir destinatarios y enviar."], [4, "**Copiar**: copia el texto para pegarlo donde quieras."]]));
s.push(h2("Avisos de tus pedidos"));
s.push(...imagen("u_popup_pedidos", 10, "Aviso que llega de Control de Pedidos (ejemplo)."));
s.push(p("Si has guardado tu usuario y contraseña de Control de Pedidos en **Admin → Mi Usuario**, el Organizador te avisa de lo que pasa con **tus pedidos**: cambios de estado y pedidos que llevan días sin avance (con el pedido, el hotel, el estado, el proveedor, el artículo y los días). Se repiten cada cierto tiempo según lo decida Control de Pedidos y solo se cierran con **Entendido**: no se pueden desactivar desde aquí."));
s.push(h2("Alertas de pedidos: todas en una ventana"));
s.push(...imagen("u_popup_resumen", 12, "Resumen de las alertas de pedidos (datos de ejemplo)."));
s.push(p("Los pedidos que llevan días sin respuesta o con la fecha de entrega cerca o pasada ya no salen de uno en uno: llegan **todos juntos en la ventana «Alertas de pedidos»**, con el mismo resumen que recibes en el chat (conversación «Control Pedidos»)."));
s.push(...leyenda([[1, "**Recuentos**: urgentes, avisos, los urgentes de otros hoteles que recibes como supervisión y los que hoy se han reclamado al proveedor por correo."],
  [2, "**Cada pedido**, en su apartado (🔴 Urgentes, 🟡 Avisos, 👁 Supervisión): proveedor, días, hotel, pedido, estado y la causa de la alerta; «📧 Reclamado hoy al proveedor» si se le ha escrito. **Abrir ↗** abre ese pedido en Control de Pedidos."],
  [3, "**Abrir Control Pedidos** abre la web."],
  [4, "**Entendido** (o Escape) cierra la ventana. Con muchos pedidos, la lista se desplaza con la rueda del ratón."]]));
s.push(h2("El Organizador y Control de Pedidos en el mismo PC"));
s.push(p("Control de Pedidos sabe si tienes el Organizador **abierto en el PC desde el que entras**. Si no lo está, a compras y administración les sale una vez al día en la web una ventana con **«🖥️ Abrir el Organizador»** (o descargarlo e instalarlo, también en versión portátil)."));
for (const t of ["**La primera vez en cada PC** (y en cada navegador), pulsa **«🖥️ Abrir el Organizador»** aunque ya lo tengas abierto. El navegador pregunta si permites abrir «Organizador Princess»: acepta (puedes marcar que lo recuerde). El Organizador se abre (si ya estaba abierto, se reinicia una vez) y queda **vinculado con ese navegador**.",
  "Desde entonces, la web **solo te avisa si en ese PC no tienes el Organizador abierto**.",
  "Para que funcione, el Organizador tiene que tener guardada tu cuenta de Control de Pedidos (Admin → Mi Usuario)."]) s.push(vineta(t));
s.push(h2("Saludo del día"));
s.push(...imagen("u_saludo", 10, "Saludo del día."));
s.push(p("La primera vez que abres el Organizador cada día aparece un saludo con tu nombre, cuántos eventos tienes hoy y, si los hay, cuántos pedidos tienen alerta. **Ver eventos** abre el detalle de hoy. Solo sale una vez al día."));

// 7
s.push(h1("7. Chat"));
s.push(p("El **Chat** te conecta con los compañeros que tienen cuenta en Control de Pedidos. Para usarlo hace falta haber guardado tu usuario y contraseña en **Admin → Mi Usuario**: sin ellos, el chat no se abre y te dice dónde configurarlos. Se abre con el botón **Chat** del menú."));
s.push(...imagen("u_chat", 16, "Ventana del chat (datos de ejemplo)."));
s.push(...leyenda([[1, "**Estado** de la conexión: «Conectado» en verde cuando todo va bien."],
  [2, "**Conversaciones**: el canal General, los chats privados y los grupos, cada uno con su foto (o sus iniciales sobre un círculo de color si no tiene). El número entre paréntesis son los mensajes sin leer."],
  [3, "**Nueva conversación**."], [4, "**⋮** Menú de la conversación: **🔔 Sonido de este chat** (apartado «Sonido de los mensajes»), **🧹 Vaciar chat** y, en los chats privados, **🗑 Eliminar chat**."],
  [5, "**Mensajes**: los tuyos, a la derecha en verde; los de los demás, a la izquierda. Cada burbuja lleva la fecha y la hora. Una respuesta lleva arriba el mensaje citado. Un adjunto se abre haciendo clic en él; las imágenes se ven en miniatura. Un **mensaje de voz** (🎤) se escucha con un clic (apartado «Mensajes de voz»). Los **enlaces** salen subrayados en azul y se abren con un clic (apartado «Enlaces y vídeos»)."],
  [6, "Escribe aquí y pulsa **Intro** o **Enviar**."], [7, "😊 **Emoticonos** y respuestas rápidas (siguiente imagen)."],
  [8, "📎 **Adjuntar** una imagen o un documento."], [9, "**Enviar**."],
  [10, "🖼 **Fotos**: cambiar o quitar tu foto de perfil y, en un grupo, la foto del grupo (siguiente apartado)."],
  [11, "**Tarjeta de un enlace de vídeo** (TikTok, YouTube o Instagram): la imagen del vídeo, el sitio, el título y el autor. Un clic la abre en el navegador."]]));
s.push(h2("Copiar, responder, reenviar y eliminar"));
s.push(...tabla(["Quiero…", "Cómo"], [
  ["Copiar un mensaje", "**Doble clic** sobre él (sale «✓ Copiado»), o clic derecho → «Copiar mensaje»."],
  ["Responder citando", "Clic derecho → **↩ Responder**. Encima de la caja de escribir sale «Respondiendo a…» (✕ para quitarlo) y tu respuesta lleva el mensaje citado arriba."],
  ["Reenviar", "Clic derecho → **↪ Reenviar…** y eliges la conversación o el compañero. Vale también para fotos y archivos (no se vuelven a subir). La copia lleva «↪ Reenviado»."],
  ["Eliminar un mensaje mío", "Clic derecho → **🗑 Eliminar**. Pide confirmación y queda como «🚫 Mensaje eliminado» para todos, al momento."],
  ["Ver una imagen", "Pulsa su miniatura."],
  ["Guardar un adjunto", "Clic derecho sobre él → «Abrir», «Guardar como…» o «Copiar nombre del archivo»."],
  ["Editar un documento recibido", "Word, Excel y PowerPoint lo abren en **Vista protegida** (barra amarilla), porque viene de fuera. Si confías en quien lo envió, pulsa **Habilitar edición**. Las macros no se ejecutan sin preguntar."]], [2600, 7038]));
s.push(...recuadro("nota", "Archivos que no se abren solos", ["Por seguridad, el Organizador solo abre directamente fotos, PDF, documentos de Office, texto, audio y vídeo. Cualquier otro archivo (por ejemplo, un programa) se guarda en **Descargas** y se enseña en el Explorador, sin abrirlo."]));
s.push(p("Todo esto funciona igual en la ventana grande y en la burbuja flotante."));
s.push(h2("Vaciar o eliminar un chat"));
s.push(...tabla(["Quiero…", "Cómo"], [
  ["Vaciar una conversación", "**⋮ → 🧹 Vaciar chat**. Desaparecen los mensajes que hay ahora, **solo para ti**, en el PC y en la app del móvil. Los demás siguen viendo los suyos."],
  ["Eliminar un chat privado", "**⋮ → Eliminar chat**. La conversación sale de tu lista (en el PC y en el móvil) con sus mensajes. Solo vuelve a aparecer si esa persona te escribe de nuevo."]], [2600, 7038]));
s.push(p("Ambas opciones piden confirmación. En un grupo no se puede eliminar el chat: para dejarlo, sal del grupo (apartado «Integrantes de un grupo»)."));
s.push(h2("Sonido de los mensajes"));
s.push(p("Cada mensaje nuevo suena. Puedes elegir **un sonido general** y, si quieres, **otro distinto para cada chat o grupo**, o dejar alguno en silencio. Se guarda **solo en este PC**: el móvil tiene sus propios sonidos (capítulo 8)."));
s.push(...imagen("u_sonido_chat", 10, "Sonido de una conversación (datos de ejemplo)."));
s.push(...leyenda([[1, "Elige el sonido: **Como el general**, uno de los **8 tonos** (Clásico, Campanita, Burbuja, Ascendente, Suave, Triple toque, Gota, Timbre), **🔕 Silencio** o **📁 Archivo propio (.wav)…** para usar un sonido de tu PC. Se guarda al momento y suena para que lo oigas."],
  [2, "**▶** vuelve a hacerlo sonar."], [3, "**🔔 Todos los sonidos…** abre la lista completa (Administración → «🔔 Sonidos del chat»), con el sonido general."]]));
s.push(...tabla(["Quiero…", "Cómo"], [
  ["Cambiar el sonido de un chat o grupo", "En la ventana del chat, **⋮ → 🔔 Sonido de este chat…**; en la burbuja, el botón **🔔** de arriba."],
  ["Cambiar el sonido de todos", "**Admin → 🔔 Sonidos del chat** → «Sonido general». Los chats con «Como el general» lo siguen."],
  ["Silenciar un chat", "Elige **🔕 Silencio**: el mensaje llega y se ve, pero sin sonido."]], [2600, 7038]));
s.push(p("Si no cambias nada, todo sigue sonando como siempre (tono «Clásico»). Si el archivo .wav propio se borra o se mueve, suena «Clásico»."));
s.push(h2("Compañeros desactivados o que ya no existen"));
s.push(p("Si un compañero está **desactivado** en Control de Pedidos, junto a su nombre se ve **⏸ Temporalmente desactivado**. Si le escribes, el mensaje no se envía: te avisa y el texto vuelve a la caja de escribir."));
s.push(p("Si se ha **eliminado** su usuario, se ve **⛔ Ya no existe**. Al escribirle te lo dice y te ofrece **eliminar el chat** directamente."));
s.push(h2("Mensajes de voz"));
s.push(p("Los mensajes de voz se **graban en el móvil** (capítulo 8); en el Organizador se **escuchan**. Se ven como **«🎤 Mensaje de voz (0:12)»**, con su duración."));
s.push(...tabla(["Quiero…", "Cómo"], [
  ["Escuchar un mensaje de voz", "**Un clic** sobre él: suena en el propio Organizador, con los altavoces o auriculares del PC."],
  ["Pararlo", "**Otro clic** sobre el mismo mensaje. Si pulsas otro mensaje de voz, el primero se para y suena el nuevo."],
  ["Guardarlo, reenviarlo o eliminarlo (si es tuyo)", "**Clic derecho**, como cualquier otro mensaje."]], [2600, 7038]));
s.push(p("Funciona igual en la ventana grande y en la burbuja flotante. Si el reproductor de Windows no puede reproducirlo, el mensaje se abre con el programa de audio del equipo."));
s.push(h2("Enlaces y vídeos"));
s.push(...tabla(["Quiero…", "Cómo"], [
  ["Abrir un enlace", "**Un clic** sobre el enlace (sale subrayado en azul): se abre en el navegador."],
  ["Ver un vídeo de TikTok, YouTube o Instagram", "Bajo el enlace sale una **tarjeta** con la imagen del vídeo, el título y el autor (marca 11 de la ventana del chat). **Un clic** en ella lo abre en el navegador. Si el sitio no da sus datos, la tarjeta sale solo con su nombre."],
  ["Ver un vídeo enviado como archivo", "Sale con **🎬** y «▶ clic para ver»: **un clic** lo abre con el reproductor de vídeo de Windows."],
  ["Enviar un enlace", "Pégalo en la caja de escribir (Ctrl+V) y envíalo como cualquier mensaje."]], [2600, 7038]));
s.push(p("Los vídeos enviados como archivo tienen el mismo límite que cualquier adjunto: **10 MB**. En el móvil se ven dentro de la propia app (capítulo 8)."));
s.push(h2("Avisos de Control Pedidos"));
s.push(...imagen("u_chat_avisos", 14, "Conversación «Control Pedidos» (avisos de ejemplo)."));
s.push(...leyenda([[1, "**Control Pedidos** aparece en tu lista de conversaciones. Ahí te llegan **tus** avisos (pedidos sin entregar, cambios de estado, techo de gastos…), que suenan y avisan como cualquier mensaje."],
  [2, "En esta conversación **no se puede escribir**: solo llegan avisos. Un aviso se puede **reenviar** a un compañero (clic derecho → «↪ Reenviar…»)."]]));
s.push(p("Qué avisos recibe cada persona se decide en Control de Pedidos (Configuración de avisos)."));
s.push(h2("Integrantes de un grupo"));
s.push(...imagen("u_grupo_info", 8, "Integrantes de un grupo (datos de ejemplo)."));
s.push(p("Con un grupo abierto, **pulsa su foto o su nombre** (arriba, en la conversación) para ver quién está en él y quién lo gestiona."));
s.push(...leyenda([[1, "**Integrantes**, con su foto. «(tú)» eres tú; «gestiona el grupo», quien lo creó."],
  [2, "**➕ Añadir** y **➖ Quitar** compañeros (solo quien gestiona el grupo)."], [3, "**✏ Renombrar** el grupo o **🗑 Eliminarlo** con todos sus mensajes y archivos (solo quien lo gestiona)."],
  [4, "**🚪 Salir del grupo**: cualquier miembro. Si sale quien lo gestiona, pasa a gestionarlo otro miembro."]]));
s.push(p("Cada cambio queda anotado dentro del grupo («👥 Ana ha añadido a Carla») y la lista de conversaciones se actualiza sola para todos. En los grupos creados antes de la versión 4.18.48 no consta quién los creó: puede gestionarlos cualquier miembro, y el primero que lo hace queda como gestor."));
s.push(h2("Emoticonos y respuestas rápidas"));
s.push(...imagen("u_chat_emoticonos", 8, "Panel de emoticonos."));
s.push(...leyenda([[1, "**Emoticonos**: un clic añade el emoticono a lo que estás escribiendo y cierra el panel. Con **Mayús + clic** el panel se queda abierto para poner varios."],
  [2, "**Respuestas rápidas** («👍 Ok», «👌 Perfecto», «🙏 Gracias», «✅ Hecho»…): se añaden igual; luego pulsa Enviar. **Esc** o hacer clic fuera cierran el panel."]]));
s.push(p("El botón 😊 está también en la burbuja flotante. Los emoticonos se ven en color en el panel y en los mensajes. Viajan como texto normal: los ven todos los compañeros, también en el móvil o con una versión anterior del Organizador (en ese caso, de un solo color)."));
s.push(h2("Nueva conversación"));
s.push(...imagen("u_chat_nueva", 9, "Elegir compañeros."));
s.push(...leyenda([[1, "Elige a quién quieres escribir. **Un compañero** → chat privado. **Dos o más** (con Ctrl) → se crea un grupo y te pide un nombre para él."], [2, "**Abrir chat** para empezar."]]));
s.push(h2("Fotos de perfil"));
s.push(p("Cada persona puede poner **su propia foto**, y cualquier miembro de un grupo puede poner **la foto del grupo**. Se ven en la lista de conversaciones, en la cabecera de la conversación, junto a los mensajes de los demás en General y en los grupos, y en la burbuja flotante. Quien no tiene foto aparece con sus **iniciales** sobre un círculo de color (el mismo color en el Organizador y en el móvil)."));
for (const t of ["**Tu foto**: botón **🖼 Fotos** → «Cambiar mi foto…» y elige una imagen (jpg, png, webp…). Se recorta sola en cuadrado. «Quitar mi foto» vuelve a las iniciales.",
  "**Foto de un grupo**: abre el grupo y pulsa **🖼 Fotos** → «Cambiar la foto del grupo…» (o «Quitar la foto del grupo»). Solo aparece con un grupo abierto.",
  "Los cambios se ven al momento en los equipos y móviles de todos. La foto que pongas en el móvil es la misma que en el Organizador, y al revés."]) s.push(vineta(t));
s.push(h2("Enviar imágenes y documentos"));
s.push(p("Hay tres formas de adjuntar. En todas, el Organizador pregunta antes «¿Enviar a …?» con la lista de archivos, y solo se envía si contestas **Sí**:"));
for (const t of ["**📎**: elige el archivo en el Explorador (imágenes png, jpg, gif, bmp, webp y documentos pdf, doc, docx, xls, xlsx).",
  "**Arrastrar y soltar**: arrastra uno o varios archivos desde el Explorador de Windows sobre la ventana del chat o sobre una burbuja.",
  "**Pegar (Ctrl+V)**: con el cursor en la caja de texto, pega una captura de pantalla o archivos copiados en el Explorador. Si lo copiado es texto, se pega como siempre."]) s.push(vineta(t));
s.push(...recuadro("nota", "Límites de los archivos", ["Las imágenes se reducen solas antes de enviarlas. Los documentos se envían tal cual y no pueden pasar de **10 MB**. Al arrastrar o pegar, hasta **5 archivos** a la vez.",
  "Por seguridad, el chat rechaza programas, scripts y archivos con macros (por ejemplo .exe, .bat, .ps1, .lnk, .html, .xlsm o .docm)."]));
s.push(h2("La burbuja flotante"));
s.push(...imagen("u_chat_burbuja", 6, "Burbuja flotante con un mensaje nuevo."));
s.push(p("Cuando te escriben aparece una **burbuja** pequeña abajo a la derecha de la pantalla, con un aviso sonoro. Muestra toda la conversación (sube para ver los mensajes anteriores). Desde ella puedes leer y responder, poner emoticonos con 😊, adjuntar con 📎, **arrastrar archivos** encima o pegarlos con **Ctrl+V**, y enviar con ➤. **🔔** cambia el sonido de esa conversación, **✕** la cierra y **⤢** abre la ventana completa del chat. Si te escriben varias personas, se apilan varias burbujas."));
s.push(...recuadro("consejo", "La conversación sigue en la burbuja", ["Si tienes abierta la ventana grande del chat en una conversación y la otra persona contesta, la ventana grande se cierra y la conversación sigue en la burbuja. Lo que estuvieras escribiendo pasa a la burbuja, no se pierde. Para volver a la ventana grande, pulsa ⤢.", "Lo mismo al escribir tú: en cuanto envías un mensaje o un archivo desde la ventana grande, se cierra y la conversación sigue en la burbuja, igual que en el equipo de quien lo recibe. La ventana grande queda para buscar contactos y empezar conversaciones."]));

// 8
s.push(h1("8. El chat en el móvil"));
s.push(p("**Chat Dpto. Compras Princess** es el mismo chat en un móvil Android: las mismas conversaciones, la misma cuenta de Control de Pedidos y los mismos emoticonos. Puedes estar conectado **a la vez** en el Organizador y en el móvil: los mensajes llegan a los dos, también los que escribes tú desde el otro."));
s.push(...tabla(["", "Organizador (Windows)", "Chat Dpto. Compras Princess (Android)"], [
  ["Conversaciones, privados y grupos", "Sí", "Sí"], ["Emoticonos y respuestas rápidas", "Sí", "Sí"],
  ["Enviar fotos y documentos", "📎, arrastrar o Ctrl+V", "Cámara, galería o documento"],
  ["Mensajes de voz", "Escucharlos (un clic)", "Grabarlos (mantener pulsado 🎤) y escucharlos"],
  ["Enlaces y vídeos", "Enlaces pulsables y tarjeta de los vídeos web; los vídeos enviados se abren con el reproductor de Windows", "Enlaces pulsables y tarjeta de los vídeos web; los vídeos enviados se ven dentro de la app"],
  ["Foto de perfil (tuya y de los grupos)", "🖼 Fotos, en la ventana del chat", "Ajustes → Mi foto (galería o cámara); la del grupo, en su cabecera"],
  ["Avisos de mensajes nuevos", "Burbuja flotante con sonido", "Notificación del móvil, también con la app cerrada"],
  ["Sonido de los mensajes (general y de cada chat o grupo)", "8 tonos, un .wav del PC o silencio (⋮ del chat, 🔔 de la burbuja o Admin)", "Tonos del móvil o silencio (Ajustes y ⋮ del chat)"],
  ["Orden de las conversaciones", "General arriba y después por el último mensaje", "General y «Control Pedidos» fijos arriba; debajo, la última utilizada primero"],
  ["Agenda, calendario, accesos y avisos de pedidos", "Sí", "No: solo el chat"],
  ["Actualizaciones", "Aviso «Actualizar ahora»", "Aviso al abrir la app"]], [3300, 3169, 3169]));
s.push(h2("Instalarla la primera vez"));
s.push(p("En el Organizador, abre el **Chat** y pulsa **📱 Chat en el móvil**: se abre esta ventana con un código QR."));
s.push(...imagen("u_chat_movil", 13, "Ventana «Chat en el móvil»."));
s.push(...leyenda([[1, "**Código QR**: escanéalo con la cámara del móvil. Lleva a la página de descarga de la última versión."],
  [2, "**Los pasos** para instalarla y dejarla lista."], [3, "**El enlace**, por si prefieres abrirlo a mano o enviártelo al móvil."],
  [4, "**Cómo se actualiza** (apartado siguiente)."]]));
s.push(...pasos(["En la página que se abre, toca el archivo **ChatPrincess_….apk** para descargarlo. Si el navegador avisa de que el archivo **«puede ser dañino»**, pulsa **Descargar de todas formas**.",
  "Abre el archivo descargado (desde la notificación de descarga o la app **Archivos**). La primera vez, Android pregunta si permites **«Instalar apps desconocidas»** desde el navegador o la app de archivos: actívalo, vuelve atrás y pulsa **Instalar**.",
  "Si aparece **Google Play Protect** («App no segura», «App desconocida» o «Bloqueada por Play Protect»), toca **Más detalles** y después **Instalar de todas formas** (en algunos móviles, **Instalar sin analizar**). Si pregunta si quieres **enviar la app para analizarla**, puedes contestar lo que prefieras: no cambia nada en la instalación.",
  "Abre **Chat Dpto. Compras Princess** y entra con tu **usuario y contraseña de Control de Pedidos**, los mismos del Organizador.",
  "Acepta las **notificaciones**.",
  "En **Ajustes** de la app, pulsa **«Quitar el ahorro de batería»**. En algunos móviles (Xiaomi, Huawei, Oppo…) hay que permitir además el «inicio automático»."]));
s.push(...recuadro("importante", "¿Por qué avisa Android de que puede ser peligrosa?", ["Android y Google Play Protect avisan de **cualquier app que no se instala desde Google Play**, y más si la usa poca gente y pide permisos para funcionar en segundo plano, arrancar con el móvil o instalar sus propias actualizaciones. Chat Dpto. Compras Princess necesita esos permisos para avisarte de los mensajes con la app cerrada y para actualizarse sola.",
  "Es la app del departamento, publicada en su repositorio oficial, y cada versión va firmada siempre con la misma clave. Descárgala **solo** desde el código QR del Organizador o desde su enlace; si alguien te la pasa por otro medio (WhatsApp, correo…), no la instales."]));
s.push(...recuadro("nota", "El aviso fijo «Chat conectado»", ["Mientras la app mantiene la conexión verás un aviso fijo «Chat conectado» en la barra de notificaciones. Es lo que permite que te avise de los mensajes con la app cerrada; al encender el móvil se vuelve a conectar solo."]));
s.push(...recuadro("consejo", "El manual, también en la app", ["En el móvil, **Ajustes → 📖 Manual de uso** explica todo esto sin necesidad de conexión, con un buscador (por ejemplo, «voz» o «batería»). Al final tiene el enlace a este manual completo en PDF."]));
s.push(h2("Orden de las conversaciones y sonidos"));
for (const t of ["**Arriba, siempre fijos**, el chat **General** y **«Control Pedidos»**. Debajo, las demás conversaciones: la **última que has usado** (con un mensaje enviado o recibido, o al abrirla en el móvil) va la primera.",
  "**Sonido general**: Ajustes → Sonidos de los mensajes → **Cambiar** (selector de tonos del móvil).",
  "**Sonido de un chat o grupo**: menú **⋮** de la conversación (o mantenerla pulsada en la lista) → **🔔 Sonido de este chat**: «Elegir tono…», «🔕 Silencio» o «Como el general». En Ajustes se ven los que tienen sonido propio.",
  "Los sonidos se guardan **solo en el móvil**: los del Organizador se eligen aparte (capítulo 7)."]) s.push(vineta(t));
s.push(h2("Mensajes de voz"));
s.push(p("Con la caja de escribir **vacía**, a su derecha aparece el **🎤** (cuando escribes algo, cambia por el botón de enviar)."));
s.push(...pasos(["**Mantén pulsado el 🎤** y habla. Mientras grabas, en lugar de la caja de escribir se ve **🔴** y el tiempo que llevas.",
  "**Suelta** para enviarlo.",
  "Si no quieres enviarlo, **desliza el dedo a la izquierda** antes de soltar: cuando aparece **«Suelta para cancelar»**, suelta y no se envía nada.",
  "Para **escucharlo**, pulsa **▶** en la burbuja del mensaje (⏸ lo para); la barra muestra lo que lleva."]));
s.push(p("La primera vez, Android pregunta si la app puede **usar el micrófono**: pulsa **Permitir**. Un mensaje de voz dura como mucho **3 minutos**: al llegar, se envía solo. Si lo pulsas sin mantenerlo, la app te recuerda que hay que mantenerlo pulsado. Como cualquier mensaje, manteniéndolo pulsado se puede **responder, reenviar, guardar, compartir** o **eliminar** (si es tuyo)."));
s.push(h2("Enlaces y vídeos"));
s.push(p("Los **enlaces** de los mensajes salen subrayados: tócalos y se abren en su app (TikTok, YouTube…) o en el navegador. Bajo un enlace de **TikTok, YouTube o Instagram** sale una **tarjeta** con la imagen del vídeo, el título y el autor; tócala para verlo."));
s.push(p("Un **vídeo enviado como archivo** (📎 → «Documento», hasta 10 MB) sale con **▶**: tócalo y se ve **dentro de la app**, a pantalla completa (✕ lo cierra). Nunca empieza solo."));
s.push(h2("Cómo se actualiza"));
s.push(...pasos(["Al abrir la app, si hay una versión nueva, aparece el aviso **«Nueva versión…»** con sus novedades.",
  "Pulsa **Descargar e instalar**: la app la descarga y comprueba que es la publicada (SHA-256).",
  "Android muestra su pantalla de instalación: pulsa **Actualizar**. La primera vez pedirá permitir que **Chat Dpto. Compras Princess** instale apps. Si vuelve a salir **Play Protect**, igual que al instalarla: **Más detalles → Instalar de todas formas**.",
  "No se pierde nada: la sesión y las conversaciones siguen igual."]));
s.push(p("También puedes buscarla cuando quieras en **Ajustes → Buscar actualización**. Android no deja instalar sin confirmar, por eso el último paso siempre lo haces tú."));
s.push(...recuadro("consejo", "Cerrar sesión en el móvil", ["En **Ajustes → Cerrar sesión** se borran del móvil el usuario y la contraseña y deja de avisar. Hazlo si cambias de móvil o si el móvil no es solo tuyo."]));

s.push(h1("9. Actualizar la aplicación"));
s.push(p("Al arrancar, y después cada 2 horas aproximadamente, el Organizador comprueba si hay una **versión nueva** publicada. Si la hay, se abre la ventana «Actualización disponible»."));
s.push(...imagen("u_actualizacion", 11, "Actualización disponible (ejemplo)."));
s.push(...leyenda([[1, "**Novedades** de la versión nueva."], [2, "**Actualizar ahora**: lo hace todo solo (pasos siguientes)."], [3, "**Recordar después**, si prefieres hacerlo más tarde."]]));
s.push(...pasos(["Pulsa **Actualizar ahora**. El Organizador descarga la versión nueva y comprueba que el archivo es el publicado (SHA-256); si no coincide, lo borra y te pide reintentar.",
  "Windows pregunta si permites que el instalador haga cambios: contesta **Sí**.",
  "El Organizador se cierra, se instala la versión nueva (solo verás una barra de progreso) y **vuelve a abrirse solo**, con un mensaje «Organizador actualizado». Tu configuración y tu agenda se mantienen."]));
s.push(p("En la **versión portátil** (capítulo 10) no hay instalador ni pregunta de Windows: se descarga, se comprueba y el Organizador se cierra y se vuelve a abrir ya actualizado, en la misma carpeta."));
s.push(...recuadro("nota", "Si algo no va", ["Si contestas **No** a la pregunta de Windows, la ventana ofrece **Instalar** para volver a intentarlo y **Abrir carpeta** para ver el instalador descargado y abrirlo a mano."]));
s.push(h2("Nueva versión detectada"));
s.push(p("Si la versión nueva se instaló con **Actualizar ahora**, no aparece nada más: se mantienen tu configuración y tu agenda. La primera vez que se abre el Organizador en un PC tampoco pregunta nada. Si el instalador se abrió a mano sobre una versión anterior, la primera vez que abres la versión nueva aparece esta ventana, que pregunta cómo continuar:"));
s.push(...imagen("u_nueva_version", 10, "Nueva versión detectada."));
s.push(...leyenda([[1, "**Solo actualizar versión**: mantiene tu configuración y tu agenda. Es la opción normal."],
  [2, "**Instalación desde cero**: borra la configuración y la agenda."], [3, "Con «desde cero», puedes hacer antes una **copia de seguridad** de la agenda (vacaciones y festivos incluidos) en la carpeta que elijas."],
  [4, "**Confirmar**."]]));
s.push(...recuadro("importante", "Elige «Solo actualizar versión»", ["La instalación desde cero es una restauración completa: úsala solo si te lo pide quien administra el Organizador."]));
s.push(h2("Cierre automático a las 22:00"));
s.push(p("Cada día a las **22:00** el Organizador guarda tu agenda y se cierra solo. Antes deja en pantalla, por encima de las demás ventanas, el aviso **«Fin de la jornada: reinicia el equipo»**, que se queda aunque el Organizador ya esté cerrado y explica por qué conviene reiniciar: libera la memoria, aplica las actualizaciones de Windows que esperan un reinicio y mañana se empieza con las conexiones limpias."));
s.push(p("**Reiniciar ahora** reinicia Windows en 1 minuto (guarda antes lo que tengas abierto). **Entendido** cierra el aviso sin reiniciar."));
s.push(p("Si abres el Organizador después de las 22:00, ya no se cierra hasta las 22:00 del día siguiente. Si el PC estaba en suspensión a esa hora y se despierta poco después, se cierra al despertar."));
s.push(...recuadro("nota", "Una sola ventana a la vez", ["Solo puede haber un Organizador abierto. Si lo arrancas por segunda vez, se cierra el anterior y continúa el nuevo, para evitar avisos duplicados."]));

s.push(h2("Novedades de cada versión"));
s.push(...imagen("u_notas_version", 11, "Novedades de la versión instalada."));
s.push(p("Pulsa el **número de versión** (abajo a la derecha en el menú principal, en Administración o en Configuración) para ver las novedades de esa versión. **Todas las versiones** (1) muestra las de todas; **Ver en GitHub**, la página de versiones."));
s.push(h2("Tus datos se conservan"));
s.push(p("Actualizar nunca borra nada, y desde la versión 4.18.62 **desinstalar tampoco**: si desinstalas y vuelves a instalar, encontrarás tu configuración, tu agenda y «Mi Usuario» como los dejaste. Para empezar de cero en un PC, quien administra el Organizador tiene en Admin el botón **♻ Borrado completo y reinicio limpio** (Manual de administrador)."));

// 10
s.push(h1("10. Versión portátil"));
s.push(p("Para los PC que **no permiten instalar programas**, cada versión se publica también como **OrganizadorPrincess_Portatil_v….zip**, en la misma página de descargas que el instalador (también la ofrece la ventana «Abrir el Organizador» de Control de Pedidos). Es el mismo programa: misma agenda, configuración, chat y manual."));
s.push(...pasos(["Descomprime el .zip y abre **OrganizadorPrincess.exe**. No pide permisos de administrador.",
  "La primera vez te pregunta **en qué carpeta guardarlo** (siguiente imagen). Se copia allí y se vuelve a abrir desde esa carpeta: es la que arranca y la que se actualiza.",
  "Si más adelante abres otra copia (por ejemplo, la que quedó en Descargas), te dice dónde está la tuya y la abre."]));
s.push(...imagen("u_portatil", 13, "Primera vez de la versión portátil."));
s.push(...leyenda([[1, "**Carpeta** donde se guarda. Propone Documentos\\Organizador Princess."], [2, "**Cambiar…** para elegir otra. «Dejarlo donde está ahora» usa la carpeta desde la que lo has abierto."],
  [3, "**Arrancar al iniciar sesión** (acceso directo en la carpeta de Inicio de Windows) y **acceso directo en el escritorio**. Se pueden desmarcar."],
  [4, "**Guardar aquí**. «Ahora no» lo deja para la próxima vez."]]));
s.push(...recuadro("nota", "Se actualiza sola", ["Igual que la instalada: al pulsar «Actualizar ahora» descarga la versión nueva, comprueba su SHA-256 y se vuelve a abrir ya actualizada (capítulo 9). Si ya tienes el Organizador **instalado**, no necesitas la portátil."]));

// 11
s.push(h1("11. Problemas frecuentes"));
s.push(...tabla(["Problema", "Qué hacer"], [
  ["Un botón no abre nada o da error", "Comprueba que tienes acceso a la red (carpetas) o a Internet (webs). Si sigue igual, la ruta puede estar mal: díselo a quien administra el Organizador."],
  ["Un botón dice «POR DEFINIR»", "Está sin configurar. Púlsalo para configurarlo (o pide que lo configuren)."],
  ["No me salta un aviso", "Revisa en la Agenda que no esté DESACTIVADO, que la fecha y la hora son correctas y que el Organizador estaba abierto a esa hora. Puede haberse callado con «Silenciar hoy»."],
  ["No me sale el saludo", "Solo aparece la primera vez que abres el Organizador cada día."],
  ["No me llegan avisos de pedidos", "Revisa Admin → Mi Usuario: tu usuario y contraseña de Control de Pedidos deben estar guardados y ser los que usas allí."],
  ["El chat dice que no hay credenciales", "Entra en Admin con tu contraseña de Control de Pedidos: tu cuenta se guarda sola en Mi Usuario y el chat se conecta. También puedes escribirla en Admin → Mi Usuario."],
  ["El móvil no avisa de los mensajes", "Comprueba que la app tiene permiso de notificaciones, que se ve el aviso «Chat conectado» y quita el ahorro de batería (Ajustes de la app)."],
  ["«Admin» me pide una contraseña", "Es la de tu cuenta de Control de Pedidos. Tras 3 fallos se bloquea 5 minutos. Si no tienes cuenta, pulsa «Crear acceso» (Manual de administrador)."],
  ["Error al comprobar actualizaciones", "Pulsa «Copiar texto» en la ventana de error y envíaselo a informática. No impide trabajar."],
  ["Control de Pedidos dice que no tengo el Organizador abierto, pero sí lo está", "La primera vez en ese PC y navegador hay que pulsar «🖥️ Abrir el Organizador» en el aviso de la web para vincularlos (capítulo 6)."],
  ["En la conversación «Control Pedidos» no puedo escribir", "Es normal: solo recibe avisos. Para comentarlos, reenvíalos a un compañero."],
  ["En este PC no me deja instalar el Organizador", "Usa la versión portátil (capítulo 10)."]], [3300, 6338]));
s.push(h2("Referencia rápida"));
s.push(...tabla(["Quiero…", "Cómo"], [["Abrir una carpeta, web o programa", "Pulsar su botón del menú"], ["Apuntar un recordatorio", "Agenda → + Añadir Aviso"],
  ["Pausar un aviso", "En su ventana emergente, «Desactivar evento»"], ["Ver vacaciones y festivos", "Calendario → Vacaciones / Festivos"],
  ["Imprimir la agenda", "Calendario → Agenda del Día / Semanal / Mensual"], ["Escribir a un compañero", "Chat → Nueva conversación"],
  ["Enviar un archivo por el chat", "📎, arrastrarlo a la ventana o Ctrl+V"], ["Cambiar mi nombre o mis credenciales", "Admin → Mi Usuario"],
  ["Tener el chat en el móvil", "Chat → 📱 Chat en el móvil (código QR)"],
  ["Responder, reenviar o eliminar un mensaje", "Clic derecho sobre el mensaje"], ["Ver las novedades de la versión", "Pulsar el número de versión"],
  ["Consultar el manual o abrir este PDF", "Botón Manual del menú (buscador y «Abrir el manual completo»), o «Manual de Usuario» en el menú Inicio de Windows"]], [4000, 5638]));

L.generar(process.argv[2] || "salida/Manual_Usuario_OrganizadorPrincess.docx", "Manual de usuario — Organizador Princess", "de usuario", s);
