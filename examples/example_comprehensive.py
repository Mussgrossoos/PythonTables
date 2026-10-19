"""
Umfassende Beispiele für Console Table Library
Demonstriert alle Features mit real-world Anwendungsfällen
"""

from gridforge import create

print("=" * 80)
print("UMFASSENDE BEISPIELE - Console Table Library")
print("=" * 80)
print()

# ============================================================================
# Beispiel 1: Einfacher Einstieg
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 1: Einfacher Einstieg")
print("=" * 80)
print()

create(["Name", "Alter", "Stadt"]) \
    .add_row("Max Mustermann", 28, "Berlin") \
    .add_row("Anna Schmidt", 32, "München") \
    .add_row("Peter Müller", 45, "Hamburg") \
    .display()

# ============================================================================
# Beispiel 2: Verkaufsbericht mit Footer
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 2: Verkaufsbericht mit Footer")
print("=" * 80)
print()

sales_data = [
    ("Januar", 50000, 12000, "↑"),
    ("Februar", 55000, 13500, "↑"),
    ("März", 60000, 15000, "↑"),
    ("April", 58000, 14000, "↓"),
]

table = create(["Monat", "Umsatz", "Gewinn", "Trend"]) \
    .set_border_style("rounded") \
    .set_alignment("center")

for row in sales_data:
    table.add_row(*row)

# Footer mit Gesamtwerten
total_revenue = sum(row[1] for row in sales_data)
total_profit = sum(row[2] for row in sales_data)
table.set_footer("Gesamt", total_revenue, total_profit, "")

table.display()

# ============================================================================
# Beispiel 3: Produktkatalog mit Status-Farben
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 3: Produktkatalog mit Status-Farben")
print("=" * 80)
print()

products = [
    (1, "Laptop", 999.99, "Verfügbar"),
    (2, "Maus", 29.99, "Wenig"),
    (3, "Monitor", 299.99, "Ausverkauft"),
    (4, "Tastatur", 79.99, "Verfügbar"),
    (5, "Webcam", 89.99, "Wenig"),
]

table = create(["ID", "Produkt", "Preis", "Status"]) \
    .set_colors(True) \
    .set_theme("colorful")

for i, product in enumerate(products):
    table.add_row(*product)
    # Status-basierte Farben
    status = product[3]
    if status == "Verfügbar":
        table.color_row(i, "green")
    elif status == "Wenig":
        table.color_row(i, "yellow")
    elif status == "Ausverkauft":
        table.color_row(i, "red")

table.display()

# ============================================================================
# Beispiel 4: Datenanalyse mit Sortierung
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 4: Datenanalyse mit Sortierung")
print("=" * 80)
print()

quarterly_data = [
    ("Q1", 45000, 12000, 26.7),
    ("Q2", 52000, 15000, 28.8),
    ("Q3", 48000, 14000, 29.2),
    ("Q4", 55000, 17000, 30.9),
]

table = create(["Quartal", "Umsatz", "Gewinn", "Marge %"])

for row in quarterly_data:
    table.add_row(*row)

# Gesamtwerte berechnen
total_revenue = sum(row[1] for row in quarterly_data)
total_profit = sum(row[2] for row in quarterly_data)
avg_margin = sum(row[3] for row in quarterly_data) / len(quarterly_data)

table.set_footer("Gesamt", total_revenue, total_profit, f"{avg_margin:.1f}")

# Nach Marge sortieren (höchste zuerst)
table.sort(3, reverse=True)

table.set_border_style("double") \
    .set_alignment("right") \
    .display()

# ============================================================================
# Beispiel 5: Filterung - Nur verfügbare Produkte
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 5: Filterung - Nur verfügbare Produkte")
print("=" * 80)
print()

all_products = [
    ("Laptop", 999.99, "Verfügbar", 5),
    ("Maus", 29.99, "Wenig", 2),
    ("Monitor", 299.99, "Ausverkauft", 0),
    ("Tastatur", 79.99, "Verfügbar", 10),
    ("Webcam", 89.99, "Wenig", 1),
]

table = create(["Produkt", "Preis", "Status", "Lager"])

for product in all_products:
    table.add_row(*product)

# Nur verfügbare Produkte anzeigen
table.filter(lambda row: row[2] == "Verfügbar") \
    .set_colors(True) \
    .color_row(0, "green") \
    .display()

# ============================================================================
# Beispiel 6: Pagination für große Datensätze
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 6: Pagination für große Datensätze")
print("=" * 80)
print()

# Große Datenmenge erstellen
table = create(["ID", "Name", "Wert", "Kategorie"])

categories = ["A", "B", "C"]
for i in range(1, 26):
    category = categories[i % 3]
    table.add_row(i, f"Item {i}", i * 10, category)

print("Seite 1 (10 Einträge pro Seite):")
table.page(10).display()

print("\nSeite 2:")
table.next_page().display()

print("\nSeite 3:")
table.next_page().display()

# ============================================================================
# Beispiel 7: Log-Analyse mit Farben
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 7: Log-Analyse mit Farben")
print("=" * 80)
print()

