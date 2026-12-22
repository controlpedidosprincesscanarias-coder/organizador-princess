# CLAUDE.md — Organizador Princess

> **Autoría:** la idea y el desarrollo de la aplicación Organizador Princess, incluidas sus pruebas, son de **Víctor Alejandro Martín Andrade**, para el Departamento de Central de Compras de Princess Hotels en Canarias. Ver `AUTORIA.md`.

Instrucciones para Claude Code en este repositorio. Responde siempre en **español**.

## Qué es
Aplicación de escritorio para Windows 10/11 de la Central de Compras Princess Canarias: agenda con avisos programados, vacaciones y festivos, accesos rápidos, chat interno y popups con los avisos de **Control de Pedidos** (la app web del departamento, repo `control-pedidos-princess`).
- **Python 3.10–3.13 + ttkbootstrap (Tkinter).** Punto de entrada: `main_agenda.py`. Persistencia local en SQLite (`app/db/sqlite.py`) y en `%APPDATA%\OrganizadorPrincess\`.
- **Compilación:** `compilar.bat` (copia el proyecto a `C:\build_temp\OrganizadorPrincess` y lanza PyInstaller con `main.spec`). Un módulo nuevo que se importe de forma dinámica va en `hiddenimports` de `main.spec` (ya pasó con `ui.dnd_windows`).
- **Instalador:** Inno Setup con `OrganizadorPrincess_Setup.iss` → `OrganizadorPrincess_Setup_<versión>.exe`.
- **Compilación automática:** `.github/workflows/compilar.yml`, solo a mano desde la pestaña Actions (Windows de GitHub, Python 3.12, `compilacion/requisitos.txt`). Destino «solo-descarga» (instalador como descarga del workflow, sin Release) o «borrador» (Release en **borrador**, invisible para `/releases/latest`; se publica a mano con «Publish release»). Las comprobaciones previas están en `compilacion/preparar_release.py`. Nunca publicar una Release directamente desde el workflow ni lanzarlo al subir código.

## Estructura
- `main_agenda.py` — menú principal (maquetación, vista extendida/reducida) y arranque de los servicios. Desde v4.18.08 las ventanas Agenda, Calendario y Administración están en `app/ui/agenda.py`, `calendario.py` y `admin.py`; reciben el `AppContext` (`app/context.py`), y `main_agenda` solo tiene envoltorios `abrir_agenda()` / `abrir_calendario()` / `abrir_admin()`. Constantes del menú en `app/ui/disposicion.py`; colores en `app/ui/colores.py`. Un módulo nuevo de `app/` va también en `hiddenimports` de `main.spec`.
- `pedidos_agenda_bridge.py` — conexión con Control de Pedidos (`/api/bridge/login`, `/api/bridge/alertas`, `/api/bridge/notificaciones`, `/api/bridge/agenda`) a través del Worker `proxy.controlpedidosprincess-canarias.workers.dev`. Cada petición lleva `X-Organizador-Version` y `X-Organizador-Navegadores` (los códigos de navegador que guarda `services/vinculo_navegador.py` al abrir el enlace `organizadorprincess://`, que registra el instalador): Control Pedidos los usa para el aviso «abre o instala el Organizador». No cambiarlos sin adaptar Control Pedidos.
- `app/services/` — `update_service.py` (actualizaciones, ver «Actualización automática»), `chat_client.py` (chat, Worker `proxy-chat.controlpedidosprincess-canarias.workers.dev`), `admin_auth.py` (acceso a Administración). «Actualizar ahora» descarga a una carpeta temporal, comprueba el SHA-256 y lanza el instalador con `/SILENT`. Ese código lo ejecuta la versión **instalada**: un cambio en él se nota a partir de la actualización siguiente. Lo vigila `test_actualizacion.py`.
- **Agenda sincronizada con el usuario de Control Pedidos** (`app/services/sincro_agenda.py`, sin red ni Tk, y el hilo `_loop_agenda` de `pedidos_agenda_bridge.py`): lo que toca `agenda_data` va al hilo de Tk con `_en_principal` y bajo `sincro_agenda.CERROJO`. Una ventana nueva que edite la agenda edita con `reemplazar()`, borra con `quitar()` (por id, no por posición) y se registra con `registrar_refresco()`. Cada cambio sube con `base`: **no volver a decidir solo por la hora** (en Windows el reloj avanza cada ~15 ms y los PC pueden ir desajustados). Avisos, vacaciones y festivos son de cada usuario. Pruebas: `test_sincro_agenda.py`.
- **Reconexión del chat:** la de python-socketio está desactivada (`reconnection=False`) y la hace `ChatClient._vigilar` (`app/services/chat_client.py`): login nuevo si la sesión no es de hoy o el servidor la rechazó, y no insiste con una contraseña rechazada con 401 (8 fallos en 15 min bloquean también el bridge). **No volver a la reconexión de la librería.** Pruebas: `test_chat_reconexion.py`.
- **La conversación sigue en la burbuja al escribir** (`_seguir_en_burbuja`, `app/ui/ventana_chat.py`; se desactiva con `"chat_seguir_en_burbuja": false` en `config.json`). Los hilos de envío vuelven a Tk con `ctx.app.after` (la ventana puede estar ya cerrada). Pruebas: `test_chat_seguir_burbuja.py`.
- `app/negocio/` — `alertas.py` (popups y recordatorios; `_AUTOCIERRE_BRIDGE_MIN`), `correo.py`.
- `app/ui/` — ventanas (agenda, calendario, chat y burbujas, configuración, festivos, vacaciones, saludo, manual…); qué hay en cada archivo y qué versión del servidor del chat necesita cada parte, en `docs/FUNCIONAMIENTO.md`. Reglas: los emoticonos van en color como imágenes de `emoticonos_color/` (Tk en Windows los dibuja de un solo color; se regeneran con `compilacion/generar_emoticonos.py` si cambia la lista); los sonidos del chat son de **cada equipo** (`config.json` → `chat_sonidos`, sin sincronizar con el móvil ni tocar el servidor); arrastrar y soltar se desactiva con `"chat_arrastrar_soltar": false`.
- `app/db/` — `sqlite.py` y `dpapi.py` (cifrado con la API de Windows). Desde v4.18.58 no hay lista fija de usuarios: el nombre del saludo es el de Control de Pedidos al entrar (`guardar_nombre_si_falta`, solo si el equipo no tiene uno propio) o el de Admin → Mi Usuario. **No volver a poner nombres de personas en el código** (repositorio público).
- **Cierre diario a las 22:00** (`app/services/cierre_diario.py`, `app/ui/aviso_reinicio.py`): a la hora, el Organizador se abre a sí mismo con `--aviso-reinicio <hora>` y se cierra con su ✕. En `main_agenda.py` esa copia sale **antes de cualquier otra cosa** (instancia única, configuración, agenda, conexiones): mantenerlo así. El texto da motivos **reales** para reiniciar: no añadir comprobaciones que el programa no haga. Pruebas: `test_cierre_diario.py`.
- **Ventana «Alertas de pedidos»** (`app/ui/popup_resumen.py`, `app/utils/resumen_alertas.py` sin Tk): pinta el aviso de Control Pedidos que trae `datos` con `tipo` «resumen_alertas»; un aviso sin `datos` sigue como antes (Control Pedidos anterior). La rueda del ratón se enlaza en la propia ventana (no con `<Enter>`/`<Leave>` del Canvas). Pruebas: `test_resumen_alertas.py`.
- **Botón «Manual»** (v4.18.76, petición de Víctor): ventana consultable como Ajustes → 📖 Manual de uso del móvil (`ui/manual.py`: buscador, apartados plegables, «Abrir el manual completo» y «Guardar una copia…» del PDF, que busca `_ruta_manual()` de `main_agenda.py`). El texto, resumen del manual de usuario, está en `utils/manual_consulta.py` (`test_manual_consulta.py`): si cambia una pantalla, actualizarlo junto con `docs/manuales_fuente/manual_usuario.js`.
- `release_notes/` — `release_notes.md` (todas las versiones) y `release_notes_actual.txt` (la actual; la muestra el instalador).
- `docs/` y `Manual_Usuario_OrganizadorPrincess.pdf` — manuales (el PDF de la raíz es el que abre el botón «Manual»). Se regeneran con `docs/manuales_fuente/` (v4.18.12): capturas reales del Organizador en Linux con datos inventados y sin red (`capturas.sh`), y maquetación con `docx` de Node en el estilo de los manuales de Control Pedidos (`generar.sh usuario|admin`); ver su README. Si un cambio altera una pantalla que sale en un manual, regenerarlo.

