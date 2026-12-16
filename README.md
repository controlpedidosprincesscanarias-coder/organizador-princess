# Organizador Princess
**Central de Compras Princess Canarias – © VAMA 2026**

> **Autoría:** la idea y el desarrollo de la aplicación Organizador Princess, incluidas sus pruebas, son de **Víctor Alejandro Martín Andrade**, para el Departamento de Central de Compras de Princess Hotels en Canarias. Ver `AUTORIA.md`.

Aplicación de escritorio desarrollada en **Python + ttkbootstrap**, que combina una agenda/calendario con avisos programados y un sistema de accesos rápidos a carpetas y aplicaciones internas. Se integra en tiempo real con **Control de Pedidos** (la app web del departamento) a través de un sistema de notificaciones en segundo plano (bridge), mostrando como popup en pantalla los mismos avisos que se envían por Telegram — solo para el usuario y rol correspondiente.

---

## 📌 Características principales

- 📅 Agenda con eventos, avisos recurrentes y calendario con colores, imprimible por día/semana/mes.
- 🏖 Gestión de Vacaciones y Festivos.
- 🫧 (v4.18.90) Tras enviar un mensaje o un archivo desde la ventana grande del chat, la ventana se cierra y la conversación sigue en la burbuja (`_seguir_en_burbuja` en `app/ui/ventana_chat.py`; se desactiva con `"chat_seguir_en_burbuja": false` en `config.json`). La burbuja pinta lo que llega mientras carga el historial después de él.
- 💬 (v4.18.88) El chat se vuelve a conectar solo tras cualquier corte (PC suspendido, red, servidor actualizado o arranque sin red), con login nuevo si la sesión es de otro día, y al volver avisa de los mensajes que llegaron durante el corte (`ChatClient._vigilar` y `_recuperar_perdidos` en `app/services/chat_client.py`, prueba `test_chat_reconexion.py`).
- 🌙 (v4.18.84) Cierre automático cada día a las 22:00 (`app/services/cierre_diario.py`): antes de cerrarse deja en pantalla, por encima de todo, el aviso «Fin de la jornada: reinicia el equipo» (`app/ui/aviso_reinicio.py`, el mismo programa con `--aviso-reinicio`), con «Reiniciar ahora» y «Entendido». Se desactiva o cambia la hora en `config.json` → `cierre_diario`.
- 🔄 (v4.18.82) «Actualizar ahora» sin el aviso de «no se puede borrar» el anterior: el instalador lo libera justo antes de copiar y el Organizador se cierra solo al empezar a instalarse.
- 🔒 (v4.18.80) Los adjuntos del chat se guardan con la marca de Internet (`app/utils/marca_internet.py`): Office los abre en Vista protegida y Windows avisa antes de ejecutar nada. Los vídeos adjuntos se abren con el reproductor.
- 👤 (v4.18.78) «Mi Usuario» se rellena solo al entrar en Admin con la cuenta de Control de Pedidos (siempre editable), y con la cuenta guardada Admin pide la contraseña una vez al día (`services/admin_auth.py`: `completar_credenciales`, `acceso_admin_de_hoy`).
- 🔔 (v4.18.76) Sonidos del chat a gusto de cada persona: uno general y otro para cada chat o grupo (8 tonos incluidos, un `.wav` propio o «🔕 Silencio»), desde el menú ⋮ de la conversación, el 🔔 de la burbuja o Administración → «🔔 Sonidos del chat». Se guarda en `config.json` de ese equipo (`app/services/sonidos_chat.py`, `app/ui/sonidos_chat.py`).
- 🎨 (v4.18.72) Agenda, Calendario, Vacaciones y Festivos con aspecto nuevo: tarjetas con la franja del color de cada tipo, hora o fecha en grande, resumen y próximo aviso en la cabecera y, en el calendario, una línea por aviso con su hora y su título (`ui/estilo_calendario.py`, textos en `utils/textos_calendario.py`).
- 🗓️ (v4.18.66) Agenda, vacaciones y festivos sincronizados con el usuario de Control de Pedidos: la misma agenda en todos los PC donde entres con ese usuario (necesita Control de Pedidos v12.34.38).
- 🔔 Sistema de notificaciones en segundo plano (bridge) conectado a Control de Pedidos: recibe los mismos avisos que Telegram (techo de gastos, familias repetidas, solicitudes de usuario, cambios de estado de pedidos…) como popup en pantalla, filtrados automáticamente según el usuario y su rol.
- 🔄 Actualizaciones automáticas desde GitHub Releases, con ventana de "novedades" al terminar de instalar.
- 💼 Versión portátil (v4.18.54): `OrganizadorPrincess_Portatil_v….zip` en cada Release, para los PC que no permiten instalar. Se descomprime en una carpeta del usuario, se abre `OrganizadorPrincess.exe` y se actualiza sola sin administrador (`app/services/portatil.py`).
- 🖼️ Interfaz basada en **ttkbootstrap**, con logo corporativo embebido e icono multirresolución para Windows.
- 📖 Manual de Usuario accesible desde la propia aplicación: desde la v4.18.76 el botón «Manual» abre un manual para consultar, con buscador y apartados, y el PDF completo para abrir o guardar (`app/ui/manual.py`, contenido en `app/utils/manual_consulta.py`). Manual de Administrador en el menú Inicio y en `docs/`.
- 🗂️ Compatible con Windows 10/11, distribuido como instalador `.exe` (Inno Setup) — no requiere tener Python instalado en el equipo destino.

