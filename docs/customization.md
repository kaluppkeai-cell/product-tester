# Anpassung und Erweiterung

## Eigene Personas erstellen
1. Kopiere personas/_template.md
2. Fulle die Felder aus (Name, Alter, Beruf, Tech-Level, Geraet, Motivation)
3. Definiere Testverhalten (wie navigiert die Person?)
4. Erstelle ein Test-Projekt (was wuerde diese Person anlegen?)
5. Speichere als personas/meinepersona.md
6. Nutze mit: /product-test --persona meinepersona

## Eigene Szenarien erstellen
1. Kopiere scenarios/_template.md
2. Definiere Schritte mit Pruefpunkten
3. Jeder Schritt hat: Aktion, Pruefung, Screenshot-Anweisung
4. Speichere unter scenarios/

## Eigene Spec verwenden
1. Schreibe Produktspezifikation als Markdown
2. Strukturiere mit nummerierten Anforderungen
3. Nutze /spec-check um Requirements zu extrahieren
4. Die extrahierte requirements.json wird fuer Tests verwendet

## CI/CD Integration
- Product-Tests koennen als Claude Code Task in CI/CD-Pipelines laufen
- Beispiel GitHub Action:
  1. Spec auschecken
  2. App starten (Docker Compose)
  3. claude -p 'product-test --url http://localhost:8080 --mode spec-validation'
  4. Report als Artefakt hochladen
