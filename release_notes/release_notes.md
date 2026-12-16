# ✨ Organizador Princess v4.18.90

## 🫧 Después de escribir, la conversación sigue en la burbuja

- Al **enviar un mensaje o un archivo** desde la ventana grande del chat, la ventana se cierra sola y la conversación sigue en la **burbuja**, igual que en el equipo de quien lo recibe. La ventana grande queda para buscar contactos y empezar o retomar conversaciones.
- Vale para chats con una persona, grupos y el General, también al empezar una conversación nueva.
- Con un archivo, la ventana se cierra cuando ya se ha enviado; si se estaba escribiendo algo, pasa a la caja de la burbuja.
- Si el mensaje no llega a enviarse (la otra persona está desactivada), el texto vuelve a la caja de la burbuja y se avisa.
- Además, un mensaje que llega mientras la burbuja está cargando la conversación ya sale debajo, en su sitio (antes podía quedar por encima de los anteriores).
- Para un equipo concreto se puede desactivar en `config.json` con `"chat_seguir_en_burbuja": false`.
- Manual de usuario al día.

---

# ✨ Organizador Princess v4.18.88

## 💬 El chat vuelve a conectarse solo

Algunos equipos dejaban de recibir los mensajes del chat y los avisos de Control de Pedidos hasta cerrar y abrir el Organizador.

- **Se reconecta solo** cuando se corta la conexión: al despertar el PC por la mañana, tras un corte de red o de Wi-Fi, cuando se actualiza el servidor del chat o si al encender el equipo todavía no había red. Antes, en esos casos, había que cerrar y abrir el Organizador.
- **Los mensajes que llegan durante el corte ya no se pierden:** al volver la conexión salen con su burbuja y su sonido, como si hubieran llegado en su momento.
- Si la sesión del día anterior ya no vale, el Organizador entra de nuevo solo con tu usuario de «Mi Usuario». Si tu contraseña de Control de Pedidos ha cambiado, no insiste (para no bloquear tu cuenta): basta con poner la nueva en Administración → «Mi Usuario».
- No cambia nada de lo que se ve.

---

# ✨ Organizador Princess v4.18.86

## 🔔 Alertas de pedidos en una sola ventana

Control de Pedidos (v12.34.56) agrupa las alertas diarias de pedidos: cada persona recibe un solo mensaje en el chat y un solo aviso en el Organizador con todos sus pedidos, en vez de uno por pedido.

- **Ventana «Alertas de pedidos»**, con el mismo aspecto que el resto del Organizador (azul marino y dorado):
  - arriba, el número de pedidos y la fecha, y pastillas con los **urgentes**, los **avisos**, los urgentes de otros hoteles que llegan como **supervisión** y los **reclamados hoy** al proveedor por correo;
  - debajo, los pedidos por apartados (🔴 Urgentes, 🟡 Avisos, 👁 Supervisión), cada uno en una tarjeta con franja de color: proveedor, días, hotel, pedido, estado, la causa de la alerta (días sin respuesta o fecha de entrega) y «📧 Reclamado hoy al proveedor» si se le ha escrito;
  - **«Abrir ↗»** abre ese pedido en Control de Pedidos y **«Abrir Control Pedidos»**, la web;
  - con muchos pedidos, la lista se desplaza con la rueda del ratón; **«Entendido»** o Escape la cierran, y se cierra sola a los 10 minutos si nadie la atiende, como los demás avisos de Control de Pedidos.
- Cuando el Organizador recibe **varias alertas a la vez** (por ejemplo, al abrirlo por la mañana), también salen todas en esta ventana. Una sola alerta sigue saliendo en la ventana de siempre.
- Los demás avisos (cambios de estado, techo, familias repetidas, agenda, vacaciones y festivos) no cambian.
- Manual de usuario al día, con la ventana nueva (datos de ejemplo).

---

# ✨ Organizador Princess v4.18.84

## 🌙 Cierre automático a las 22:00 con aviso para reiniciar el equipo

Petición de Víctor (3 dic 2026): «que el Organizador de escritorio se cierre solo todos los días a las 22:00, pero que primero lance un mensaje bonito que quede en la pantalla sobre cualquier otra aplicación indicando que debería reiniciar el equipo».

- **A las 22:00** el Organizador guarda tu agenda y se cierra solo, como al pulsar la ✕.
- **Antes**, deja en pantalla el aviso **«Fin de la jornada: reinicia el equipo»**. Queda por encima de cualquier otra ventana y sigue ahí aunque el Organizador ya esté cerrado. Explica por qué conviene reiniciar, con motivos reales:
  - libera la memoria y los recursos acumulados durante el día;
  - aplica las actualizaciones de Windows y del antivirus que esperan un reinicio;
  - cierra las conexiones y sesiones abiertas;
  - al volver a abrirse, el Organizador busca versión nueva, sincroniza la agenda y se conecta otra vez al chat y a los avisos de pedidos.
- **Botones:** «🔄 Reiniciar ahora» pregunta y reinicia Windows en 1 minuto (Windows avisa; guarda antes lo que tengas abierto). «Entendido» cierra el aviso.
- **Solo si estaba abierto a esa hora:** si lo abres después de las 22:00, sigue abierto hasta las 22:00 del día siguiente. Si el PC estaba en suspensión y se despierta antes de las 0:00, se cierra al despertar; si se despierta más tarde (por la mañana), no.
- **Para un equipo concreto:** en `config.json` se puede desactivar (`"cierre_diario": {"activo": false}`) o cambiar la hora (`"cierre_diario": {"hora": "21:30"}`).
- Funciona igual en la versión instalada y en la portátil.

---

# ✨ Organizador Princess v4.18.82

## 🔄 «Actualizar ahora» sin el aviso de «no se puede borrar»

Petición de Víctor (3 dic 2026): al instalar la versión nueva con «Actualizar ahora» salía que no se podía borrar la anterior.

- **Por qué pasaba:** el instalador cerraba el Organizador al empezar, pero no comprobaba que Windows hubiera soltado el programa anterior cuando iba a copiar el nuevo. Si seguía ocupado (el antivirus revisándolo, otra sesión de Windows con el Organizador abierto o un cierre lento), no se podía sustituir.
- **En el instalador** (se nota ya en esta actualización): justo antes de copiar, comprueba si el programa anterior sigue en uso y lo vuelve a cerrar, hasta unos 12 segundos. Si aun así Windows no lo suelta, lo aparta con otro nombre (`OrganizadorPrincess.exe.anterior1`), porque Windows deja renombrar un programa abierto aunque no deje borrarlo, y la versión nueva se copia en su sitio. Lo apartado se borra al terminar o en la siguiente instalación.
- **En el Organizador** (se nota a partir de la actualización siguiente, porque «Actualizar ahora» lo ejecuta la versión que ya estaba instalada): en cuanto el instalador arranca, el Organizador se cierra solo como al pulsar la ✕, guardando la agenda, en vez de esperar a que el instalador lo cierre a la fuerza.
- No cambia nada de tus datos, la configuración ni la copia portátil.

---

# ✨ Organizador Princess v4.18.80

## 🔒 Chat más seguro

Petición de Víctor (25 nov 2026): «Con el chat del organizador de escritorio, ¿hay que realizar algún arreglo de seguridad?».

- Se revisó todo lo que hace el chat con lo que llega de otros: archivos, imágenes, voz, vídeos y enlaces, además de la conexión y la sesión. Lo importante ya estaba bien: solo se abren directamente tipos inofensivos (fotos, PDF, Office, texto, audio y vídeo); cualquier otro, por ejemplo un programa, solo se enseña en el Explorador. Las descargas solo vienen del almacén del chat, los nombres de archivo se limpian, los enlaces solo se abren si son páginas web normales y la contraseña va cifrada con Windows.
- **Lo que faltaba:** los archivos del chat se guardan ahora con la **marca de Internet**, como los navegadores. Así Word, Excel y PowerPoint los abren en **Vista protegida** y no ejecutan macros, el lector de PDF los abre en modo protegido y Windows avisa antes de ejecutar cualquier cosa. Antes, un `.doc` o `.xls` con macros recibido por el chat se abría como un archivo de confianza del PC. Si confías en quien lo envió, pulsa «Habilitar edición».
- Un ajuste avanzado (`chat_hosts_adjuntos` de `config.json`) escrito sin el punto inicial ya no acepta otros dominios que solo terminan igual.

## 🎬 Vídeos adjuntos

- Corregido: los vídeos enviados como archivo se abren con el reproductor de Windows al pulsarlos, como anunciaba la v4.18.74. Hasta ahora solo se enseñaban en la carpeta Descargas.

---

# ✨ Organizador Princess v4.18.78

## 👤 «Mi Usuario» se rellena solo

Petición de Víctor (22 nov 2026): «si el usuario está registrado en Control Pedidos, que directamente quede cumplimentado este apartado sin necesidad de que se tenga que rellenar, siempre editable por si se quiere modificar el usuario».

- Al entrar en **Admin** con tu contraseña de Control de Pedidos, si **Mi Usuario** todavía no tenía tu cuenta, se guarda sola (tu usuario de Windows y esa contraseña, cifrada como siempre). El chat y los avisos de tus pedidos se ponen en marcha al momento, sin reiniciar.
- Si tu contraseña de Control de Pedidos cambió, se actualiza sola la próxima vez que entres en Admin.
- **Siempre editable**: en Mi Usuario se puede cambiar. Un usuario distinto puesto allí a mano no se sustituye nunca. Si el campo «Usuario» está vacío, se propone tu usuario de Windows.

## 🔑 La contraseña de Admin, una vez al día

Decisión de Víctor (22 nov 2026): con la cuenta ya guardada en Mi Usuario, Admin pide la contraseña (la misma de Control de Pedidos) solo la **primera vez de cada día**. El resto del día se abre directamente. Sin cuenta guardada se pide como siempre.

## Correcciones

- Los textos de Mi Usuario hablaban todavía de Telegram y no llevaban tildes.

---

# ✨ Organizador Princess v4.18.76

## 🔔 Sonidos del chat a tu gusto

Petición de Víctor (20 nov 2026): «quiero que desde Herramientas o Administrador se pueda cambiar el sonido de los mensajes, pudiendo elegir diferentes según el chat o grupo».

- **Un sonido general y otro para cada chat o grupo.** Hasta ahora todos los mensajes sonaban con el mismo doble pitido de los avisos. Sin cambiar nada, sigue sonando igual («Clásico»).
- **Qué se puede elegir:** 8 tonos incluidos (Clásico, Campanita, Burbuja, Ascendente, Suave, Triple toque, Gota y Timbre), un sonido **.wav** de tu PC o **«🔕 Silencio»**. Con ▶ se escucha antes de elegirlo.
- **Dónde:** en el menú **⋮** de cada conversación («🔔 Sonido de este chat»), en el botón **🔔** de la burbuja y en **Administración → «🔔 Sonidos del chat»**, con el sonido general y la lista de todas tus conversaciones.
- Cada persona elige los suyos y se guardan **solo en este equipo**. El móvil tiene sus propios sonidos en Ajustes.

## 📖 Manual para consultar

Petición de Víctor (20 nov 2026): «que el botón manual del organizador funcione como el del chat móvil, que al pulsar se pueda realizar consultas y también descargar el manual completo».

- El botón **Manual** abre la ventana **«📖 Manual de uso»**: un **buscador** (no importan tildes ni mayúsculas) y los apartados del manual, que se abren y se cierran con un clic. Con una búsqueda escrita salen solo los apartados que hablan de ello, ya abiertos.
- Abajo, **«📄 Abrir el manual completo»** (el PDF de siempre) y **«💾 Guardar una copia…»** para descargarlo donde quieras.
- Funciona sin conexión. Manuales de usuario y de administrador actualizados.

## Correcciones

- La compilación automática no se paraba si fallaba la prueba de la sincronización de la agenda.
- El manual de usuario decía que la agenda es «de cada PC»: desde la v4.18.66 va con el usuario de Control de Pedidos.

---

# ✨ Organizador Princess v4.18.74

## 🎬 Enlaces y vídeos en el chat

Petición de Víctor (19 nov 2026): «¿se podría poner reproductor de vídeos o vídeos web si se envían?», también en el chat de escritorio.

- **Enlaces pulsables.** Los enlaces de los mensajes salen subrayados en azul; con un clic se abren en el navegador.
- **Tarjeta de los enlaces de vídeo.** Bajo un enlace de TikTok, YouTube o Instagram sale una tarjeta con la imagen del vídeo, el sitio, el título y el autor. Un clic la abre. Los datos los da el servidor del chat (v1.9.0); si no puede, la tarjeta sale solo con el nombre del sitio.
- **Vídeos adjuntos.** Los vídeos enviados como archivo salen con 🎬 y «▶ clic para ver»: un clic los abre con el reproductor de Windows.
- En la ventana del chat y en la burbuja.

---

# ✨ Organizador Princess v4.18.72

## 🎨 Agenda, Calendario, Vacaciones y Festivos con aspecto nuevo

- **Calendario más claro.** Cada día muestra una línea por festivo, vacaciones y aviso, con su hora y el principio del título (si no caben, «+N más»). Hoy va con borde y número dorados, el día que pulsas en cian y los días del mes anterior y siguiente en gris.
- **Botón «Hoy»** para volver al mes o a la semana actual, y leyenda de colores en lugar de iconos.
- **En la vista Semana** se puede pulsar cualquier parte del día, no solo la cabecera.
- **El detalle del día** muestra cada cosa en una tarjeta del color de su tipo y la fecha completa («28 de noviembre de 2026»).
- **Agenda**: avisos únicos y repetitivos por separado, cada uno con la hora en grande, cuándo salta («Cada viernes», «Día 5 de cada mes»…), cuánto falta y la antelación. Arriba, cuántos hay y cuál es el próximo.
- **Vacaciones y Festivos**: tarjetas con la fecha como la hoja de un calendario, cuánto falta y la antelación del aviso. Arriba, los días de vacaciones del año, los festivos que quedan y el próximo. Lo ya pasado sale en gris y lo que está en curso, marcado.
- El calendario ya no tiene botón «Chat»: el chat está en el menú principal.
- Corregido: el botón «Nuevo Periodo» salía con otra letra.

---

# ✨ Organizador Princess v4.18.70

