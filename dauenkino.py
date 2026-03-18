import argparse
import os
import sys
import math
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageSequence

# Konstanten für A4 in Pixeln (bei 300 DPI für gute Druckqualität)
A4_PORTRAIT = (2480, 3508)
A4_LANDSCAPE = (3508, 2480)

def get_frames_from_video(video_path, target_count):
    """Extrahiert Frames aus einer Videodatei mit OpenCV."""
    print(f"Lese Video: {video_path}")
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print("Fehler: Konnte das Video nicht öffnen.")
        sys.exit(1)
        
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"Original-Video hat {total_frames} Bilder.")
    
    if target_count.lower() == 'auto':
        target = total_frames
    else:
        target = min(int(target_count), total_frames)
        if int(target_count) > total_frames:
            print(f"Warnung: Du hast {target_count} Bilder angefordert, aber das Video hat nur {total_frames}. Es werden {total_frames} verwendet.")

    # Berechne, welche Frame-Indizes wir brauchen (gleichmäßige Verteilung)
    indices = [int(i * total_frames / target) for i in range(target)]
    
    frames = []
    current_idx = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        # Wenn der aktuelle Frame in unserer Wunschliste ist, speichern wir ihn
        while current_idx in indices:
            # OpenCV nutzt BGR, wir brauchen RGB für PIL (PDF)
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_img = Image.fromarray(frame_rgb)
            frames.append(pil_img)
            indices.remove(current_idx) # Entfernen, falls mehrfach benötigt (bei Upsampling, was wir hier aber abfangen)
            
        current_idx += 1

    cap.release()
    return frames

def get_frames_from_gif(gif_path, target_count):
    """Extrahiert Frames aus einer GIF-Datei mit Pillow."""
    print(f"Lese GIF: {gif_path}")
    gif = Image.open(gif_path)
    
    all_frames = []
    for frame in ImageSequence.Iterator(gif):
        all_frames.append(frame.copy().convert("RGB"))
        
    total_frames = len(all_frames)
    print(f"Original-GIF hat {total_frames} Bilder.")
    
    if target_count.lower() == 'auto':
        target = total_frames
    else:
        target = min(int(target_count), total_frames)
        if int(target_count) > total_frames:
            print(f"Warnung: Du hast {target_count} Bilder angefordert, aber das GIF hat nur {total_frames}. Es werden {total_frames} verwendet.")
            
    # Indizes berechnen
    indices = [int(i * total_frames / target) for i in range(target)]
    return [all_frames[i] for i in indices]

def determine_best_orientation(frame_width, frame_height, cols, rows):
    """Entscheidet intelligent, ob Hoch- oder Querformat besser für das Raster passt."""
    frame_ratio = frame_width / frame_height
    
    # Zellen-Verhältnis im Hochformat
    cell_w_p = A4_PORTRAIT[0] / cols
    cell_h_p = A4_PORTRAIT[1] / rows
    ratio_p = cell_w_p / cell_h_p
    
    # Zellen-Verhältnis im Querformat
    cell_w_l = A4_LANDSCAPE[0] / cols
    cell_h_l = A4_LANDSCAPE[1] / rows
    ratio_l = cell_w_l / cell_h_l
    
    # Welches Zellen-Verhältnis ist näher am Video-Verhältnis?
    diff_p = abs(frame_ratio - ratio_p)
    diff_l = abs(frame_ratio - ratio_l)
    
    if diff_p < diff_l:
        return A4_PORTRAIT, "Hochformat (Portrait)"
    else:
        return A4_LANDSCAPE, "Querformat (Landscape)"

def get_truetype_font(size):
    """Versucht, eine skalierbare Schriftart OS-übergreifend zu laden."""
    font_paths = [
        "arial.ttf", # Windows
        "/Library/Fonts/Arial.ttf", # macOS
        "/System/Library/Fonts/Supplemental/Arial.ttf", # macOS neuere Versionen
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", # Linux
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf" # Linux Fallback
    ]
    
    for path in font_paths:
        try:
            return ImageFont.truetype(path, size)
        except IOError:
            continue
            
    print("Warnung: Konnte keine skalierbare TrueType-Schriftart finden. Nutze winzigen Fallback-Font.")
    return ImageFont.load_default()

