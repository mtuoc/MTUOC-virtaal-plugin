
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

## Linux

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

## Windows

**Abans de començar**

Necessites:
- Virtaal 1.0 (beta o posterior), disponible a la pàgina de Releases.
- Un servidor MTUOC en funcionament, i saber-ne l'adreça i el port.

> **Important:** Tanca Virtaal abans d'instal·lar.

---

**Mètode A: automàtic (recomanat)**

1. Desa `MTUOC-Virtaal.zip` al teu ordinador.
2. Fes-hi clic dret, tria **Extreu-ho tot** i confirma. No executis res des de dins del ZIP.
3. Obre la carpeta extreta i fes doble clic a `installa.bat`. Si no veus les extensions, és el fitxer `installa` de tipus *Fitxer per lots de Windows*.
4. Si Windows mostra un avís de seguretat, continua només si el fitxer prové d'una font de confiança (**Més informació** → **Executa igualment**).
5. Prem una tecla quan t'ho demani i espera el missatge d'instal·lació correcta.

---

**Mètode B: manual**

1. Obre la carpeta de Virtaal
Prem `Win + R`, escriu `%APPDATA%\Virtaal` i prem **Enter**. Si no existeix, obre Virtaal una vegada i tanca'l.

2. Mostra les extensions
A l'Explorador de fitxers, activa **Visualitza → Mostra → Extensions de nom de fitxer** (a Windows 10, la casella és a la pestanya **Visualitza**). Així evitaràs crear fitxers com `__init__.py.txt`.

3. Crea les carpetes i els fitxers
Has d'obtenir aquesta estructura:

```text
%APPDATA%\Virtaal\
└── virtaal_plugins\
    ├── __init__.py          (buit)
    └── tm\
        ├── __init__.py      (amb una línia)
        └── models\
            ├── __init__.py  (buit)
            └── mtuoc_virtaal.py
```

Per crear cada `__init__.py`, fes clic dret, tria **Nou → Document de text**, canvia tot el nom a `__init__.py` (amb dos guions baixos a cada banda) i accepta el canvi d'extensió.

4. Escriu la línia imprescindible
Obre `virtaal_plugins\tm\__init__.py` amb el Bloc de notes, escriu això i desa:

```python
from virtaal.plugins.tm import Plugin
```

> Sense aquesta línia, desapareix la memòria de traducció de Virtaal.

5. Copia el connector
Copia `mtuoc_virtaal.py` a `virtaal_plugins\tm\models\`. El nom ha de ser exactament aquest.

---

**Configuració (tots dos mètodes)**

1. Obre Virtaal, comprova que MTUOC està activat a les preferències de **Translation Memory**, i tanca'l.
2. Si el servidor no és `localhost:8000`, prem `Win + R` i executa `notepad %APPDATA%\Virtaal\tm.ini`.
3. Modifica aquest apartat, o afegeix-lo si no hi és, sense duplicar-lo:

```ini
[mtuoc_virtaal]
host = 192.168.1.50
port = 8000
max_matches = 3
```

> L'adreça és un exemple: posa-hi la del teu servidor. `max_matches` limita les propostes de MTUOC.

4. Desa el fitxer.

---

**Comprovació**

Engega el servidor, obre Virtaal i un fitxer de traducció, i selecciona un segment sense traduir. La proposta hauria d'aparèixer sota l'editor.

---

**Solució de problemes**

| Problema | Què cal revisar |
| :--- | :--- |
| Ha desaparegut Translation Memory | La línia del pas B4 |
| MTUOC no surt a la llista | La ruta, els noms i les extensions dels fitxers |
| MTUOC no proposa res | Que el servidor estigui engegat, l'adreça, el port i el tallafoc |
| Els canvis de `tm.ini` es perden | Que Virtaal estigui tancat mentre l'edites |

---

**Desinstal·lació**

Tanca Virtaal i executa `desinstalla.bat`, o esborra manualment `mtuoc_virtaal.py`. Deixa la resta de carpetes i fitxers, sobretot si tens altres connectors.

## macOS

### Requisits

* macOS 15 (Sequoia) o posterior
* Virtaal 1.0 (beta o posterior), el .dmg de la pàgina de Releases
* Un servidor MTUOC en funcionament

### Mètode A: automàtic

* Tanca Virtaal (Cmd + Q).
* Fes doble clic al ZIP per descomprimir-lo.
* Obre Terminal, escriu `bash ` (amb un espai al final), arrossega-hi installa.command i prem Retorn.
* Segueix les instruccions fins al missatge de confirmació.

També pots instal·lar-lo amb doble clic a `installa.command`. Si macOS indica que no tens permisos per executar-lo, escriu a Terminal `chmod +x installa.command`.

Si macOS bloqueja l'script perquè no està signat, `chmod +x` no ho resol. Si confies en l'origen, autoritza'l a Configuració del Sistema → Privacitat i seguretat → Obrir igualment.

### Mètode B: manual

* Tanca Virtaal.
* Al Finder, prem Cmd + Shift + G, escriu ~/Library/Application Support/Virtaal i prem Retorn. Si no existeix, obre i tanca Virtaal una vegada.
* Crea aquesta estructura i copia-hi el connector:
```
virtaal_plugins/
├── __init__.py          (buit)
└── tm/
    ├── __init__.py      (amb una línia)
    └── models/
        ├── __init__.py  (buit)
        └── mtuoc_virtaal.py
```
El fitxer tm/__init__.py ha de contenir:
```
python
from virtaal.plugins.tm import Plugin
```

Per crear els fitxers amb TextEdit, tria primer Format → Convertir a text sense format, desa'ls amb el nom exacte __init__.py i comprova que no acabin en .txt.

### Configuració i prova

* Obre Virtaal, comprova que MTUOC està activat a les preferències de Translation Memory, i tanca'l.
* Si el servidor no és localhost:8000, executa a Terminal:

`open -e "$HOME/Library/Application Support/Virtaal/tm.ini"`

* Modifica o afegeix aquest apartat i desa:

```
[mtuoc_virtaal]
host = localhost
port = 8000
max_matches = 3
```

* Engega el servidor, obre Virtaal i selecciona un segment sense traduir.

Si no funciona:

* Desapareix Translation Memory: revisa la línia de tm/__init__.py.
* MTUOC no surt a la llista: revisa les rutes, els noms i les extensions.
* No proposa res: comprova que el servidor està engegat, l'adreça, el port i el tallafoc.

### Desinstal·lació

Executa desinstalla.command de la mateixa manera que l'instal·lador (si fas servir el doble clic, pot necessitar el mateix chmod +x), o esborra mtuoc_virtaal.py.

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