---

## 📁 Estructura del proyecto

```
/
├── main_agenda.py                 (punto de entrada: menú principal y arranque de los servicios)
├── pedidos_agenda_bridge.py       (sistema de notificaciones — conexión con Control de Pedidos)
├── app/
│   ├── context.py                 (AppContext — dependencias compartidas)
│   ├── db/sqlite.py                (persistencia local: config, credenciales del bridge…)
│   ├── negocio/
│   │   ├── alertas.py              (procesamiento de avisos y recordatorios)
│   │   └── correo.py
│   ├── services/update_service.py  (comprobación de versión y novedades vía GitHub Releases)
│   ├── services/sincro_agenda.py   (v4.18.66: agenda sincronizada con el usuario de Control de Pedidos, sin red ni Tk)
│   ├── services/sonidos_chat.py    (v4.18.76: sonido de los mensajes del chat, general y por chat o grupo, sin Tk)
│   ├── ui/
│   │   ├── agenda.py, calendario.py, admin.py   (ventanas Agenda, Calendario y Administración — v4.18.08)
│   │   ├── disposicion.py, colores.py           (constantes del menú y vista; colores comunes)
│   │   ├── estilo_calendario.py                 (v4.18.72: aspecto común de Agenda, Calendario, Vacaciones y Festivos)
│   │   ├── sonidos_chat.py                      (v4.18.76: ventanas «🔔 Sonidos del chat» y «Sonido de este chat»)
│   │   ├── agenda_helpers.py, festivos.py, vacaciones.py, ventana_config.py, ventana_chat.py, saludo.py, assets.py, importexport.py
│   │   └── __init__.py
│   └── utils/
│       ├── fechas.py, rutas.py, sonido.py, textos_calendario.py (v4.18.72)
├── assets/                         (logo.ico multirresolución, imágenes del wizard de instalación)
├── release_notes/
│   ├── release_notes.md            (historial completo acumulado — nombre fijo, no lleva versión)
│   └── release_notes_actual.txt    (solo la versión actual, texto plano — se muestra en el instalador)
├── OrganizadorPrincess_Setup.iss   (script de Inno Setup)
├── Manual_Usuario_OrganizadorPrincess.pdf   (el que abre el botón «Manual»)
├── docs/                           (manuales de usuario y de administrador, .docx y .pdf)
│   └── manuales_fuente/            (capturas con datos de ejemplo y maquetación de los manuales — ver su README)
└── README.md
```

---

## 🧩 Requisitos

### Para ejecutar en modo desarrollo
- Python 3.10 – 3.13
- pip actualizado
- Librerías necesarias:

```
pip install ttkbootstrap pillow pyinstaller requests "python-socketio[client]" websocket-client cryptography
```

---

## ▶️ Ejecución en modo desarrollo

```
python main_agenda.py
```

El sistema de notificaciones (bridge) arranca automáticamente junto con la aplicación principal; no requiere ejecutarse por separado. Las credenciales de conexión con Control de Pedidos se configuran desde **Admin → Mi Usuario** dentro de la propia app, y quedan guardadas localmente (SQLite).

Para depurar el bridge de forma aislada, su actividad (sincronizaciones, notificaciones push recibidas, errores internos) queda registrada en:

```
%APPDATA%\OrganizadorPrincess\pedidos_bridge.log
```

---

## 🛠️ Compilación a .EXE (Windows)

### Opción recomendada: compilación automática en GitHub

En GitHub, pestaña **Actions** → **Compilar Organizador** → **Run workflow**. Antes, sube a `main` la versión nueva con sus notas (paso 2 de abajo).

