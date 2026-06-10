---
name: product-tester
description: >
  Use this skill when the user wants to test a software product with
  simulated user personas against a product specification. Triggers on:
  product test, persona test, spec validation, phase test, usability test,
  UX review, user simulation, spec check, acceptance test.
  Supports headless (Playwright) and desktop (Chrome) modes.
  Three experience levels: Rookie, Intermediate, Expert.
---

# Product Tester Skill

Persona-basiertes Produkt-Testing gegen eine Produkt-Spezifikation.

## Quick Start

1. Spec bereitstellen (Markdown mit Pflicht-Funktionen)
2. Modus waehlen: spec-validation | explorativ | phase-test
3. Persona(s) waehlen: rookie | intermediate | expert | all
4. URL der zu testenden App angeben

## Modi

### Modus A: Spec-Validation (Kern)
Liest die Produkt-Spec, extrahiert testbare Anforderungen, navigiert die App per Playwright, prueft jede Anforderung. Output: Spec-Compliance-Report mit bestanden/nicht bestanden/teilweise.

### Modus B: Explorative Nutzung
Persona durchlaeuft eine Szenario-Sequenz (Tag 1-28). Output: Nutzungstagebuch mit Frustrationen, Lob, Verbesserungsvorschlaegen.

### Modus C: Phasen-Test
Testet NUR die Features einer bestimmten Phase aus der Spec. Output: Phasen-Abnahme-Report.

## Persona-System

Drei Erfahrungsstufen mit unterschiedlichem Testverhalten:
- **Rookie** (personas/rookie_default.md): Klickt langsam, liest alles, verwirrt bei Fachbegriffen
- **Intermediate** (personas/intermediate_default.md): Kennt Projekttools, erwartet Standards
- **Expert** (personas/expert_default.md): Testet Edge Cases, sucht Fehler, prueft Datenintegritaet

Custom-Personas: personas/_template.md kopieren und anpassen.

## Ablauf

1. Spec laden und Anforderungen extrahieren (specs/ oder uebergeben)
2. Persona laden (personas/)
3. Szenario laden (scenarios/ oder automatisch)
4. Optional: Konkurrenz-Recherche (Web-Suche)
5. Browser oeffnen (Playwright headless oder Chrome Desktop)
6. Tests ausfuehren, Screenshots bei Findings
7. Report generieren (reports/)

## Companion-Files

- personas/*.md — Persona-Definitionen
- scenarios/*.md — Szenario-Sequenzen
- specs/ — Produkt-Spezifikationen
- scripts/ — Hilfs-Skripte
- reports/ — Test-Reports (Output)
- commands/ — Slash-Command-Definitionen
- docs/ — Dokumentation
