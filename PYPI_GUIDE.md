# PyPI Veröffentlichung - GridForge

## Schnellstart

### 1. Voraussetzungen

**PyPI Account erstellen:**
- Gehe zu https://pypi.org/account/register/
- Erstelle einen Account
- Notiere Username und Passwort (oder erstelle ein API Token)

**Tools installieren:**
```bash
pip3 install twine build
```

### 2. Package bauen und hochladen

**Automatisch (empfohlen):**
```bash
cd "/Users/christian/N8N Context Test/Python lol"
chmod +x publish.sh
./publish.sh
```

Das Script führt dich durch den gesamten Prozess!

**Manuell:**

```bash
cd "/Users/christian/N8N Context Test/Python lol"

# 1. Alte Builds entfernen
rm -rf dist/ build/ *.egg-info gridforge.egg-info

# 2. Package bauen
python3 -m build

# 3. Auf PyPI hochladen
python3 -m twine upload dist/*
```

Du wirst nach deinen PyPI-Credentials gefragt:
- **Username:** dein PyPI-Username
- **Password:** dein PyPI-Passwort oder API Token

### 3. Testen

Nach ein paar Minuten (manchmal bis zu 10 Minuten):

```bash
pip install gridforge
```

Dann kannst du es verwenden:

```python
from gridforge import grid

grid().columns("Name", "Alter") \
    .row("Max", 28) \
    .show()
```

## Wichtige Hinweise

1. **Version erhöhen:** Bei Updates die Version in `gridforge/__init__.py` erhöhen
2. **Tests:** Führe Tests aus: `pytest tests/`
3. **README:** Stelle sicher, dass README.md vollständig ist
4. **LICENSE:** Stelle sicher, dass LICENSE-Datei vorhanden ist

## Nach der Veröffentlichung

- ✅ Verfügbar unter: `pip install gridforge`
- 🌐 PyPI-Seite: `https://pypi.org/project/gridforge/`
- 📦 Installation funktioniert weltweit!

## TestPyPI (für Tests)

Falls du zuerst auf TestPyPI testen möchtest:

```bash
# Upload auf TestPyPI
python3 -m twine upload --repository testpypi dist/*

# Test-Installation
pip install --index-url https://test.pypi.org/simple/ gridforge
```

TestPyPI Account: https://test.pypi.org/account/register/

## Troubleshooting

**Fehler: "Package already exists"**
- Die Version existiert bereits auf PyPI
- Erhöhe die Version in `gridforge/__init__.py` und `setup.py`

**Fehler: "403 Forbidden"**
- Der Package-Name ist bereits vergeben
- GridForge sollte verfügbar sein, aber falls nicht, wähle einen anderen Namen

**Fehler: "pip command not found"**
- Verwende `pip3` statt `pip`
- Oder `python3 -m pip` statt `pip`

## Vollständige Anleitung

Siehe [PUBLISH.md](PUBLISH.md) für eine detaillierte Anleitung.

