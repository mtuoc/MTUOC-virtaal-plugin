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

## Linux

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

## Windows

**Antes de empezar**

Necesitas:
- Virtaal 1.0 (beta o posterior), disponible en la página de Releases.
- Un servidor MTUOC en funcionamiento, y saber su dirección y puerto.

> **Importante:** Cierra Virtaal antes de instalar.

---

**Método A: automático (recomendado)**

1. Guarda `MTUOC-Virtaal.zip` en tu ordenador.
2. Haz clic derecho sobre él, elige **Extraer todo** y confirma. No ejecutes nada desde dentro del ZIP.
3. Abre la carpeta extraída y haz doble clic en `installa.bat`. Si no ves las extensiones, es el archivo `installa` de tipo *Archivo por lotes de Windows*.
4. Si Windows muestra una advertencia de seguridad, continúa solo si el archivo proviene de una fuente de confianza (**Más información** → **Ejecutar de todas formas**).
5. Pulsa una tecla cuando te lo pida y espera el mensaje de instalación correcta.

---

**Método B: manual**

1. Abre la carpeta de Virtaal
Pulsa `Win + R`, escribe `%APPDATA%\Virtaal` y pulsa **Enter**. Si no existe, abre Virtaal una vez y ciérralo.

2. Muestra las extensiones
En el Explorador de archivos, activa **Ver → Mostrar → Extensiones de nombre de archivo** (en Windows 10, la casilla está en la pestaña **Vista**). Así evitarás crear archivos como `__init__.py.txt`.

3. Crea las carpetas y los archivos
Debes obtener esta estructura:

```text
%APPDATA%\Virtaal\
└── virtaal_plugins\
    ├── __init__.py          (vacío)
    └── tm\
        ├── __init__.py      (con una línea)
        └── models\
            ├── __init__.py  (vacío)
            └── mtuoc_virtaal.py
```

Para crear cada `__init__.py`, haz clic derecho, elige **Nuevo → Documento de texto**, cambia todo el nombre a `__init__.py` (con dos guiones bajos a cada lado) y acepta el cambio de extensión.

4. Escribe la línea imprescindible
Abre `virtaal_plugins\tm\__init__.py` con el Bloc de notas, escribe esto y guarda:

```python
from virtaal.plugins.tm import Plugin
```

> Sin esta línea, desaparece la memoria de traducción de Virtaal.

5. Copia el conector
Copia `mtuoc_virtaal.py` en `virtaal_plugins\tm\models\`. El nombre debe ser exactamente este.

---

**Configuración (ambos métodos)**

1. Abre Virtaal, comprueba que MTUOC está activado en las preferencias de **Translation Memory**, y ciérralo.
2. Si el servidor no es `localhost:8000`, pulsa `Win + R` y ejecuta `notepad %APPDATA%\Virtaal\tm.ini`.
3. Modifica este apartado, o añádelo si no está, sin duplicarlo:

```ini
[mtuoc_virtaal]
host = 192.168.1.50
port = 8000
max_matches = 3
```

> La dirección es un ejemplo: pon la de tu servidor. `max_matches` limita las propuestas de MTUOC.

4. Guarda el archivo.

---

**Comprobación**

Arranca el servidor, abre Virtaal y un archivo de traducción, y selecciona un segmento sin traducir. La propuesta debería aparecer debajo del editor.

---

**Solución de problemas**

| Problema | Qué hay que revisar |
| :--- | :--- |
| Ha desaparecido Translation Memory | La línea del paso B4 |
| MTUOC no sale en la lista | La ruta, los nombres y las extensiones de los archivos |
| MTUOC no propone nada | Que el servidor esté arrancado, la dirección, el puerto y el cortafuegos |
| Los cambios de `tm.ini` se pierden | Que Virtaal esté cerrado mientras lo editas |

---

**Desinstalación**

Cierra Virtaal y ejecuta `desinstalla.bat`, o borra manualmente `mtuoc_virtaal.py`. Deja el resto de carpetas y archivos, sobre todo si tienes otros conectores.
  ```

## macOS

### Requisitos

- macOS 15 (Sequoia) o posterior
- Virtaal 1.0 (beta o posterior), el .dmg de la página de Releases
- Un servidor MTUOC en funcionamiento

### Método A: automático

- Cierra Virtaal (Cmd + Q).
- Haz doble clic en el ZIP para descomprimirlo.
- Abre Terminal, escribe `bash ` (con un espacio al final), arrastra allí installa.command y pulsa Retorno.
- Sigue las instrucciones hasta el mensaje de confirmación.

También puedes instalarlo haciendo doble clic en `installa.command`. Si macOS indica que no tienes permisos para ejecutarlo, escribe en Terminal `chmod +x installa.command`.

Si macOS bloquea el script porque no está firmado, `chmod +x` no lo resuelve. Si confías en el origen, autorízalo en Ajustes del Sistema → Privacidad y seguridad → Abrir de todos modos.

### Método B: manual

- Cierra Virtaal.
- En el Finder, pulsa Cmd + Shift + G, escribe ~/Library/Application Support/Virtaal y pulsa Retorno. Si no existe, abre y cierra Virtaal una vez.
- Crea esta estructura y copia en ella el conector:
```
virtaal_plugins/
├── __init__.py          (vacío)
└── tm/
    ├── __init__.py      (con una línea)
    └── models/
        ├── __init__.py  (vacío)
        └── mtuoc_virtaal.py
```
El archivo tm/__init__.py debe contener:
```
python
from virtaal.plugins.tm import Plugin
```

Para crear los archivos con TextEdit, elige primero Formato → Convertir a texto sin formato, guárdalos con el nombre exacto __init__.py y comprueba que no terminen en .txt.

### Configuración y prueba

- Abre Virtaal, comprueba que MTUOC está activado en las preferencias de Translation Memory, y ciérralo.
- Si el servidor no es localhost:8000, ejecuta en Terminal:

`open -e "$HOME/Library/Application Support/Virtaal/tm.ini"`

- Modifica o añade este apartado y guarda:

```
[mtuoc_virtaal]
host = localhost
port = 8000
max_matches = 3
```

- Inicia el servidor, abre Virtaal y selecciona un segmento sin traducir.

Si no funciona:

- Desaparece Translation Memory: revisa la línea de tm/__init__.py.
- MTUOC no aparece en la lista: revisa las rutas, los nombres y las extensiones.
- No propone nada: comprueba que el servidor esté iniciado, la dirección, el puerto y el cortafuegos.

### Desinstalación

Ejecuta desinstalla.command de la misma manera que el instalador (si usas el doble clic, puede necesitar el mismo chmod +x), o borra mtuoc_virtaal.py.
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