## Actualización automática — LO MÁS DELICADO
Todos los equipos se actualizan solos desde las **Releases de este repositorio**:
- `update_service.py` consulta `https://api.github.com/repos/controlpedidosprincesscanarias-coder/organizador-princess/releases/latest` **sin iniciar sesión** y descarga el `.exe` de la Release, comprobando el `.sha256` si se publica.
- Por eso **este repositorio nunca puede pasar a privado**: los equipos dejarían de actualizarse. Tampoco se borran ni renombran Releases ni etiquetas antiguas sin que Víctor lo confirme.
- La versión se compara como números (`_parse_version`: `v4.18.04` = `v4.18.4`). En cada versión:
  - `APP_VERSION` en `main_agenda.py` (buscar `APP_VERSION =`) y `#define MyAppVersion` en el `.iss` iguales;
  - etiqueta de la Release igual a esa versión;
  - subir el `.exe` y su `.sha256`;
  - numeración **par** en el último número (decisión de Víctor: 4.18.00, 4.18.02, 4.18.04…).
- **Datos del usuario y reinicio limpio** (v4.18.62, decisión de Víctor): el desinstalador **ya no borra** `%APPDATA%\OrganizadorPrincess` (configuración, agenda, `usuarios.db` con «Mi Usuario» y las credenciales, copias): solo `{app}`. Para empezar de cero, Administración → «♻ Borrado completo y reinicio limpio» (`app/ui/admin.py`): confirma dos veces (escribir BORRAR), `services/reinicio_limpio.programar()` deja una marca, relanza el programa y sale; la copia nueva cierra la antigua (`utils/instancia_unica.py`) y `aplicar()` borra la carpeta en `main_agenda.py` **justo después de la instancia única y antes de `load_config()` / `load_agenda()`** (si se borrara después, se volverían a guardar los datos de memoria). Conserva `portatil.json` (dónde está la copia portátil). Pruebas: `test_reinicio_limpio.py` (también vigila que el `.iss` no vuelva a borrar `{userappdata}`).
- **Copia portátil** (v4.18.54, `app/services/portatil.py`), para los PC que no permiten instalar:
  - Cada Release lleva también `OrganizadorPrincess_Portatil_v<versión>.zip` y su `.sha256`, con el mismo `OrganizadorPrincess.exe` que mete el instalador. Lo crea el workflow.
  - Se reconoce porque no tiene al lado el desinstalador `unins000.exe`. Se actualiza sola, como la Consola Registro Info y sin administrador: descarga el `.zip`, comprueba el SHA-256 (obligatorio), deja el `.exe` nuevo como «.nuevo.exe», cambia el actual a «.anterior.exe» y lo abre. Al arrancar, borra los restos y registra `organizadorprincess://` en HKCU.
  - El manual y `release_notes.md` van **dentro** del `.exe` (`main.spec`, carpeta `documentos`).
  - **Primer arranque** (`ui/primer_arranque_portatil.py`): pregunta la carpeta (por defecto `Documentos\Organizador Princess`), se copia allí y se reabre desde ella; acceso directo en la carpeta de Inicio (arranque al iniciar sesión) y en el escritorio con PowerShell, o `HKCU\…\Run` si PowerShell está bloqueado. La copia buena se guarda en `%APPDATA%\OrganizadorPrincess\portatil.json`; si se abre otra, ofrece abrir esa.
  - **ANTI-REGRESION:** la copia portátil va **siempre en un `.zip`**, nunca como `.exe` suelto en la Release. Los Organizadores instalados hasta la v4.18.52 cogen el **primer `.exe`** de la Release como instalador: con un segundo `.exe` podrían bajarse el portátil y no actualizarse nunca. Lo vigila `test_portatil.py`.
