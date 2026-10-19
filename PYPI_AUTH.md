# PyPI Authentifizierung - GridForge

## Problem: 403 Forbidden Error

Wenn du den Fehler `403 Forbidden - Invalid or non-existent authentication information` bekommst, liegt das an falschen Credentials.

## Lösung 1: API Token erstellen (Empfohlen)

### Schritt 1: API Token auf PyPI erstellen

1. Gehe zu: https://pypi.org/manage/account/#api-tokens
2. Klicke auf "Add API token"
3. Gib einen Namen ein (z.B. "GridForge Upload")
4. Wähle Scope: **Entire account** (für alle Projekte) oder **Specific project** (nur für gridforge)
5. Klicke auf "Add token"
6. **WICHTIG:** Kopiere das Token sofort! Es wird nur einmal angezeigt!

### Schritt 2: Token verwenden

Wenn du nach Credentials gefragt wirst:
- **Username:** `__token__` (mit zwei Unterstrichen!)
- **Password:** Das Token, das du kopiert hast (beginnt mit `pypi-`)

**Beispiel:**
```
Enter your username: __token__
Enter your password: pypi-AgEIcHlwaS5vcmcCJGY4Yz... (dein vollständiges Token)
```

## Lösung 2: Username/Password verwenden

Falls du kein API Token verwenden möchtest:

1. Gehe zu: https://pypi.org/account/login/
2. Logge dich ein
3. Wenn du nach Credentials gefragt wirst:
   - **Username:** Dein PyPI-Username
   - **Password:** Dein PyPI-Passwort

**WICHTIG:** Wenn du 2FA (Two-Factor Authentication) aktiviert hast, musst du ein API Token verwenden!

## Lösung 3: .pypirc Datei erstellen (Für wiederholte Uploads)

Erstelle eine Datei `~/.pypirc` in deinem Home-Verzeichnis:

```ini
[pypi]
username = __token__
password = pypi-AgEIcHlwaS5vcmcCJGY4Yz... (dein Token)

[testpypi]
username = __token__
password = pypi-AgEIcHlwaS5vcmcCJGY4Yz... (dein TestPyPI Token)
```

Dann kannst du einfach `twine upload` ausführen, ohne Credentials eingeben zu müssen.

**Sicherheit:** Stelle sicher, dass die Datei nur für dich lesbar ist:
```bash
chmod 600 ~/.pypirc
```

## Troubleshooting

### "Invalid or non-existent authentication information"
- ✅ Prüfe, ob das Token korrekt kopiert wurde (keine Leerzeichen!)
- ✅ Stelle sicher, dass du `__token__` als Username verwendest (mit zwei Unterstrichen!)
- ✅ Prüfe, ob das Token nicht abgelaufen ist
- ✅ Erstelle ein neues Token, falls nötig

### "403 Forbidden - The user 'USERNAME' isn't allowed to upload to project 'gridforge'"
- Der Package-Name `gridforge` ist bereits vergeben
- Du musst einen anderen Namen wählen oder den Besitzer kontaktieren

### "401 Unauthorized"
- Falsches Passwort oder Token
- Prüfe deine Credentials

## Nochmal versuchen

Nachdem du dein API Token erstellt hast:

```bash
cd "/Users/christian/N8N Context Test/Python lol"
python3 -m twine upload dist/*
```

Dann:
- Username: `__token__`
- Password: Dein API Token