- **solo-descarga**: compila y deja el instalador y su `.sha256` como descarga del propio workflow (30 días). No crea ninguna Release y los equipos no se enteran. Sirve para probar.
- **borrador**: además crea la Release **en borrador** con el instalador, el `.sha256`, la copia portátil (`.zip` y su `.sha256`) y las novedades de `release_notes.md`. Los equipos no la ven (consultan `/releases/latest`, que nunca devuelve borradores). Para que se actualicen, en **Releases** abre el borrador y pulsa **Publish release**.

Antes de compilar se comprueba (`compilacion/preparar_release.py`) que `APP_VERSION` y `MyAppVersion` coinciden, que la versión es par, que `release_notes.md` empieza por esa versión y, para el borrador, que no existe ya una Release con esa versión. Si algo falla, no se crea nada.

Para hacerlo a mano en un equipo con Windows, los pasos son estos:

### 1. Compilar el ejecutable con PyInstaller

```
pyinstaller main.spec
```

El ejecutable resultante queda en `dist/OrganizadorPrincess.exe`.

### 2. Preparar las notas de la versión

Antes de generar el instalador, en cada release:

1. Antepón la nueva sección arriba de `release_notes/release_notes.md` (formato Markdown, historial acumulado).
2. Sustituye el contenido de `release_notes/release_notes_actual.txt` por esa misma sección, en texto plano (Inno Setup no renderiza Markdown).
3. Sube `APP_VERSION` en `main_agenda.py` y `MyAppVersion` en `OrganizadorPrincess_Setup.iss` al mismo número.

### 3. Compilar el instalador con Inno Setup

Abre `OrganizadorPrincess_Setup.iss` en Inno Setup Compiler y compila (`Ctrl+F9`). El instalador se genera en `dist_installer/`, y al terminar la instalación muestra automáticamente las novedades de `release_notes_actual.txt`.

### 4. Publicar el release en GitHub

Crea un release con el tag `vX.Y.Z` (debe coincidir exactamente con `APP_VERSION`) y pega como descripción la sección correspondiente de `release_notes.md` — es el `body` que lee `app/services/update_service.py` para mostrar la ventana de "novedades" dentro de la app.

---

## 🔔 Sistema de notificaciones (bridge)

`pedidos_agenda_bridge.py` sondea periódicamente Control de Pedidos (cada 15 segundos) para comprobar si hay avisos pendientes para el usuario conectado. El filtrado por destinatario lo hace el propio servidor (cada usuario solo recibe lo suyo); el bridge se limita a mostrar en pantalla lo que el servidor le entrega.

Se autentica mediante `/api/bridge/login`, una vía de acceso dedicada para procesos en segundo plano (distinta del login normal de la web), pensada para reconectar automáticamente sin intervención humana.

### 🗓️ Agenda sincronizada (v4.18.66)

Con la misma sesión, el hilo `PedidosBridge-Agenda` (`_loop_agenda`) guarda la agenda (avisos, vacaciones y festivos) en Control de Pedidos (`GET`/`POST /api/bridge/agenda`, v12.34.36) al arrancar, a los 3 s de cada cambio y cada 2 minutos. Qué subir y cómo fusionar está en `app/services/sincro_agenda.py` (pruebas en `test_sincro_agenda.py`):
- cada elemento lleva un id estable (`_sid`) y la hora de su último cambio; `db/sqlite.save_agenda` anota lo cambiado y lo borrado al guardar, venga de la ventana que venga;
- (v4.18.68) cada cambio lleva la versión del servidor sobre la que se hizo (`base`): si nadie lo ha tocado entretanto, se acepta sin mirar las horas (en Windows el reloj tiene poca precisión y los PC pueden ir desajustados); si lo cambiaron dos PC, gana el más reciente;
- los borrados se propagan y sin red se sigue con la copia local;
- la primera vez se fusionan las agendas de todos los PC (lo idéntico no se duplica);
- los avisos de pedidos (`_bridge_gestionado`) no se suben;
- con un Control de Pedidos anterior (404) se sigue con la copia local y se vuelve a mirar cada hora.

---

## 🖼️ Logo e icono

- El logo principal está incrustado en Base64 dentro de `main_agenda.py` — no depende de archivos externos.
- `assets/logo.ico` debe incluir las resoluciones 16, 24, 32, 48, 64, 128 y 256 px. Si falta alguna capa, Windows muestra una carpeta amarilla genérica en vez del icono.
