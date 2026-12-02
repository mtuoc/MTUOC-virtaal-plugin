
# Connector MTUOC per a Virtaal (`mtuoc_virtaal`)

*Llegiu aquesta documentació en altres idiomes: [Espanyol](README.es.md) | [Anglès](README.en.md)*

Connector de traducció automàtica neuronal (NMT) per a **Virtaal 1.0.0** (Python 3 / GTK 3) que permet consultar directament un servidor **MTUOC** mitjançant el seu protocol natiu JSON/HTTP, mostrant tant la traducció principal com les traduccions alternatives (*alternate translations*).

## Característiques

* **Connexió nativa amb MTUOC:** Envia peticions JSON al punt d'accés `/translate` del servidor MTUOC.
* **Suport per a múltiples propostes:** Mostra la traducció principal i les hipòtesis alternatives deduplicades.
* **Execució asíncrona:** Les consultes al servidor es realitzen en segon pla sense bloquejar la interfície de Virtaal.
* **Configuració flexible:** Permet definir l'adreça IP o nom del servidor (`host`), el port (`port`) i el nombre màxim de propostes (`max_matches`) des del fitxer `tm.ini`.

---

## Requisits previs

1. Disposar d'un servidor **MTUOC** en execució (localment o en xarxa) configurat amb el protocol natiu (`type: MTUOC`).
2. Tenir instal·lat **Virtaal 1.0.0** (versió Python 3 / GTK 3).

> **Nota sobre executables monolítics:** En distribucions empaquetades en un únic fitxer executable tancat (com l'AppImage de Linux o un `.exe` compilat en mode *onefile*), Python no carrega fitxers `.py` externs. En aquests casos, feu servir el paquet Flatpak (Linux), el paquet de carpeta / `.app` o una instal·lació estàndard amb Python.

---

## Instal·lació

Copieu el fitxer `mtuoc_virtaal.py` al directori intern `virtaal/plugins/tm/models/` de la vostra instal·lació de Virtaal segons el vostre sistema operatiu:

### Linux

* **Instal·lació amb Flatpak:**
  ```bash
  DEST=$(find ~/.local/share/flatpak /var/lib/flatpak -path "*/io.github.translate.Virtaal/*/tm/models" 2>/dev/null | head -n 1)
  cp mtuoc_virtaal.py "$DEST/"
  ```

* **Instal·lació nativa de Python:**
  ```bash
  DEST=$(python3 -c "import virtaal.plugins.tm.models as m; print(m.__path__[0])")
  cp mtuoc_virtaal.py "$DEST/"
  ``` 

### Windows

* **Instal·lació amb executable / instal·lador (carpeta d'aplicació):**
  Copieu `mtuoc_virtaal.py` dins la carpeta d'instal·lació de Virtaal (habitualment a `C:\Program Files\Virtaal\`):
  ```text
  C:\Program Files\Virtaal\_internal\virtaal\plugins\tm\models\
  ```
  *(O bé a `C:\Program Files\Virtaal\virtaal\plugins\tm\models\` segons la versió de l'instal·lador).*

* **Instal·lació via Python:**
  ```text
  <RUTA_PYTHON>\Lib\site-packages\virtaal\plugins\tm\models\
  ```

### macOS

* **Paquet d'aplicació (`Virtaal.app`):**
  Feu clic dret sobre `Virtaal.app` > *Mostra el contingut del paquet* (o accediu-hi des del terminal) i copieu `mtuoc_virtaal.py` a:
  ```text
  Virtaal.app/Contents/Resources/lib/python3.x/virtaal/plugins/tm/models/
  ```
  *(O bé a `Virtaal.app/Contents/Frameworks/virtaal/plugins/tm/models/`).*

* **Instal·lació via Python:**
  ```text
  <RUTA_PYTHON>/lib/python3.x/site-packages/virtaal/plugins/tm/models/
  ```

---

## Activació i configuració

### 1. Activar el connector a Virtaal

1. Obriu **Virtaal**.
2. Aneu a **Edita > Preferències > Connectors** (*Edit > Preferences > Plugins*).
3. Seleccioneu **Translation Memory** a la llista i feu clic a **Configura** (*Configure*).
4. Marqueu la casella **MTUOC**.
5. Tanqueu Virtaal perquè es desi l'estat inicial al fitxer de configuració `tm.ini`.

### 2. Configurar el servidor i el límit de propostes (`tm.ini`)

Obriu el fitxer de configuració `tm.ini` corresponent al vostre sistema operatiu:

* **Linux (Flatpak):**
  `~/.var/app/io.github.translate.Virtaal/config/virtaal/tm.ini`
* **Linux (natiu):**
  `~/.virtaal/tm.ini`
* **Windows:**
  `%APPDATA%\Virtaal\tm.ini`
* **macOS:**
  `~/Library/Application Support/Virtaal/tm.ini` *(o `~/.virtaal/tm.ini` si s'executa des del terminal)*

Afegiu o editeu la secció `[mtuoc_virtaal]` al final del fitxer:

```ini
[mtuoc_virtaal]
host = localhost
port = 8000
max_matches = 3
```

* **`host`**: Adreça IP o nom del servidor on s'executa MTUOC (per defecte: `localhost`).
* **`port`**: Port d'escolta del servidor MTUOC (per defecte: `8000`).
* **`max_matches`**: Nombre màxim de propostes d'MTUOC que es mostraran per segment (per defecte: `3`).

Desa els canvis i torna a obrir Virtaal.

---

## Ús

1. Assegureu-vos que el servidor **MTUOC** està en marxa i accessible a l'adreça i el port configurats.
2. Obriu qualsevol fitxer de traducció a **Virtaal** (`.po`, `.xlf`, `.tmx`, `.ts`, etc.).
3. En seleccionar un segment, la proposta principal d'MTUOC i les alternatives configurades apareixeran automàticament al panell inferior de suggeriments:
   * Premeu **`Ctrl+1`** per inserir la traducció principal.
   * Premeu **`Ctrl+2`**, **`Ctrl+3`**, etc. per inserir les traduccions alternatives.

---

## Llicència

Aquest projecte es distribueix sota la llicència **GNU General Public License v2.0 (GPLv2)**, compatible amb la llicència de Virtaal.
