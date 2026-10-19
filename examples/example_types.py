"""
Automatische Typ-Formatierung Beispiele
Demonstriert die automatische Erkennung und Formatierung verschiedener Datentypen
"""

from gridforge import create
from datetime import datetime, date

print("=" * 80)
print("AUTOMATISCHE TYP-FORMATIERUNG")
print("=" * 80)
print()

# ============================================================================
# Beispiel 1: Alle Datentypen automatisch erkannt
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 1: Automatische Typ-Erkennung")
print("=" * 80)
print()

t = create(["Typ", "Wert", "Formatiert"])
t.format_int().format_float().format_bool().format_datetime().format_none()
t.add_row("Integer", 42, 1000) \
    .add_row("Float", 3.14159, 2.71828) \
    .add_row("Boolean", True, False) \
    .add_row("None", None, None) \
    .add_row("String", "Text", "Mehr Text") \
    .add_row("Datetime", datetime(2024, 1, 15, 10, 30, 0), datetime.now()) \
    .display()

# ============================================================================
# Beispiel 2: Integer mit Tausendertrennzeichen
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 2: Integer mit Tausendertrennzeichen")
print("=" * 80)
print()

t = create(["Produkt", "Verkäufe", "Umsatz"])
t.format_int(enabled=True, thousands_sep=True)
t.add_row("Laptop", 1234, 1234567) \
    .add_row("Maus", 5678, 567890) \
    .add_row("Tastatur", 9012, 901234) \
    .display()

# ============================================================================
# Beispiel 3: Float-Formatierung mit verschiedenen Präzisionen
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 3: Float-Formatierung")
print("=" * 80)
print()

t = create(["Wert", "2 Dezimalen", "4 Dezimalen", "0 Dezimalen"])
t.format_float(enabled=True, precision=2)
t.add_row(3.14159, 3.14159, 3.14159, 3.14159) \
    .add_row(2.71828, 2.71828, 2.71828, 2.71828) \
    .add_row(1.61803, 1.61803, 1.61803, 1.61803) \
    .display()

print("\nMit 4 Dezimalstellen:")
t2 = create(["Wert", "Formatiert"])
t2.format_float(enabled=True, precision=4)
t2.add_row(3.14159265, 3.14159265) \
    .add_row(2.71828182, 2.71828182) \
    .display()

# ============================================================================
# Beispiel 4: Boolean-Formatierung (verschiedene Stile)
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 4: Boolean-Formatierung - Verschiedene Stile")
print("=" * 80)
print()

styles = ["True/False", "Yes/No", "Ja/Nein", "✓/✗", "1/0"]

for style in styles:
    print(f"\nStil: {style}")
    t = create(["Status", "Aktiv", "Verfügbar"])
    t.format_bool(enabled=True, style=style)
    t.add_row("Max", True, False) \
        .add_row("Anna", False, True) \
        .add_row("Peter", True, True) \
        .display()

# ============================================================================
# Beispiel 5: Datetime-Formatierung
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 5: Datetime-Formatierung")
print("=" * 80)
print()

# Standard-Format
t = create(["Ereignis", "Datum/Zeit"])
t.format_datetime(enabled=True)
t.add_row("Start", datetime(2024, 1, 15, 10, 30, 0)) \
    .add_row("Ende", datetime(2024, 1, 15, 18, 45, 30)) \
    .add_row("Jetzt", datetime.now()) \
    .display()

# Custom-Format
print("\nCustom-Format (nur Datum):")
t2 = create(["Ereignis", "Datum"])
t2.format_datetime(enabled=True, format_string="%d.%m.%Y")
t2.add_row("Geburtstag", date(1990, 5, 15)) \
    .add_row("Hochzeit", date(2020, 6, 20)) \
    .add_row("Heute", date.today()) \
    .display()

# ============================================================================
# Beispiel 6: None-Formatierung
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 6: None-Formatierung")
print("=" * 80)
print()

# Standard (mit "-")
t = create(["Name", "Alter", "Stadt"])
t.format_none(enabled=True, display="-")
t.add_row("Max", 28, "Berlin") \
    .add_row("Anna", None, "München") \
    .add_row("Peter", 45, None) \
    .add_row("Lisa", None, None) \
    .display()

# Custom (mit "N/A")
print("\nMit 'N/A':")
t2 = create(["Name", "Alter", "Stadt"])
t2.format_none(enabled=True, display="N/A")
t2.add_row("Max", 28, "Berlin") \
    .add_row("Anna", None, "München") \
    .add_row("Peter", 45, None) \
    .display()

# ============================================================================
# Beispiel 7: Kombination aller Typen
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 7: Kombination aller Typen")
print("=" * 80)
print()

t = create(["ID", "Name", "Aktiv", "Preis", "Datum", "Notizen"])
t.format_int(enabled=True, thousands_sep=True) \
    .format_float(enabled=True, precision=2) \
    .format_bool(enabled=True, style="✓/✗") \
    .format_datetime(enabled=True, format_string="%d.%m.%Y") \
    .format_none(enabled=True, display="-")
t.add_row(1, "Laptop", True, 999.99, datetime(2024, 1, 15), "Neu") \
    .add_row(2, "Maus", False, 29.99, datetime(2024, 1, 16), None) \
    .add_row(3, "Monitor", True, 299.999, None, "Verfügbar") \
    .add_row(1000, "Tastatur", True, 79.5, datetime(2024, 1, 17), None) \
    .display()

# ============================================================================
# Beispiel 8: Real-world Beispiel - Produktkatalog
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 8: Real-world - Produktkatalog")
print("=" * 80)
print()

t = create(["ID", "Produkt", "Verfügbar", "Preis", "Hinzugefügt"])
t.set_colors(True) \
    .format_int(enabled=True, thousands_sep=True) \
    .format_float(enabled=True, precision=2) \
    .format_bool(enabled=True, style="✓/✗") \
    .format_datetime(enabled=True, format_string="%d.%m.%Y") \
    .format_none(enabled=True, display="-")
t.add_row(1001, "Laptop Pro", True, 1299.99, datetime(2024, 1, 10)) \
    .add_row(1002, "Gaming Maus", True, 79.99, datetime(2024, 1, 12)) \
    .add_row(1003, "4K Monitor", False, 449.99, datetime(2024, 1, 8)) \
    .add_row(1004, "Mechanische Tastatur", True, 149.50, None) \
    .color_row(2, "red") \
    .display()

# ============================================================================
# Beispiel 9: Deaktivierte Formatierung
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 9: Formatierung deaktiviert (Standard str())")
print("=" * 80)
print()

t = create(["Typ", "Wert"])
t.format_int(enabled=False) \
    .format_float(enabled=False) \
    .format_bool(enabled=False) \
    .format_datetime(enabled=False) \
    .format_none(enabled=False)
t.add_row("Integer", 42) \
    .add_row("Float", 3.14159) \
    .add_row("Boolean", True) \
    .add_row("None", None) \
    .add_row("Datetime", datetime.now()) \
    .display()

print("\n" + "=" * 80)
print("FERTIG! Automatische Typ-Formatierung demonstriert.")
print("=" * 80)
print("\n💡 Features:")
print("   ✅ Integer-Formatierung (mit Tausendertrennzeichen)")
print("   ✅ Float-Formatierung (mit konfigurierbarer Präzision)")
print("   ✅ Boolean-Formatierung (5 verschiedene Stile)")
print("   ✅ Datetime-Formatierung (mit Custom-Format)")
print("   ✅ None-Formatierung (mit Custom-Display)")
print("   ✅ Alle Typen werden automatisch erkannt!")

