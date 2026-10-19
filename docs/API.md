# API Referenz - Console Table Library

Vollständige API-Dokumentation für alle verfügbaren Methoden und Funktionen.

## Inhaltsverzeichnis

- [Haupt-API](#haupt-api)
- [Table-Klasse](#table-klasse)
- [Basis-Methoden](#basis-methoden)
- [Styling-Methoden](#styling-methoden)
- [Datenmanipulation](#datenmanipulation)
- [Import/Export](#importexport)

## Haupt-API

### `create(headers=None)`

Factory-Funktion zum Erstellen einer neuen Tabelle.

**Parameter:**
- `headers` (optional, list): Liste von Header-Strings

**Rückgabe:** `Table`-Instanz

**Beispiel:**
```python
from console_table import create

# Mit Headern
table = create(["Name", "Alter"])

# Ohne Header
table = create()
```

## Table-Klasse

Die Hauptklasse für Tabellenerstellung und -verwaltung.

## Basis-Methoden

### `create(headers=None)`

Erstellt eine neue Tabelle oder setzt sie zurück.

**Parameter:**
- `headers` (optional, list): Liste von Header-Strings

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table = Table()
table.create(["Name", "Alter"])
```

### `add_row(*args)`

Fügt eine Zeile zur Tabelle hinzu.

**Parameter:**
- `*args`: Werte für die Zeile (beliebig viele Argumente)

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.add_row("Max", 28, "Berlin")
table.add_row("Anna", 32, "München")
```

**Hinweis:** Die Anzahl der Werte sollte der Anzahl der Spalten entsprechen.

### `set_footer(*args)`

Setzt einen Footer für die Tabelle.

**Parameter:**
- `*args`: Footer-Werte (beliebig viele Argumente)

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.set_footer("Gesamt", 1000, 500)
```

### `display()`

Zeigt die Tabelle in der Konsole an.

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.display()
```

**Hinweis:** Bei aktivierten Farben wird `rich` für die Ausgabe verwendet.

## Styling-Methoden

### `set_border_style(style)`

Setzt den Border-Stil der Tabelle.

**Parameter:**
- `style` (str): Einer der folgenden Werte:
  - `"single"` - Standard, einfache Linien
  - `"double"` - Doppelte Linien
  - `"rounded"` - Abgerundete Ecken
  - `"minimal"` - Minimaler Stil
  - `"none"` - Keine Borders

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.set_border_style("double")
```

### `set_alignment(alignment)`

Setzt die Textausrichtung für alle Zellen.

**Parameter:**
- `alignment` (str): Einer der folgenden Werte:
  - `"left"` - Linksbündig (Standard)
  - `"center"` - Zentriert
  - `"right"` - Rechtsbündig

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.set_alignment("center")
```

### `set_colors(enabled=True)`

Aktiviert oder deaktiviert Farben.

**Parameter:**
- `enabled` (bool): `True` aktiviert Farben, `False` deaktiviert sie

**Rückgabe:** `self` (für Method-Chaining)

**Hinweis:** Benötigt `rich` für Farb-Unterstützung.

**Beispiel:**
```python
table.set_colors(True)
```

### `set_theme(theme_name)`

Setzt ein vordefiniertes Theme.

**Parameter:**
- `theme_name` (str): Einer der folgenden Werte:
  - `"default"` - Standard-Theme (cyan/yellow)
  - `"dark"` - Dunkles Theme (white)
  - `"light"` - Helles Theme (blue/magenta)
  - `"colorful"` - Buntes Theme (bright_cyan/bright_yellow)

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.set_theme("colorful")
```

### `color_row(row_index, color)`

Färbt eine bestimmte Zeile ein.

**Parameter:**
- `row_index` (int): Index der Zeile (0-basiert)
- `color` (str): Rich-Farbstring (z.B. `"green"`, `"bold red"`, `"yellow"`)

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.color_row(0, "green")
table.color_row(1, "bold yellow")
```

**Hinweis:** Muss vor `display()` aufgerufen werden.

### `color_cell(row_index, col_index, color)`

Färbt eine bestimmte Zelle ein.

**Parameter:**
- `row_index` (int): Index der Zeile (0-basiert)
- `col_index` (int): Index der Spalte (0-basiert)
- `color` (str): Rich-Farbstring

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.color_cell(0, 2, "red")
```

**Hinweis:** Muss vor `display()` aufgerufen werden.

## Datenmanipulation

### `sort(column_index, reverse=False)`

Sortiert die Tabelle nach einer Spalte.

**Parameter:**
- `column_index` (int): Index der Spalte zum Sortieren (0-basiert)
- `reverse` (bool): `True` für absteigende, `False` für aufsteigende Sortierung

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
# Aufsteigend nach Spalte 1
table.sort(1)

# Absteigend nach Spalte 1
table.sort(1, reverse=True)
```

**Hinweis:** Sortierung wird bei jedem `display()` angewendet.

### `filter(filter_func)`

Filtert Zeilen basierend auf einer Funktion.

**Parameter:**
- `filter_func` (callable): Funktion, die eine Zeile (list) als Parameter nimmt und `True`/`False` zurückgibt

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
# Nur Zeilen mit "Berlin" in Spalte 2
table.filter(lambda row: row[2] == "Berlin")

# Nur Zeilen mit Wert > 100 in Spalte 1
table.filter(lambda row: row[1] > 100)

# Komplexer Filter
table.filter(lambda row: row[1] > 50 and row[2] == "Aktiv")
```

**Hinweis:** Filter wird bei jedem `display()` angewendet.

### `clear_filter()`

Entfernt alle Filter.

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.clear_filter()
```

### `page(page_size)`

Aktiviert Pagination.

**Parameter:**
- `page_size` (int): Anzahl der Zeilen pro Seite

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.page(10)  # Zeigt 10 Zeilen pro Seite
```

**Hinweis:** `None` deaktiviert Pagination.

### `next_page()`

Geht zur nächsten Seite.

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.next_page()
```

### `prev_page()`

Geht zur vorherigen Seite.

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.prev_page()
```

## Import/Export

### `from_csv(filepath, has_header=True)`

Lädt Daten aus einer CSV-Datei.

**Parameter:**
- `filepath` (str): Pfad zur CSV-Datei
- `has_header` (bool): `True` wenn erste Zeile Header enthält

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
# Mit Header
table = create().from_csv("data.csv", has_header=True)

# Ohne Header
table = create().from_csv("data.csv", has_header=False)
```

**Hinweis:** Erstellt automatisch eine neue Tabelle.

### `from_json(filepath)`

Lädt Daten aus einer JSON-Datei.

**Parameter:**
- `filepath` (str): Pfad zur JSON-Datei

**Rückgabe:** `self` (für Method-Chaining)

**Unterstützte Formate:**
- Liste von Dictionaries: `[{"key": "value"}, ...]`
- Dictionary mit "headers" und "rows": `{"headers": [...], "rows": [...]}`
- Dictionary mit Index als Key: `{0: {...}, 1: {...}}`

**Beispiel:**
```python
table = create().from_json("data.json")
```

**Hinweis:** Erstellt automatisch eine neue Tabelle.

### `to_csv(filepath)`

Exportiert die Tabelle nach CSV.

**Parameter:**
- `filepath` (str): Pfad zur Ausgabedatei

**Rückgabe:** `self` (für Method-Chaining)

**Beispiel:**
```python
table.to_csv("output.csv")
```

**Hinweis:** Header werden automatisch als erste Zeile geschrieben (falls vorhanden).

### `to_json(filepath)`

Exportiert die Tabelle nach JSON.

**Parameter:**
- `filepath` (str): Pfad zur Ausgabedatei

**Rückgabe:** `self` (für Method-Chaining)

**Format:** Liste von Dictionaries (records-Orientierung)

**Beispiel:**
```python
table.to_json("output.json")
```

## Fehlerbehandlung

### Häufige Fehler

#### `ValueError: Tabelle muss zuerst mit create() erstellt werden`

**Ursache:** Methoden werden aufgerufen, bevor `create()` aufgerufen wurde.

**Lösung:**
```python
table = create(["Header"])  # Zuerst create() aufrufen
table.add_row("Wert")
```

#### `ValueError: Ungültiger Border-Stil`

**Ursache:** Ungültiger Border-Stil angegeben.

**Lösung:** Verwende einen der unterstützten Stile: `"single"`, `"double"`, `"rounded"`, `"minimal"`, `"none"`

#### `IOError: Fehler beim CSV-Import`

**Ursache:** Datei nicht gefunden oder ungültiges Format.

**Lösung:** Prüfe Dateipfad und Format.

## Performance-Hinweise

- Für große Datensätze (>1000 Zeilen) empfiehlt sich Pagination
- Filter und Sortierung werden bei jedem `display()` neu angewendet
- Farben haben einen geringen Performance-Overhead

## Kompatibilität

- Python 3.7+
- Terminal mit Unicode-Unterstützung empfohlen
- `rich` optional für Farben


