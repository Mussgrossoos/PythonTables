# Farb- und Formatierungs-Guide

Vollständige Anleitung zu allen Farb- und Formatierungs-Features der Console Table Library.

## Übersicht

Die Bibliothek unterstützt umfassende Farb- und Formatierungs-Optionen:

- ✅ **ANSI-Colors** - Standard-Farben (red, green, blue, etc.)
- ✅ **RGB-Support** - Beliebige RGB-Farben (rgb(r,g,b))
- ✅ **Hintergrundfarben** - Für Zeilen und Zellen
- ✅ **Text-Formatierung** - Bold, Italic, Underline
- ✅ **Themes** - Vordefinierte und benutzerdefinierte Themes

## ANSI-Colors (Standard-Farben)

### Verfügbare Farben

```python
from console_table import create

colors = [
    "black", "red", "green", "yellow", "blue", 
    "magenta", "cyan", "white",
    "bright_black", "bright_red", "bright_green", 
    "bright_yellow", "bright_blue", "bright_magenta", 
    "bright_cyan", "bright_white"
]

table = create(["Farbe", "Beispiel"]) \
    .set_colors(True)

for i, color in enumerate(colors[:8]):
    table.add_row(color, "Text")
    table.color_row(i, color)

table.display()
```

### Kombinationen

```python
# Fett + Farbe
table.color_row(0, "bold red")

# Mehrere Attribute
table.color_row(0, "bold bright_cyan")
```

## RGB-Farben

### RGB-Vordergrundfarben

```python
from console_table import create

table = create(["Name", "Wert"]) \
    .set_colors(True)

table.add_row("Max", 100)
table.add_row("Anna", 50)

# RGB-Farben erstellen
red = table.rgb_color(255, 0, 0)        # Rot
green = table.rgb_color(0, 255, 0)      # Grün
blue = table.rgb_color(0, 0, 255)      # Blau
orange = table.rgb_color(255, 165, 0)   # Orange
purple = table.rgb_color(128, 0, 128)   # Lila

table.color_row(0, green)
table.color_row(1, orange)

table.display()
```

### RGB-Hintergrundfarben

```python
from console_table import create

table = create(["Status", "Wert"]) \
    .set_colors(True)

table.add_row("OK", 100)
table.add_row("Warnung", 50)
table.add_row("Fehler", 0)

# RGB-Hintergrundfarben
table.color_row_bg(0, table.rgb_bg_color(0, 200, 0))    # Grün
table.color_row_bg(1, table.rgb_bg_color(255, 255, 0)) # Gelb
table.color_row_bg(2, table.rgb_bg_color(200, 0, 0))   # Rot

table.display()
```

## Hintergrundfarben

### Standard-Hintergrundfarben

```python
from console_table import create

create(["Produkt", "Status"]) \
    .set_colors(True) \
    .add_row("Laptop", "Verfügbar") \
    .add_row("Maus", "Wenig") \
    .add_row("Monitor", "Ausverkauft") \
    .color_row_bg(0, "on green") \
    .color_row_bg(1, "on yellow") \
    .color_row_bg(2, "on red") \
    .display()
```

### Zell-Hintergrundfarben

```python
from console_table import create

create(["Name", "Status", "Wert"]) \
    .set_colors(True) \
    .add_row("Max", "OK", 100) \
    .add_row("Anna", "Warnung", 50) \
    .color_cell_bg(0, 1, "on green") \
    .color_cell_bg(1, 1, "on yellow") \
    .display()
```

## Text-Formatierung

### Zeilen formatieren

```python
from console_table import create

create(["Text", "Formatierung"]) \
    .set_colors(True) \
    .add_row("Normal", "Standard") \
    .add_row("Fett", "Bold") \
    .add_row("Kursiv", "Italic") \
    .add_row("Unterstrichen", "Underline") \
    .add_row("Kombiniert", "Bold+Italic") \
    .format_row(1, bold=True) \
    .format_row(2, italic=True) \
    .format_row(3, underline=True) \
    .format_row(4, bold=True, italic=True) \
    .display()
```

### Zellen formatieren

```python
from console_table import create

create(["Name", "Wert", "Status"]) \
    .set_colors(True) \
    .add_row("Max", 100, "OK") \
    .add_row("Anna", 50, "Warnung") \
    .format_cell(0, 1, bold=True) \
    .format_cell(1, 2, italic=True, underline=True) \
    .display()
```

## Kombinationen

### Farbe + Hintergrund + Formatierung

