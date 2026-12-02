# Conector MTUOC para Virtaal (`mtuoc_virtaal`)

*Lea esta documentación en otros idiomas: [Catalán](README.md) | [Inglés](README.en.md)*

Conector de traducción automática neuronal (NMT) para **Virtaal 1.0.0** (Python 3 / GTK 3) que permite consultar directamente un servidor **MTUOC** mediante su protocolo nativo JSON/HTTP, mostrando tanto la traducción principal como las traducciones alternativas (*alternate translations*).

## Características

* **Conexión nativa con MTUOC:** Envía peticiones JSON al punto de acceso `/translate` del servidor MTUOC.
* **Soporte para múltiples propuestas:** Muestra la traducción principal y las hipótesis alternativas deduplicadas.
* **Ejecución asíncrona:** Las consultas al servidor se realizan en segundo plano sin bloquear la interfaz de Virtaal.
* **Configuración flexible:** Permite definir la dirección IP o nombre del servidor (`host`), el puerto (`port`) y el número máximo de propuestas (`max_matches`) desde el archivo `tm.ini`.

---

## Requisitos previos

1. Disponer de un servidor **MTUOC** en ejecución (en local o en red) configurado con el protocolo nativo (`type: MTUOC`).
2. Tener instalado **Virtaal 1.0.0** (versión Python 3 / GTK 3).

> **Nota sobre ejecutables monolíticos:** En distribuciones empaquetadas en un único archivo ejecutable cerrado (como el AppImage de Linux o un `.exe` compilado en modo *onefile*), Python no carga archivos `.py` externos. En estos casos, utilice el paquete Flatpak (Linux), el paquete de carpeta / `.app` o una instalación estándar con Python.

---

## Instalación

Copie el archivo `mtuoc_virtaal.py` en el directorio interno `virtaal/plugins/tm/models/` de su instalación de Virtaal según su sistema operativo:

### Linux

* **Instalación con Flatpak:**
  ```bash
  DEST=$(find ~/.local/share/flatpak /var/lib/flatpak -path "*/io.github.translate.Virtaal/*/tm/models" 2>/dev/null | head -n 1)
  cp mtuoc_virtaal.py "$DEST/"
  ```

* **Instalación nativa de Python:**
  ```bash
  DEST=$(python3 -c "import virtaal.plugins.tm.models as m; print(m.__path__[0])")
  cp mtuoc_virtaal.py "$DEST/"
  ```

### Windows

* **Instalación con ejecutable / instalador (carpeta de aplicación):**
  Copie `mtuoc_virtaal.py` dentro de la carpeta de instalación de Virtaal (habitualmente en `C:\Program Files\Virtaal\`):
  ```text
  C:\Program Files\Virtaal\_internal\virtaal\plugins\tm\models\
  ```
  *(O bien en `C:\Program Files\Virtaal\virtaal\plugins\tm\models\` según la versión del instalador).*

* **Instalación mediante Python:**
  ```text
  <RUTA_PYTHON>\Lib\site-packages\virtaal\plugins\tm\models\
  ```

### macOS

* **Paquete de aplicación (`Virtaal.app`):**
  Haga clic derecho sobre `Virtaal.app` > *Mostrar contenido del paquete* (o acceda desde el terminal) y copie `mtuoc_virtaal.py` en:
  ```text
  Virtaal.app/Contents/Resources/lib/python3.x/virtaal/plugins/tm/models/
  ```
  *(O bien en `Virtaal.app/Contents/Frameworks/virtaal/plugins/tm/models/`).*

* **Instalación mediante Python:**
  ```text
  <RUTA_PYTHON>/lib/python3.x/site-packages/virtaal/plugins/tm/models/
  ```

---

## Activación y configuración

### 1. Activar el conector en Virtaal

1. Abra **Virtaal**.
2. Vaya a **Editar > Preferencias > Complementos** (*Edit > Preferences > Plugins*).
3. Seleccione **Translation Memory** en la lista y haga clic en **Configurar** (*Configure*).
4. Marque la casilla **MTUOC**.
5. Cierre Virtaal para que se guarde el estado inicial en el archivo de configuración `tm.ini`.

### 2. Configurar el servidor y el límite de propuestas (`tm.ini`)

Abra el archivo de configuración `tm.ini` correspondiente a su sistema operativo:

* **Linux (Flatpak):**
  `~/.var/app/io.github.translate.Virtaal/config/virtaal/tm.ini`
* **Linux (nativo):**
  `~/.virtaal/tm.ini`
* **Windows:**
  `%APPDATA%\Virtaal\tm.ini`
* **macOS:**
  `~/Library/Application Support/Virtaal/tm.ini` *(o `~/.virtaal/tm.ini` si se ejecuta desde el terminal)*

Añada o edite la sección `[mtuoc_virtaal]` al final del archivo:

```ini
[mtuoc_virtaal]
host = localhost
port = 8000
max_matches = 3
```

* **`host`**: Dirección IP o nombre del servidor donde se ejecuta MTUOC (por defecto: `localhost`).
* **`port`**: Puerto de escucha del servidor MTUOC (por defecto: `8000`).
* **`max_matches`**: Número máximo de propuestas de MTUOC que se mostrarán por segmento (por defecto: `3`).

Guarde los cambios y vuelva a abrir Virtaal.

---

## Uso

1. Asegúrese de que el servidor **MTUOC** está en marcha y accesible en la dirección y el puerto configurados.
2. Abra cualquier archivo de traducción en **Virtaal** (`.po`, `.xlf`, `.tmx`, `.ts`, etc.).
3. Al seleccionar un segmento, la propuesta principal de MTUOC y las alternativas configuradas aparecerán automáticamente en el panel inferior de sugerencias:
   * Pulse **`Ctrl+1`** para insertar la traducción principal.
   * Pulse **`Ctrl+2`**, **`Ctrl+3`**, etc. para insertar las traducciones alternativas.

---

## Licencia

Este proyecto se distribuye bajo la licencia **GNU General Public License v2.0 (GPLv2)**, compatible con la licencia de Virtaal.