- El repositorio guarda el **código** junto a las Releases. Añadir o cambiar archivos del código no afecta al actualizador.

## Seguridad
- **Nunca** escribir contraseñas, tokens ni claves en el código: el repositorio es público y el código se puede extraer del `.exe`.
- **Adjuntos del chat** (auditoría del 25 nov 2026, v4.18.80): solo de `url_adjunto_permitida` (https y almacén del chat), nombre limpio (`nombre_adjunto_seguro`), solo se abren directamente las extensiones de `EXT_ABRIR_DIRECTO` (nunca programas ni scripts: lo vigila `test_chat_fase7.py`) y todo lo que se guarda lleva la marca de Internet (`utils/marca_internet.marcar`, flujo `Zone.Identifier`): un punto nuevo que guarde un archivo recibido tiene que llamarla.
- La conexión con Control de Pedidos usa el **usuario y la contraseña de cada persona**, guardados cifrados en su propio equipo. El código no lleva ninguna clave compartida.
- El acceso a Administración se valida contra Control de Pedidos (`admin_auth.py`). Desde v4.18.78 (petición y decisión de Víctor, 22 nov 2026), al validarse online se rellena «Mi Usuario» con esa cuenta si faltaba o si cambió la contraseña del mismo usuario (`completar_credenciales`; nunca sustituye otro usuario puesto a mano) y se pone en marcha sin reiniciar (`_aplicar_credenciales_en_marcha` de `ui/admin.py`); con la cuenta guardada, la contraseña de Admin se pide una vez al día (`anotar_acceso_admin` / `acceso_admin_de_hoy`, el día va en el almacén cifrado). Pruebas en `test_bd_y_acceso.py`. La antigua contraseña fija se eliminó en v4.10.6: no reintroducir credenciales fijas (comentario ANTI-REGRESION en `main_agenda.py`).

