"""
Erweiterte Farb- und Formatierungs-Beispiele
Demonstriert alle neuen Features: RGB, Hintergrundfarben, Text-Formatierung, Custom Themes
"""

from gridforge import create

print("=" * 80)
print("ERWEITERTE FARB- UND FORMATIERUNGS-FEATURES")
print("=" * 80)
print()

# ============================================================================
# Beispiel 1: RGB-Farben
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 1: RGB-Farben")
print("=" * 80)
print()

table = create(["Name", "Status", "Wert"]) \
    .set_colors(True)

# Zeilen zuerst hinzufügen
table.add_row("Max", "OK", 100)
table.add_row("Anna", "Warnung", 50)
table.add_row("Peter", "Fehler", 0)
table.add_row("Lisa", "Info", 75)

# Dann RGB-Farben anwenden
table.color_row(0, table.rgb_color(0, 255, 0))      # Grün
table.color_row(1, table.rgb_color(255, 165, 0))     # Orange
table.color_row(2, table.rgb_color(255, 0, 0))      # Rot
table.color_row(3, table.rgb_color(0, 0, 255))      # Blau

table.display()

# ============================================================================
# Beispiel 2: Hintergrundfarben
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 2: Hintergrundfarben")
print("=" * 80)
print()

table = create(["Produkt", "Status", "Preis"]) \
    .set_colors(True)

table.add_row("Laptop", "Verfügbar", 999.99)
table.add_row("Maus", "Wenig", 29.99)
table.add_row("Monitor", "Ausverkauft", 299.99)

# Hintergrundfarben für Zeilen
table.color_row_bg(0, "on green")
table.color_row_bg(1, "on yellow")
table.color_row_bg(2, "on red")

table.display()

# ============================================================================
# Beispiel 3: RGB-Hintergrundfarben
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 3: RGB-Hintergrundfarben")
print("=" * 80)
print()

table = create(["Kategorie", "Wert", "Trend"]) \
    .set_colors(True)

table.add_row("Q1", 45000, "↑")
table.add_row("Q2", 52000, "↑")
table.add_row("Q3", 48000, "↓")
table.add_row("Q4", 55000, "↑")

# RGB-Hintergrundfarben
table.color_row_bg(0, table.rgb_bg_color(0, 200, 0))      # Grün
table.color_row_bg(1, table.rgb_bg_color(0, 200, 0))      # Grün
table.color_row_bg(2, table.rgb_bg_color(200, 0, 0))      # Rot
table.color_row_bg(3, table.rgb_bg_color(0, 200, 0))      # Grün

table.display()

# ============================================================================
# Beispiel 4: Text-Formatierung (Bold, Italic, Underline)
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 4: Text-Formatierung (Bold, Italic, Underline)")
print("=" * 80)
print()

table = create(["Text", "Formatierung", "Beispiel"]) \
    .set_colors(True)

table.add_row("Normal", "Standard", "Text")
table.add_row("Fett", "Bold", "Wichtig")
table.add_row("Kursiv", "Italic", "Hervorhebung")
table.add_row("Unterstrichen", "Underline", "Link")
table.add_row("Kombiniert", "Bold+Italic", "Beides")

# Formatierung anwenden
table.format_row(1, bold=True)
table.format_row(2, italic=True)
table.format_row(3, underline=True)
table.format_row(4, bold=True, italic=True)

table.display()

# ============================================================================
# Beispiel 5: Zell-Formatierung
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 5: Zell-Formatierung")
print("=" * 80)
print()

table = create(["Name", "Wert", "Status"]) \
    .set_colors(True)

table.add_row("Max", 100, "OK")
table.add_row("Anna", 50, "Warnung")
table.add_row("Peter", 0, "Fehler")

# Spezifische Zellen formatieren
table.format_cell(0, 1, bold=True)  # Wert fett
table.format_cell(1, 2, italic=True)  # Status kursiv
table.format_cell(2, 2, bold=True, underline=True)  # Status fett und unterstrichen

table.display()

# ============================================================================
# Beispiel 6: Kombination - Farben + Hintergrund + Formatierung
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 6: Kombination aller Features")
print("=" * 80)
print()