## 🎤 Mensajes de voz en el chat

- **Los compañeros ya pueden enviar mensajes de voz desde la app del móvil.** En el Organizador se ven como «🎤 Mensaje de voz (0:12)», con su duración.
- **Un clic en el mensaje lo escucha** en el propio Organizador; otro clic lo para. Solo suena uno a la vez. Funciona igual en la ventana del chat y en las burbujas.
- Si el reproductor de Windows no puede reproducirlo, se abre con el programa de audio predeterminado del equipo.
- Los mensajes de voz se graban desde el móvil: en el Organizador solo se escuchan. Se pueden reenviar, guardar y eliminar como cualquier otro mensaje.
- Necesita el servidor del chat v1.8.0.

---

# ✨ Organizador Princess v4.18.68

## 🗓️ Tu agenda, la misma en todos tus PC

*(Primera versión con la agenda sincronizada: la 4.18.66 no llegó a publicarse.)*

- **La agenda, las vacaciones y los festivos se guardan ahora con tu usuario de Control de Pedidos** (el mismo con el que entras al chat). Si entras con ese usuario en otro PC, tendrás allí la misma agenda.
- **Lo que cambias en un PC llega a los demás en unos minutos**: avisos nuevos, cambios, avisos desactivados y lo que borras. Si las ventanas de Agenda, Calendario, Vacaciones o Festivos están abiertas, se actualizan solas.
- **Sin conexión sigues trabajando igual** con la copia de tu PC; lo pendiente se sube en cuanto vuelve la conexión.
- **Si cambias lo mismo en dos PC**, se queda el cambio más reciente.
- **La primera vez**, si ya tenías agenda en varios PC, se juntan todas, sin duplicar lo que estaba igual en los dos.
- Si en un PC entra otro usuario de Control de Pedidos, verá su propia agenda (la del anterior sigue guardada con su usuario).
- **«Importar agenda»** (copia de seguridad) reemplaza la agenda también en tus otros PC.
- Los avisos de pedidos que llegan de Control de Pedidos no cambian: siguen siendo de cada sesión.
- Un cambio nunca se pierde por la hora del PC: aunque un equipo vaya atrasado, lo que cambias sobre la última versión se guarda siempre.
- Necesita Control de Pedidos v12.34.38 o posterior; con una versión anterior, la agenda sigue solo en este PC, como hasta ahora.

---

# ✨ Organizador Princess v4.18.64

## 💬 Vaciar y eliminar chats, igual que en el móvil

- En el menú **⋮** de la conversación (arriba a la derecha), **«🧹 Vaciar chat»** vacía la conversación para ti, aquí y en la app del móvil. Los demás participantes siguen viendo sus mensajes. Antes «Limpiar chat» solo la vaciaba en este equipo.
- **«🗑 Eliminar chat»** (solo en los chats privados) la quita de tu lista, aquí y en el móvil, con todos sus mensajes. Solo vuelve a salir si esa persona te escribe de nuevo.
- **Si escribes a alguien que está desactivado en Control Pedidos**, se te avisa de que está temporalmente desactivado: el mensaje no se envía y vuelve a la caja de escribir.
- **Si esa persona ya no existe**, se te dice y se te ofrece eliminar el chat directamente. En la lista de conversaciones y junto al nombre se ve ⏸ (desactivado) o ⛔ (ya no existe).
- Funciona igual en la ventana del chat y en las burbujas. Necesita el servidor del chat v1.7.0.

---

# ✨ Organizador Princess v4.18.62

## ♻️ Desinstalar ya no borra tus datos, y hay un «reinicio limpio»

- **Desinstalar el Organizador ya no borra tu configuración, tu agenda ni «Mi Usuario».** Si lo desinstalas y lo vuelves a instalar, lo encontrarás todo como lo dejaste. (Actualizar nunca borraba nada.)
- **Nuevo en Administración: «♻ Borrado completo y reinicio limpio».** Si quieres empezar de cero en un equipo, pulsa ese botón (abajo a la derecha): te explica qué se borra, te pide escribir **BORRAR** para confirmar y el Organizador se cierra y se vuelve a abrir **vacío**, como la primera vez. No hace falta buscar ni borrar carpetas a mano.
- Se borran la configuración de botones y accesos, la agenda con sus avisos, vacaciones y festivos, «Mi Usuario» con el acceso a Control de Pedidos y las copias de seguridad guardadas en la carpeta del Organizador. Si quieres conservar algo, usa antes **Exportar** (Configuración y Agenda).

## 📖 Manuales al día

- Los manuales de usuario y de administrador recogen todo lo nuevo desde la 4.18.36: versión portátil, avisos de Control Pedidos en el chat, responder, reenviar y eliminar mensajes, integrantes de los grupos, novedades de cada versión, el aviso «Abrir el Organizador» de Control Pedidos y el reinicio limpio.

---

# ✨ Organizador Princess v4.18.60

## 🖥️ Control Pedidos sabe si lo tienes abierto en este PC

- Hasta ahora Control Pedidos solo sabía si tenías el Organizador abierto **en algún PC**: si lo tenías abierto en tu equipo de siempre, no te avisaba en otro donde no lo tenías.
- Ahora, **la primera vez en cada PC** (y en cada navegador), el aviso de Control Pedidos te pide pulsar **«🖥️ Abrir el Organizador»**. El Organizador se abre (si ya estaba abierto, se reinicia una vez) y queda **vinculado con ese navegador**. La ventana del aviso se cierra sola.
- Desde entonces, Control Pedidos **solo te avisa si en ESE PC no tienes el Organizador abierto**.
- Si en ese PC no puedes instalar programas, el aviso también ofrece la **versión portátil**.

Necesita Control Pedidos v12.34.32.

---

# ✨ Organizador Princess v4.18.58

## 👋 El saludo con tu nombre de Control Pedidos

- Si en tu equipo **no tenías puesto tu nombre**, el menú principal te saluda con el de **tu cuenta de Control Pedidos** en cuanto el Organizador entra con ella (⚙️ Configuración / Admin → Mi Usuario).
- Si **ya lo tenías puesto**, no cambia nada. Puedes cambiarlo cuando quieras en **Admin → Mi Usuario**.
- El Organizador ya no lleva dentro una lista con los nombres de los compañeros del departamento.
- **Corregido:** cambiar el nombre en *Mi Usuario* podía borrar el usuario y la contraseña de Control Pedidos guardados en el equipo.

---

# ✨ Organizador Princess v4.18.56

## 🆕 Sin preguntas la primera vez en un equipo

- La primera vez que abres el Organizador en un PC ya **no sale** «Nueva versión detectada — Versión anterior: desconocida». No había nada que instalar: se hace «Solo actualizar versión», que no borra nada. Con una versión anterior guardada, se sigue preguntando como siempre.
- En la **versión portátil**, la ventana «Organizador Princess sin instalar» (carpeta y arranque con Windows) **espera a que no haya otra ventana abierta** (el saludo, un aviso…), para no salir una encima de otra.

## 💼 Versión portátil

- Si usas la versión portátil (4.18.54), esta es su **primera actualización automática**: pulsa «Actualizar ahora» y se cerrará y volverá a abrirse sola, ya actualizada, en la misma carpeta.

---

# ✨ Organizador Princess v4.18.54

## 💼 Versión portátil, sin instalar

- Para los PC que **no permiten instalar programas**: cada versión se publica también como **`OrganizadorPrincess_Portatil_v….zip`**, en la misma página de descargas que el instalador.
- **Cómo usarla:** descomprime el `.zip` y abre **`OrganizadorPrincess.exe`**. No pide permisos de administrador.
- **La primera vez** te pregunta **en qué carpeta guardarlo** (propone *Documentos\Organizador Princess*; con «Cambiar…» eliges otra). Se copia allí y se vuelve a abrir desde esa carpeta: es la que arranca y la que se actualiza. Además pone un acceso directo en la **carpeta de Inicio de Windows**, para que **arranque solo al iniciar sesión**, y otro en el **escritorio** (las dos opciones se pueden desmarcar).
- Si más adelante abres otra copia (por ejemplo, la que quedó en *Descargas*), te dice dónde está la tuya y la abre.
- **Se actualiza solo**, igual que la Consola Registro Info: al pulsar «Actualizar ahora» descarga la versión nueva, comprueba su SHA-256 y se vuelve a abrir ya actualizado.
- Usa la **misma agenda, configuración y chat** que la versión instalada, y lleva dentro el manual y estas notas.
- El botón **«🖥️ Abrir el Organizador»** de Control Pedidos también funciona con la versión portátil (se registra solo para tu usuario de Windows).

Si ya lo tienes **instalado**, no tienes que hacer nada: se sigue actualizando con el instalador, como siempre.

---

# ✨ Organizador Princess v4.18.52

## 🖥️ Control Pedidos sabe que tienes el Organizador abierto

- Si entras en Control Pedidos **sin el Organizador abierto**, te sale una ventana para **abrirlo** o **descargarlo e instalarlo** (solo a compras y administradores, una vez al día).
- El botón **«🖥️ Abrir el Organizador»** de esa ventana abre el programa desde el navegador. La primera vez, el navegador pregunta si permites abrir «Organizador Princess»: acepta (puedes marcar que lo recuerde).
- Para que Control Pedidos lo sepa, el Organizador tiene que tener puesta **tu cuenta de Control Pedidos** (⚙️ Configuración).
- En Control Pedidos, *Usuarios* muestra quién tiene el Organizador abierto y con qué versión.

Necesita Control Pedidos v12.34.26.

---

# ✨ Organizador Princess v4.18.50

## 🔔 Los avisos de Control Pedidos, en el chat

- Los avisos que hasta ahora llegaban por **Telegram** (pedidos sin entregar, techo de gastos, cambios de estado…) llegan también al chat, en una conversación nueva: **«Control Pedidos»**. Suenan y avisan como cualquier mensaje.
- Cada uno recibe **solo sus avisos**, los mismos que le llegaban por Telegram.
- En esa conversación **no se puede escribir**: solo llegan avisos. Un aviso se puede **reenviar** a un compañero (clic derecho → «↪ Reenviar…»).
- Durante un tiempo seguirán llegando también por Telegram; cuando se compruebe que todo llega bien al chat, Telegram se apagará.

Necesita el servicio del chat v1.6.0 y Control Pedidos v12.34.22.

---

# ✨ Organizador Princess v4.18.48

## 👥 Grupos del chat: integrantes y gestión

- **Pulsa la foto o el nombre de un grupo** (arriba, en la conversación) para ver quién está en él, con su foto, y quién lo gestiona.
- **Quien creó el grupo** puede **➕ Añadir** y **➖ Quitar** compañeros, **✏ Renombrarlo** y **🗑 Eliminarlo** (con todos sus mensajes y archivos).
- **Cualquier miembro** puede **🚪 Salir del grupo**. Si sale quien lo gestiona, pasa a gestionarlo otro miembro.
- En los grupos creados antes de esta versión no consta quién los creó: puede gestionarlos cualquier miembro, y el primero que lo hace queda como gestor.
- Cada cambio queda anotado dentro del grupo («👥 Ana ha añadido a Carla»), y la lista de conversaciones se actualiza sola para todos.

Necesita el servicio del chat v1.5.0.

---

# ✨ Organizador Princess v4.18.46

## ↩️ Responder, reenviar y eliminar mensajes

Clic derecho sobre un mensaje del chat, en la ventana grande o en la burbuja:
- **↩ Responder:** encima de la caja de escribir sale «Respondiendo a…» (✕ para quitarlo), y tu respuesta lleva el mensaje citado arriba, con quién lo escribió. Como en WhatsApp.
- **↪ Reenviar…:** eliges la conversación o el compañero. Sirve también para fotos y archivos, que no se vuelven a subir. La copia lleva «↪ Reenviado».
- **🗑 Eliminar** (solo tus mensajes): pide confirmación y queda como «🚫 Mensaje eliminado» para todos, al momento.

Necesita el servicio del chat v1.4.0.

---

# ✨ Organizador Princess v4.18.44

## 💬 Chat más cómodo

- **Copiar un mensaje con doble clic** (sale «✓ Copiado»). También con clic derecho → «Copiar mensaje».
- **Las imágenes se ven en la conversación**, en miniatura, en vez de solo su nombre. Al pulsar la miniatura se abre la imagen.
- **Clic derecho sobre un adjunto**: «Abrir», «Guardar como…» (eliges dónde y con qué nombre) o «Copiar nombre del archivo».
- **La burbuja muestra toda la conversación**: se puede subir para ver los mensajes anteriores, como en la ventana grande. Antes solo enseñaba los 3 últimos de hoy.

## 📜 Novedades de cada versión

- **Pulsa el número de versión** (abajo a la derecha en el menú principal, en Administración o en Configuración) para ver las notas de esa versión, con un botón para ver las de todas.

## 📱 Chat en el móvil

- El **código QR descarga la app directamente** (`ChatPrincess.apk`), sin tener que elegir el archivo en la página de GitHub. Funciona en cuanto se publique la próxima versión de la app del móvil, que trae ese archivo. Mientras tanto, «📜 Página de versiones» lleva a la página de siempre.

---

# ✨ Organizador Princess v4.18.42

## 💬 El chat avisa si falta tu cuenta

- Sin usuario y contraseña de Control de Pedidos guardados (Administración → **Mi Usuario**), el chat no puede iniciar sesión. Antes se abría igual, vacío y sin conversaciones, y parecía que no funcionaba. Ahora no se abre y avisa de dónde configurarla. Vale para el botón del menú, el del calendario y la burbuja.

---

# ✨ Organizador Princess v4.18.40

## 🔧 Se vuelve a abrir bien después de actualizar

- Con la 4.18.38, al terminar «Actualizar ahora» el Organizador nuevo podía no abrirse: «Failed to load Python DLL …\_MEI…\python312.dll». La instalación sí se había hecho; fallaba solo la reapertura automática.
- **Causa:** el instalador heredaba del Organizador viejo las variables internas de PyInstaller (`_PYI_*`) y se las pasaba al nuevo, que buscaba Python en la carpeta temporal del viejo. Antes de la 4.18.38 esa carpeta seguía ahí porque el viejo se cerraba a la fuerza; desde que se cierra normalmente, se borra.
- **Arreglo:** el instalador abre el Organizador nuevo sin esas variables y con `PYINSTALLER_RESET_ENVIRONMENT=1`, lo que también arregla la actualización desde la 4.18.38. Además, el Organizador las quita antes de lanzar el instalador.

