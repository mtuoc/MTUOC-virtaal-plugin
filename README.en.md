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

## Linux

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

## Windows

**Before you begin**

You need:

* Virtaal 1.0 (beta or later), available on the Releases page.

* A running MTUOC server, and its address and port.

> **Important:** Close Virtaal before installing.

---

**Method A: automatic (recommended)**

1. Save `MTUOC-Virtaal.zip` to your computer.

2. Right-click it, choose **Extract All**, and confirm. Do not run anything from inside the ZIP file.

3. Open the extracted folder and double-click `installa.bat`. If you do not see file extensions, it is the `installa` file of type *Windows Batch File*.

4. If Windows displays a security warning, proceed only if the file comes from a trusted source (**More info** → **Run anyway**).

5. Press any key when prompted and wait for the successful installation message.

---

**Method B: manual**

1. Open the Virtaal folder
   Press `Win + R`, type `%APPDATA%\Virtaal` and press **Enter**. If it does not exist, open Virtaal once and close it.

2. Show file extensions
   In File Explorer, enable **View → Show → File name extensions** (in Windows 10, the checkbox is on the **View** tab). This prevents creating files like `__init__.py.txt`.

3. Create the folders and files
   You must obtain this structure:

```text
%APPDATA%\Virtaal\
└── virtaal_plugins\
    ├── __init__.py          (empty)
    └── tm\
        ├── __init__.py      (with one line)
        └── models\
            ├── __init__.py  (empty)
            └── mtuoc_virtaal.py
```

To create each `__init__.py`, right-click, choose **New → Text Document**, rename the entire file to `__init__.py` (with two underscores on each side), and accept the extension change.

4. Write the essential line
   Open `virtaal_plugins\tm\__init__.py` with Notepad, type this, and save:

```python
from virtaal.plugins.tm import Plugin
```

> Without this line, Virtaal's translation memory disappears.

5. Copy the connector
   Copy `mtuoc_virtaal.py` into `virtaal_plugins\tm\models\`. The name must be exact.

---

**Configuration (both methods)**

1. Open Virtaal, verify that MTUOC is enabled in the **Translation Memory** preferences, and close it.

2. If the server is not `localhost:8000`, press `Win + R` and run `notepad %APPDATA%\Virtaal\tm.ini`.

3. Modify this section, or add it if it is not there, without duplicating it:

```ini
[mtuoc_virtaal]
host = 192.168.1.50
port = 8000
max_matches = 3
```

> The address is an example: enter your server's address. `max_matches` limits the suggestions from MTUOC.

4. Save the file.

---

**Verification**

Start the server, open Virtaal and a translation file, and select an untranslated segment. The suggestion should appear below the editor.

---

**Troubleshooting**

| Issue | What to check |
| :--- | :--- |
| Translation Memory has disappeared | The line from step B4 |
| MTUOC does not appear in the list | The path, names, and file extensions |
| MTUOC suggests nothing | That the server is running, the address, the port, and the firewall |
| Changes to `tm.ini` are lost | That Virtaal is closed while you edit it |

---

**Uninstallation**

Close Virtaal and run `desinstalla.bat`, or manually delete `mtuoc_virtaal.py`. Leave the rest of the folders and files intact, especially if you have other connectors.

## macOS

### Requirements

* macOS 15 (Sequoia) or later

* Virtaal 1.0 (beta or later), the .dmg from the Releases page

* A running MTUOC server

### Method A: automatic

* Close Virtaal (Cmd + Q).

* Double-click the ZIP file to unzip it.

* Open Terminal, type `bash ` (with a space at the end), drag installa.command into the window, and press Return.

* Follow the instructions until the confirmation message appears.

You can also install it by double-clicking `installa.command`. If macOS states that you do not have permission to execute it, type `chmod +x installa.command` in Terminal.

If macOS blocks the script because it is unsigned, `chmod +x` will not solve it. If you trust the source, authorize it in System Settings → Privacy & Security → Open Anyway.

### Method B: manual

* Close Virtaal.

* In Finder, press Cmd + Shift + G, type \~/Library/Application Support/Virtaal and press Return. If it does not exist, open and close Virtaal once.

* Create this structure and copy the connector into it:

```
virtaal_plugins/
├── __init__.py          (empty)
└── tm/
    ├── __init__.py      (with one line)
    └── models/
        ├── __init__.py  (empty)
        └── mtuoc_virtaal.py

```

The tm/__init__.py file must contain:

```
python
from virtaal.plugins.tm import Plugin

```

To create the files with TextEdit, first choose Format → Make Plain Text, save them with the exact name __init__.py, and verify they do not end in .txt.

### Configuration and testing

* Open Virtaal, verify that MTUOC is enabled in the Translation Memory preferences, and close it.

* If the server is not localhost:8000, run in Terminal:

`open -e "$HOME/Library/Application Support/Virtaal/tm.ini"`

* Modify or add this section and save:

```
[mtuoc_virtaal]
host = localhost
port = 8000
max_matches = 3

```

* Start the server, open Virtaal, and select an untranslated segment.

If it does not work:

* Translation Memory disappears: check the line in tm/__init__.py.

* MTUOC does not appear in the list: check the paths, names, and extensions.

* It suggests nothing: verify that the server is running, as well as the address, port, and firewall.

### Uninstallation

Run desinstalla.command the same way as the installer (if you use double-click, it may require the same chmod +x), or delete mtuoc_virtaal.py.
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
