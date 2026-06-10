# Product Test Report: CoveLab Planer
**Persona:** Marco Hoffmann (Intermediate) | **Datum:** 2026-06-10
## Ergebnisse

### Schritt 2: Startseite (Home)
**URL:** http://127.0.0.1:8080/  
**Seitenname:** Home — Cockpit

**Was Marco sieht:**
- Header: "Planer"-Logo + "+ Neu"-Button + DE/EN-Sprachumschalter
- Linke Sidebar-Navigation: 4 Punkte — Home, Projekte, Posteingang, Einstellungen
- Quick-Actions: Neues Projekt, Neuer Kontakt, Import, Zeiterfassung
- Dashboard-Kacheln: "3 Überfällige Aufgaben", "6 Aktive Projekte"
- Projektliste: 6 Projekte (3x Hochzeit Mueller, Urlaub Malediven, 2x Website-Relaunch)
- Drop-Zone: "Dateien hierher ziehen"
- AI Chat-Button unten rechts (bereits geöffnet: "AI Assistent"-Panel)

**Navigations-Zählung:** 4 Sidebar-Punkte + 1 Header-Button "+Neu" = 5 primäre Navigation-Elemente

**Befund:** PASS — Startseite lädt vollständig. Übersicht klar strukturiert. 1 Console-Error vorhanden (zu untersuchen).


### Schritt 3: Neues Projekt
**URL:** http://127.0.0.1:8080/projekt/neu  
**Seitenname:** Neues Projekt — Cockpit

**Was Marco sieht:**
- Zurück-Link: "← Dashboard"
- Heading: "Neues Projekt anlegen"
- Formular:
  - Pflichtfeld "Projektname *" (Fokus automatisch gesetzt, Placeholder: "z.B. Website-Relaunch, Kundenprojekt Muster GmbH ...")
  - "Beschreibung" — Textarea mit sehr detailliertem Placeholder (3 Beispiele: Haus, Website, Garten)
  - Hinweis: "Mindestens 20 Wörter und 2 Sätze — sonst fragen wir nach."
  - "Projekt-E-Mail (optional)" mit Erklärungstext für Auto-Zuordnung
- Buttons: "Aufnahme-Gespräch starten ▶" + "Abbrechen"
- AI Chat-Fenster bleibt persistent (auch auf dieser Seite sichtbar)

**Marco-Perspektive (vs. Trello):**
- Trello: Board anlegen = nur Name eingeben, fertig. Hier: mehr Kontext gefordert
- Der strukturierte Placeholder mit Beispielen ist sehr hilfreich — keine Raterei
- "Aufnahme-Gespräch starten" ist ungewohnt, aber spannend (AI-gestützt?)
- Mindest-Wort-Anforderung könnte frustrieren bei schnellem Erstellen

**Befund:** PASS — Formular vollständig, klare UX. "Aufnahme-Gespräch"-Konzept differenziert sich positiv von Trello.


### Schritt 4: Chat-Icon / AI Assistent
**Ausgangszustand:** Chat-Panel war bereits geöffnet beim Seitenaufruf (persistent global)  
**Aktion:** Klick auf "AI Chat"-Button  
**Ergebnis:** Textfeld im Panel erhält Fokus ([active]) — Panel bleibt geöffnet

**Was Marco sieht:**
- AI Chat-Button unten rechts (floating)
- Panel zeigt: "AI Assistent" als Titel + ✕-Schließen-Button
- Eingabefeld "Nachricht eingeben..." + Sende-Button
- Panel ist auf allen Seiten persistent sichtbar

**Marco-Perspektive:**
- Der AI-Chat ist immer erreichbar — gut für kontextabhängige Hilfe
- Der Button-Name "AI Chat" ist klar verständlich
- Vergleich Trello: kein eingebauter AI-Assistent — das ist ein klares Differenzierungsmerkmal
- Chat scheint keine Kontext-Nachrichten anzuzeigen (leeres Panel) — unklar ob er weiß, auf welcher Seite man ist

**Befund:** PASS — AI Chat erreichbar und persistent. Leeres Panel ohne Willkommens-Nachricht ist minimal, wirkt etwas kahl.