logs = [
    ("2024-01-15 10:30", "INFO", "User login", "user123"),
    ("2024-01-15 10:35", "WARN", "Slow query", "db1"),
    ("2024-01-15 10:40", "ERROR", "Connection failed", "api"),
    ("2024-01-15 10:45", "INFO", "User logout", "user123"),
    ("2024-01-15 10:50", "INFO", "Cache updated", "cache"),
    ("2024-01-15 10:55", "ERROR", "Timeout", "api"),
]

table = create(["Zeit", "Level", "Nachricht", "Quelle"]) \
    .set_colors(True) \
    .set_border_style("minimal")

for i, log in enumerate(logs):
    table.add_row(*log)
    # Level-basierte Farben
    level = log[1]
    if level == "INFO":
        table.color_row(i, "cyan")
    elif level == "WARN":
        table.color_row(i, "yellow")
    elif level == "ERROR":
        table.color_row(i, "red")

table.display()

# ============================================================================
# Beispiel 8: Team-Leistungsübersicht
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 8: Team-Leistungsübersicht")
print("=" * 80)
print()

team_data = [
    ("Max", "Entwicklung", 45, 38, 84.4),
    ("Anna", "Design", 42, 40, 95.2),
    ("Peter", "Entwicklung", 40, 35, 87.5),
    ("Lisa", "Marketing", 38, 36, 94.7),
    ("Tom", "Entwicklung", 35, 30, 85.7),
]

table = create(["Name", "Abteilung", "Punkte", "Tore", "Quote %"]) \
    .set_border_style("rounded") \
    .set_colors(True) \
    .set_theme("colorful") \
    .set_alignment("center")

for i, member in enumerate(team_data):
    table.add_row(*member)
    # Top-Performer grün färben
    if member[4] > 90:
        table.color_row(i, "green")
    elif member[4] < 85:
        table.color_row(i, "yellow")

# Nach Quote sortieren
table.sort(4, reverse=True)

table.display()

# ============================================================================
# Beispiel 9: Budget-Übersicht
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 9: Budget-Übersicht")
print("=" * 80)
print()

budget_items = [
    ("Marketing", 5000, 4500, -500),
    ("Entwicklung", 15000, 12000, -3000),
    ("Support", 3000, 3200, 200),
    ("Infrastruktur", 8000, 7500, -500),
]

table = create(["Kategorie", "Budget", "Ist", "Differenz"]) \
    .set_border_style("double") \
    .set_colors(True)

for i, item in enumerate(budget_items):
    table.add_row(*item)
    # Positive/negative Differenz färben
    diff = item[3]
    if diff < 0:
        table.color_row(i, "red")
    elif diff > 0:
        table.color_row(i, "green")

# Gesamtwerte
total_budget = sum(item[1] for item in budget_items)
total_actual = sum(item[2] for item in budget_items)
total_diff = sum(item[3] for item in budget_items)

table.set_footer("Gesamt", total_budget, total_actual, total_diff) \
    .set_alignment("right") \
    .display()

# ============================================================================
# Beispiel 10: Kombination aller Features
# ============================================================================
print("\n" + "=" * 80)
print("BEISPIEL 10: Kombination aller Features")
print("=" * 80)
print()

# Komplexe Datenstruktur
complex_data = [
    ("Projekt A", "Aktiv", 85, 120000, "Hoch"),
    ("Projekt B", "Pausiert", 45, 80000, "Mittel"),
    ("Projekt C", "Aktiv", 95, 150000, "Hoch"),
    ("Projekt D", "Abgeschlossen", 100, 200000, "Niedrig"),
    ("Projekt E", "Aktiv", 60, 95000, "Mittel"),
]

table = create(["Projekt", "Status", "Fortschritt %", "Budget", "Priorität"]) \
    .set_border_style("rounded") \
    .set_colors(True) \
    .set_theme("colorful") \
    .set_alignment("center")

for i, row in enumerate(complex_data):
    table.add_row(*row)
    
    # Mehrfache Farb-Logik
    status = row[1]
    progress = row[2]
    priority = row[4]
    
    if status == "Aktiv" and progress > 80:
        table.color_row(i, "green")
    elif status == "Pausiert":
        table.color_row(i, "yellow")
    elif status == "Abgeschlossen":
        table.color_row(i, "cyan")
    
    # Spezielle Zelle färben
    if priority == "Hoch":
        table.color_cell(i, 4, "bold red")

# Filter: Nur aktive Projekte
table.filter(lambda row: row[1] == "Aktiv")

# Sortierung: Nach Fortschritt
table.sort(2, reverse=True)

table.display()

print("\n" + "=" * 80)
print("FERTIG! Alle Beispiele wurden gezeigt.")
print("=" * 80)
print("\n💡 Tipp: Siehe docs/TUTORIAL.md für detaillierte Anleitungen!")
print("📚 Siehe docs/API.md für vollständige API-Referenz!")
print("✨ Siehe docs/BEST_PRACTICES.md für Best Practices!")


