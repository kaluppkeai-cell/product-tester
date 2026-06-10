# /product-test

Starte einen Persona-basierten Produkttest.

## Syntax
/product-test --url URL --persona PERSONA --mode MODE [--phase PHASE] [--competitors] [--output DIR]

## Parameter
- --url (Pflicht): URL der zu testenden Anwendung
- --persona: rookie | intermediate | expert | all (Default: all)
- --mode: spec-validation | explorativ | phase-test (Default: spec-validation)
- --phase: I | II | III | IV (nur bei mode=phase-test)
- --competitors: Wenn gesetzt, wird vor dem Test eine Konkurrenz-Recherche durchgefuehrt
- --output: Ausgabe-Verzeichnis fuer Reports (Default: reports/)

## Beispiele
/product-test --url http://localhost:8080 --persona rookie --mode phase-test --phase I
/product-test --url https://app.example.com --persona all --mode spec-validation --competitors
