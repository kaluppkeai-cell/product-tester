# KONZEPT: CoveLab Product Tester — Persona-Based Product Testing Skill

**Status:** FREIGEGEBEN (CEO, 2026-06-10)
**Datum:** 2026-06-09
**Autor:** CTO-Chat auf Basis von Web-Recherche (CTO) + Team-Report (recherche-Agent)
**Ziel:** Marktfähiger, GitHub-publizierbarer Claude Code Skill für Persona-basiertes Produkt-Testing
**CEO-Freigabe:** Konzept 1:1 übernommen, keine Änderungen.

---

## 1. VISION

Ein Claude Code Skill der Software-Produkte mit simulierten Nutzer-Personas testet — nicht nur die Oberfläche, sondern die gesamte Funktionalität gegen eine Produkt-Spezifikation. Tester mit unterschiedlichen Erfahrungsniveaus (Rookie, Intermediate, Expert) simulieren wochenlange Nutzung, erstellen eigene Projekte, prüfen jeden Link und jede Funktion, und liefern strukturiertes Feedback mit Verbesserungsvorschlägen.

**Kern-USP (Marktlücke — Team-Recherche bestätigt):**
Bestehende Tools testen entweder UX-Oberfläche (ncklrs/claude-chrome-user-testing, PersonaIQ, Jenova) oder machen Marktforschung mit Personas (claude-persona, Synthetic Users, TinyTroupe). KEINER testet ein Produkt gegen seine eigene Spezifikation mit unterschiedlichen Erfahrungsniveaus. Funktionale Qualitätssicherung gegen eine dokumentierte Spec ist ein blinder Fleck im gesamten Markt (Quelle: Team-Recherche recherche_A_repos_markt.md).

**Fünf Alleinstellungsmerkmale (aus Markt-Gap-Analyse):**
1. **Spec-as-Input:** Strukturiertes Spezifikations-Dokument als Referenz für den Testing-Agent
2. **Erfahrungslevel-gesteuerte Testpfade:** Rookie testet Haupt-Flows, Expert testet Edge-Cases
3. **Spec-Coverage-Report:** % der Spec-Items gefunden/nicht gefunden pro Persona-Level
4. **Delta UX-Erwartung vs. Spec:** Persona erwartet X laut Spec, findet Y im Browser = Finding
5. **Regression gegen Spec:** Bei Code-Änderungen Spec-Items per Persona re-validieren (CI/CD)

---

## 2. WAS DER SKILL KANN

### 2.1 Drei Test-Modi

**Modus A: Spec-Validation (Kern-Feature)**
- Liest die Produkt-Spezifikation (z.B. KONZEPT_PLANER_GESAMT.md)
- Extrahiert daraus testbare Anforderungen (z.B. "PDF-Ticket muss per Klick abrufbar sein")
- Persona navigiert die App und prüft jede Anforderung
- Ergebnis: Spec-Compliance-Report (bestanden/nicht bestanden/teilweise je Anforderung)

**Modus B: Explorative Nutzung (Simulierte Wochen)**
- Persona "lebt" mit dem Produkt über eine Szenario-Sequenz
- Tag 1: Onboarding, erstes Projekt anlegen
- Tag 3: Erste Daten importieren (Mail-Scan, CSV)
- Tag 7: Aufgaben bearbeiten, Status ändern, Dokumente hochladen
- Tag 14: Reporting prüfen, exportieren, Projekte archivieren
- Tag 28: Edge Cases (viele Projekte, große Dateien, gleichzeitige Aktionen)
- Ergebnis: Nutzungstagebuch mit Frustrationen, Lob, Verbesserungsvorschlägen

**Modus C: Phasen-Test (Gezielt)**
- CEO sagt: "Phase 1 ist fertig, teste Phase 1"
- Skill liest die Phase-Definition aus der Spec
- Testet NUR die Features dieser Phase
- Ergebnis: Phasen-Abnahme-Report

### 2.2 Persona-System

**Drei Erfahrungsstufen:**