def create_flipbook_pdf(frames, output_path, cols, rows, font_size=60, page_margin_mm=15, binding_margin_mm=15):
    """Setzt die Frames in ein Raster und speichert sie als PDF."""
    if not frames:
        print("Keine Bilder zum Verarbeiten gefunden.")
        return

    # Basis-Größen
    frame_w, frame_h = frames[0].size
    
    # Intelligenz: Seitenformat bestimmen
    page_size, orientation_name = determine_best_orientation(frame_w, frame_h, cols, rows)
    print(f"Automatisches Seitenformat gewählt: {orientation_name}")
    
    page_width, page_height = page_size
    
    # Seitenrand in Pixel umrechnen (bei 300 dpi entspricht 1 inch = 25.4 mm)
    margin_px = int((page_margin_mm * 300) / 25.4)
    
    # Klebefläche (binding margin) in Pixel umrechnen
    binding_margin = int((binding_margin_mm * 300) / 25.4)
    
    # Nutzbare Seitengröße nach Abzug der Ränder
    usable_page_width = page_width - (2 * margin_px)
    usable_page_height = page_height - (2 * margin_px)
    
    cell_width = usable_page_width // cols
    cell_height = usable_page_height // rows
    
    # Margins (Ränder) in Pixeln
    padding = 20          # Abstand zum Schnittrand
    
    # Nutzbarer Bereich für das Bild innerhalb einer Zelle
    usable_w = cell_width - binding_margin - (2 * padding)
    usable_h = cell_height - (2 * padding)
    
    pages = []
    current_page = None
    draw = None
    
    # Font für die Nummerierung (Skalierbaren Font laden)
    font = get_truetype_font(font_size)

    images_per_page = cols * rows
    total_frames = len(frames)
    total_pages = math.ceil(total_frames / images_per_page)
    
    print(f"Erstelle PDF mit {total_frames} Bildern in einem {cols}x{rows} Raster auf {total_pages} Seiten...")

    use_stack_cutter_sorting = total_pages > 2
    if use_stack_cutter_sorting:
        print("Stapelschneider-Sortierung aktiviert (mehr als 2 Seiten).")
    else:
        print("Normale Sortierung (2 oder weniger Seiten).")

    # Wir iterieren über alle möglichen physischen Platzhalter auf den Seiten,
    # da durch die neue Sortierung am Ende einige Plätze leer bleiben könnten.
    for i in range(total_pages * images_per_page):
        # Neue Seite anfangen, wenn nötig
        if i % images_per_page == 0:
            current_page = Image.new('RGB', (page_width, page_height), 'white')
            draw = ImageDraw.Draw(current_page)
            pages.append(current_page)
            
        # Position in der Matrix
        cell_idx = i % images_per_page
        col_idx = cell_idx % cols
        row_idx = cell_idx // cols
        page_idx = i // images_per_page
        
        # Mapping: Welcher Frame gehört an diesen physischen Platz?
        if use_stack_cutter_sorting:
            # Für den Stapelschneider: Jede Zelle (z.B. oben links) über alle Seiten 
            # hinweg ist ein fortlaufender Block.
            mapped_frame_idx = cell_idx * total_pages + page_idx
        else:
            mapped_frame_idx = i
            
        # Oben links Koordinaten der aktuellen Zelle (inklusive des äußeren Seitenrandes)
        x0 = margin_px + (col_idx * cell_width)
        y0 = margin_px + (row_idx * cell_height)
        
        # Schneidekanten zeichnen (dezentes Grau) - immer zeichnen, auch bei leeren Zellen
        draw.rectangle([x0, y0, x0 + cell_width, y0 + cell_height], outline=(200, 200, 200), width=2)
        
        # Prüfen, ob für diesen Platz ein Frame existiert (es könnte am Ende leere Zellen geben)
        if mapped_frame_idx < total_frames:
            frame = frames[mapped_frame_idx]
            
            # Bild skalieren (Aspect Ratio beibehalten)
            frame_ratio = frame.width / frame.height
            target_ratio = usable_w / usable_h
            
            if frame_ratio > target_ratio:
                # Bild ist breiter als der verfügbare Platz -> Breite anpassen
                new_w = usable_w
                new_h = int(usable_w / frame_ratio)
            else:
                # Bild ist höher als der verfügbare Platz -> Höhe anpassen
                new_h = usable_h
                new_w = int(usable_h * frame_ratio)
                
            resized_frame = frame.resize((int(new_w), int(new_h)), Image.Resampling.LANCZOS)
            
            # Bild in der Zelle zentrieren (unter Berücksichtigung des Bindungs-Randes)
            offset_x = x0 + binding_margin + padding + (usable_w - new_w) // 2
            offset_y = y0 + padding + (usable_h - new_h) // 2
            
            # Bild in die Seite einfügen
            current_page.paste(resized_frame, (int(offset_x), int(offset_y)))
            
            # Frame-Nummerierung hinzufügen (aber nicht für das allererste Bild, da dies das Deckblatt ist)
            if mapped_frame_idx > 0:
                num_text = f"{mapped_frame_idx + 1}"
                
                # Textgröße berechnen für genaue Platzierung
                bbox = font.getbbox(num_text)
                text_w = bbox[2] - bbox[0]
                text_h = bbox[3] - bbox[1]
                
                # Frame-Nummerierung auf der Vorderseite in der Klebefläche (links) zentriert hinzufügen
                text_x = x0 + (binding_margin // 2) - (text_w // 2)
                text_y = y0 + (cell_height // 2) - (text_h // 2)
                draw.text((text_x, text_y), num_text, fill=(100, 100, 100), font=font)
            
            # Optional: Eine kleine gestrichelte Linie markiert den Bereich zum Kleben/Tackern
            draw.line([(x0 + binding_margin, y0), (x0 + binding_margin, y0 + cell_height)], fill=(230, 230, 230), width=2)

    # Als PDF speichern
    if pages:
        first_page = pages[0]
        first_page.save(
            output_path,
            "PDF",
            resolution=300.0,
            save_all=True,
            append_images=pages[1:]
        )
        print(f"\nErfolg! Daumenkino wurde als '{output_path}' gespeichert.")
        print(f"Insgesamt generierte Seiten: {len(pages)}")

def main():
    parser = argparse.ArgumentParser(description="Erstelle ein Daumenkino (PDF-Druckvorlage) aus einem Video oder GIF.")
    parser.add_argument("-i", "--input", required=True, help="Pfad zum Eingabevideo oder GIF.")
    parser.add_argument("-o", "--output", default=None, help="Name der Output-PDF (Standard: [input]_[raster].pdf).")
    parser.add_argument("-c", "--count", default="auto", help="Anzahl der Bilder für das Daumenkino (Zahl oder 'auto' für alle).")
    parser.add_argument("-g", "--grid", default="3x4", help="Raster auf der DIN A4 Seite (Spalten x Zeilen, z.B. 3x4).")
    parser.add_argument("-s", "--size", type=int, default=40, help="Schriftgröße der Zahlen (Standard: 40).")
    parser.add_argument("-f", "--frame", type=int, default=15, help="Äußerer Seitenrand in mm (Standard: 15, 0 für randlos).")
    parser.add_argument("-e", "--edge", type=int, default=15, help="Breite der Klebefläche in mm (Standard: 15).")
    
    args = parser.parse_args()
    
    # Output Name automatisch generieren, falls nicht angegeben
    if args.output is None:
        base_name = os.path.splitext(os.path.basename(args.input))[0]
        args.output = f"{base_name}_{args.grid.lower()}.pdf"
        
    # Raster parsen
    try:
        cols, rows = map(int, args.grid.lower().split('x'))
    except ValueError:
        print("Fehler: Das Raster muss im Format 'Spalten x Zeilen' angegeben werden (z.B. 3x4).")
        sys.exit(1)
        
    input_ext = os.path.splitext(args.input)[1].lower()
    
    # Frames einlesen basierend auf dem Dateityp
    if input_ext == '.gif':
        frames = get_frames_from_gif(args.input, args.count)
    elif input_ext in ['.mp4', '.avi', '.mov', '.mkv']:
        frames = get_frames_from_video(args.input, args.count)
    else:
        print(f"Fehler: Nicht unterstütztes Dateiformat ({input_ext}). Bitte Video oder GIF verwenden.")
        sys.exit(1)
        
    # PDF generieren
    create_flipbook_pdf(frames, args.output, cols, rows, font_size=args.size, page_margin_mm=args.frame, binding_margin_mm=args.edge)

if __name__ == "__main__":
    main()