```python
from console_table import create

table = create(["Item", "Wert", "Status"]) \
    .set_colors(True)

table.add_row("Task 1", 100, "Hoch")
table.add_row("Task 2", 75, "Mittel")

# Kombination aller Features
table.color_row(0, "white")
table.color_row_bg(0, table.rgb_bg_color(200, 0, 0))  # Roter Hintergrund
table.format_row(0, bold=True)

table.color_row(1, "black")
table.color_row_bg(1, table.rgb_bg_color(255, 255, 0))  # Gelber Hintergrund
table.format_row(1, italic=True)

table.display()
```

## Themes

### Vordefinierte Themes

```python
from console_table import create

themes = ["default", "dark", "light", "colorful"]

for theme in themes:
    create(["Theme", "Beispiel"]) \
        .set_colors(True) \
        .set_theme(theme) \
        .add_row(theme, "Test") \
        .display()
    print()
```

### Benutzerdefinierte Themes

```python
from console_table import create

table = create(["Monat", "Umsatz", "Gewinn"])

# Eigenes Theme registrieren
table.register_theme(
    "corporate",
    header_color=table.rgb_color(0, 100, 200),        # Blau
    footer_color=table.rgb_color(200, 100, 0),        # Orange
    header_bg=table.rgb_bg_color(240, 240, 240),      # Hellgrau
    footer_bg=table.rgb_bg_color(240, 240, 240)       # Hellgrau
)

# Theme verwenden
table.set_colors(True) \
    .set_theme("corporate") \
    .add_row("Januar", 50000, 12000) \
    .add_row("Februar", 55000, 13500) \
    .set_footer("Gesamt", 105000, 27000) \
    .display()
```

### Komplexes Custom Theme

```python
from console_table import create

table = create(["Kategorie", "Wert"])

# Theme mit allen Features
table.register_theme(
    "premium",
    header_color="bold " + table.rgb_color(255, 215, 0),  # Gold
    footer_color="bold " + table.rgb_color(192, 192, 192), # Silber
    header_bg=table.rgb_bg_color(30, 30, 30),              # Dunkelgrau
    footer_bg=table.rgb_bg_color(30, 30, 30)               # Dunkelgrau
)

table.set_colors(True) \
    .set_theme("premium") \
    .add_row("A", 100) \
    .add_row("B", 200) \
    .set_footer("Gesamt", 300) \
    .display()
```

## Best Practices

### 1. Farben für Status

```python
def color_by_status(table, status_col_index):
    """Färbt Zeilen basierend auf Status."""
    for i, row in enumerate(table._rows):
        status = row[status_col_index]
        if status == "OK":
            table.color_row(i, "green")
            table.color_row_bg(i, table.rgb_bg_color(0, 100, 0))
        elif status == "Warnung":
            table.color_row(i, "yellow")
            table.color_row_bg(i, table.rgb_bg_color(100, 100, 0))
        elif status == "Fehler":
            table.color_row(i, "red")
            table.color_row_bg(i, table.rgb_bg_color(100, 0, 0))
    return table
```

### 2. Konsistente Farbpalette

```python
# Farbpalette definieren
COLORS = {
    "success": "green",
    "warning": "yellow",
    "error": "red",
    "info": "cyan"
}

# Verwenden
table.color_row(0, COLORS["success"])
```

### 3. RGB-Farbpalette

```python
# RGB-Farbpalette
CORPORATE_COLORS = {
    "primary": (0, 100, 200),
    "secondary": (200, 100, 0),
    "success": (0, 200, 0),
    "danger": (200, 0, 0)
}

table = create(["Status"])
for i, (name, rgb) in enumerate(CORPORATE_COLORS.items()):
    table.add_row(name)
    table.color_row(i, table.rgb_color(*rgb))
table.display()
```

## Verfügbare Methoden

### Farben
- `color_row(row_index, color)` - Zeile färben
- `color_cell(row_index, col_index, color)` - Zelle färben
- `color_row_bg(row_index, bg_color)` - Zeilen-Hintergrund
- `color_cell_bg(row_index, col_index, bg_color)` - Zell-Hintergrund
- `rgb_color(r, g, b)` - RGB-Farbe erstellen
- `rgb_bg_color(r, g, b)` - RGB-Hintergrundfarbe erstellen

### Formatierung
- `format_row(row_index, bold=False, italic=False, underline=False)` - Zeile formatieren
- `format_cell(row_index, col_index, bold=False, italic=False, underline=False)` - Zelle formatieren

### Themes
- `set_theme(theme_name)` - Theme setzen
- `register_theme(theme_name, header_color, footer_color, header_bg, footer_bg)` - Custom Theme

## Beispiele

Siehe `examples/example_colors.py` für umfassende Beispiele aller Features!

