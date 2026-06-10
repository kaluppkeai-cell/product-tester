# /phase-test

Teste eine bestimmte Phase der Produktspezifikation.

## Syntax
/phase-test --phase PHASE --spec PFAD --url URL [--persona PERSONA]

## Parameter
- --phase (Pflicht): I | II | III | IV
- --spec (Pflicht): Pfad zur Spezifikation
- --url (Pflicht): URL der Anwendung
- --persona: rookie | intermediate | expert | all (Default: all)

## Beispiel
/phase-test --phase I --spec specs/requirements.json --url http://localhost:8080 --persona rookie
