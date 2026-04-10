## 🇬🇧 English Version

# 📸 Picture Book Generator / Photo Collage Creator

This script allows you to easily generate structured PDF documents from a collection of images or videos, perfect for scrapbooks, memory books, or printable displays.

### ✨ Features

*   **Batch Processing:** Process all supported media files (Videos/GIFs) in the current directory at once.
*   **Single File Input:** Process one specific input file using the `-i` flag.
*   **Custom Layout Control:** Define the grid layout for your output pages (e.g., `3x4`).
*   **Sizing & Margins:** Fine-tune the dimensions with options for image size, page margins, and bleed areas.
*   **Advanced Options:**
    *   `--leave`: Leaves the first page blank, ideal for a title page or personalized message.
    *   `--trim`: Crops images to fill the entire frame area without white borders.

### 🚀 Usage

#### 1. Batch Mode (Processing all files in the directory)

To process every supported video/GIF file in the current folder:

```bash
python your_script_name.py --batch [OPTIONS]
```

**Example:** To create a collage of all videos found, laid out in a 3x4 grid, with default settings:
```bash
python your_script_name.py --batch
```

#### 2. Single File Mode (Processing one specific file)

To process only one designated input file:

```bash
python your_script_name.py -i /path/to/your/input_video.mp4 [OPTIONS]
```

### ⚙️ Options Reference

| Flag | Long Form | Type | Default | Description |
| :--- | :--- | :--- | :--- | :--- |
| `-b` | `--batch` | Action | `False` | Enables batch mode; processes all supported media files in the current directory. |
| `-i` | `--input` | Path | `None` | **Required** when not using batch mode. Path to the single input video or GIF. |
| `-o` | `--output` | String | `None` | Name of the output PDF file (Ignored in batch mode). |
| `-c` | `--count` | String | `"auto"` | Number of images/pages to process (or `'auto'`). |
| `-g` | `--grid` | String | `"3x4"` | Defines the grid layout for the output PDF (e.g., `2x3`, `1x6`). |
| `-s` | `--size` | Integer | `40` | Font size used if displaying numbers/captions on the page. |
| `-f` | `--frame` | Integer | `15` | Outer margin (page border) in millimeters (mm). |
| `-e` | `--edge` | Integer | `15` | Width of the adhesive/border area in millimeters (mm). |
| `--leave` | N/A | Flag | `False` | Leaves the first page blank, suitable for a title page. |
| `--trim` | N/A | Flag | `False` | Crops images to fill the entire frame area, removing white borders. |

### 📚 Notes

*   **Supported Extensions:** `.mp4`, `.avi`, `.mov`, `.mkv`, `.gif`.
*   The script uses PDF saving capabilities (e.g., `save_all=True`) when generating the final output.

***

## 🇩🇪 Deutsche Version

# 📸 Bilderbuch Generator / Foto-Collage Ersteller

Dieses Skript ermöglicht es Ihnen, strukturierte PDF-Dokumente aus einer Sammlung von Bildern oder Videos zu erstellen – perfekt für Scrapbooks, Erinnerungsbücher oder druckbare Ausstellungen.

### ✨ Funktionen

*   **Batch-Verarbeitung:** Verarbeitet alle unterstützten Mediendateien (Videos/GIFs) im aktuellen Verzeichnis auf einmal.
*   **Einzeldatei-Eingabe:** Verarbeitet eine spezifische Eingabedatei mithilfe des Flags `-i`.
*   **Layout-Steuerung:** Definieren Sie das Rasterlayout für Ihre Ausgabeseiten (z.B. `3x4`).
*   **Größen & Ränder:** Passen Sie die Dimensionen mit Optionen für Bildgröße, Seitenränder und Klebeflächen an.
*   **Erweiterte Optionen:**
    *   `--leave`: Lässt die erste Seite leer, ideal als Titelblatt oder Platz für handschriftliche Notizen.
    *   `--trim`: Schneidet Bilder so zu, dass sie den gesamten Rahmen ausfüllen und weiße Ränder eliminieren.

### 🚀 Verwendung

#### 1. Batch-Modus (Verarbeitung aller Dateien im Verzeichnis)

Um alle unterstützten Video-/GIF-Dateien im aktuellen Ordner zu verarbeiten:

```bash
python name_des_skripts.py --batch [OPTIONEN]
```

**Beispiel:** Erstellung eines Collagen aus allen gefundenen Videos, angeordnet in einem 3x4 Raster mit Standardeinstellungen:
```bash
python name_des_skripts.py --batch
```

#### 2. Einzeldatei-Modus (Verarbeitung einer spezifischen Datei)

Um nur eine bestimmte Eingabedatei zu verarbeiten:

```bash
python name_des_skripts.py -i /pfad/zu/ihrem/eingabevideo.mp4 [OPTIONEN]
```

### ⚙️ Optionen-Referenz

| Flag | Langform | Typ | Standardwert | Beschreibung |
| :--- | :--- | :--- | :--- | :--- |
| `-b` | `--batch` | Aktion | `False` | Aktiviert den Batch-Modus; verarbeitet alle unterstützten Medien im aktuellen Verzeichnis. |
| `-i` | `--input` | Pfad | `None` | **Erforderlich**, wenn kein Batch-Modus genutzt wird. Pfad zur einzelnen Eingabedatei. |
| `-o` | `--output` | String | `None` | Name der Ausgabedatei (Wird im Batch-Modus ignoriert). |
| `-c` | `--count` | String | `"auto"` | Anzahl der Bilder/Seiten zu verarbeiten (oder `'auto'`). |
| `-g` | `--grid` | String | `"3x4"` | Definiert das Rasterlayout für die Ausgabe (z.B. `2x3`, `1x6`). |
| `-s` | `--size` | Integer | `40` | Schriftgröße, falls Zahlen/Beschriftungen angezeigt werden sollen. |
| `-f` | `--frame` | Integer | `15` | Äußerer Seitenrand in Millimetern (mm). |
| `-e` | `--edge` | Integer | `15` | Breite der Klebefläche/des Randes in Millimetern (mm). |
| `--leave` | N/A | Flag | `False` | Lässt die erste Seite leer, ideal als Titelblatt. |
| `--trim` | N/A | Flag | `False` | Schneidet Bilder zu, um den gesamten Rahmen auszufüllen und weiße Ränder zu entfernen. |

### 📚 Hinweise

*   **Unterstützte Erweiterungen:** `.mp4`, `.avi`, `.mov`, `.mkv`, `.gif`.
*   Das Skript nutzt PDF-Speicherfunktionen (z.B. `save_all=True`) bei der Generierung des finalen Outputs.
