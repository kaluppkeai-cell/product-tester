# Test-Modi

## Headless-Modus (Standard)
- Verwendet Playwright MCP fuer Browser-Automation
- Laeuft ohne sichtbaren Browser
- Ideal fuer CI/CD, Nacht-Runs, automatisierte Tests
- Voraussetzung: Playwright MCP konfiguriert
- Output: Markdown-Report + JSON-Ergebnisse

### Setup
1. Playwright MCP in .claude/settings.json konfigurieren
2. Spec-Datei bereitstellen
3. /product-test --url URL --persona PERSONA

## Desktop-Modus
- Verwendet Claude in Chrome oder Computer Use
- Browser ist sichtbar — CEO/Tester kann zuschauen
- Interaktiver: Persona fragt nach wenn unklar
- Ideal fuer Demos, manuelle Inspektion, Layout-Pruefung
- Output: Report + Playwright Trace (optional)

### Setup
1. Claude Code CLI mit Chrome-Extension oder Computer Use
2. Browser muss sichtbar laufen
3. /product-test --url URL --persona PERSONA --mode desktop

### Unterschiede Headless vs Desktop
| Aspekt | Headless | Desktop |
|--------|----------|--------|
| Browser sichtbar | Nein | Ja |
| Layout-Bugs erkennbar | Eingeschraenkt (Screenshots) | Ja |
| Automatisierbar | Ja (CI/CD) | Nein |
| Geschwindigkeit | Schnell | Langsamer |
| Interaktiv | Nein | Ja |
| Playwright Trace | Nein | Optional |
