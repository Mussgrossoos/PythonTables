# Tutorial - Console Table Library

Ein umfassendes Tutorial für den Einstieg in die Console Table Library.

## Inhaltsverzeichnis

1. [Erste Schritte](#erste-schritte)
2. [Grundlegende Verwendung](#grundlegende-verwendung)
3. [Styling & Anpassung](#styling--anpassung)
4. [Datenmanipulation](#datenmanipulation)
5. [Import & Export](#import--export)
6. [Erweiterte Beispiele](#erweiterte-beispiele)

## Erste Schritte

### Installation

```bash
pip install console-table-lib
```

### Erste Tabelle

```python
from console_table import create

# Einfachste Tabelle
create(["Name", "Alter"]) \
    .add_row("Max", 28) \
    .add_row("Anna", 32) \
    .display()
```

**Ausgabe:**
```
┌──────┬───────┐
│ Name │ Alter │
├──────┼───────┤
│ Max  │ 28    │
│ Anna │ 32    │
└──────┴───────┘
```

## Grundlegende Verwendung

### Tabelle ohne Header

```python
from console_table import create

# Tabelle ohne Header
create() \
    .add_row("Produkt A", 19.99) \
    .add_row("Produkt B", 29.99) \
    .display()
```

### Mehrere Zeilen hinzufügen

```python
from console_table import create

table = create(["ID", "Name", "Status"])

# Zeilen einzeln hinzufügen
table.add_row(1, "Task 1", "Erledigt")
table.add_row(2, "Task 2", "In Bearbeitung")
table.add_row(3, "Task 3", "Offen")

table.display()
```

### Mit Footer

```python
from console_table import create

create(["Produkt", "Preis", "Anzahl"]) \
    .add_row("Laptop", 999.99, 5) \
    .add_row("Maus", 29.99, 20) \
    .add_row("Tastatur", 79.99, 15) \
    .set_footer("Gesamt", 1109.97, 40) \
    .display()
```

**Ausgabe:**
```
┌──────────┬─────────┬────────┐
│ Produkt  │ Preis   │ Anzahl │
├──────────┼─────────┼────────┤
│ Laptop   │ 999.99  │ 5      │
│ Maus     │ 29.99   │ 20     │
│ Tastatur │ 79.99   │ 15     │
├──────────┼─────────┼────────┤
│ Gesamt   │ 1109.97 │ 40     │
└──────────┴─────────┴────────┘
```

## Styling & Anpassung

### Border-Stile

```python
from console_table import create

# Single (Standard)
create(["Test"]).add_row("Single").set_border_style("single").display()

# Double
create(["Test"]).add_row("Double").set_border_style("double").display()

# Rounded
create(["Test"]).add_row("Rounded").set_border_style("rounded").display()

# Minimal
create(["Test"]).add_row("Minimal").set_border_style("minimal").display()

# None
create(["Test"]).add_row("None").set_border_style("none").display()
```

### Textausrichtung

```python
from console_table import create

# Links (Standard)
create(["Name"]).add_row("Max Mustermann").set_alignment("left").display()

# Zentriert
create(["Name"]).add_row("Max Mustermann").set_alignment("center").display()

# Rechts
create(["Name"]).add_row("Max Mustermann").set_alignment("right").display()
```

### Farben aktivieren

```python
from console_table import create

create(["Status", "Anzahl"]) \
    .set_colors(True) \
    .set_theme("colorful") \
    .add_row("Erfolgreich", 150) \
    .add_row("Fehler", 30) \
    .display()
```

### Themes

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

### Zeilen färben

```python
from console_table import create

create(["Status", "Wert"]) \
    .set_colors(True) \
    .color_row(0, "green") \
    .color_row(1, "yellow") \
    .color_row(2, "red") \
    .add_row("OK", 100) \
    .add_row("Warnung", 50) \
    .add_row("Fehler", 0) \
    .display()
```

### Zellen färben

```python
from console_table import create

create(["Name", "Status", "Wert"]) \
    .set_colors(True) \
    .color_cell(0, 1, "green") \
    .color_cell(1, 1, "yellow") \
    .color_cell(2, 2, "red") \
    .add_row("Max", "OK", 100) \
    .add_row("Anna", "Warnung", 50) \
    .add_row("Peter", "Fehler", 0) \
    .display()
```

### RGB-Farben

```python
from console_table import create

table = create(["Name", "Wert"]) \
    .set_colors(True)

# RGB-Farben erstellen
red = table.rgb_color(255, 0, 0)
green = table.rgb_color(0, 255, 0)
blue = table.rgb_color(0, 0, 255)

table.add_row("Max", 100)
table.add_row("Anna", 50)
table.add_row("Peter", 0)

table.color_row(0, green)
table.color_row(1, table.rgb_color(255, 165, 0))  # Orange
table.color_row(2, red)

table.display()
```

### Hintergrundfarben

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

### RGB-Hintergrundfarben

```python
from console_table import create

table = create(["Kategorie", "Wert"]) \
    .set_colors(True)

table.add_row("Q1", 45000)
table.add_row("Q2", 52000)

# RGB-Hintergrundfarben
table.color_row_bg(0, table.rgb_bg_color(0, 200, 0))  # Grün
table.color_row_bg(1, table.rgb_bg_color(200, 0, 0))  # Rot

table.display()
```

### Text-Formatierung (Bold, Italic, Underline)

```python
from console_table import create

create(["Text", "Formatierung"]) \
    .set_colors(True) \
    .add_row("Normal", "Standard") \
    .add_row("Fett", "Bold") \
    .add_row("Kursiv", "Italic") \
    .add_row("Unterstrichen", "Underline") \
    .format_row(1, bold=True) \
    .format_row(2, italic=True) \
    .format_row(3, underline=True) \
    .display()
```

### Zell-Formatierung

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

### Benutzerdefinierte Themes

```python
from console_table import create

table = create(["Monat", "Umsatz"])

# Eigenes Theme registrieren
table.register_theme(
    "corporate",
    header_color=table.rgb_color(0, 100, 200),      # Blau
    footer_color=table.rgb_color(200, 100, 0),      # Orange
    header_bg=table.rgb_bg_color(240, 240, 240),    # Hellgrau
    footer_bg=table.rgb_bg_color(240, 240, 240)     # Hellgrau
)

table.set_colors(True) \
    .set_theme("corporate") \
    .add_row("Januar", 50000) \
    .add_row("Februar", 55000) \
    .set_footer("Gesamt", 105000) \
    .display()
```

### Kombination aller Features

```python
from console_table import create

table = create(["Item", "Wert", "Status"]) \
    .set_colors(True)

table.add_row("Task 1", 100, "Hoch")
table.add_row("Task 2", 75, "Mittel")

# Kombination: Farbe + Hintergrund + Formatierung
table.color_row(0, "white")
table.color_row_bg(0, table.rgb_bg_color(200, 0, 0))  # Roter Hintergrund
table.format_row(0, bold=True)

table.color_row(1, "black")
table.color_row_bg(1, table.rgb_bg_color(255, 255, 0))  # Gelber Hintergrund
table.format_row(1, italic=True)

table.display()
```

## Datenmanipulation

### Sortierung

```python
from console_table import create

# Nach Spalte sortieren
create(["Name", "Punkte"]) \
    .add_row("Max", 45) \
    .add_row("Anna", 60) \
    .add_row("Peter", 30) \
    .sort(1, reverse=True) \
    .display()
```

### Filterung

```python
from console_table import create

# Einfacher Filter
create(["Name", "Stadt"]) \
    .add_row("Max", "Berlin") \
    .add_row("Anna", "München") \
    .add_row("Peter", "Berlin") \
    .filter(lambda row: row[1] == "Berlin") \
    .display()

# Komplexer Filter
create(["Produkt", "Preis", "Lager"]) \
    .add_row("Laptop", 999.99, 5) \
    .add_row("Maus", 29.99, 20) \
    .add_row("Monitor", 299.99, 0) \
    .filter(lambda row: row[2] > 0 and row[1] < 100) \
    .display()
```

### Pagination

```python
from console_table import create

# Große Tabelle mit Pagination
table = create(["ID", "Name", "Wert"])

# Viele Zeilen hinzufügen
for i in range(1, 26):
    table.add_row(i, f"Item {i}", i * 10)

# Erste Seite anzeigen (5 Zeilen)
table.page(5).display()

# Nächste Seite
table.next_page().display()

# Vorherige Seite
table.prev_page().display()
```

## Import & Export

### CSV Import

```python
from console_table import create

# Aus CSV laden
table = create().from_csv("data.csv", has_header=True)
table.display()
```

**data.csv:**
```csv
Name,Alter,Stadt
Max,28,Berlin
Anna,32,München
Peter,45,Hamburg
```

### CSV Export

```python
from console_table import create

# Tabelle erstellen und exportieren
create(["Name", "Alter", "Stadt"]) \
    .add_row("Max", 28, "Berlin") \
    .add_row("Anna", 32, "München") \
    .to_csv("output.csv")
```

### JSON Import

```python
from console_table import create

# Aus JSON laden
table = create().from_json("data.json")
table.display()
```

**data.json:**
```json
[
  {"Name": "Max", "Alter": 28, "Stadt": "Berlin"},
  {"Name": "Anna", "Alter": 32, "Stadt": "München"}
]
```

### JSON Export

```python
from console_table import create

# Tabelle erstellen und exportieren
create(["Name", "Alter", "Stadt"]) \
    .add_row("Max", 28, "Berlin") \
    .add_row("Anna", 32, "München") \
    .to_json("output.json")
```

## Erweiterte Beispiele

### Verkaufsbericht

```python
from console_table import create

create(["Monat", "Umsatz", "Gewinn", "Trend"]) \
    .set_border_style("rounded") \
    .set_alignment("center") \
    .set_colors(True) \
    .set_theme("colorful") \
    .add_row("Januar", 50000, 12000, "↑") \
    .add_row("Februar", 55000, 13500, "↑") \
    .add_row("März", 60000, 15000, "↑") \
    .add_row("April", 58000, 14000, "↓") \
    .set_footer("Gesamt", 223000, 54500, "") \
    .sort(1, reverse=True) \
    .display()
```

### Produktkatalog mit Status

```python
from console_table import create

table = create(["ID", "Produkt", "Preis", "Status"])

# Produkte hinzufügen
products = [
    (1, "Laptop", 999.99, "Verfügbar"),
    (2, "Maus", 29.99, "Wenig"),
    (3, "Monitor", 299.99, "Ausverkauft"),
    (4, "Tastatur", 79.99, "Verfügbar"),
]

for product in products:
    table.add_row(*product)

# Status-basierte Farben
table.set_colors(True)
table.color_row(0, "green")   # Verfügbar
table.color_row(1, "yellow")  # Wenig
table.color_row(2, "red")     # Ausverkauft
table.color_row(3, "green")   # Verfügbar

table.display()
```

### Datenanalyse

```python
from console_table import create

# Daten sammeln
data = [
    ("Q1", 45000, 12000, 26.7),
    ("Q2", 52000, 15000, 28.8),
    ("Q3", 48000, 14000, 29.2),
    ("Q4", 55000, 17000, 30.9),
]

table = create(["Quartal", "Umsatz", "Gewinn", "Marge %"])

for row in data:
    table.add_row(*row)

# Gesamtwerte berechnen
total_revenue = sum(row[1] for row in data)
total_profit = sum(row[2] for row in data)
avg_margin = sum(row[3] for row in data) / len(data)

table.set_footer("Gesamt", total_revenue, total_profit, f"{avg_margin:.1f}")

# Nach Marge sortieren
table.sort(3, reverse=True)

table.set_border_style("double")
table.set_alignment("right")
table.display()
```

### Log-Analyse

```python
from console_table import create

logs = [
    ("2024-01-15 10:30", "INFO", "User login", "user123"),
    ("2024-01-15 10:35", "WARN", "Slow query", "db1"),
    ("2024-01-15 10:40", "ERROR", "Connection failed", "api"),
    ("2024-01-15 10:45", "INFO", "User logout", "user123"),
]

table = create(["Zeit", "Level", "Nachricht", "Quelle"])

for log in logs:
    table.add_row(*log)

# Nach Level filtern
table.set_colors(True)
table.color_row(0, "cyan")    # INFO
table.color_row(1, "yellow")  # WARN
table.color_row(2, "red")     # ERROR
table.color_row(3, "cyan")    # INFO

# Nur Fehler anzeigen
table.filter(lambda row: row[1] == "ERROR")
table.display()
```

## Best Practices

### 1. Method Chaining nutzen

```python
# ✅ Gut: Kompakt und lesbar
create(["Name", "Wert"]) \
    .add_row("A", 1) \
    .add_row("B", 2) \
    .display()

# ❌ Schlecht: Zu viele Variablen
table = create(["Name", "Wert"])
table.add_row("A", 1)
table.add_row("B", 2)
table.display()
```

### 2. Daten vorbereiten

```python
# ✅ Gut: Daten strukturiert vorbereiten
data = [
    ("Max", 28, "Berlin"),
    ("Anna", 32, "München"),
]

table = create(["Name", "Alter", "Stadt"])
for row in data:
    table.add_row(*row)
table.display()

# ❌ Schlecht: Alles inline
create(["Name", "Alter", "Stadt"]) \
    .add_row("Max", 28, "Berlin") \
    .add_row("Anna", 32, "München") \
    .display()
```

### 3. Wiederverwendbare Funktionen

```python
def create_sales_table(data):
    """Erstellt eine Verkaufstabelle mit Standard-Formatierung."""
    return create(["Monat", "Umsatz", "Gewinn"]) \
        .set_border_style("rounded") \
        .set_colors(True) \
        .set_theme("colorful")
```

## Nächste Schritte

- Siehe [API Referenz](API.md) für alle verfügbaren Methoden
- Siehe [Beispiele](../examples/) für mehr Code-Beispiele
- Siehe [Best Practices](BEST_PRACTICES.md) für Tipps und Tricks


