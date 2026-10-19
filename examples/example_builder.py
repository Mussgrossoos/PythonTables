"""
GridBuilder API Beispiele
Demonstriert die moderne, flüssige Builder-API von GridForge
"""

from gridforge import grid
from datetime import datetime

print("=" * 80)
print("GRIDFORGE BUILDER API")
print("=" * 80)
print()

# ============================================================================
# Beispiel 1: Einfachste Verwendung
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 1: Einfachste Verwendung")
print("=" * 80)
print()

grid().columns("Name", "Alter", "Stadt") \
    .row("Max Mustermann", 28, "Berlin") \
    .row("Anna Schmidt", 32, "München") \
    .row("Peter Weber", 45, "Hamburg") \
    .show()

# ============================================================================
# Beispiel 2: Mit Styling
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 2: Mit Styling")
print("=" * 80)
print()

grid().columns("Produkt", "Preis", "Verfügbar") \
    .row("Laptop", 999.99, True) \
    .row("Maus", 29.99, True) \
    .row("Monitor", 299.99, False) \
    .style(border="rounded", colors=True, theme="colorful") \
    .format_float(precision=2) \
    .format_bool(style="✓/✗") \
    .show()

# ============================================================================
# Beispiel 3: Mit Typ-Formatierung
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 3: Mit Typ-Formatierung")
print("=" * 80)
print()

grid().columns("ID", "Name", "Aktiv", "Preis", "Datum") \
    .row(1001, "Laptop Pro", True, 1299.99, datetime(2024, 1, 15)) \
    .row(1002, "Gaming Maus", True, 79.99, datetime(2024, 1, 16)) \
    .row(1003, "4K Monitor", False, 449.99, datetime(2024, 1, 17)) \
    .format_int(thousands_sep=True) \
    .format_float(precision=2) \
    .format_bool(style="✓/✗") \
    .format_datetime(format_string="%d.%m.%Y") \
    .style(colors=True) \
    .show()

# ============================================================================
# Beispiel 4: Mit mehreren Zeilen auf einmal
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 4: Mit rows() - mehrere Zeilen auf einmal")
print("=" * 80)
print()

data = [
    ["Max", 28, "Berlin"],
    ["Anna", 32, "München"],
    ["Peter", 45, "Hamburg"],
    ["Lisa", 29, "Köln"]
]

grid().columns("Name", "Alter", "Stadt") \
    .data(data) \
    .style(border="double") \
    .show()

# ============================================================================
# Beispiel 5: Mit Footer
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 5: Mit Footer")
print("=" * 80)
print()

grid().columns("Monat", "Umsatz", "Gewinn") \
    .row("Januar", 50000, 12000) \
    .row("Februar", 55000, 13500) \
    .row("März", 60000, 15000) \
    .footer("Gesamt", 165000, 40500) \
    .format_int(thousands_sep=True) \
    .style(colors=True, theme="dark") \
    .show()

# ============================================================================
# Beispiel 6: Mit Sortierung
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 6: Mit Sortierung")
print("=" * 80)
print()

grid().columns("Name", "Punkte", "Rang") \
    .row("Max", 95, 1) \
    .row("Anna", 87, 2) \
    .row("Peter", 92, 3) \
    .row("Lisa", 78, 4) \
    .sort(1, reverse=True) \
    .style(border="rounded") \
    .show()

# ============================================================================
# Beispiel 7: Komplexes Beispiel
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 7: Komplexes Beispiel - Produktkatalog")
print("=" * 80)
print()

grid().columns("ID", "Produkt", "Verfügbar", "Preis", "Hinzugefügt") \
    .row(1001, "Laptop Pro", True, 1299.99, datetime(2024, 1, 10)) \
    .row(1002, "Gaming Maus", True, 79.99, datetime(2024, 1, 12)) \
    .row(1003, "4K Monitor", False, 449.99, datetime(2024, 1, 8)) \
    .row(1004, "Tastatur", True, 149.50, None) \
    .format_int(thousands_sep=True) \
    .format_float(precision=2) \
    .format_bool(style="✓/✗") \
    .format_datetime(format_string="%d.%m.%Y") \
    .format_none(display="N/A") \
    .style(border="rounded", colors=True, theme="colorful", alignment="center") \
    .color_row(2, "red") \
    .show()

# ============================================================================
# Beispiel 8: build() statt show() - für String-Output
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 8: build() - String-Output")
print("=" * 80)
print()

table_str = grid().columns("A", "B", "C") \
    .row(1, 2, 3) \
    .row(4, 5, 6) \
    .build()

print("Als String:")
print(table_str)
print(f"\nLänge: {len(table_str)} Zeichen")

# ============================================================================
# Beispiel 9: Method Chaining - alles in einer Zeile
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 9: Method Chaining - alles in einer Zeile")
print("=" * 80)
print()

(grid()
    .columns("Name", "Wert")
    .row("Test", 42)
    .row("Demo", 100)
    .style(border="rounded", colors=True)
    .format_int()
    .show())

print("\n" + "=" * 80)
print("FERTIG! GridBuilder API demonstriert.")
print("=" * 80)
print("\n💡 Features:")
print("   ✅ Flüssige, moderne Builder-API")
print("   ✅ Method Chaining")
print("   ✅ Typ-sichere Konfiguration")
print("   ✅ Performance-optimiert")
print("   ✅ Einfach und intuitiv!")

