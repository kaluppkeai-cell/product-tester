# Product Test Report: CoveLab Planer
**Persona:** Lena Weber (Rookie) | **Modus:** Phase-Test (Phase I) | **Datum:** 2026-06-10
**Status:** COMPLETE

---

## Tester-Profil: Lena Weber
- Hochzeitsplanerin, 28 Jahre, Berlin
- Erste Berührung mit digitalen Planungs-Tools
- Erwartet: intuitiv, wenige Klicks, klar beschriftete Aktionen

---

## Schritt 2: Startseite

**URL:** http://127.0.0.1:8080/ | **Titel:** "Home — Cockpit"

**Sichtbare Elemente:**
- Header: "Planer"-Logo (Link /), "+ Neu"-Button, Sprachschalter DE/EN
- Schnellaktionen: Neues Projekt, Neuer Kontakt, Import, Zeiterfassung
- Datei-Drop-Zone: "Dateien hierher ziehen"
- Dashboard-Kacheln: "3 Überfällige Aufgaben", "3 Aktive Projekte"
- Projektliste: Hochzeit Mueller, Hochzeit Mueller Test, Urlaub Malediven (43 offen)
- Floating AI-Chat-Button (unten rechts)
- AI-Chat-Panel bereits im DOM sichtbar (mit Textfeld und Senden-Button)

**Persona-Eindruck (Lena):** Dashboard ist übersichtlich. Die Schnellaktionen sind klar benannt. Die Zahl der überfälligen Aufgaben ist sofort sichtbar – leicht einschüchternd für einen Rookie, aber informativ.

**Ergebnis:** PASS — Startseite lädt, alle Kernelemente vorhanden.

---

## Schritt 3: Navigation

**Menüpunkte (Sidebar):** Home, Projekte, Posteingang, Einstellungen → **4 Punkte** (Spec: max 4) ✅

**Struktur:**
| # | Label | URL |
|---|-------|-----|
| 1 | Home | / |
| 2 | Projekte | /uebersicht |
| 3 | Posteingang | /eingang |
| 4 | Einstellungen | /einstellungen |

**Ergebnis:** PASS — Navigation erfüllt Spec (max 4 Punkte).

---

## Schritt 4: Neues Projekt

**URL:** http://127.0.0.1:8080/projekt/neu | **Titel:** "Neues Projekt — Cockpit"

**Formular-Felder:**
| Feld | Pflicht | Beschreibung |
|------|---------|--------------|
| Projektname | ✅ Ja | Freitext, Placeholder: "z.B. Website-Relaunch..." |
| Beschreibung | Nein | Textarea mit konkreten Beispielen im Placeholder |
| Projekt-E-Mail | Nein | Optional, für automatische Mail-Zuordnung |

**Aktion:** "Aufnahme-Gespräch starten ▶" (Button), "Abbrechen" (Link zurück /)

**Eingabe-Test:** "Hochzeit Mueller" erfolgreich in Projektname-Feld eingetragen ✅

**Beschreibung-Hilfetext:** "Mindestens 20 Wörter und 2 Sätze — sonst fragen wir nach. Was soll am Ende fertig sein? Bis wann?"

**Persona-Eindruck (Lena):** Placeholder-Beispiele im Beschreibungsfeld sind sehr hilfreich für Rookies — zeigt konkret was erwartet wird. Der Knopf "Aufnahme-Gespräch starten ▶" klingt professionell, aber unklar was danach passiert. Ein "Weiter"-Tooltip wäre hilfreich.

**Ergebnis:** PASS — Formular lädt korrekt, Felder reagieren auf Eingaben.

---

## Schritt 5: AI-Chat

**Fundort:** Floating Button "AI Chat" (unten rechts, seitenübergreifend sichtbar)

**Verhalten:**
- Button auf Startseite und auf /projekt/neu sichtbar ✅
- Nach Klick: Chat-Panel öffnet sich, Eingabefeld `Nachricht eingeben...` wird aktiv (fokussiert) ✅
- Panel enthält: Header "AI Assistent", Schließen-Button "✕", Texteingabefeld, Senden-Button
- Panel ist global — persistiert über Seiten-Navigation hinweg

**Auffälligkeit:** Das Chat-Panel-HTML ist beim Seitenlade bereits im DOM (nicht lazy-geladen). Toggle-Logik über CSS/JS. Kein Fehler beobachtet.