## Historial compartido
`HISTORIAL_CAMBIOS.md` es **el mismo documento** que `docs/HISTORIAL_CAMBIOS.md` de Control Pedidos (y `docs/archivo/` el mismo archivo antiguo). Entrada más reciente arriba, cabecera `## AAAA-MM-DD HH:MM — [Componente] Título (versión)`, componentes: los de «Forma de trabajar con Víctor», punto 4. Cada cambio se anota en los dos repositorios con el mismo texto.

## Forma de trabajar con Víctor (común a todas las aplicaciones)
> Esta sección es **la misma en los siete `CLAUDE.md`**: Control Pedidos, chat (`control-pedidos-chat`), chat móvil (`chat-movil-princess`), Organizador, Catálogo Asignaciones (`dali-sap-articulos-app`), Activo Operacional y Consola Registro Info. Si cambia, se cambia igual en todos (decisión de Víctor, 18 nov 2026). Lo propio de cada aplicación está en el resto de este archivo y manda sobre lo general.

**Las aplicaciones y cómo se publican** (todo el acceso público, a través de los Workers de Cloudflare; nunca directo a onrender.com):

| Repositorio | Qué es | Cómo llega a producción |
|---|---|---|
| `control-pedidos-princess` | Control Pedidos (web, Flask) | Render, al fusionar en `main` |
| `control-pedidos-chat` | Servidor del chat | Render, al fusionar en `main` |
| `dali-sap-articulos-app` | Catálogo Asignaciones (web) | Render (`autoDeploy`), al fusionar; migraciones SQL **a mano** |
| `activo-operacional-princess` | Activo Operacional (web) | Render (`autoDeploy`), al fusionar; migraciones SQL **a mano** |
| `organizador-princess` | Organizador (Windows) | Workflow `compilar.yml` a mano → Release en **borrador** → Víctor pulsa «Publish release» |
| `consola-registro-info` | Consola Registro Info (Windows) | Igual que el Organizador |
| `chat-movil-princess` | Chat en el móvil (Android) | Igual que el Organizador |

