# MTUOC Plugin for Virtaal (`mtuoc_virtaal`)

*Read this documentation in other languages: [Catalan](README.md) | [Spanish](README.es.md)*

Neural Machine Translation (NMT) plugin for **Virtaal 1.0.0** (Python 3 / GTK 3) that directly queries an **MTUOC** server using its native JSON/HTTP protocol, displaying both the primary translation and deduplicated alternate translations.

## Features

* **Native MTUOC Connection:** Sends JSON requests directly to the `/translate` endpoint of an MTUOC server.
* **Multiple Translation Candidates:** Displays the primary translation along with deduplicated alternate hypotheses.
* **Asynchronous Execution:** Performs server queries in background threads without freezing the Virtaal user interface.
* **Flexible Configuration:** Allows setting the server IP address or hostname (`host`), listening port (`port`), and maximum number of proposals (`max_matches`) from the `tm.ini` file.

---

## Prerequisites

1. A running **MTUOC** server (locally or over the network) configured with the native protocol (`type: MTUOC`).
2. **Virtaal 1.0.0** (Python 3 / GTK 3 build) installed.

> **Note on single-file executables:** Distributions bundled as a single closed binary (such as the Linux AppImage or a Windows `.exe` compiled in *onefile* mode) cannot load external `.py` files. In those cases, use the Flatpak package (Linux), the folder / `.app` bundle, or a standard Python installation.

---

## Installation

Copy `mtuoc_virtaal.py` into the internal `virtaal/plugins/tm/models/` directory of your Virtaal installation according to your operating system:

### Linux

* **Flatpak installation:**
  ```bash
  DEST=$(find ~/.local/share/flatpak /var/lib/flatpak -path "*/io.github.translate.Virtaal/*/tm/models" 2>/dev/null | head -n 1)
  cp mtuoc_virtaal.py "$DEST/"
  ```

* **Native Python installation:**
  ```bash
  DEST=$(python3 -c "import virtaal.plugins.tm.models as m; print(m.__path__[0])")
  cp mtuoc_virtaal.py "$DEST/"
  ```

### Windows

* **Executable / Installer (application folder):**
  Copy `mtuoc_virtaal.py` into your Virtaal installation directory (typically under `C:\Program Files\Virtaal\`):
  ```text
  C:\Program Files\Virtaal\_internal\virtaal\plugins\tm\models\
  ```
  *(Or `C:\Program Files\Virtaal\virtaal\plugins\tm\models\` depending on the installer version).*

* **Python installation:**
  ```text
  <PYTHON_PATH>\Lib\site-packages\virtaal\plugins\tm\models\
  ```

### macOS

* **Application bundle (`Virtaal.app`):**
  Right-click `Virtaal.app` > *Show Package Contents* (or access it via Terminal) and copy `mtuoc_virtaal.py` to:
  ```text
  Virtaal.app/Contents/Resources/lib/python3.x/virtaal/plugins/tm/models/
  ```
  *(Or `Virtaal.app/Contents/Frameworks/virtaal/plugins/tm/models/`).*

* **Python installation:**
  ```text
  <PYTHON_PATH>/lib/python3.x/site-packages/virtaal/plugins/tm/models/
  ```

---

## Enabling and Configuring

### 1. Enable the plugin in Virtaal

1. Launch **Virtaal**.
2. Go to **Edit > Preferences > Plugins**.
3. Select **Translation Memory** from the list and click **Configure**.
4. Check the **MTUOC** box.
5. Close Virtaal so that its initial state is saved to the `tm.ini` configuration file.

### 2. Configure the server and candidate limit (`tm.ini`)

Open the `tm.ini` configuration file corresponding to your operating system:

* **Linux (Flatpak):**
  `~/.var/app/io.github.translate.Virtaal/config/virtaal/tm.ini`
* **Linux (native):**
  `~/.virtaal/tm.ini`
* **Windows:**
  `%APPDATA%\Virtaal\tm.ini`
* **macOS:**
  `~/Library/Application Support/Virtaal/tm.ini` *(or `~/.virtaal/tm.ini` when launched from Terminal)*

Add or edit the `[mtuoc_virtaal]` section at the end of the file:

```ini
[mtuoc_virtaal]
host = localhost
port = 8000
max_matches = 3
```

* **`host`**: IP address or hostname where the MTUOC server is running (default: `localhost`).
* **`port`**: Listening port of the MTUOC server (default: `8000`).
* **`max_matches`**: Maximum number of MTUOC suggestions displayed per segment (default: `3`).

Save the changes and relaunch Virtaal.

---

## Usage

1. Make sure the **MTUOC** server is running and reachable at the configured host and port.
2. Open any translation file in **Virtaal** (`.po`, `.xlf`, `.tmx`, `.ts`, etc.).
3. When selecting a segment, the primary MTUOC translation and any configured alternatives will automatically appear in the bottom suggestions pane:
   * Press **`Ctrl+1`** to insert the primary translation.
   * Press **`Ctrl+2`**, **`Ctrl+3`**, etc. to insert the alternate translations.

---

## License

This project is distributed under the **GNU General Public License v2.0 (GPLv2)**, compatible with Virtaal's license.