| Level | Name | Verhalten | Erwartung |
|-------|------|-----------|-----------|
| Rookie | "Lena, 52, Floristin" | Klickt langsam, liest alles, verwirrt bei Fachbegriffen, braucht Tooltips | "Ich will einfach nur meine Bestellungen organisieren" |
| Intermediate | "Marco, 34, Freelance-Designer" | Kennt Projekttools (Trello, Notion), erwartet Drag&Drop, Keyboard-Shortcuts | "Das muss schneller gehen als Trello" |
| Expert | "Sarah, 41, IT-Projektleiterin" | Testet Edge Cases, sucht API-Fehler, prüft Datenintegrität, erwartet Export | "Wo ist der Bulk-Import? Warum kein ICS-Sync?" |

**Zusätzliche Dimensionen (optional aktivierbar):**
- Mobilnutzer (375px Viewport, Touch-only)
- Internationaler Nutzer (RTL, andere Locale)
- Accessibility (Screen-Reader, Keyboard-only)
- Schlechte Verbindung (Slow-3G Throttling)

### 2.3 Persona-Verhalten (was sie ANDERS macht als E2E-Tests)

Jede Persona hat ein eigenes Verhaltensprofil das sich fundamental von E2E-Tests unterscheidet:

- **Rookies** übersehen Menüpunkte, klicken auf das Falsche, brechen Wizards ab, lesen Fehlermeldungen nicht
- **Intermediates** vergleichen mit Konkurrenz-Produkten, erwarten Features die "alle haben", sind ungeduldig bei mehr als 3 Klicks
- **Experts** provozieren Fehler (leere Felder, Sonderzeichen, schnelle Doppelklicks), prüfen Datenintegrität nach Aktionen
- Jede Persona recherchiert vorher 3-5 Konkurrenten und bewertet relativ (Web-Suche)
- Jede Persona hat ein eigenes Test-Projekt (z.B. Rookie: "Hochzeit planen", Expert: "Software-Launch")

---

## 3. TECHNISCHE ARCHITEKTUR

### 3.1 Dual-Mode

**Headless-Modus (VPS/CI):**
- Playwright MCP für Browser-Automation
- Läuft ohne sichtbaren Browser
- Automatisierbar (Nacht-Runs, CI/CD)
- Output: JSON-Report + Screenshots

**Desktop-Modus (Claude Code + Chrome):**
- Claude in Chrome / Computer Use / Playwright mit sichtbarem Browser
- CEO kann zuschauen
- Interaktiver (Persona fragt nach wenn unklar)
- Output: Report + Playwright Trace

### 3.2 Ordnerstruktur

```
product-tester/
├── SKILL.md                    # Haupt-Skill (Frontmatter + Anweisungen)
├── README.md                   # GitHub-Dokumentation (mit Demo-Screenshots)
├── LICENSE                     # MIT
├── CHANGELOG.md
├── .claude-plugin/
│   └── marketplace.json        # Plugin-Marketplace-Metadata
├── personas/
│   ├── rookie_default.md       # Lena (Floristin, 52)
│   ├── intermediate_default.md # Marco (Designer, 34)
│   ├── expert_default.md       # Sarah (IT-PL, 41)
│   ├── mobile_user.md          # Mobilnutzer-Overlay
│   ├── accessibility_user.md   # Barrierefreiheit-Overlay
│   └── _template.md            # Vorlage für eigene Personas
├── scenarios/
│   ├── onboarding.md           # Tag 1: Erstkontakt
│   ├── daily_usage.md          # Tag 3-7: Tägliche Nutzung
│   ├── advanced_usage.md       # Tag 14-28: Fortgeschrittene Nutzung
│   ├── stress_test.md          # Edge Cases + Last
│   └── _template.md            # Vorlage für eigene Szenarien
├── specs/
│   └── example_spec.md         # Beispiel-Produktspezifikation
├── scripts/
│   ├── extract_requirements.py # Spec → testbare Anforderungen (JSON)
│   └── generate_report.py      # Strukturierten Report erzeugen
├── reports/
│   └── .gitkeep                # Output-Verzeichnis
├── commands/
│   ├── test.md                 # /product-test [--url] [--persona] [--mode]
│   ├── spec-check.md           # /spec-check [--spec] [--url]
│   └── phase-test.md           # /phase-test [--phase] [--spec] [--url]
├── docs/
│   ├── personas.md
│   ├── commands.md
│   ├── modes.md
│   └── customization.md
└── demo/
    ├── demo_spec.md            # Beispiel-Spec (vereinfachter Projektplaner)
    └── demo_report.md          # Beispiel-Report (was rauskommt)
```