---

# ✨ Organizador Princess v4.18.38

## 🛡️ Configuración y agenda a prueba de cortes

- `config.json` y `agenda.json` se escriben en un archivo temporal y se sustituyen de golpe, con copia `.bak` de la versión anterior. Antes se escribía encima: si el Organizador se cerraba en medio (el instalador lo cierra a la fuerza al actualizar), el archivo quedaba vacío y la configuración se perdía sin avisar.
- Si al abrirse alguno está vacío o dañado, se recupera solo de la copia `.bak` (o, la configuración, de la copia `config_backup_…` de la última actualización). El dañado se guarda aparte.
- Al actualizar, el instalador pide primero al Organizador que se cierre (guarda la agenda) y solo lo fuerza si a los 4 s sigue abierto.

---

# ✨ Organizador Princess v4.18.36

> Incluye también lo de la 4.18.34, que no llegó a publicarse.

## 🧹 Limpieza tras actualizar

- Al abrirse la versión nueva se borra el **instalador descargado** (unos 40 MB en `%TEMP%\OrganizadorPrincess_actualizacion`), que antes se quedaba hasta la actualización siguiente. Solo se borran los de esta versión o anteriores; uno más nuevo que no llegó a instalarse se deja.
- El aviso **«Organizador actualizado»** lo confirma («El instalador descargado ya se ha borrado»). Si no se puede borrar (en uso), se reintenta en el próximo arranque.

---

# ✨ Organizador Princess v4.18.34

> Incluye también todo lo de la 4.18.32 y anteriores que no llegaron a publicarse (desde la 4.18.12).

## 📱 Instalar la app del móvil, paso a paso

- La ventana **📱 Chat en el móvil** explica qué hacer con cada aviso de Android al instalar la app: «Descargar de todas formas» en el navegador, «Instalar apps desconocidas» y, si aparece **Google Play Protect**, «Más detalles» → **«Instalar de todas formas»**.
- El **Manual de usuario** lo explica igual, con un recuadro sobre por qué Android avisa de que puede ser peligrosa y de dónde descargarla con seguridad.

---

# ✨ Organizador Princess v4.18.32

> Incluye también todo lo de la 4.18.30 y anteriores que no llegaron a publicarse (desde la 4.18.12).

## 🛠 Corrección de «Actualizar ahora»

- Con **Actualizar ahora**, el Organizador se cerraba pero la versión nueva no se instalaba ni se volvía a abrir. El instalador, al cerrar el Organizador, se cerraba también a sí mismo. Corregido: a partir de esta versión se instala y se vuelve a abrir solo.

---

# ✨ Organizador Princess v4.18.30

> Incluye también todo lo de la 4.18.28 y anteriores que no llegaron a publicarse (desde la 4.18.12).

## 👁 Botones del chat más visibles

- En la ventana del chat, **📱 Chat en el móvil** y **🖼 Fotos** tienen ahora el mismo color que «Limpiar chat». Antes eran grises y parecían desactivados.

---

# ✨ Organizador Princess v4.18.28

> Incluye también todo lo de la 4.18.26 y anteriores que no llegaron a publicarse (desde la 4.18.12).

## 🖼 Fotos de perfil en el chat

- Cada persona puede poner **su foto**, y cualquier miembro de un grupo **la foto del grupo**, con el botón **🖼 Fotos** de la ventana del chat. La imagen se recorta sola en cuadrado.
- Las fotos se ven en la lista de conversaciones, en la cabecera de la conversación, junto a los mensajes de los demás en General y en los grupos, y en la burbuja flotante. Quien no tiene foto aparece con sus **iniciales** sobre un círculo de color (el mismo color que en el móvil).
- Son las mismas fotos que en la app **Chat Dpto. Compras Princess**, y los cambios se ven al momento en todos los equipos y móviles.
- El Manual de usuario explica cómo cambiarlas.

---

# ✨ Organizador Princess v4.18.26

> Incluye también todo lo de la 4.18.24 y anteriores que no llegaron a publicarse (desde la 4.18.12).

## 📱 Nombre de la app del móvil

- La app del chat para Android se llama ahora **Chat Dpto. Compras Princess**, con la corona de Princess como icono. La ventana «📱 Chat en el móvil» y el manual ya usan el nombre nuevo.

---

# ✨ Organizador Princess v4.18.24

> Incluye también todo lo de la 4.18.22 y anteriores que no llegaron a publicarse (desde la 4.18.12).

## 📱 El chat también en el móvil

- Nueva app **Chat Dpto. Compras Princess para Android**: el mismo chat, con tu cuenta de Control de Pedidos. Puedes estar conectado a la vez en el Organizador y en el móvil.
- En el chat, el botón **📱 Chat en el móvil** muestra un código QR para descargarla y los pasos para instalarla.
- El **Manual de usuario** tiene un capítulo nuevo, «El chat en el móvil»: cómo instalar la app y cómo se actualiza.

---

# ✨ Organizador Princess v4.18.22

> Incluye también todo lo de la 4.18.20, la 4.18.18, la 4.18.16, la 4.18.14 y la 4.18.12, que no llegaron a publicarse.

## 😊 Emoticonos en color

- El panel de emoticonos del chat, las respuestas rápidas y el botón 😊 se ven ahora **en color** (antes, en blanco).
- Los emoticonos del panel se ven también en color **dentro de los mensajes**, en la ventana del chat y en la burbuja.

---

# ✨ Organizador Princess v4.18.20

> Incluye también todo lo de la 4.18.18, la 4.18.16, la 4.18.14 y la 4.18.12, que no llegaron a publicarse.

## 🆙 Actualizar con un solo clic

- En la ventana «Nueva versión disponible», el botón **Actualizar ahora** lo hace todo: descarga la versión nueva, comprueba que es la publicada, la instala y el Organizador **se vuelve a abrir solo**. Solo hay que aceptar el permiso de Windows.
- Ya no pregunta dónde guardar el instalador, y después de actualizar no aparece la ventana «Nueva versión detectada».
- Funciona a partir de la próxima actualización, porque la ventana la muestra la versión que ya está instalada.

---

# ✨ Organizador Princess v4.18.18

> Incluye también todo lo de la 4.18.16, la 4.18.14 y la 4.18.12, que no llegaron a publicarse.

## 😊 Emoticonos en el chat

- Botón **😊** en la ventana del chat y en la burbuja. Abre un panel con **emoticonos** (👍 👌 ✅ 🙏 😊 😂…) y **respuestas rápidas** («👍 Ok», «👌 Perfecto», «👍 Me gusta», «🙏 Gracias», «✅ Hecho»…). Un clic lo añade a lo que estás escribiendo; con Mayús + clic el panel se queda abierto para poner varios.
- Los emoticonos son texto normal: los ven todos, aunque tengan una versión anterior.

---

# ✨ Organizador Princess v4.18.16

> Incluye también todo lo de la 4.18.14 y la 4.18.12, que no llegaron a publicarse.

## 💬 Chat

- Si tienes abierta la **ventana grande del chat** en una conversación y la otra persona contesta, la ventana grande se cierra y la conversación **sigue en la burbuja**. Lo que estuvieras escribiendo pasa a la burbuja.
- En la **burbuja** ahora también se pueden **arrastrar y soltar archivos** desde el Explorador y pegarlos con **Ctrl+V**, como en la ventana grande. Antes de enviar se pregunta, y si un archivo no se puede enviar sale un aviso (antes no salía nada).

## 🛠 Corrección

- Chat: cerrar la ventana grande justo mientras se cargaban las conversaciones daba un error interno. Arreglado.

---

# ✨ Organizador Princess v4.18.14

> Incluye también todo lo de la 4.18.12, que no llegó a publicarse.

## 📅 Fechas y horas más fáciles

- Al crear o editar un **aviso**, unas **vacaciones** o un **festivo**, cada fecha tiene un botón **📅** que abre un calendario: un clic en el día y listo. Se puede seguir escribiendo, y ahora también vale sin guiones (15112026) o con barras (15/11/26).
- La **hora** de los avisos se elige con dos ruedas, **horas y minutos**, sin escribir los dos puntos: con las flechas, la rueda del ratón o escribiendo el número. En los avisos «cada hora» y «cada 30 minutos» solo cuenta el minuto y la rueda de las horas se desactiva.
- Los manuales explican cómo usarlo.

---

# ✨ Organizador Princess v4.18.12

## 📘 Manuales nuevos

- El **Manual de usuario** (el que abre el botón «Manual») y el **Manual de administrador** están renovados, con el mismo estilo que los de Control de Pedidos: capturas reales de todas las pantallas con números de referencia, índice, recuadros de consejos y tablas de consulta rápida.

## 🛠 Correcciones

- **Calendario:** el mes o la semana que se está viendo sale ahora entre las flechas ◀ ▶. Antes quedaba a la izquierda del calendario y le quitaba sitio: en la vista Semana no se veía el domingo.
- **Calendario:** al pasar de «Mes» a «Semana» se abre la semana de hoy (o la del día elegido), no la del día 1 del mes.
- **Agenda:** los avisos semanales decían «Luness», «Martess»…; ahora «Lunes», «Martes»… Y los de cada 30 minutos con una hora a partir de y media mostraban minutos imposibles (por ejemplo «:45 / :75»).
- **Admin:** la ventana de subopciones mostraba una versión antigua («v4.4.3B») y los botones sin definir salían como «19 · 19. POR DEFINIR».

---

# ✨ Organizador Princess v4.18.10

> Incluye también todo lo de la 4.18.06 y la 4.18.08, que no llegaron a publicarse.

## 🆙 Actualizaciones

- En la ventana **«Nueva versión disponible»** las novedades se ven ahora con formato (títulos, viñetas, negritas), en vez de con los símbolos `#` y `**`.

---

# ✨ Organizador Princess v4.18.08

## 🛠 Corrección

- **Mi Usuario:** al cambiar el nombre a mostrar, el saludo diario seguía usando el nombre anterior hasta reiniciar el Organizador. Ahora se ve al momento.

## 🧹 Por dentro

- El código de las ventanas Agenda, Calendario y Administración está ahora ordenado en archivos propios. No cambia nada de lo que ves ni de cómo funciona.

---

# ✨ Organizador Princess v4.18.06

## 🛠 Correcciones

- Cuando Control de Pedidos no respondía, el aviso de conexión **volvía a ejecutar el arranque del Organizador por dentro**: la ventana se quedaba congelada un momento y el aviso salía sin icono (o, según la versión, podía llegar a abrirse una segunda ventana principal). Arreglado.
- **Admin:** si el usuario de Windows tenía un espacio o una «ñ», la ventana de acceso decía «Sin conexión con Control de Pedidos» aunque la hubiera. Arreglado.
- **Chat:** si un archivo adjunto no se podía descargar, ahora sí aparece el aviso de error (antes no salía nada).

## 🔄 Actualizaciones

- El Organizador busca versiones nuevas **al arrancar y después cada 2 horas** (antes, cada 30 minutos).
- Si GitHub limita las consultas de la oficina, ya no sale la ventana roja «Error al comprobar actualizaciones»: espera y vuelve a mirar más tarde, sin avisar.

## 📘 Manuales

- Puestos al día: frecuencia de las actualizaciones y, en el de administrador, la nueva forma de publicar versiones (compilación automática y release en borrador).

---

# ✨ Organizador Princess v4.18.04

## 🔔 Avisos de Control de Pedidos

- Lo que Control de Pedidos envía **mientras el Organizador está cerrado ya no aparece al abrirlo** (se pierde). Al abrir solo ves lo que programaste en el calendario, tus eventos, vacaciones y festivos, y los avisos que lleguen a partir de ese momento.
- Los popups de Control de Pedidos se **cierran solos a los 10 minutos** si no se pulsa Cerrar (antes, 30).

**Al publicar:** el tag del release debe ser `v4.18.04` y subir también `OrganizadorPrincess_Setup_4.18.04.exe.sha256`

---

# ✨ Organizador Princess v4.18.02

## 🛠 Corrección

- **Chat:** al arrastrar un archivo sobre la ventana del chat se cerraba la aplicación. Arreglado (arrastrar y soltar rehecho de forma más segura). Si aún así te diera problemas, en `%APPDATA%\OrganizadorPrincess\config.json` puedes poner `"chat_arrastrar_soltar": false` y seguir usando 📎 y Ctrl+V.

---
---

# ✨ Organizador Princess v4.18.00

## 🖥 Vista reducida del menú principal

- Nuevo botón **Vista** en Admin: **Extendida** (la de siempre) o **Reducida** (logo y cabecera, los 4 primeros accesos dorados, Agenda / Calendario / Chat y hasta 10 botones azules a elegir, en 2 filas de 5; la ventana se hace más pequeña).
- Se aplica al guardar, sin reiniciar, y se recuerda en este equipo.

## 💬 Chat

- Arrastrar y soltar archivos sobre la ventana del chat (hasta 5) y **Ctrl+V** para pegar capturas o archivos copiados. Se pide confirmación antes de enviar.

## 📘 Manuales

- Nuevos **Manual de usuario** y **Manual de administrador** (PDF y Word, carpeta `docs`). El botón **Manual** del menú abre el de usuario; el de administrador queda en el menú Inicio.

(PowerShell: `(Get-FileHash .\OrganizadorPrincess_Setup_4.18.02.exe -Algorithm SHA256).Hash.ToLower() + "  OrganizadorPrincess_Setup_4.18.02.exe" | Out-File -Encoding ascii OrganizadorPrincess_Setup_4.18.02.exe.sha256`).

================================================================

# ✨ Organizador Princess v4.16.9

**Seguridad** (auditoría de octubre 2026):

- **`app/services/chat_client.py`** — adjuntos del chat: el nombre se
  limpia (sin rutas ni caracteres peligrosos), la URL tiene que ser de
  `*.supabase.co` (ampliable con `chat_hosts_adjuntos` en `config.json`),
  la descarga tiene tope de 12 MB, el archivo se crea sin pisar otros y
  solo se abren directamente imágenes, PDF, Office y texto; el resto se
  muestra en el Explorador.