**Persona-Eindruck (Lena):** Das schwebende Icon ist leicht zu finden. "AI Assistent" als Titel ist klar. Kein Onboarding-Hinweis was der Chat kann — für Rookies wäre ein Begrüßungstext ("Wie kann ich helfen?") hilfreich.

**Ergebnis:** PASS — AI-Chat-Button vorhanden, Panel öffnet sich, Eingabe möglich.

---

## Schritt 6: Kontakte

**URL getestet:** /kontakt/neu (Formular) und /kontakte (Liste)

**Formular /kontakt/neu:**
| Feld | Typ |
|------|-----|
| Vorname | Textbox |
| Nachname | Textbox |
| Email | Textbox |
| Telefon | Textbox |
| Mobil | Textbox |
| Firma | Textbox |
| Rolle | Combobox (Auftraggeber / Zulieferer / Partner / Intern / Sonstige) |
| Tags | Textbox (kommasepariert) |
| Adresse | Textbox |
| Notizen | Textbox |
| → Button | "Kontakt speichern" |

**Liste /kontakte:**
- Heading: "Kontakte", "+ Neuer Kontakt"-Link
- Suchfeld: "Suche nach Name, Email, Firma..."
- Empty-State: "Keine Kontakte — Erstelle deinen ersten Kontakt oder scanne Emails." + CTA-Link ✅

**⚠ Auffälligkeit (Befund #1):** Kein direkter "Kontakte"-Link in der Sidebar-Navigation.  
Lena findet Kontakte nur über:  
a) Dashboard-Kachel "Neuer Kontakt" → /kontakt/neu (neuer Kontakt, nicht Liste)  
b) Direkte URL /kontakte  
c) "← Zurück"-Link im Formular  
→ **Kontaktliste ist von Sidebar aus nicht direkt erreichbar** — Rookie-Problem.

**Persona-Eindruck (Lena):** Das Formular ist vollständig und strukturiert. Aber ich würde "Kontakte" in der Seitenleiste erwarten wie in jedem CRM. Die Dashboard-Kachel öffnet ein Formular, nicht die Liste — das ist verwirrend.

**Ergebnis:** PARTIAL — Formular funktioniert, aber Navigation zur Kontaktliste fehlt in Sidebar.

---

## Zusammenfassung

**Datum:** 2026-06-10 | **Tester:** AI (Playwright-Simulation) | **Persona:** Lena Weber (Rookie)

### Gesamt-Bewertung: PARTIAL PASS (4/5 Tests bestanden)

| Schritt | Feature | Ergebnis | Anmerkung |
|---------|---------|----------|-----------|
| 2 | Startseite | ✅ PASS | Übersichtlich, alle Kernelemente vorhanden |
| 3 | Navigation max 4 | ✅ PASS | Exakt 4 Punkte (Home, Projekte, Posteingang, Einstellungen) |
| 4 | Neues Projekt | ✅ PASS | Formular vollständig, Eingabe funktioniert |
| 5 | AI Chat | ✅ PASS | Floating Button vorhanden, Panel öffnet, Eingabe aktiv |
| 6 | Kontakte | ⚠ PARTIAL | Formular OK, aber Kontaktliste nicht in Sidebar |

### Top-5-Verbesserungen (Rookie-Perspektive Lena)

1. **Kontakte in Sidebar** — `/kontakte` fehlt als Navigationspunkt. Ein Rookie sucht das in der Seitenleiste (Befund #1, hoch).
2. **AI-Chat Begrüßungstext** — Kein Hinweis was der Chat kann ("Wie kann ich helfen?" oder Vorschläge). Rookie weiß nicht was tippen.
3. **"Aufnahme-Gespräch starten" erklären** — Der Button-Text ist ungewöhnlich. Tooltip oder Kurzbeschreibung was danach kommt würde Vertrauen aufbauen.
4. **Dashboard-Kachel "Neuer Kontakt" → Kontaktliste** — Kachel sollte zur Liste /kontakte führen, nicht direkt zum Formular. Lena will erst sehen ob der Kontakt schon existiert.
5. **Überfällige Aufgaben Kachel** — "3 Überfällige Aufgaben" in Rot/Orange prominent auf dem Dashboard könnte Rookies beim ersten Login einschüchtern. Soft-Onboarding-Hinweis wäre besser.

### Persona-Gesamtfeedback Lena

> "Die App sieht aufgeräumt aus und ich finde mich schnell zurecht. Das Projekt anlegen war einfach. Aber wo sind meine Kontakte? Der Seitenleiste fehlt ein Punkt. Und der AI-Chat — toll! Aber ich weiß nicht was ich ihn fragen soll."