### 3.3 SKILL.md Kern

```yaml
---
name: product-tester
description: >
  Use this skill when the user wants to test a software product with
  simulated user personas. Triggers on: product test, persona test,
  spec validation, phase test, usability test, UX review, user simulation.
  Supports headless (Playwright) and desktop (Chrome) modes.
---
```

Body enthält (progressiv geladen, unter 5.000 Tokens):
1. Modus-Erkennung (welcher der 3 Modi?)
2. Persona-Laden (Companion-File aus personas/)
3. Szenario-Sequenz (Companion-File aus scenarios/)
4. Konkurrenz-Recherche (Web-Suche wenn verfügbar)
5. Report-Generierung (Template aus scripts/)

Detail-Anweisungen in den Companion-Files, nicht im SKILL.md selbst.

### 3.4 Report-Format

```markdown
# Product Test Report: [Produktname]
**Persona:** Lena (Rookie) | **Modus:** Spec-Validation | **Datum:** YYYY-MM-DD

## Zusammenfassung
- Getestete Anforderungen: 47
- Bestanden: 38 (81%)
- Nicht bestanden: 6 (13%)
- Teilweise: 3 (6%)

## Kritische Findings
1. [F-CRIT-001] PDF-Ticket nicht per Klick abrufbar (Spec: §1.2)
   - Erwartet: Klick auf Fährfahrt → PDF öffnet sich
   - Tatsächlich: Kein PDF-Icon sichtbar, nur Text
   - Empfehlung: PDF-Badge mit direktem Download-Link

## Persona-Feedback
"Ich konnte die Fähre finden, aber wo ist mein Ticket?
Bei Booking.com sehe ich sofort den Barcode." — Lena (Rookie)

## Verbesserungsvorschläge (Top 5)
1. PDF-Anhänge als Badges mit Preview anzeigen
2. Bezahlt-Status deutlicher hervorheben (grünes Häkchen)
3. Barcode-Quick-View ohne PDF öffnen zu müssen
4. Onboarding-Tooltip bei erstem Besuch
5. Leere Zustände mit CTA versehen

## Konkurrenz-Vergleich
| Feature | Unser Produkt | Booking.com | TripIt | Notion |
|---------|--------------|-------------|--------|--------|
| PDF-Tickets | ❌ | ✅ inline | ✅ | ❌ |
| Bezahlt-Status | ⚠️ nur Text | ✅ Badge | ✅ | ❌ |
```

---

## 4. DIFFERENZIERUNG

| Feature | Unser Skill | ncklrs/user-testing | claude-persona | playwright-skill |
|---------|------------|--------------------|--------------|--------------------|
| Spec-Validierung | ✅ Kern | ❌ | ❌ | ❌ |
| Erfahrungslevel | ✅ 3 Stufen | ❌ generational | ❌ | ❌ |
| Explorative Nutzung | ✅ Tag 1-28 | ⚠️ einzelne Tasks | ✅ Interviews | ❌ |
| Browser-Automation | ✅ Playwright | ✅ Chrome | ❌ | ✅ |
| Konkurrenz-Vergleich | ✅ auto | ❌ | ❌ | ❌ |
| Phasen-Tests | ✅ | ❌ | ❌ | ❌ |
| Dual-Mode | ✅ | ❌ nur Chrome | ❌ | ✅ nur headless |
| Eigene Personas | ✅ Template | ✅ | ✅ | ❌ |

---

## 5. PLANER ALS ERSTER EINSATZ

### Spec-Quelle
KONZEPT_PLANER_GESAMT.md (eingefroren, 16 Pflicht-Funktionen, 4 Phasen)

### Beispiel: Rookie testet Phase I