**Al empezar un hilo:** leer este archivo y el de los repositorios que toque. Si la tarea afecta a otra aplicación (contrato del chat o del puente, base de datos compartida, historial compartido), añadir ese repositorio al hilo en vez de suponer cómo está. Responder siempre en **español**, claro y sin jerga: Víctor no siempre ve los comandos ni su salida.

**Cada sesión trabaja sola, de punta a punta** (decisión de Víctor, 20 nov 2026: «cuando pido hacer algo en cualquiera de los 7 proyectos, trabajar directamente en el que corresponda, abrir automáticamente las PR necesarias y solo pedir fusionar»):
- Cualquier sesión de Claude Code trabaja igual, la abra Víctor desde donde la abra. Decide ella sola en qué repositorio va cada cosa, mirando la tabla de arriba y el código.
- **Repositorio que falta en la sesión:** si la petición toca un repositorio que no está en la sesión (también el historial compartido, que está en Control Pedidos y en el Organizador), lo añade ella misma con la herramienta para añadir repositorios y lo clona, sin esperar a que se lo pida. Si no puede, dice qué paso de GitHub falla (clonar, subir la rama o abrir la PR) y cómo arreglarlo: conectar GitHub en https://claude.ai/connect-github e instalar la app de Claude en la organización `controlpedidosprincesscanarias-coder`, con acceso a todos los repositorios.
- **Al terminar el trabajo, abre siempre las PR** (la del cambio y las del historial compartido) sin preguntar, y da los enlaces. **Nunca fusiona** hasta que Víctor diga «fusionar». Tampoco hace push a `main`.
- **Pregunta solo** lo que únicamente puede decidir Víctor (criterio de negocio, qué manda sobre qué, dónde va algo en pantalla), con opciones y una recomendada. Lo demás lo decide y lo dice.
- **Para que funcione así**, Víctor abre las sesiones en **claude.ai/code** (no en un chat normal de Claude, que no puede tocar los repositorios), con los 7 repositorios seleccionados (o al menos el principal de la tarea), el entorno «Default» y los permisos en modo automático.

**Cómo se trabaja una petición:**
1. Investigar en el código real antes de proponer. Lo que solo puede decidir Víctor (un criterio de negocio, qué manda sobre qué) se le pregunta con opciones y una recomendada; lo demás se decide y se dice.
2. Rama nueva desde `main` al día, commits pequeños con la versión en el mensaje y cada error encontrado en su **propio commit**.
3. Cada entrega lleva, sin esperar a que se pida: versión (con la regla de numeración de cada repositorio), CHANGELOG, historial, README, pruebas al día y, si cambia una pantalla que sale en un manual, **regenerar el manual** con el generador del repositorio (`docs/manuales_fuente/` o el que diga su apartado), siempre con **datos inventados**.
   **CHANGELOG, historiales y notas de versión** (decisión de Víctor, 5 dic 2026): describen solo la actualización realizada (qué cambia, la causa si la hay, lo probado y lo no probado), sin «Víctor pide», «Víctor dice», «petición de Víctor» ni citas suyas. No se reescriben las entradas anteriores.
4. **Historial compartido:** el mismo texto en `docs/HISTORIAL_CAMBIOS.md` de Control Pedidos y en `HISTORIAL_CAMBIOS.md` del Organizador (entrada nueva arriba, `## AAAA-MM-DD HH:MM — [Componente] Título (versión)`), aunque la entrega sea de otra aplicación: entonces hay PR también en esos dos repositorios. Comprobar que quedan idénticos.
5. Pruebas siempre en **local** (nunca contra Supabase, Render ni Control de Pedidos de producción). Decir siempre qué se ha probado y qué no (y qué queda por probar en Windows, en el móvil o con datos reales).
6. Abrir la PR con `gh api repos/controlpedidosprincesscanarias-coder/<repo>/pulls`. Cuerpo: qué cambia (con la petición de Víctor), «Probado» y «No probado», y las dependencias con otras PR o aplicaciones. Citar siempre las PR como enlace completo (`owner/repo#n`).
7. Mantener informado: una frase cuando un trabajo largo va por la mitad. Al terminar, resumen corto: qué cambia, enlace a la PR, qué queda por probar y qué tiene que hacer Víctor (aplicar una migración, lanzar una compilación, publicar una Release, comprobar un despliegue).

