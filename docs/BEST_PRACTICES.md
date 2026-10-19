# Best Practices - Console Table Library

Tipps und Tricks für die effektive Nutzung der Console Table Library.

## Inhaltsverzeichnis

1. [Code-Organisation](#code-organisation)
2. [Performance](#performance)
3. [Styling](#styling)
4. [Datenverarbeitung](#datenverarbeitung)
5. [Fehlerbehandlung](#fehlerbehandlung)
6. [Wiederverwendbarkeit](#wiederverwendbarkeit)

## Code-Organisation

### ✅ Method Chaining nutzen

**Gut:**
```python
create(["Name", "Wert"]) \
    .add_row("A", 1) \
    .add_row("B", 2) \
    .set_border_style("rounded") \
    .display()
```

**Schlecht:**
```python
table = create(["Name", "Wert"])
table.add_row("A", 1)
table.add_row("B", 2)
table.set_border_style("rounded")
table.display()
```

### ✅ Daten vorbereiten

**Gut:**
```python
# Daten strukturiert vorbereiten
data = [
    ("Max", 28, "Berlin"),
    ("Anna", 32, "München"),
]

table = create(["Name", "Alter", "Stadt"])
for row in data:
    table.add_row(*row)
table.display()
```

**Schlecht:**
```python
# Alles inline (schwer zu warten)
create(["Name", "Alter", "Stadt"]) \
    .add_row("Max", 28, "Berlin") \
    .add_row("Anna", 32, "München") \
    .display()
```

### ✅ Wiederverwendbare Funktionen

**Gut:**
```python
def create_sales_table(data):
    """Erstellt eine Verkaufstabelle mit Standard-Formatierung."""
    table = create(["Monat", "Umsatz", "Gewinn"]) \
        .set_border_style("rounded") \
        .set_colors(True) \
        .set_theme("colorful")
    
    for row in data:
        table.add_row(*row)
    
    return table

# Verwendung
sales_data = [
    ("Januar", 50000, 12000),
    ("Februar", 55000, 13500),
]

create_sales_table(sales_data).display()
```

## Performance

### ✅ Pagination für große Datensätze

**Gut:**
```python
# Große Datenmenge mit Pagination
table = create(["ID", "Name"])
for i in range(1000):
    table.add_row(i, f"Item {i}")

table.page(20).display()  # Nur 20 Zeilen pro Seite
```

**Schlecht:**
```python
# Alle 1000 Zeilen auf einmal anzeigen
table = create(["ID", "Name"])
for i in range(1000):
    table.add_row(i, f"Item {i}")

table.display()  # Zu viele Zeilen!
```

### ✅ Filter vor Sortierung

**Gut:**
```python
# Zuerst filtern, dann sortieren (effizienter)
table.filter(lambda row: row[1] > 100)
table.sort(1, reverse=True)
table.display()
```

### ✅ Daten vor Verarbeitung bereinigen

**Gut:**
```python
# Daten bereinigen bevor Tabelle erstellt wird
cleaned_data = [
    row for row in raw_data 
    if row[1] is not None and row[2] > 0
]

table = create(["Name", "Wert"])
for row in cleaned_data:
    table.add_row(*row)
table.display()
```

## Styling

### ✅ Konsistente Themes verwenden

**Gut:**
```python
# Theme für gesamte Anwendung definieren
THEME = "colorful"

def create_table(headers, data):
    table = create(headers) \
        .set_colors(True) \
        .set_theme(THEME)
    
    for row in data:
        table.add_row(*row)
    
    return table
```

### ✅ Farben für Status nutzen

**Gut:**
```python
def color_by_status(table, status_col_index):
    """Färbt Zeilen basierend auf Status."""
    for i, row in enumerate(table._rows):
        status = row[status_col_index]
        if status == "OK":
            table.color_row(i, "green")
        elif status == "Warnung":
            table.color_row(i, "yellow")
        elif status == "Fehler":
            table.color_row(i, "red")
    return table

table = create(["Name", "Status"])
table.add_row("Max", "OK")
table.add_row("Anna", "Warnung")
color_by_status(table, 1).display()
```

### ✅ Border-Stil nach Kontext wählen

```python
# Für formelle Berichte
table.set_border_style("double")

# Für moderne UI
table.set_border_style("rounded")

# Für minimale Ausgabe
table.set_border_style("minimal")
```

## Datenverarbeitung

### ✅ Komplexe Filter als Funktionen

**Gut:**
```python
def is_high_value(row):
    """Prüft ob Zeile hohen Wert hat."""
    return row[1] > 1000 and row[2] == "Aktiv"

table.filter(is_high_value).display()
```

**Schlecht:**
```python
# Komplexe Lambda-Funktion (schwer lesbar)
table.filter(lambda r: r[1] > 1000 and r[2] == "Aktiv" and r[3] not in ["X", "Y"]).display()
```

### ✅ Mehrfache Filter kombinieren

**Gut:**
```python
# Filter schrittweise anwenden
table.filter(lambda row: row[1] > 100)
table.filter(lambda row: row[2] == "Aktiv")
table.display()
```

### ✅ Sortierung nach mehreren Kriterien

**Gut:**
```python
# Daten vorbereiten mit Sortier-Schlüssel
data_with_key = [
    (row[0], row[1], row[2], (row[1], row[2]))  # Sortier-Schlüssel hinzufügen
    for row in data
]

# Nach Sortier-Schlüssel sortieren
data_with_key.sort(key=lambda x: x[3], reverse=True)

# Tabelle erstellen
table = create(["Name", "Wert1", "Wert2"])
for row in data_with_key:
    table.add_row(row[0], row[1], row[2])
table.display()
```

## Fehlerbehandlung

### ✅ Try-Except für Import/Export

**Gut:**
```python
try:
    table = create().from_csv("data.csv")
    table.display()
except IOError as e:
    print(f"Fehler beim Laden: {e}")
except Exception as e:
    print(f"Unerwarteter Fehler: {e}")
```

### ✅ Datenvalidierung

**Gut:**
```python
def validate_row(row, expected_length):
    """Validiert Zeile vor dem Hinzufügen."""
    if len(row) != expected_length:
        raise ValueError(f"Zeile hat {len(row)} Spalten, erwartet {expected_length}")
    return True

table = create(["Name", "Alter", "Stadt"])
for row in data:
    if validate_row(row, 3):
        table.add_row(*row)
```

### ✅ Leere Tabellen behandeln

**Gut:**
```python
def safe_display(table):
    """Zeigt Tabelle an, wenn Daten vorhanden."""
    if table._rows:
        table.display()
    else:
        print("Keine Daten zum Anzeigen.")
```

## Wiederverwendbarkeit

### ✅ Template-Funktionen erstellen

**Gut:**
```python
def create_report_table(headers, data, title=None):
    """Erstellt eine standardisierte Report-Tabelle."""
    table = create(headers) \
        .set_border_style("double") \
        .set_alignment("center") \
        .set_colors(True) \
        .set_theme("colorful")
    
    if title:
        print(f"\n{title}\n")
    
    for row in data:
        table.add_row(*row)
    
    return table

# Verwendung
sales_data = [("Jan", 50000), ("Feb", 55000)]
create_report_table(
    ["Monat", "Umsatz"],
    sales_data,
    title="Verkaufsbericht Q1"
).display()
```

### ✅ Konfigurierbare Tabellen

**Gut:**
```python
class TableConfig:
    def __init__(self):
        self.border_style = "rounded"
        self.alignment = "center"
        self.colors = True
        self.theme = "colorful"

def create_configured_table(headers, data, config):
    """Erstellt Tabelle mit Konfiguration."""
    table = create(headers)
    
    if config.colors:
        table.set_colors(True).set_theme(config.theme)
    
    table.set_border_style(config.border_style)
    table.set_alignment(config.alignment)
    
    for row in data:
        table.add_row(*row)
    
    return table

# Verwendung
config = TableConfig()
table = create_configured_table(["Name", "Wert"], data, config)
table.display()
```

## Weitere Tipps

### ✅ Dokumentation im Code

```python
def create_sales_report(data):
    """
    Erstellt einen Verkaufsbericht.
    
    Args:
        data: Liste von Tupeln (Monat, Umsatz, Gewinn)
    
    Returns:
        Table-Instanz
    """
    return create(["Monat", "Umsatz", "Gewinn"]) \
        .set_colors(True) \
        .set_theme("colorful")
```

### ✅ Konstanten für wiederkehrende Werte

```python
# Konstanten definieren
DEFAULT_THEME = "colorful"
DEFAULT_BORDER = "rounded"
PAGE_SIZE = 20

# Verwendung
table = create(headers) \
    .set_theme(DEFAULT_THEME) \
    .set_border_style(DEFAULT_BORDER) \
    .page(PAGE_SIZE)
```

### ✅ Logging für Debugging

```python
import logging

logger = logging.getLogger(__name__)

def create_table_with_logging(headers, data):
    logger.info(f"Erstelle Tabelle mit {len(data)} Zeilen")
    table = create(headers)
    for row in data:
        table.add_row(*row)
    logger.debug("Tabelle erstellt")
    return table
```

## Zusammenfassung

- ✅ Nutze Method Chaining für kompakten Code
- ✅ Bereite Daten vor dem Erstellen der Tabelle vor
- ✅ Verwende Pagination für große Datensätze
- ✅ Erstelle wiederverwendbare Funktionen
- ✅ Nutze konsistente Themes und Styles
- ✅ Behandle Fehler angemessen
- ✅ Dokumentiere deinen Code

Diese Best Practices helfen dir, sauberen, wartbaren und effizienten Code zu schreiben!