```
Persona: Lena (Rookie, Floristin, 52)
Phase: Phase I (UI-Reset + Chat + Kontakte)
Projekt: "Hochzeit Familie Müller, 15. August 2026"

Tag 1 — Onboarding:
  → App öffnen, Cockpit sehen, Projekt anlegen

Tag 3 — Erste Mails scannen:
  → Mail-Scan-Button finden, Zeitraum wählen, Ergebnisse prüfen

Tag 7 — Artefakte prüfen:
  → Klick auf "Fähre" → PDF abrufbar? Bezahlt-Status? Zeitstrahl?

Tag 14 — Aufgaben bearbeiten:
  → Erledigt-Toggle, Ausblenden, manuelle Aufgabe anlegen
```

---

## 6. GITHUB-VERÖFFENTLICHUNG

- **Repo:** `covelab/product-tester`
- **Lizenz:** MIT
- **Topics:** claude-code, product-testing, personas, playwright, spec-validation
- **Installation:** Plugin-Marketplace + npx + git clone
- **Listing-Ziel:** awesome-claude-skills, awesome-skill-md

**Qualitäts-Anforderungen:**
- README mit Demo-Screenshots oder GIF
- Vollständige docs/ Dokumentation
- 1 Demo-Projekt mit echtem Report-Output
- SKILL.md unter 5.000 Tokens (progressive disclosure)
- CHANGELOG, CONTRIBUTING, LICENSE

---

## 7. BAU-SEQUENZ

### Phase A: MVP (Kern-Skill)
1. Ordnerstruktur + SKILL.md anlegen
2. 3 Personas definieren (Rookie/Intermediate/Expert)
3. Spec-Extraktion (Markdown → testbare Anforderungen)
4. Basis-Report-Format
5. Headless-Test am Planer (Playwright)
6. **CEO-Gate: Demo zeigen**

### Phase B: Erweiterte Features
7. Szenario-Sequenzen (Tag 1-28)
8. Konkurrenz-Recherche (Web-Suche)
9. Desktop-Modus (Chrome/Computer Use)
10. Custom-Persona-Template
11. **CEO-Gate: Volltest am Planer**

### Phase C: GitHub-Ready
12. README + docs/
13. Demo-Projekt + Output
14. CHANGELOG, CONTRIBUTING, LICENSE, marketplace.json
15. **CEO-Gate: Veröffentlichung**

---

## 8. KOSTEN & EINSCHRÄNKUNGEN

**Kosten pro Test-Run:**
- Playwright: kostenlos (open source)
- Claude API (BYOK): ~$0.10-0.50 pro Persona je nach Tiefe
- Web-Suche (Konkurrenz): kostenlos (DuckDuckGo MCP)

**Ehrliche Einschränkungen:**
- Personas sind Prompt-Engineering, keine echten Menschen — Qualität = Persona-Definition
- "4 Wochen" = Szenario-Sequenz, nicht echte Zeitspanne
- Headless kann keine Layout-Bugs erkennen (Farbe, Abstand) — dafür Desktop-Modus oder Screenshots
- Spec-Validierung nur so gut wie die Spec — vage Specs = vage Tests
- Kein Ersatz für echte Nutzertests — ergänzende Schicht für schnelles Feedback

---

## 9. QUELLEN

- github.com/ncklrs/claude-chrome-user-testing — 25 Personas, Chrome-Plugin
- github.com/takechanman1228/claude-persona — Panel-Konzept, Concept-Testing
- github.com/lackeyjb/playwright-skill — Playwright als Claude-Skill
- github.com/storbeck/user_persona_tests — Playwright + Persona-Prompts
- github.com/ComposioHQ/awesome-claude-skills — Skill-Struktur-Standard
- playwright.dev/docs/test-agents — Planner/Generator/Healer Agents
- testriq.com — Persona-Based Testing Best Practices
- firecrawl.dev/blog/best-claude-code-skills — Skill Best Practices 2026
- dev.to/muhammad_moeed — Claude Code Skills Guide 2026

---

## NÄCHSTER SCHRITT

Konzept FREIGEGEBEN. Phase A (MVP) starten.