### Schritt 5: Kontakte
**URL:** http://127.0.0.1:8080/kontakte  
**Seitenname:** Kontakte — Cockpit

**Weg zur Seite:**
- Kontakte erscheint NICHT in der Sidebar-Navigation
- Erreichbar via: Home-Quick-Action "Neuer Kontakt" → /kontakt/neu → "← Zurück" → /kontakte
- Oder direkt via URL /kontakte

**Kontakt-Formular (/kontakt/neu) — Felder:**
- Vorname, Nachname, Email, Telefon, Mobil, Firma
- Rolle (Dropdown): Auftraggeber, Zulieferer, Partner, Intern, Sonstige
- Tags (kommasepariert), Adresse, Notizen
- Button: "Kontakt speichern"

**Kontakte-Liste (/kontakte):**
- Heading: "Kontakte" + "+ Neuer Kontakt"-Button
- Suchfeld: "Suche nach Name, Email, Firma..."
- Empty State: "Keine Kontakte" / "Erstelle deinen ersten Kontakt oder scanne Emails."
- Call-to-Action: "+ Neuer Kontakt"

**Marco-Perspektive:**
- KRITISCH: Kontakte nicht in der Haupt-Navigation! Trello-Nutzer findet Kontakte nicht intuitiv
- Das Rollen-Dropdown ist professionell und nützlich für Freelancer/Designer
- Leerer Zustand mit Hinweis "scanne Emails" deutet auf Email-Import-Feature hin — gut kommuniziert
- Tags-Feld entspricht Trello-Labels — Marco wird das verstehen

**Befund:** PARTIAL — Funktionsumfang gut, aber Navigation-Auffindbarkeit ist Problem. Kontakte fehlen in Sidebar.


---

## Zusammenfassung

| Schritt | Bereich | Status |
|---------|---------|--------|
| Startseite laden | Home / Dashboard | PASS |
| Neues Projekt | /projekt/neu | PASS |
| AI Chat | Floating Panel | PASS |
| Kontakte | /kontakte | PARTIAL |

**Gesamt: PASS mit Einschränkungen**

---

## Marco's Feedback (Intermediate, Designer, Trello-Kenntnis)

**Positiv:**
- "Das Dashboard ist sofort verständlich — ich sehe direkt was brennt (3 überfällige Aufgaben)"
- "Das Aufnahme-Gespräch für neue Projekte ist interessant, sowas hat Trello nicht"
- "Der AI-Assistent ist immer da — ich könnte damit live Fragen stellen"
- "Die Beispiel-Texte im Beschreibungsfeld helfen wirklich, ich weiß was ich eingeben soll"

**Negativ / Verwirrend:**
- "Wo sind die Kontakte? Ich sehe sie nicht in der Navigation links"
- "Der AI-Chat startet leer — kein 'Hallo' oder Hinweis, was ich fragen kann"
- "Der '+ Neu'-Button oben öffnet immer ein Projekt, aber ich will manchmal auch einen Kontakt"
- "1 Console-Error beim Laden — ob das was kaputt macht?"

---

## Top-3-Verbesserungen

1. **Kontakte in die Sidebar-Navigation** — aktuell nicht direkt erreichbar, nur über Umwege. Ein "Kontakte"-Eintrag in der linken Nav würde Marco sofort navigieren können (Trello: jede Liste ist direkt sichtbar).

2. **AI-Chat mit Willkommens-Nachricht / Kontext-Awareness** — Ein "Ich sehe du bist auf 'Neues Projekt' — soll ich helfen?" würde den Mehrwert sofort zeigen. Leeres Panel ist verschenkte Chance.

3. **"+ Neu"-Button erweitern** — Aktuell nur Projekt anlegen. Ein Dropdown (Projekt / Kontakt / Aufgabe) würde den globalen CTA deutlich mächtiger machen ohne Navigation-Aufwand.

---

*Tester: Playwright-Automatisiert | Session: 2026-06-10 | Persona: Marco Hoffmann (Intermediate, 34, Designer)*