- **`app/db/dpapi.py`, `app/db/sqlite.py`, `pedidos_agenda_bridge.py`** —
  la contraseña de `usuarios.db` se cifra con DPAPI de Windows y se migra
  sola; el puente la lee a través de `get_bridge_credentials()`.
- **`app/services/update_service.py`** — se quita el respaldo sin
  verificación TLS y se comprueba el SHA-256 si el release publica
  `<instalador>.sha256` o `SHA256SUMS`.
- **`app/services/admin_auth.py`** — `compare_digest` sobre bytes (con ñ
  o tildes lanzaba `TypeError`).
- **`main_agenda.py`** — HTML de impresión escapado.

================================================================

# ✨ Organizador Princess v4.16.8

**`app/ui/ventana_chat.py`, `app/ui/chat_popup.py`** — corregidos los
mensajes propios que aparecían duplicados en el chat: una burbuja sin
hora y otra con hora.

**Motivo:** al enviar un mensaje, se pinta al instante en pantalla para
que se sienta rápido, antes de que el servidor confirme nada. Cuando
esa confirmación llegaba (con la hora real), se pintaba una segunda
vez porque no había forma de reconocer que ya estaba en pantalla.

**Cambio:** ahora el mensaje pintado al instante se recuerda a la
espera de su confirmación; cuando esta llega, se reconoce y no se
repite. Solo queda una burbuja por mensaje.

================================================================

# ✨ Organizador Princess v4.16.6

**`app/ui/saludo.py`** — corregida una regresión: los avisos con
repetición Diaria, Cada hora o Cada 30 min y fecha de inicio futura
volvían a aparecer antes de tiempo, pero solo en el popup de
bienvenida y en el detalle del día (botón "Ver eventos").

**Motivo:** este mismo problema ya se había corregido en v4.10.2, pero
esa corrección solo llegó a `app/ui/agenda_helpers.py`. `saludo.py`
tiene su propia copia de la lógica de "qué avisos caen hoy" (una para
el popup de bienvenida, otra para el detalle del día) y en ninguna de
las dos se comprobaba la fecha de inicio del aviso frente a la fecha
de hoy — así que un aviso Diario con fecha de inicio, por ejemplo,
15-01-2027, aparecía igualmente el 19-08-2026.

**Cambio:** las dos copias de esa lógica en `saludo.py` comprueban
ahora `fecha de hoy >= fecha de inicio` antes de dar por bueno un
aviso repetido, igual que ya hacía `agenda_helpers.py`.

================================================================

# ✨ Organizador Princess v4.16.5

**`app/services/update_service.py`** — misma gracia de 5 minutos
aplicada al check de actualizaciones contra GitHub.

**Motivo:** a diferencia del aviso de conexión con Control de Pedidos
(corregido en v4.16.4), este check no tenía ningún límite — cada fallo
(HTTPError, URLError, o cualquier excepción) mostraba el diálogo rojo
"⚠️ Error al comprobar actualizaciones" de inmediato y se reprogramaba
a los 30 minutos sin más. Si GitHub no era alcanzable un rato (proxy
corporativo, incidencia de GitHub, corte puntual), el diálogo podía
reaparecer cada 30 minutos indefinidamente, sin ningún tope diario.

**Cambio:** `_check_update_github()` gana un parámetro interno
`_es_reintento_gracia`. El primer fallo NO muestra el diálogo — llama
a `_conceder_gracia_update()`, que programa un único reintento
silencioso a los 5 minutos del mismo check. Si el reintento tiene
éxito, se descarta sin avisar (con log) y sigue el ciclo normal de 30
min. Si el reintento también falla, entonces sí se abre el diálogo,
con el error de ese segundo intento, y el propio reintento retoma el
ciclo normal de 30 min al reprogramarse.

# ✨ Organizador Princess v4.16.4

**`pedidos_agenda_bridge.py` v4.9** — gracia de 5 minutos antes de
avisar de un corte de conexión con Control de Pedidos.

**Motivo:** el diálogo "⚠️ Error de conexión con Control de Pedidos"
saltaba con el primer fallo de red (login, alertas o notificaciones
push), aunque fuera algo puntual que se resuelve solo (un corte de
wifi de un segundo, un cold start de Render, una petición perdida).

**Cambio:** ningún fallo de conexión muestra el diálogo al momento.
La primera vez que falla login, `/api/bridge/alertas` o
`/api/bridge/notificaciones`, el bridge NO avisa — programa un único
reintento a los 5 minutos de esa misma operación. Si el reintento
tiene éxito, el fallo se descarta en silencio (solo queda constancia
en el log, `bridge_errors.log`). Si el reintento también falla,
entonces sí se abre el diálogo, con el error real de ese segundo
intento. Si llegan varios fallos casi a la vez (p. ej. login y
alertas juntos), no se programa un reintento por cada uno — todos son
síntoma del mismo corte, así que basta uno.

El límite ya existente de "1 diálogo por tipo de error y día" se
mantiene igual — la gracia de 5 minutos ocurre antes de llegar a ese
punto, no lo sustituye.

# ✨ Organizador Princess v4.16.3

**`pedidos_agenda_bridge.py`** (`_sincronizar_alertas()`) — **PRUEBA
2026-08-04:** dedup de popups de pedidos con demora movido al
servidor.

**Motivo:** un comprador (INSIRE) reportó recibir el mismo popup
"continuamente" en el mismo día. El dedup de v4.4-v4.7
(`_estado_popups`, con reintento cada `popup_horas_critico`/`normal`)
vivía solo en memoria de este proceso: si Organizador Princess se
reiniciaba, ese historial se perdía y los avisos volvían a saltar de
golpe; y con varios pedidos urgentes acumulados, cada uno repetía por
su cuenta cada hora, dando sensación de repetición constante.

**Cambio:** desde Control de Pedidos v12.29.46, `/api/bridge/alertas`
ya no devuelve todas las alertas activas — filtra en servidor (tabla
`bridge_popup_visto`, persistente) y solo manda los pedidos que ese
usuario aún no ha recibido como popup. `_sincronizar_alertas()` se
simplifica: cada alerta que llega se muestra exactamente una vez, sin
reintentos horarios ni al reiniciar la app — si Organizador Princess
estaba cerrado cuando el pedido entró en alerta, se entrega en cuanto
vuelve a conectar, pero solo esa vez. El resumen del saludo diario ya
no puede salir de `alertas` (ahora es solo lo nuevo de este ciclo); el
servidor manda aparte `total_activas`/`urgentes_activas`/
`normales_activas` sin filtrar, con fallback a los campos antiguos si
habla con un Control de Pedidos anterior a v12.29.46.

`_config_repeticion` / `_debe_mostrar_popup` / `_registrar_popup_mostrado`
/ `_resetear_al_cambio_de_dia` y `_estado_popups` quedan sin usar pero
**sin borrar**, por si hay que revertir la prueba rápido.

# ✨ Organizador Princess v4.16.2

**Bug reportado:** "Limpiar chat" debería borrar solo la conversación
abierta, no otras.