table = create(["Item", "Wert", "Priorität"]) \
    .set_colors(True)

table.add_row("Task 1", 100, "Hoch")
table.add_row("Task 2", 75, "Mittel")
table.add_row("Task 3", 50, "Niedrig")

# Kombination: Farbe + Hintergrund + Formatierung
table.color_row(0, "white")
table.color_row_bg(0, table.rgb_bg_color(200, 0, 0))  # Roter Hintergrund
table.format_row(0, bold=True)

table.color_row(1, "black")
table.color_row_bg(1, table.rgb_bg_color(255, 255, 0))  # Gelber Hintergrund
table.format_row(1, italic=True)

table.color_row(2, "white")
table.color_row_bg(2, table.rgb_bg_color(0, 200, 0))  # Grüner Hintergrund

table.display()

# ============================================================================
# Beispiel 7: Custom Themes
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 7: Benutzerdefinierte Themes")
print("=" * 80)
print()

# Eigenes Theme registrieren
table = create(["Monat", "Umsatz", "Gewinn"])

# Custom Theme mit RGB-Farben (Theme muss vor set_theme registriert werden)
table.register_theme(
    "corporate",
    header_color=table.rgb_color(0, 100, 200),      # Blau
    footer_color=table.rgb_color(200, 100, 0),       # Orange
    header_bg=table.rgb_bg_color(240, 240, 240),     # Hellgrau
    footer_bg=table.rgb_bg_color(240, 240, 240)      # Hellgrau
)

table.set_colors(True) \
    .set_theme("corporate") \
    .add_row("Januar", 50000, 12000) \
    .add_row("Februar", 55000, 13500) \
    .add_row("März", 60000, 15000) \
    .set_footer("Gesamt", 165000, 40500) \
    .display()

# ============================================================================
# Beispiel 8: Komplexe Formatierung mit allen Features
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 8: Komplexe Formatierung")
print("=" * 80)
print()

table = create(["ID", "Name", "Status", "Wert"]) \
    .set_colors(True) \
    .set_border_style("rounded")

# Daten hinzufügen
data = [
    (1, "Projekt A", "Aktiv", 85),
    (2, "Projekt B", "Pausiert", 45),
    (3, "Projekt C", "Aktiv", 95),
    (4, "Projekt D", "Abgeschlossen", 100),
]

for i, row in enumerate(data):
    table.add_row(*row)
    
    # Status-basierte Formatierung
    status = row[2]
    if status == "Aktiv":
        table.color_row(i, "white")
        table.color_row_bg(i, table.rgb_bg_color(0, 150, 0))  # Grün
        table.format_row(i, bold=True)
    elif status == "Pausiert":
        table.color_row(i, "black")
        table.color_row_bg(i, table.rgb_bg_color(255, 255, 0))  # Gelb
        table.format_row(i, italic=True)
    elif status == "Abgeschlossen":
        table.color_row(i, "white")
        table.color_row_bg(i, table.rgb_bg_color(100, 100, 100))  # Grau
        table.format_cell(i, 3, bold=True)  # Wert fett

table.display()

# ============================================================================
# Beispiel 9: ANSI-Fallback (ohne Rich)
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 9: Standard-Farben (funktioniert auch ohne Rich)")
print("=" * 80)
print()

table = create(["Name", "Status"]) \
    .set_colors(True)

table.add_row("Max", "OK")
table.add_row("Anna", "Fehler")

# Standard ANSI-Farben (funktionieren auch ohne Rich)
table.color_row(0, "green")
table.color_row(1, "red")

table.display()

print("\n" + "=" * 80)
print("FERTIG! Alle erweiterten Farb- und Formatierungs-Features gezeigt.")
print("=" * 80)
print("\n💡 Features:")
print("   ✅ RGB-Farben (rgb(r,g,b))")
print("   ✅ Hintergrundfarben (on color, on rgb(r,g,b))")
print("   ✅ Text-Formatierung (bold, italic, underline)")
print("   ✅ Custom Themes")
print("   ✅ Kombination aller Features")
print("   ✅ ANSI-Color Fallback")