**Qué quiere decir Víctor con…**
- «Sí», «adelante», «prepara la PR»: hacer el trabajo y abrir la PR, **sin fusionar**.
- «Fusionar» / «fusionar todo»: fusionar las PR abiertas de lo hablado («todo»: todas las del hilo). Antes, comprobar `mergeable_state` (si sale `unknown`, esperar y volver a mirar); método `merge`; en orden de dependencia (la que contiene a otra, después; el servidor antes que los clientes). Después, decir qué se despliega solo y qué hay que compilar o publicar.
- «Regenerar»: los manuales afectados, con su generador.
- Un log o una captura de Render, GitHub, Cloudflare o cron-job.org: diagnosticarlo y decirle el paso concreto que tiene que dar en esa pantalla.

**Nunca sin que Víctor lo confirme:** push a `main`; publicar una Release (los workflows solo crean borradores) o borrar o renombrar Releases y etiquetas; cambiar datos de producción (y entonces idempotente, avisado y con ⚠️ en el historial); credenciales, tokens o correos de cuentas en el código, commits o documentos.

**Después de fusionar:** las apps de Render se despliegan solas (pedir que confirme «Live», o revisar el log si lo pega). Las de Windows y Android esperan a que Víctor lance la compilación y publique el borrador. Recordar las migraciones SQL que haya que aplicar a mano y anotar lo que quede pendiente (pruebas del lunes, logs que va a mandar…) en el apartado de pendientes del repositorio.

## Reglas de trabajo
1. Leer el código real antes de proponer cambios; buscar todos los usos de una función antes de modificarla.
2. Cada entrega: versión nueva (número par), `release_notes_actual.txt`, entrada arriba en `release_notes/release_notes.md` y en `HISTORIAL_CAMBIOS.md` (en los dos repositorios), y manuales si cambia algo visible.
3. Trabajar en rama y con PR; **no hacer push a `main` sin confirmación de Víctor**.
4. Los errores que se encuentren se reparan aunque ya estuvieran, en un commit propio.
5. Conservar siempre la línea de autoría en documentos y cabeceras, y añadirla en los nuevos.
6. Sin Windows no se puede probar la interfaz real: compilar con `python -m py_compile` y probar la lógica aislada (como en `test_filtrado_popups.py`), y decir claramente qué queda por probar en Windows.
7. Pruebas: todas las `test_*.py` de la raíz (`python test_xxx.py`); la compilación automática las lanza con la lista de `.github/workflows/compilar.yml`, así que una prueba nueva se añade también allí. `test_chat_reconexion.py` levanta un servidor de chat local en 127.0.0.1; `test_chat_seguir_burbuja.py` y `test_resumen_alertas.py` necesitan Tk y pantalla (sin ellas se saltan); `test_estructura` y `test_limite_github` simulan Tkinter si no está instalado.
   **Prueba de uso** (`pruebas_uso/`, ver su README): arranca el Organizador real en Linux con pantalla virtual y lo maneja con «usuario prueba» (31 comprobaciones y una captura por pantalla). Ejecutarla tras cambios en la interfaz. No envía mensajes de chat ni crea pedidos salvo que se pida (`CHAT_DESTINO`, `CREAR_PEDIDO_PR=1`).
8. **Nunca importar `main_agenda` desde otro módulo**: es el script de arranque (`__main__`) y el import vuelve a ejecutar la aplicación entera (pasó en `pedidos_agenda_bridge.py` hasta v4.18.06). Lo compartido va en `app/`. Lo vigila `test_estructura.py`.

## Pendientes
Lo que queda por probar o por hacer está en `PENDIENTES.md`: al terminar una entrega, anotar allí lo pendiente (pruebas en Windows, logs que va a mandar Víctor…).