**`app/db/sqlite.py`** — causa raíz: al abrir una conversación privada
NUEVA (sin mensajes todavía), `_abrir_nueva_conversacion()` pasa
`canal_id=None` a propósito ("lo resuelve el backend en el primer
mensaje", comentario ya existente en `ventana_chat.py`). Sin guarda,
`set_chat_limpiado(None, ...)` guardaba la marca bajo la clave JSON
`"null"` — y **todas** las conversaciones nuevas sin resolver comparten
ese mismo `canal_id=None` hasta que reciben su primer mensaje. Resultado:
limpiar una conversación nueva marcaba como limpiadas TODAS las demás
conversaciones nuevas sin resolver que hubiera en ese momento, no solo la
abierta.

Corregido con una guarda `if not canal_id: return` (o `return None` en el
getter) en las 3 funciones (`get_chat_limpiado`, `set_chat_limpiado`,
indirectamente `filtrar_mensajes_limpiados` a través del getter) — un
canal sin resolver simplemente no guarda ni aplica ninguna marca (tampoco
hace falta: si no tiene `canal_id` es porque no tiene mensajes todavía,
no hay nada que limpiar de verdad).

No hizo falta tocar `ventana_chat.py` ni `chat_popup.py` — ya llamaban
correctamente a estas funciones, el fallo estaba solo en la capa de
almacenamiento.

# ✨ Organizador Princess v4.16.0

**`main_agenda.py`** (`_comprobar_existencia_bg`) — bug real en el fix de
v4.14.4: la condición `_solicitud_pendiente` exigía además
`not _bp_pend` (bridge_password vacío). Eso cubría el primer reinicio
tras enviar la solicitud (sin contraseña local todavía), pero en cuanto
el usuario creaba su contraseña momentánea (bloque "1-bis" de
`admin_auth.verificar_acceso()`, que la guarda vía
`update_bridge_credentials` con la contraseña ya puesta), `bridge_password`
dejaba de estar vacío — y en el SIGUIENTE reinicio la condición volvía a
dar `False`, cayendo al `elif` y forzando otra vez `_modo_alta()` (el
formulario de "Enviar solicitud"). Resultado: quien ya tenía contraseña
momentánea se quedaba bloqueado sin poder volver a entrar nunca al panel
Admin, ni con esa contraseña — porque el formulario que salía no era el
de login, era el de alta.

Corregido: se quita el requisito de `bridge_password` vacío —
`_solicitud_pendiente` ahora es simplemente "el usuario de Windows ya
tiene una solicitud registrada" (`bridge_user == uwin`), sin importar si
ya hay contraseña local o no. El subtítulo del diálogo cambia según el
caso (invita a "crear" la contraseña si aún no hay, o simplemente a
"introducirla" si ya existe), pero en ambos casos se queda en modo login
y nunca fuerza el formulario de alta mientras la solicitud siga sin
aprobar.

De paso, confirmado que el guardado automático en "Mi Usuario" →
credenciales bridge ya funcionaba correctamente (`get_bridge_credentials`
se relee en cada apertura de esa ventana) — el usuario no llegaba a verlo
por este bloqueo previo, no era un problema aparte.

# ✨ Organizador Princess v4.14.8

**Cambio de comportamiento a petición del usuario:** "Limpiar chat" pasa de
ser un vaciado puramente visual (se restauraba todo al reabrir, diseño
deliberado desde v4.14.2) a un vaciado **persistente por equipo**.

**`app/db/sqlite.py`** — 3 funciones nuevas, sobre el mismo `config.json`
que ya usa el resto de la app (`load_config`/`save_config`), sin tocar
SQLite:
- `get_chat_limpiado(canal_id)` / `set_chat_limpiado(canal_id, marca_iso)`
  — guardan/leen, bajo la clave `"chat_limpiado"`, la fecha/hora (ISO 8601
  UTC) del último "Limpiar chat" de cada canal.
- `filtrar_mensajes_limpiados(canal_id, mensajes)` — descarta los mensajes
  con `creado_en` anterior o igual a esa marca. Comparación de strings
  directa (ambos formatos ISO 8601 UTC, sin necesidad de parsear fechas).

**`app/ui/ventana_chat.py`**:
- `_limpiar_chat()` ahora llama a `set_chat_limpiado(canal_actual["id"],
  datetime.utcnow().isoformat() + "Z")` antes de vaciar la vista.
- `_cargar_historial()` pasa los mensajes ya ordenados por
  `filtrar_mensajes_limpiados()` antes de pintarlos.
- Texto del diálogo de confirmación actualizado para explicar el nuevo
  alcance: persiste en este equipo, no borra nada del servidor, no afecta
  a otros participantes ni a otros equipos del mismo usuario.

**`app/ui/chat_popup.py`** — mismo filtro aplicado en `_cargar()`, antes de
recortar a "últimos 3 mensajes de hoy", para que la burbuja flotante sea
coherente con la ventana principal (si se limpió un canal, tampoco debe
reaparecer ahí).

**Importante — alcance local, no de servidor:** no hay acceso desde este
proyecto al backend de chat (Flask/SocketIO independiente), así que esto
es un filtro en el cliente, por equipo — el marcador vive en
`config.json` de `%APPDATA%\OrganizadorPrincess`. El mismo usuario en otro
PC seguirá viendo el histórico completo hasta que también limpie ahí. Si
se quiere un borrado real de servidor (visible — o no — para el resto de
participantes), habría que implementarlo en el backend de chat, fuera del
alcance de este repo.

# ✨ Organizador Princess v4.14.6

**`app/ui/ventana_chat.py`** — corregido el contraste de 3 elementos de
texto que usaban `bootstyle="secondary"`/`"secondary-outline"`, un color
casi ilegible sobre el tema oscuro `superhero` de la app: `secondary`
(`#4e5d6c`) contra el fondo `bg` (`#2b3e50`) da un ratio de contraste de
~1.6:1, muy por debajo del mínimo legible (4.5:1 para texto normal según
WCAG AA). Verificado consultando la paleta real del tema (`ttkbootstrap.
themes.standard.STANDARD_THEMES["superhero"]`), no a ojo.

- Botón "🧹 Limpiar chat": `secondary-outline` → `info-outline`
  (`#5bc0de` sobre `#2b3e50` ≈ 4.8:1).
- Texto de ayuda bajo "Elige uno o varios compañeros:" (diálogo de
  nueva conversación, `_abrir_nueva_conversacion`): `secondary` →
  `light` (`#ABB6C2` sobre `#2b3e50` ≈ 5.0:1).
- De propina, mismo problema encontrado sin que se pidiera
  explícitamente: la etiqueta `lbl_estado` ("Conectando…", estado
  inicial antes de que la conexión resuelva a 🟢/🟡/🔴) también usaba
  `secondary` → cambiada a `light` igual que las anteriores.

Verificado también el comportamiento de "Limpiar chat" (reportado como
duda, no como bug): efectivamente solo vacía la vista local
(`msgs.limpiar()` + `_ids_pintados.clear()`), nunca borra nada del
servidor — es el diseño ya documentado desde v4.14.2/2026-07-29, y el
propio diálogo de confirmación ya avisa de ello antes de limpiar. No se
ha tocado ese comportamiento.

`app/ui/chat_popup.py` no tiene ni el botón "Limpiar chat" ni el
selector de compañeros (solo existen en la ventana principal), así que
no había nada que corregir ahí para estos 2 puntos.

# ✨ Organizador Princess v4.14.4

**`main_agenda.py`** (`_comprobar_existencia_bg` dentro del diálogo de
«⚙ Admin» / Crear acceso) — cuando `admin_auth.existe_en_plataforma(uwin)`
devuelve `False`, antes se forzaba siempre `_modo_alta()` (formulario de
"Enviar solicitud"), sin distinguir entre "nunca se ha pedido acceso" y
"ya se pidió, está pendiente de aprobación". Esto último también da
`existe=False` (aún no se ha creado el usuario en Control de Pedidos), así
que reabrir el diálogo con una solicitud ya enviada volvía a mostrar el
formulario de alta en vez de dejar continuar.

Corregido: se consulta `get_bridge_credentials(uwin)` — si `bridge_user`
coincide con `uwin` y `bridge_password` está vacío (estado que deja
`_crear_acceso()` justo al enviar la solicitud, vía
`update_bridge_credentials(uwin, uwin, "")`), se considera solicitud
pendiente y se mantiene el modo login con un subtítulo explicativo, en vez
de forzar `_modo_alta()`. Esto permite que el usuario llegue al bloque
"1-bis" ya existente en `admin_auth.verificar_acceso()` (2026-07-28), que
acepta la primera contraseña que escriba ahí como su contraseña momentánea
de acceso local mientras se aprueba el alta — antes nunca se llegaba a
esa pantalla.

No fue necesario tocar `admin_auth.py`: la lógica de aceptar la
contraseña momentánea ya existía y funcionaba bien, el problema era
exclusivamente que la UI no dejaba llegar hasta ahí.

# ✨ Organizador Princess v4.14.2

**`app/ui/chat_bubbles.py`** — nueva función `fecha_hora_local()`
(igual que `hora_local()` pero con formato `%d/%m %H:%M`). Usada en
vez de `hora_local()` en `ventana_chat.py` y `chat_popup.py` — el
ancho de la burbuja ya se recalculaba dinámicamente según el texto
más ancho presente (título, mensaje u hora), así que no hizo falta
ningún ajuste adicional de layout para el texto más largo.

**`app/ui/ventana_chat.py`** — botón "📎" ensanchado (`width=4` +
`ipady=4, ipadx=2`, antes `width=3` sin padding interno). Añadido
botón "🧹 Limpiar chat" en una nueva fila de cabecera junto al título
de la conversación (`frm_titulo_chat`), con confirmación
(`messagebox.askyesno`) antes de vaciar — deja claro que solo limpia
la vista local (`msgs.limpiar()` + `_ids_pintados.clear()`), no borra
nada en el servidor.

**`app/ui/chat_popup.py`** — botón "📎" ensanchado (`font=("Segoe UI",
13)` + `pady=4`, antes tamaño 10 sin padding). Sin botón de limpiar
aquí — solo se pidió para la ventana principal.

# ✨ Organizador Princess v4.14.0

**`pedidos_agenda_bridge.py` (`_aviso_para_popup`)** — el título del
popup usaba `alerta.get("id")`, el id interno de la fila en la base
de datos (un contador global desde el origen del sistema, sin relación
con lo que se ve en la web), en vez de un identificador reconocible.
Ahora usa `pedido_num` (SAP) si existe, o si no `norden` (el "Nº" de
línea que se ve en el panel), con el id interno solo como último
recurso — mismo criterio que ya aplicaba el cuerpo del mensaje de
Telegram, que sí mostraba el número correcto.

**Contraparte de backend, `control_pedidos` (`app.py`,
`_enviar_telegram_compradores`)** — mismo fix en `titulo_bridge`, el
título que se genera para la cola de notificaciones push
(`bridge_notificaciones`) — usaba `pedido.get("id")` directamente.

**Contexto:** reportado como aparente fallo de seguridad (alertas
cruzadas entre hoteles) — investigado a fondo con el usuario,
confirmado con una petición real de red (`GET /api/pedidos/13537`)
que el número SÍ correspondía al pedido correcto del hotel correcto;
el problema real era de claridad de interfaz, no de seguridad ni de
segmentación de datos.

# ✨ Organizador Princess v4.12.8

**`main_agenda.py` (`_modo_alta` → `_crear_acceso`)** — tras un envío
correcto a `/api/solicitar-usuario/directo`, se precargan en la DB
local (`config_usuarios`) el nombre a mostrar (`nombre` + primer
apellido) y el usuario de login del bridge (= usuario de Windows
detectado, `bridge_user`), dejando `bridge_password` vacío a
propósito. El mensaje de confirmación explica el siguiente paso al
usuario.

**`app/services/admin_auth.py` (`verificar_acceso`)** — nuevo caso
("1-bis"): si `bridge_user` ya coincide con el usuario de Windows
pero `bridge_password` está vacío (justo el estado que deja el paso
anterior), la próxima contraseña que se escriba en el diálogo de
Acceso Administración se toma como la elegida por el usuario para su
equipo — se guarda vía `update_bridge_credentials()` como si fuera la
bridge_password real y se acepta el acceso (`modo:
"offline_pendiente_aprobacion"`). Con mínimo de 4 caracteres. Esta
contraseña NO se valida nunca contra Control de Pedidos — solo sirve
para el acceso local al panel; el bridge (chat, avisos) sigue
intentando login online con ella y seguirá fallando hasta que llegue
la cuenta real, momento en el que el usuario la sustituye a mano
desde "Mi Usuario" por la que reciba por correo.

**Sin cambios** en el resto de `verificar_acceso()` (validación
online, fallback offline con hash propio, bloqueo tras 3 intentos) —
el caso nuevo se inserta como una comprobación adicional antes del
intento online, no reemplaza ninguna de las anteriores.

# ✨ Organizador Princess v4.12.6

**Nuevo módulo `app/ui/chat_bubbles.py`** — widget `BubbleList`
compartido entre `ventana_chat.py` y `chat_popup.py`, sustituyendo el
`tk.Text` con tags de color (mantenido y duplicado por separado en
cada ventana) por burbujas de verdad: rectángulos redondeados
dibujados en `Canvas` (vía polígono suavizado), con ajuste de línea
por medición real de fuente (`tkinter.font.Font.measure`), scroll
suave con la rueda del ratón, y una función `hora_local()` que
convierte `creado_en` (UTC) a hora local y la formatea `HH:MM`.

**Copiar mensajes:** cada burbuja lleva un menú contextual (clic
derecho → "📋 Copiar mensaje") que copia el texto de esa burbuja al
portapapeles. No se depende de la selección nativa de un Canvas (no
existe arrastre-para-seleccionar como en un `Text`), así que se copia
el mensaje completo, no una selección parcial.

**`app/ui/chat_popup.py`** — reescrito para usar `BubbleList` en vez
de `tk.Text`. De paso, se corrigió el mismo problema de orden de
`pack()` que se arregló ayer en `ventana_chat.py`: la fila de escribir
(`frm_envio`) ahora se crea y empaqueta ANTES que la zona de mensajes
(`side="bottom"`), así que ya no depende del `height=16` fijo que
llevaba el ANTI-REGRESIÓN del 21/07 — ese workaround deja de ser
necesario con el nuevo orden. `_cargar()` ahora ordena los mensajes
por `creado_en` antes de recortar a los últimos 3 y pintarlos, en vez
de confiar en el orden que devuelva la API.

**`app/ui/ventana_chat.py`** — `txt_mensajes` (Text) sustituido por
`msgs` (`BubbleList`). `_cargar_historial()` ordena los mensajes por
`creado_en` antes de pintarlos, por la misma razón.

**Framework evaluado y descartado:** se valoró migrar a Flet o
PySide/PyQt para este rediseño; se descarta por incompatibilidad con
el resto de la app — `main.spec` excluye explícitamente `PyQt5`,
`PyQt6` y `wx` del build, y ttkbootstrap/Tkinter ya está integrado en
9 archivos de la UI. Se logra el salto visual pedido dentro del mismo
framework.

**Compatibilidad:** `services/chat_client.py` no se ha tocado — el
rediseño es una capa de presentación pura, toda la lógica de red,
sockets, canales y adjuntos sigue exactamente igual.

**No se ha podido probar en un entorno gráfico real** (sin Windows,
sin Tkinter visual en este entorno) — todo pasa `py_compile` sin
errores, pero recomiendo probarlo en local antes de darlo por
definitivo, especialmente el ajuste de línea de las burbujas con
mensajes largos y el scroll con la rueda del ratón.

# ✨ Organizador Princess v4.12.4

`app/services/admin_auth.py` — nueva función `solicitar_alta_directa()`,
que llama a `POST /api/solicitar-usuario/directo` (backend nuevo,
ver control_pedidos_princess) fusionando en una sola petición lo que
en la web son fase 1 (datos personales) + fase 2 (verificación del
usuario de Windows), ya que el Organizador conoce el usuario de
Windows de antemano y no necesita el rodeo del .bat/email. Se deja
`solicitar_alta_plataforma()` (la vieja, solo Telegram) sin usar por
la UI pero sin borrar, por si algo más la referenciaba.

`main_agenda.py` (`_ventana_login_admin` → `_modo_alta`) — reescrito
el formulario de alta: de "nombre a mostrar + contraseña + repetir"
(que creaba un acceso local propio) a los 5 campos de la fase 1 web
(nombre, apellidos, correo, móvil, hoteles — Listbox de selección
múltiple con la misma lista de 11 hoteles del formulario web) más el
usuario de Windows ya conocido. Al enviar, llama a
`solicitar_alta_directa()` en vez de `registrar_usuario_nuevo()` —
**cambio de comportamiento importante**: ya NO se crea ningún acceso
local ni contraseña propia al solicitar; hay que esperar a que un
admin apruebe la solicitud y llegue el correo con las credenciales,
igual que en el flujo web. Diálogo ensanchado de 460 a 500px para que
los nombres de hotel más largos no se corten en la lista.

# ✨ Organizador Princess v4.12.2

`app/services/chat_client.py` — `_get_rest()`, `_post_rest()` y
`conectar()` (socket) ahora detectan un `401` (REST) o un fallo de
autenticación en el handshake del socket, y reintentan `login()` una
sola vez automáticamente antes de rendirse, repitiendo después la
petición/conexión original con la cookie nueva. Mismo patrón que ya
usaba `pedidos_agenda_bridge.py`, que `chat_client.py` no tenía.
Corrige el incidente del 27/07/2026 en el que, tras un cambio de
`SECRET_KEY` en el backend, el chat se quedaba con una cookie muerta
en memoria hasta que alguien cerraba y reabría el Organizador entero
a mano.

# ✨ Organizador Princess v4.12.0

`app/ui/ventana_chat.py` — corregidos varios bugs de layout relacionados
entre sí, todos con la misma causa raíz: usar `pack()` con un tamaño fijo
adivinado a mano en vez de medir el contenido real.

1. **Fila de escribir/adjuntar/enviar** desaparecía del todo en ventanas
   justas de alto: estaba empaquetada DESPUÉS del área de mensajes
   (`txt_mensajes`, `expand=True`), que se comía todo el hueco disponible.
   Reordenado para que la fila fija se empaquete primero (`side="bottom"`)
   y reserve siempre su sitio.
2. **Diálogo "Nueva conversación"** (`_abrir_nueva_conversacion`): mismo
   patrón — el botón "Abrir chat" y el label de estado se empaquetaban
   después del Listbox expandible. Reordenado igual.
3. **Ancho del panel lateral y del diálogo "Nueva conversación"**: en vez
   de un ancho fijo en caracteres/píxeles adivinado a ojo (que se quedaba
   corto en cuanto aparecía un nombre más largo del previsto, p. ej.
   un nombre cortado en su última letra, o el propio botón "＋ Nueva
   conversación" cortado), ahora se mide con `tkinter.font.Font.measure()`
   el texto más ancho REALMENTE presente cada vez que se refresca la
   lista (conexión, mensaje nuevo, alta de usuario) o se cargan los
   usuarios del diálogo, y se ajusta el separador del `Panedwindow`
   (`paned.sashpos(0, ...)`) o el `sel.geometry()` en consecuencia — con
   un tope máximo para que un nombre desproporcionado no se coma media
   ventana, y sin encoger nunca por debajo del tamaño inicial/mínimo.

**Revisado también `app/ui/chat_popup.py`** (burbuja flotante) por el
mismo patrón — no necesitó cambios: es una ventana de tamaño fijo
(`overrideredirect`, no redimensionable, sin listas de nombres), y ya
tenía desde el 21 de julio un `height` fijo en el `Text` documentado
como anti-regresión precisamente para este mismo tipo de bug.



# ✨ Organizador Princess v4.10.8

`app/services/admin_auth.py` — `verificar_acceso()` reordenada: antes
intentaba `validar_en_plataforma()` primero y solo caía al hash local
propio (`obtener_registro_local()`) si la petición de red fallaba.
Ahora comprueba primero en local, sin tocar la red, en este orden:
`obtener_registro_local()` (hash+salt propio de admin_auth) y, si no
coincide, las credenciales de "Mi Usuario"
(`get_bridge_credentials()`, tabla `config_usuarios.bridge_password`,
comparación con `secrets.compare_digest`). Si coincide por la vía (b),
se aprovecha para poblar también el registro propio de admin_auth
(`guardar_registro_local()`), así las próximas veces resuelve ya por
(a). Solo si ninguna de las dos coincide se intenta
`validar_en_plataforma()`. Si había datos locales pero no coincidía
ninguno, ahora cuenta como intento fallido real
(`registrar_intento_fallido()`), cosa que antes solo pasaba contra el
registro propio.

`main_agenda.py` — `_ventana_login_admin()`: la ventana no es
redimensionable por el usuario (`resizable(False, False)`) y su alto
se calculaba una única vez, antes de que existiera ningún mensaje de
error. Se llama de nuevo a `_reposicionar()` tras cada intento de
login y tras el cambio de subtítulo por la comprobación de
conectividad en segundo plano, para que la ventana se reajuste al
contenido real.

`pedidos_agenda_bridge.py` (`_mostrar_error_bridge()`) y
`app/services/update_service.py` (diálogo de GitHub no accesible):
añadido auto-cierre a los 2 minutos si el usuario no interactúa —
mismo patrón que el auto-cierre de 5 minutos ya existente en la
ventana de "Nueva versión disponible" (v4.10.3).

# ✨ Organizador Princess v4.10.6

`app/ui/festivos.py` y `app/ui/vacaciones.py`: termina la unificación
con `abrir_agenda()` iniciada en v4.10.4 (que solo cubrió el ancho de
fila y el scroll). Cabecera reducida a un único `ttk.Label` en negrita
(se quita el `ttk.Label` de subtítulo que tenían antes), `resizable(True,
False)` en vez de `(False, False)`, y nuevo `_on_resize` (bind a
`<Configure>` de la ventana) que recalcula `wraplength = max(300,
event.width - 160)` en las etiquetas de cada fila al ensanchar — mismo
patrón que ya usa Agenda.

**Sistema de acceso a Administración sin credenciales hardcodeadas.**
Se elimina `ADMIN_USER = "ADMIN"` / `ADMIN_PASSWORD = "…"` (valor retirado de este documento)
(constantes fijas en `main_agenda.py`). Nuevo módulo
`app/services/admin_auth.py`:

- `get_windows_user()` (`os.getlogin()`, con fallback a la variable de
  entorno `USERNAME`) como usuario de login — fijo, no editable en la
  ventana.
- `validar_en_plataforma()` / `existe_en_plataforma()`: contra
  `/api/bridge/login` (ya existente) y `/api/bridge/existe` (endpoint
  nuevo) de Control de Pedidos.
- `registrar_usuario_nuevo()`: si el usuario de Windows no existe
  todavía en Control de Pedidos, guarda nombre+contraseña localmente
  (`admin_auth.dat`, cifrado con Fernet — clave en `admin_auth.key`,
  ambos junto a `config.json`) y notifica el alta vía
  `/api/bridge/solicitar-alta` (endpoint nuevo; deliberadamente NO
  envía la contraseña al servidor).
- Contraseña siempre guardada como `hashlib.pbkdf2_hmac("sha256", ...,
  200_000)` + salt de 16 bytes — nunca en claro, ni siquiera dentro del
  archivo ya cifrado.
- Bloqueo de 5 minutos tras 3 intentos fallidos (`MAX_INTENTOS`,
  `BLOQUEO_SEGUNDOS`), aplicado en local aunque la validación final sea
  online, para no permitir fuerza bruta ilimitada sin conexión.

`_ventana_login_admin()` reescrita: comprueba en un hilo de fondo
(`threading.Thread`) si el usuario de Windows existe en la plataforma y
alterna entre el formulario de login (contraseña) y el de alta (nombre
+ contraseña + repetir), con un enlace para cambiar de modo a mano.
Añadida la dependencia `cryptography` (`main.spec` vía `collect_all`,
igual patrón que `python-socketio`/`engineio`; también en
`compilar.bat` y `README.md`).

Requiere la versión de `control_pedidos` con los endpoints
`/api/bridge/existe` y `/api/bridge/solicitar-alta` — sin ellos, el
login de Admin funciona en modo degradado (solo validación offline
contra el hash local, si ya existía uno guardado) hasta que el backend
se actualice.

# ✨ Organizador Princess v4.10.4

`app/ui/festivos.py` y `app/ui/vacaciones.py`: mismo patrón aplicado ya en
`abrir_agenda()` (v4.8.9) — `canvas.itemconfig(_canvas_window,
width=event.width)` en el `<Configure>` del canvas (el ancho del frame
interno lo decidía su contenido más ancho, no el ancho real del canvas) y
scroll con `<MouseWheel>` enlazado solo mientras el puntero está dentro
del canvas (`<Enter>`/`<Leave>`, `unbind_all` en `<Destroy>` de la
ventana). Sin cambios de comportamiento salvo estos dos.

# ✨ Organizador Princess v4.10.3

`_mostrar_dialogo_update()` en `services/update_service.py`: `upd.after(5 *
60 * 1000, _autocierre_update)` cierra la ventana de "Nueva versión
disponible" si nadie decide en 5 minutos, equivalente a pulsar "Recordar
después" (la recomprobación a los 30 min que ya existía se sigue
encargando de reavisar). Se guarda `_estado_update["descarga_iniciada"]`,
puesto a `True` en cuanto se confirma la carpeta de destino en
`_descargar()`, para que el auto-cierre no interrumpa una descarga en
curso.

# ✨ Organizador Princess v4.10.2

`_debe_disparar` en `negocio/alertas.py`: los avisos con repetición
`diario`, `semanal`, `mensual` o `anual` no comprobaban la fecha de
inicio (`aviso["fecha"]`) antes de disparar — solo miraban si coincidía
la hora (y, según el tipo, el día de la semana/mes/año). Un aviso
"Diariamente" guardado con fecha de inicio futura (p.ej. 15-01-2027)
saltaba igualmente el mismo día en que se creaba, en cuanto llegaba la
hora configurada, en vez de esperar a esa fecha. Ahora se exige
`fecha_hoy >= aviso["fecha"]` como suelo antes de evaluar el patrón de
recurrencia, tanto en la rama sin antelación como en la rama con
antelación (donde se compara contra `fecha_hoy2`). Afecta también a
`semanal`/`mensual`/`anual`, que tenían el mismo hueco aunque fuera
menos frecuente en la práctica.

# ✨ Organizador Princess v4.10.1

`_construir_popup` en `negocio/alertas.py`: los popups marcados con
`aviso["_bridge_gestionado"]` (los que crea `pedidos_agenda_bridge.py` a
partir de alertas/push de Control de Pedidos — `_aviso_para_popup()` y
`_popup_desde_push()`) ahora fuerzan un auto-cierre fijo de 30 min,
independientemente de `repeticion` (que en estos siempre es `"ninguna"`,
ya que su propio recordatorio lo gestiona el bridge, no
`_INTERVALO_REPETICION_MIN`). Antes se quedaban abiertos indefinidamente
si nadie los cerraba, bloqueando `_popup_activo` y por tanto la cola de
cualquier otro aviso. Los avisos normales de Agenda no se ven afectados
— siguen usando la regla de la mitad del intervalo de repetición
(v4.8.11).

# ✨ Organizador Princess v4.10.0

Imágenes y documentos en el chat. `chat_client.py` gana
`enviar_archivo()` (redimensiona/comprime imágenes con Pillow antes de
enviar — lado máximo 1600 px, JPEG calidad 85 salvo PNG con
transparencia; documentos van tal cual), `descargar_adjunto()` (a la
carpeta Descargas, sin colisión de nombres) y `abrir_archivo()`
(`os.startfile` en Windows). `ventana_chat.py` y `chat_popup.py` añaden
un botón 📎 junto al de enviar (`filedialog.askopenfilename`) y pintan
los adjuntos recibidos como una línea con un tag pulsable
(`tag_bind(..., "<Button-1>", ...)`) que descarga y abre el archivo en
un hilo de fondo. Requiere `control_pedidos_chat` v1.2.0 o superior
(Supabase Storage) — sin él, el chat de texto sigue funcionando igual,
solo fallan los envíos de archivos.

# ✨ Organizador Princess v4.9.1

`ui/chat_popup.py`: el `tk.Text` de la burbuja flotante no tenía `height=`
explícito, así que pedía el valor por defecto de Tk (24 líneas) — por sí
solo ya excedía el alto total fijo de la ventana (300×380 px vía
`overrideredirect` + `geometry()`), y el `pack()` dejaba a `frm_envio`
(la caja de respuesta, empaquetada después) con 0 px de alto real,
aunque el código que la crea se ejecutara sin errores. Fijado a
`height=16`, dejando hueco de sobra para la caja de texto y el botón de
enviar.

# ✨ Organizador Princess v4.9.0

Reorganización de la cabecera del Menú Principal (`main_agenda.py`): se
crea `utilidades_frame` dentro de `title_block`, bajo el saludo, con
`btn_admin` y el nuevo `btn_manual` uno junto al otro (`side="left"`).
`abrir_manual()` deja de colgar de `right_col` — antes apilado junto a
Agenda/Calendario/Chat (4 botones, `width=18`), ahora esa columna se
queda solo con esos tres (uso diario), más estrecha.

`btn_manual` se probó primero con `bootstyle="secondary-outline"` a
juego con el resto de la fila, pero salía en gris muy claro y parecía
deshabilitado; se cambió a `bootstyle="info-outline"` (el mismo teal que
ya usan Agenda/Calendario/Chat) antes de esta versión, para que se lea
claramente clicable sin competir visualmente con el dorado
(`warning-outline`) de `btn_admin`. Ambos botones con `width=13` para
quedar simétricos en la fila.

# ✨ Organizador Princess v4.8.17

Nuevo botón "💬 Chat" en `right_col` del Menú Principal (`main_agenda.py`),
junto a Agenda/Calendario/Manual de uso — `command=lambda: _ventana_chat(ctx)`,
mismo patrón que el botón ya existente dentro de `abrir_calendario()`, que
se deja tal cual como segundo acceso. Motivado por que el chat ya se
conecta en segundo plano desde el arranque (v4.8.5), así que no hay
motivo para obligar a pasar por Calendario primero.

# ✨ Organizador Princess v4.8.16

`ui/chat_popup.py`: `win.after(150, _forzar_foco)` + bind de `<Button-1>`
para forzar `win.focus_force()` + `entry.focus_set()` — una ventana
`overrideredirect(True)` + `-topmost` no siempre recibe el foco de
teclado de Windows en el mismo instante en que se crea, así que la caja
de texto podía quedarse sin poder escribir hasta hacer clic a mano.

`_cargar()` pasa de `mensajes[-20:]` a filtrar por `_es_de_hoy(m)`
(comparando `creado_en` con `date.today()`) y quedarse con `[-3:]` — solo
las últimas 3 de hoy, pensado como vista rápida, no como historial.

# ✨ Organizador Princess v4.8.15

`chat_client.py` gana una caché `username → nombre real`
(`refrescar_mapa_nombres()` + `nombre_de()`), rellenada vía
`/api/chat/usuarios` en un hilo de fondo — al arrancar el Organizador
(`iniciar_conexion_en_segundo_plano`) y cada vez que se abre la ventana de
chat (`_iniciar()` en `ventana_chat.py`). Se usa en los tres sitios donde
antes se mostraba el username en crudo: el remitente de cada mensaje
(`ventana_chat.py` y `chat_popup.py`), el nombre de la conversación en la
lista de la izquierda, y el título al abrir un privado nuevo desde "Nueva
conversación" o al abrirse una burbuja por un mensaje entrante
(`main_agenda.py`, `poll_chat`). Si el username aún no está en caché
(primer instante tras el arranque), se muestra tal cual como fallback, sin
romper nada.

# ✨ Organizador Princess v4.8.14

Nuevo `ui/chat_popup.py`: ventana emergente de chat sin bordes nativos
(`overrideredirect`), anclada abajo a la derecha (apilable si hay varias
abiertas a la vez), con cabecera arrastrable y botones propios de
cerrar/expandir a ventana completa. `poll_chat()` en `main_agenda.py`
sustituye el `mostrar_alerta(...)` genérico por
`chat_popup.mostrar_popup_chat(...)` cuando el canal del mensaje entrante
no se está viendo en ningún sitio (ni ventana principal ni otra burbuja ya
abierta para ese canal_id); sigue reproduciendo el sonido en cualquier
caso. `chat_popup.procesar_evento(ev)` se llama siempre desde `poll_chat`
para repartir los eventos a la burbuja que corresponda por `canal_id`,
igual que ya hacía `_HANDLER` con la ventana principal.

También, burbujas de mensaje "de verdad" (fondo de color + márgenes vía
`tag_configure(..., background=..., lmargin1=..., rmargin=...)`) en vez
de solo texto de color, tanto en `ui/ventana_chat.py` como en el popup
nuevo — paleta compartida entre los dos (`_COLOR_PROPIO`/`_COLOR_AJENO`).

# ✨ Organizador Princess v4.8.13

Limpieza de código duplicado en `abrir_agenda()` (`main_agenda.py`):

- Quitada la copia local de `_descripcion_aviso` (y su `_DIAS_ES`) que
  TAPABA sin usarla la versión ya importada de `negocio.alertas` —
  existía una sola función real (la de `alertas.py`) pero dos
  implementaciones que mantener sincronizadas a mano.
- `_OPCIONES_REP` (lista de tipos de repetición) pasa de estar
  duplicada en las ventanas "Nuevo Aviso" y "Editar Aviso" a una única
  definición a nivel de `abrir_agenda()`, usada por ambas.
- `_on_rep_change` de las dos ventanas pasa a ser un wrapper de una
  línea sobre un nuevo helper compartido, `_aplicar_rep_ui(rep,
  lbl_hora_var, lbl_fecha)`, con la lógica real en un solo sitio.

Motivación: al añadir el tipo `"anual"` (v4.8.12) hubo que tocar estos
mismos bloques en varios sitios a la vez; con esta limpieza, el próximo
tipo de repetición (o cualquier ajuste de estos) solo se toca una vez.
Sin cambios de comportamiento.

# ✨ Organizador Princess v4.8.12

Nuevo tipo de repetición `"anual"` para los avisos de la Agenda (día y
mes de `fecha`, sin importar el año). Añadido en paralelo en los dos
sitios donde existía código duplicado para `"mensual"`:
`negocio/alertas.py` (`_debe_disparar` con y sin antelación,
`_descripcion_aviso`, la clave anti-repetición por día de
`monitor_avisos()`, y `_INTERVALO_REPETICION_MIN` del auto-cierre) y
`main_agenda.py` (`_REP_LABEL`, `_descripcion_aviso` local, las dos
listas `_OPCIONES_REP` de "Nuevo Aviso"/"Editar Aviso" y sus
`_on_rep_change`). No hace falta ninguna migración de datos: los avisos
existentes con `repeticion` distinta de `"anual"` no se ven afectados.

# ✨ Organizador Princess v4.8.11

`_construir_popup` en `negocio/alertas.py`: los popups de avisos con
repetición (`cada_30min`/`cada_hora`/`diario`/`semanal`/`mensual`) ahora
se auto-cierran (`pop.after(...)`, sin marcar como silenciados) pasada la
mitad de su intervalo de repetición, para que no se queden bloqueando
`_popup_activo` (y por tanto la cola de otros avisos) indefinidamente si
el usuario no está delante del PC. Tabla de intervalos en
`_INTERVALO_REPETICION_MIN`. Los avisos de disparo único (`ninguna`) no
se ven afectados — no tienen una próxima ocurrencia con la que solaparse.

# ✨ Organizador Princess v4.8.10

`_debe_disparar` en `negocio/alertas.py`: para avisos con antelación
(`ninguna`/`diario`/`semanal`/`mensual`), la comparación de hora pasa de
coincidencia exacta de minuto (`disparo_hora == hora_hoy2`) a "a partir
de esa hora" (`hora_hoy2 >= disparo_hora`) — si la app no estaba abierta
en el minuto exacto, el aviso se perdía sin remedio hasta la siguiente
ocurrencia (mes/semana/día siguiente). La clave anti-repetición en
`monitor_avisos()` pasa a ser por día (`ANT:...`) solo para estos casos,
para que no reaparezca cada minuto tras el primer disparo del día; el
resto de tipos (`cada_hora`, `cada_30min`) siguen siendo por minuto,
sin cambios.

Detectado a partir de un caso real: aviso mensual (día 22, antelación 3
días) que no saltó — el cálculo correcto de disparo es el día 19 del
mes, no el 20; y el log (`monitor_avisos.log`) mostraba que la sesión
del Organizador no llevaba corriendo desde antes de las 09:30 ese día,
consistente con la ventana de disparo exacta perdida.

# ✨ Organizador Princess v4.8.8

`abrir_agenda()` en `main_agenda.py`: el `Canvas` con scroll de "Mis
Recordatorios" no igualaba el ancho de `scrollable_frame` al del canvas
visible (`create_window` sin `width` dinámico) — lo determinaba el
contenido más ancho ya insertado, de ahí que unas filas ocuparan todo el
ancho y otras no según qué título hubiera. Se añade un binding en
`<Configure>` del canvas que fuerza `itemconfig(width=...)`. También se
añade scroll con `<MouseWheel>`, enlazado solo mientras el puntero está
sobre el canvas (`<Enter>`/`<Leave>`) para no interferir con otras
ventanas abiertas a la vez.

Popup de mensajes nuevos del chat aunque la ventana esté cerrada. El chat
pasa a conectarse en segundo plano desde el arranque del Organizador
(`ChatClient.iniciar_conexion_en_segundo_plano()`, llamado justo después de
`iniciar_bridge_pedidos`), en vez de solo al abrir su ventana. `poll_chat()`
en `main_agenda.py` es ahora el único consumidor de `cliente.eventos` —
reenvía el evento a `ui/ventana_chat.py` (vía `_HANDLER`) si la ventana está
abierta, y decide el popup/sonido de forma centralizada, evitando que dos
sitios compitan por la misma cola. Reutiliza `negocio.alertas.mostrar_alerta`,
el mismo popup que ya usan las alertas de pedidos. Aplica a General,
privados y grupos; se omite el popup (no el sonido) si ya se está viendo esa
conversación en la ventana abierta.

# ✨ Organizador Princess v4.8.6

Chats en grupo. `ventana_chat.py`: el selector de "Nueva conversación"
pasa de selección única a múltiple — 1 compañero abre/crea un privado
(igual que antes), 2 o más piden un nombre de grupo y crean un canal de
grupo (`POST /api/chat/grupos`, nuevo). `chat_client.py` añade
`crear_grupo()`. Requiere `control_pedidos_chat` v1.1.0 o superior.

# ✨ Organizador Princess v4.8.4

Corrige un `401 No autenticado` en `/api/chat/usuarios`, `/api/chat/canales`
y `/api/chat/mensajes` que persistía aunque la ventana de chat mostrara
"Conectado" (el socket sí funcionaba). La cookie de sesión obtenida en el
login no se reenviaba a las peticiones REST del chat, solo a la conexión
de socket.io — `requests` no comparte cookies entre `CONTROL_PEDIDOS_URL`
y `CHAT_URL` por tratarse de dominios distintos, igual que un navegador.
Ahora `_get_rest`/`_post_rest` fuerzan la misma cabecera `Cookie` manual
que ya usaba `conectar()`.

# ✨ Organizador Princess v4.8.2

El chat interno (`chat_client.py`) ahora conecta contra un servicio de
Render separado del principal (`CHAT_URL`), para aislar la memoria del
chat de la de pedidos/alertas — ver CHANGELOG de `control_pedidos_chat`
y de `control_pedidos v12.7.0`. El login sigue haciéndose contra el
servicio principal; solo cambia dónde vive el chat en tiempo real.

Corrige el "Error de conexión" que mostraba la ventana de chat mientras
`CHAT_URL` tenía un valor de relleno pendiente de configurar. Ahora
apunta al Worker de Cloudflare `proxy-chat.controlpedidosprincess-
canarias.workers.dev`, un segundo Worker dedicado al chat (además del
que ya existía para el servicio principal), necesario porque el
antivirus ESET bloquea las IPs de Render directas igual que ya lo hacía
para pedidos.

# ✨ Organizador Princess v4.8.0

## 🚀 Novedades principales

Corrige el propio script de comprobación de dependencias añadido en v4.8.0:
`socketio.__version__` no existe en la versión instalada de python-socketio,
así que el chequeo previo a compilar fallaba con un `AttributeError` aunque
las dependencias estuvieran perfectamente instaladas. Ahora el chequeo solo
confirma que cada módulo se puede importar, sin depender de atributos de
versión que varían entre paquetes.

Si en v4.8.0 el .exe daba `ModuleNotFoundError: No module named 'requests'`
pese a tener las dependencias instaladas, la causa más probable seguía
siendo la de v4.8.1: un `pyinstaller.exe` en el PATH resolviéndose a un
Python distinto al que tiene las dependencias — por eso `compilar.bat`
sigue usando `python -m PyInstaller` en vez de `pyinstaller` a secas.

Chat interno entre compañeros: botón "💬 Chat" en la Agenda. Reutiliza tu
mismo usuario y contraseña de Control de Pedidos (el mismo que ya usa el
bridge de avisos) — sin login nuevo. Conversación general con todos, o
privada 1 a 1. Entrega en tiempo real cuando la conexión lo permite; si no,
cae sola a modo más lento sin perder mensajes.

Requiere backend `control_pedidos` v12.6.0 o superior.

Parche de compilación: corrige el error `ModuleNotFoundError: No module
named 'requests'` al ejecutar el .exe compilado de la v4.8.0 (el chat
funcionaba en `python main_agenda.py` pero no en el ejecutable). La causa
más probable es que `pyinstaller` se estuviera resolviendo a un Python
distinto al que tenía instaladas las dependencias del chat.

`compilar.bat` ahora comprueba, antes de compilar, que `requests`,
`python-socketio`, `python-engineio` y `websocket-client` están instalados
en el mismo Python que va a usar PyInstaller (y para el propio
PyInstaller usa `python -m PyInstaller` en vez de `pyinstaller`, para
garantizar que es el mismo intérprete). También limpia la caché global de
PyInstaller (`%LOCALAPPDATA%\pyinstaller`), no solo la del proyecto.

Si ves el aviso de dependencias faltantes al compilar, ejecuta primero:
```
python -m pip install requests "python-socketio[client]" websocket-client
```

## 🔧 Corrección posterior (2026-07-20): instancias duplicadas y ventanas en blanco

Corregido un fallo por el cual, en algunos equipos, podían quedar dos
instancias de la aplicación abiertas a la vez sin que el usuario lo
notara — algo que provocaba avisos duplicados y ventanas emergentes en
blanco ("ventanitas ciegas") apiladas sobre la pantalla, incluso después
de cerrar la ventana visible.

La causa: el control de instancia única comprobaba y sustituía la
instancia anterior mediante un fichero con su PID, lo que dejaba una
pequeña ventana de tiempo en la que dos arranques casi simultáneos
podían "colarse" a la vez sin que ninguno detectara al otro. Ahora se
usa un mutex del propio sistema operativo, que Windows resuelve de
forma atómica: ya no es posible que dos instancias convivan por mala
suerte de tiempos, sea cual sea el momento exacto en que se abran.

De forma relacionada, se ha desactivado el cierre automático diario de
las 17:00 (seguía activo desde la v4.6.6/v4.6.8): ya no era necesario
como salvaguarda ahora que las instancias duplicadas están resueltas de
raíz, y no había ningún otro motivo técnico documentado que lo
justificara (`agenda.json` / `config.json` / `usuarios.db` son locales
por usuario, no un recurso compartido en red). Quien quiera dejar la
aplicación abierta todo el día puede hacerlo sin problema.

# ✨ Organizador Princess v4.7.0

## 🚀 Novedades principales

Esta versión permite configurar, desde Control de Pedidos, cada cuántas horas se repite el aviso emergente de un pedido en alerta — con un intervalo distinto según el tipo de pedido y su nivel (🔴 urgente / 🟡 aviso), o desactivar la repetición por completo para un tipo concreto. También corrige dos fallos: uno que impedía que los popups reflejaran los umbrales configurados en Admin, y otro que impedía que el aviso se repitiera correctamente al escalar de nivel.

---

## 🔧 Correcciones

### ⏱️ Los umbrales de Admin no se aplicaban a los popups de Agenda

Corregido un fallo por el cual cambiar los días de aviso/urgente de un tipo de pedido en Admin → Config Alertas solo afectaba a los avisos de email y Telegram del resumen diario, pero no a los popups que aparecen en Agenda mientras trabajas — que seguían usando un umbral fijo, sin relación con lo configurado. Ahora los tres canales (popup, email, Telegram) usan siempre el mismo umbral configurado en Admin.

### 🔁 El aviso no se repetía al escalar de "aviso" a "urgente"

Corregido un fallo por el cual, cuando un pedido pasaba de nivel 🟡 aviso a 🔴 urgente, el temporizador de repetición del popup no se reiniciaba como debía — así que podía tardar mucho más de lo esperado en volver a avisar tras el cambio de nivel.

---

## ⚡ Mejoras

### 🔁 Repetición de popups configurable por tipo de alerta

Ahora, desde Control de Pedidos → Admin → Config Alertas, se puede configurar para cada tipo de pedido (Enviado al proveedor, Firma Compras, Firma Hotel, Entrega Parcial, Cotización):

- Si el popup se repite o se muestra una única vez.
- Cada cuántas horas se repite si el pedido está en 🔴 urgente.
- Cada cuántas horas se repite si está en 🟡 aviso.

Si no se ha configurado nada para un tipo concreto, la aplicación sigue usando los intervalos de siempre, sin cambios de comportamiento.

---
---

# ✨ Organizador Princess v4.6.8

## 🚀 Novedades principales

Esta versión corrige un problema visual en los avisos emergentes con mensajes largos, y añade un control interno que evita tener la aplicación abierta dos veces sin querer en el mismo equipo.

---

## 🔧 Correcciones

### 🔔 Avisos emergentes con mensajes largos

Corregido un fallo por el cual algunos avisos con mensajes largos (por ejemplo, notificaciones de solicitudes de acceso con varios datos: usuario, email, hotel, enlace...) se mostraban con el botón "Entendido" cortado o fuera de la ventana, sin forma de cerrarlos cómodamente.

Ahora el tamaño del popup se ajusta automáticamente al contenido real de cada aviso, así que el botón siempre queda visible, independientemente de lo largo que sea el mensaje.

---

## ⚡ Mejoras

### 🖥️ Instancia única de la aplicación

Añadido un control interno que detecta si la aplicación ya estaba abierta en el mismo equipo al iniciarla de nuevo. En ese caso, la instancia anterior se cierra automáticamente de forma segura y solo queda abierta la nueva, evitando avisos duplicados y posibles conflictos al guardar datos.

El cierre automático de las 17:00 para todos los usuarios se mantiene exactamente igual que hasta ahora.

---
---

# ✨ Organizador Princess v4.6.6

## 🚀 Novedades principales

Esta versión corrige un problema visual en los avisos emergentes con mensajes largos, y añade un control interno que evita tener la aplicación abierta dos veces sin querer en el mismo equipo.

Ajuste de rendimiento en el sistema de notificaciones (bridge): los avisos de Control de Pedidos (techo de gastos, familias repetidas, solicitudes de usuario, etc.) llegan ahora como popup con mucha menos espera.

---

## 🔧 Correcciones

### 🔔 Avisos emergentes con mensajes largos

Corregido un fallo por el cual algunos avisos con mensajes largos (por ejemplo, notificaciones de solicitudes de acceso con varios datos: usuario, email, hotel, enlace...) se mostraban con el botón "Entendido" cortado o fuera de la ventana, sin forma de cerrarlos cómodamente.

La causa: el tamaño del popup se calculaba con una fórmula fija antes de construir el contenido real, sin tener en cuenta cuántas líneas iba a ocupar el mensaje. Ahora el tamaño se ajusta automáticamente al contenido real de cada aviso, así que el botón siempre queda visible, sin importar lo largo que sea el mensaje.

---

## ⚡ Mejoras

### 🖥️ Instancia única de la aplicación

Añadido un control interno que detecta si la aplicación ya estaba abierta en el mismo equipo al iniciarla de nuevo. En ese caso, la instancia anterior se cierra automáticamente de forma segura (sin dejar procesos huérfanos ni bloqueos) y solo queda abierta la nueva, evitando avisos duplicados y posibles conflictos al guardar datos.

El cierre automático de las 17:00 para todos los usuarios se mantiene exactamente igual que hasta ahora.

### 🔔 Popups más rápidos

El sistema de notificaciones en segundo plano comprobaba si había avisos nuevos cada 60 segundos. Ahora lo hace cada 15 segundos, así que un aviso enviado desde Control de Pedidos tarda como mucho 15 segundos en aparecer en pantalla, en vez de hasta 1 minuto.

El impacto en el consumo de datos es insignificante (unos pocos KB adicionales al día por equipo), y no afecta al rendimiento de la aplicación.

---
---

# ✨ Organizador Princess v4.6.4

## 🚀 Novedades principales

Esta versión no cambia nada en el uso diario de la aplicación: corrige la causa por la que los avisos de Telegram de Control de Pedidos no llegaban a mostrarse como popup en pantalla, y añade capacidad de diagnóstico al sistema de notificaciones en segundo plano (bridge), que hasta ahora no dejaba ningún rastro en disco cuando algo fallaba internamente.

---

## 🔧 Correcciones

### 🔔 Popups de Control de Pedidos no se mostraban en pantalla

Corregido el fallo raíz por el cual las notificaciones de Control de Pedidos (Telegram) se recibían y confirmaban correctamente en segundo plano, pero **nunca llegaban a mostrarse como aviso emergente**.

La causa: el sistema de notificaciones intentaba localizar la función que dibuja el popup buscándola por el nombre del programa principal. Ese nombre no está disponible cuando la aplicación se ejecuta como programa (tanto en modo desarrollo como compilada), así que la búsqueda fallaba siempre de forma silenciosa, sin ningún error visible para el usuario — el aviso quedaba registrado como "recibido" pero jamás se llegaba a dibujar en pantalla.

Ahora la aplicación principal le entrega esa función directamente al sistema de notificaciones al arrancar, sin depender de esa búsqueda por nombre. Con esto se restablece la recepción de popups en tiempo real para todos los usuarios.

### 🩺 Diagnóstico del sistema de notificaciones (bridge)

Corregido un fallo por el cual el sistema de notificaciones en segundo plano no registraba su actividad en ningún archivo de log durante el funcionamiento normal de la aplicación. El registro únicamente se generaba al ejecutar el módulo de forma manual con fines de prueba, nunca durante el uso real de Organizador Princess.

En la práctica, esto hacía imposible comprobar si una alerta de Telegram enviada desde Control de Pedidos había llegado a intentar mostrarse como aviso emergente en pantalla, o si el fallo estaba en otro punto de la cadena — y fue precisamente este registro el que permitió encontrar la causa del fallo anterior.

Ahora toda la actividad del sistema de notificaciones — sincronizaciones periódicas, notificaciones push recibidas y cualquier error interno — queda registrada en:

```
%APPDATA%\OrganizadorPrincess\pedidos_bridge.log
```

---

## 🔔 Resultado

Se restablece la recepción fiable de popups en tiempo real para los avisos de Control de Pedidos, y queda disponible un registro de diagnóstico permanente para detectar con precisión cualquier fallo futuro en esta vía de notificaciones.

---
---

# ✨ Organizador Princess v4.6.2

## 🚀 Novedades principales

Esta actualización corrige la conexión con Control de Pedidos tras la migración al nuevo proxy, y resuelve un fallo de inicio de sesión del sistema de notificaciones (bridge) provocado por las últimas mejoras de seguridad de la web.

---

## 🔧 Correcciones

### 🌐 Conexión con Control de Pedidos

Corregida una incidencia por la cual la aplicación se conectaba directamente al servidor en lugar de pasar por el proxy configurado.

El problema afectaba a todas las comunicaciones en segundo plano con Control de Pedidos, incluyendo:

- 🔔 Notificaciones push (popups en tiempo real)
- 📋 Sincronización de alertas de pedidos

Con esta versión se restablece la conexión a través de la vía correcta, mejorando la fiabilidad de las comunicaciones.

### 🔐 Inicio de sesión del sistema de notificaciones

Corregido un fallo por el cual el sistema de notificaciones en segundo plano podía quedarse sin poder conectar tras varios días de uso continuado, a raíz de una nueva verificación de seguridad por email añadida en Control de Pedidos — un paso pensado para personas, no para procesos automáticos desatendidos.

Ahora el sistema de notificaciones usa una vía de acceso dedicada para procesos en segundo plano, evitando el bloqueo sin reducir la seguridad de las cuentas de usuario.

---

## 🔔 Resultado

Con ambas correcciones, se restablece la recepción fiable de avisos en tiempo real (popups) para todos los usuarios, sin importar cuánto tiempo lleve la aplicación abierta.

---
---

# ✨ Organizador Princess v4.6.0

## 🚀 Novedades principales

Esta actualización incorpora la adaptación a la nueva web del control pedidos.

---
---

# ✨ Organizador Princess v4.5.6

## 🚀 Novedades principales

Esta actualización incorpora mejoras visuales, correcciones funcionales y continúa el proceso de estabilización iniciado tras la gran reorganización interna realizada durante la Fase 3.

---

## 🔧 Correcciones

### 📅 Gestión de Vacaciones y Festivos

Corregida una incidencia detectada tras la reorganización interna de la aplicación durante la Fase 3.

El problema afectaba a determinadas operaciones relacionadas con la configuración y gestión de:

- 🏖 Vacaciones
- 🎉 Festivos

Con esta versión se restablece completamente su funcionamiento previsto y se mejora la fiabilidad de los procesos asociados.

## 🎨 Mejoras de Interfaz

### ✨ Nueva cabecera optimizada

Se ha rediseñado la cabecera principal para ofrecer una experiencia más cómoda, organizada y visualmente atractiva.

### 👑 Nuevos accesos rápidos destacados

Se incorporan 6 botones dorados de acceso rápido para facilitar el acceso a las funciones más utilizadas de la aplicación.

Beneficios: acceso más rápido a funciones frecuentes, mejor organización visual, mayor productividad diaria, interfaz más intuitiva.

### 📖 Acceso permanente al Manual de Usuario

Se añade un nuevo botón dedicado que permite abrir el Manual de Usuario en cualquier momento sin necesidad de buscar documentación externa.

## ⚙️ Estabilidad y mantenimiento

- Mejoras internas derivadas del proceso de modularización.
- Optimización de componentes reorganizados durante la Fase 3.
- Ajustes de estabilidad y mantenimiento general.
- Preparación de la plataforma para futuras ampliaciones.

---
---

# ✨ Organizador Princess v4.5.4

## 🚀 Mejoras principales

Esta versión continúa el proceso de modernización y estabilización de la aplicación iniciado en la serie 4.5, incorporando importantes mejoras internas y correcciones de funcionamiento.

### 🔔 Sistema de avisos y recordatorios

- Corregida la incidencia que impedía mostrar algunos avisos visuales y sonoros programados.
- Reestructurado el procesamiento interno de alertas para mejorar la estabilidad.
- Mejor gestión de ventanas emergentes (popups) y notificaciones simultáneas.
- Mejor sincronización entre procesos en segundo plano y la interfaz gráfica.

### ⚙️ Estabilidad y mantenimiento

- Finalizada la Fase 3 de modularización de la aplicación.
- Reorganización interna del código para facilitar futuras ampliaciones.
- Reducción de dependencias y simplificación de componentes internos.
- Mejor gestión de errores y recuperación ante incidencias.

### 📅 Agenda y calendario

- Mejoras de fiabilidad en la gestión de eventos programados.
- Optimización del procesamiento de avisos recurrentes.
- Mayor estabilidad en la carga y guardado de información.

---
---

# ✨ Organizador Princess v4.5.1

Esta versión marca la finalización de la Fase 3 de modernización interna de la aplicación, centrada en mejorar la estabilidad, el mantenimiento y la fiabilidad general del sistema.

### 🚀 Principales mejoras

- Se incluye Manual de uso completo.
- Finalizada la modularización de la aplicación.
- Reducción significativa del tamaño y complejidad del núcleo principal.
- Incorporación de AppContext para una gestión más segura de dependencias compartidas.
- Separación de funcionalidades en módulos especializados (Agenda, Alertas, Configuración, Importación/Exportación, Vacaciones, Festivos, Actualizaciones, etc.).

### 🔔 Sistema de avisos y recordatorios

- Corregido un problema introducido durante el refactor que impedía mostrar avisos visuales y sonoros programados.
- Nuevo sistema de procesamiento de alertas basado en cola segura entre hilos.
- Mayor estabilidad en la gestión de popups y notificaciones.

---
---

# ✨ Organizador Princess v4.4.37 (Fase 3)

- Solucionado el error en la edición de submenús.
- Corregido el fallo en el lanzamiento del PopUp de Eventos de Agenda.
- Arreglada la visualización de eventos al inicio del día.
- Fase 3 de la limpieza de la aplicación terminada.

---
---

# ✨ Organizador Princess v4.4.36

- Solucionado error de agenda, PopUp activos.
- Hemos forzado la verificación para actualización en todos los PC.
- Control errores conexión, se indican una sola vez al día por error diferenciado.
- Avisos de Control de Pedidos integrados en Agenda (por comprador).
- Admin recibe solo alertas URGENTES.
- Pop-ups corregidos y mejoras de estabilidad.
- Agenda ampliada con colores y opciones de impresión (Día/Semana/Mes).
- Actualizaciones automáticas cada 30 min.
- Credenciales del bridge configurables en Admin → Mi Usuario.

---
---

# ✨ Organizador Princess v4.4.0

- Hemos forzado la verificación para actualización en todos los PC.
- Control errores conexión, se indican una sola vez al día por error diferenciado.
- Avisos de Control de Pedidos integrados en Agenda (por comprador).
- Admin recibe solo alertas URGENTES.
- Pop-ups corregidos y mejoras de estabilidad.
- Agenda ampliada con colores y opciones de impresión (Día/Semana/Mes).
- Actualizaciones automáticas cada 30 min.
- Credenciales del bridge configurables en Admin → Mi Usuario.

---
---

# ✨ Organizador Princess v4.3.8

- Control errores conexión, se indican una sola vez al día por error diferenciado.
- Avisos de Control de Pedidos integrados en Agenda (por comprador).
- Admin recibe solo alertas URGENTES.
- Pop-ups corregidos y mejoras de estabilidad.
- Agenda ampliada con colores y opciones de impresión (Día/Semana/Mes).
- Actualizaciones automáticas cada 30 min.
- Credenciales del bridge configurables en Admin → Mi Usuario.

---
---

# ✨ Organizador Princess v4.3.6

- Control de errores conexión para eventos y actualizaciones.
- Solucionado problema agenda, cada comprador sus alertas en cuanto a control pedidos, admin solo URGENTES.
- Solucionado problema Pop Up ciegos en cascada.
- Integración con Control de Pedidos optimizada, con avisos emergentes y sonoros en Agenda.
- Agenda ampliada, calendario con colores y opción de imprimir (diario, semanal, mensual).
- Botones de impresión con hoja HTML para Día / Semana / Mes.
- Actualizaciones automáticas al iniciar y cada 30 min (antes 4 h).
- Credenciales del bridge configurables en Admin → Mi Usuario.
- Actualizaciones automáticas desde GitHub activas.

---
---

# ✨ Organizador Princess v4.3.4

- Solucionado problema agenda, cada comprador sus alertas en cuanto a control pedidos, admin solo URGENTES.
- Solucionado problema Pop Up ciegos en cascada.
- Integración con Control de Pedidos optimizada, con avisos emergentes y sonoros en Agenda.
- Agenda ampliada, calendario con colores y opción de imprimir (diario, semanal, mensual).
- Botones de impresión con hoja HTML para Día / Semana / Mes.
- Fix: eventos repetitivos no aparecen antes de su fecha de inicio.
- Fix: disparadores cada_hora / cada_30min respetan fecha+hora configurada.
- Actualizaciones automáticas al iniciar y cada 30 min (antes 4 h).
- Credenciales del bridge configurables en Admin → Mi Usuario.
- Actualizaciones automáticas desde GitHub activas.
- Cuadro de novedades ampliado (600 px, 12 líneas, scrollbar, redimensionable).

---
---

# ✨ Organizador Princess v4.3.2

- Solucionado problema Pop Up ciegos en cascada.
- Integración con Control de Pedidos optimizada, con avisos emergentes y sonoros en Agenda.
- Agenda ampliada, calendario con colores y opción de imprimir (diario, semanal, mensual).
- Botones de impresión con hoja HTML para Día / Semana / Mes.
- Fix: eventos repetitivos no aparecen antes de su fecha de inicio.
- Fix: disparadores cada_hora / cada_30min respetan fecha+hora configurada.
- Actualizaciones automáticas al iniciar y cada 30 min (antes 4 h).
- Credenciales del bridge configurables en Admin → Mi Usuario.
- Actualizaciones automáticas desde GitHub activas.
- Cuadro de novedades ampliado (600 px, 12 líneas, scrollbar, redimensionable).

---
---

# ✨ Organizador Princess v4.3.0

- Integración con Control de Pedidos optimizada, con avisos emergentes y sonoros en Agenda.
- Agenda ampliada, calendario con colores y opción de imprimir (diario, semanal, mensual).
- Botones de impresión con hoja HTML para Día / Semana / Mes.
- Fix: eventos repetitivos no aparecen antes de su fecha de inicio.
- Fix: disparadores cada_hora / cada_30min respetan fecha+hora configurada.
- Actualizaciones automáticas al iniciar y cada 30 min (antes 4 h).
- Credenciales del bridge configurables en Admin → Mi Usuario.
- Actualizaciones automáticas desde GitHub activas.
- Cuadro de novedades ampliado (600 px, 12 líneas, scrollbar, redimensionable).

---
---

# ✨ Organizador Princess v4.2.8

Optimizada la conexión con el Control de Pedidos, logrando un comportamiento más estable, fluido y consistente, equiparable al sistema de integración utilizado con Telegram.

Incorporados nuevos botones de impresión para facilitar la generación de reportes en distintos formatos: Calendario diario, Calendario semanal y Calendario mensual.

---
---

# ✨ Organizador Princess v4.2.6

Mejorada la conexión con el Control de Pedidos, ahora con un comportamiento estable y fluido, equivalente al sistema de integración utilizado con Telegram.

Ampliado el tamaño de la ventana Agenda, permitiendo ahora editar y eliminar eventos de forma más cómoda y visualmente clara.

---
---

# ✨ Organizador Princess v4.2.4

Mejorada la conexión con el Control de Pedidos, ahora con un comportamiento estable y fluido, equivalente al sistema de integración utilizado con Telegram.

---
---

# ✨ Organizador Princess v4.2.2

- Colores en las celdas del calendario con eventos programados.
- Actualizaciones automáticas al arrancar la aplicación y revisión cada 4 horas.
- Solucionado problema con la actualización automática.

---
---

# ✨ Organizador Princess v4.2.0

- Sistema de avisos emergentes de Control de Pedidos integrado en agenda.
- Credenciales de bridge configurables desde Admin → Mi Usuario.
- Actualizaciones automáticas desde GitHub.
