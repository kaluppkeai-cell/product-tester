# Product Test Report: CoveLab Planer
**Persona:** Lena Weber, 52, Floristin (Rookie) | **Modus:** Phase-Test (Phase I) | **Datum:** 2026-06-10

---

## Zusammenfassung
- Getestete Anforderungen: 6 (REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-011)
- Bestanden: 4 (67 %)
- Nicht bestanden: 0 (0 %)
- Teilweise: 2 (33 %)

---

## Ergebnisse pro Anforderung

### Navigation (Spec: max 4 Punkte, verständliche Labels)
- **Status:** PASS
- **Erwartet:** Maximal 4 Hauptnavigationspunkte, klare Beschriftung
- **Tatsächlich:** Genau 4 Punkte: Home, Projekte, Posteingang, Einstellungen
- **Bewertung:** Labels sind klar und für eine Nicht-IT-Nutzerin verständlich. Kein Tech-Jargon. Konsistent auf allen Seiten vorhanden.

---

### REQ-002: Projekt-Übersicht / Dashboard
- **Status:** PASS
- **Erwartet:** Dashboard mit offenen Aufgaben, Terminen, Handlungsbedarf, Projekt-Liste
- **Tatsächlich:** Lena sieht auf der Startseite:
  - Statistik-Kacheln: "3 Überfällige Aufgaben" und "2 Aktive Projekte" (klickbar, mit Zahl-Badge)
  - Schnellaktionen: Neues Projekt, Neuer Kontakt, Import, Zeiterfassung
  - Drag-and-Drop-Zone: "Dateien hierher ziehen"
  - Projektliste mit Namen und Status
- **Befund:** Die Übersicht-Seite (/uebersicht) zeigt alle Projekte mit Status-Badge (laeuft, entwurf) und Fortschritt (3/30 Aufgaben). Zwei Ansichten: Kacheln + Wochenansicht.
- **Hinweis:** Drag-and-Drop-Zone auf Dashboard ist ungewohnt prominent — könnte Lena verwirren ("Was kann ich da reinziehen?")

---

### REQ-003: AI-Chat-Assistent
- **Status:** PARTIAL
- **Erwartet:** Schwebender Chat-Button, Eingabefeld, AI-Antwort mit Streaming
- **Tatsächlich:**
  - Chat-FAB-Button unten rechts vorhanden (alle Seiten)
  - Chat-Panel öffnet sich mit Textfeld "Nachricht eingeben..."
  - Nachricht "Hallo, was kann ich hier machen?" wurde gesendet (User-Bubble erschien)
  - AI-Antwort: **"KI antwortet nicht — prüfe API-Key in Einstellungen"**
- **Ursache:** Kein API-Key in der Planer-Konfiguration hinterlegt
- **UI-Bewertung:** Fehlermeldung ist klar formuliert. Lena würde sie finden und verstehen. Aber ohne API-Key ist die Funktion nicht nutzbar.

---

### REQ-004: Task-Management / Projekt-Erstellung
- **Status:** PASS
- **Erwartet:** Projekt anlegen, Aufgaben hinzufügen, Aufgaben verwalten
- **Tatsächlich:**
  - "Neues Projekt" Button auf Dashboard und in Header ("+ Neu") sichtbar
  - Formular mit: Projektname (Pflicht), Beschreibung (mit Beispiel-Platzhalter), Projekt-E-Mail (optional)
  - Nach Absenden → Seite "Aufnahme-Gespräch" mit KI-Analyse ("Wir analysieren Deine Beschreibung…")
  - Projekt "Hochzeit Mueller" wurde erfolgreich erstellt und erscheint sofort im Dashboard
  - Projekt-Detail zeigt Aufgaben-Sektion mit "Erledigte ausblenden" Toggle
- **Hinweis:** Beschreibungs-Feld zeigt sehr detaillierte Hilfstexte ("Je konkreter (Was, Wann, Budget/Ressourcen)...") — hilfreich für Lena als Rookie

---

### REQ-005: Dokument-Upload
- **Status:** PASS
- **Erwartet:** Upload-Bereich, Drag-and-Drop-Zone, Upload-Button sichtbar
- **Tatsächlich:**
  - Dashboard: "Dateien hierher ziehen" Drop-Zone vorhanden
  - Projekt-Detail (/projekt/.../fokus): "Choose File" Button + "Hochladen" Button vorhanden
  - Sektion "Dokumente" mit Status "Noch keine Dokumente."
- **Nicht getestet:** Tatsächliches Hochladen einer Datei (würde Datei-Auswahl-Dialog erfordern)

---

### REQ-006: Kontakte
- **Status:** PASS
- **Erwartet:** Kontakt-Übersicht, Kontakt anlegen, Formular mit Kontakt-Daten
- **Tatsächlich:**
  - "Neuer Kontakt" Schnellaktion auf Dashboard
  - Formular unter /kontakt/neu mit vollständigen Feldern:
    - Vorname, Nachname, Email, Telefon, Mobil, Firma
    - Rolle (Dropdown: Auftraggeber, Zulieferer, Partner, Intern, Sonstige)
    - Tags (kommasepariert), Adresse, Notizen
  - "Kontakt speichern" Button vorhanden
- **Hinweis:** Kein "Kontakte"-Link in der Hauptnavigation — Lena muss über Dashboard oder "Zurück" navigieren. Kontakte-Übersicht unter /kontakte nicht aus Nav erreichbar.

---

### REQ-011: Feedback-System (Toast-Meldungen)
- **Status:** PARTIAL
- **Erwartet:** Visuelle Bestätigung nach jeder Aktion (Toast, Snackbar, Erfolgsmeldung)
- **Tatsächlich:**
  - Nach Projekt-Erstellung: Weiterleitung zur Aufnahme-Seite (implizit positiv), aber kein Toast
  - Nach Formular-Ausfüllung: Kein "Gespeichert"-Feedback beobachtet
  - AI Chat Fehlermeldung erscheint als Text in der Chat-Bubble (funktional, aber nicht als Toast)
  - Keine Toast-Notifications, keine Snackbars während des gesamten Tests beobachtet
- **Risiko:** Lena weiss nicht, ob ihre Aktion erfolgreich war

---

## Persona-Feedback (In-Character: Lena Weber, 52, Floristin)

"Das sieht eigentlich ganz übersichtlich aus — vier Knöpfe oben links, das kann ich mir merken. Ich hab meinen Hochzeit-Mueller-Auftrag angelegt, das hat geklappt, aber dann kam so eine Seite mit 'Wir analysieren Deine Beschreibung' — und die hat sich ewig gedreht. Ich wusste nicht, ob ich warten soll oder schon weiterklicken kann.

Der Chat-Assistent hat mir gar nicht geantwortet, da stand was von 'API-Key' — das ist für mich Kauderwelsch. Entweder der funktioniert oder er steht nicht da.

Kontakte anlegen war einfach, da hatte ich alle Felder die ich kenne. Aber wo finde ich danach meine ganzen Kontakte wieder? In der Navigation steht da nichts von 'Kontakte'.

Und wenn ich was speichere — kommt da irgendwo 'Gespeichert'? Ich bin mir nie sicher ob's geklappt hat."

---

## Kritische Findings

1. **AI-Chat ohne API-Key nicht funktionsfähig** — zentrales Feature der Phase I ist defekt; Fehlermeldung klar aber Nutzerin muss Einstellungen finden
2. **Keine Toast-/Erfolgs-Meldungen** nach Aktionen (Projekt anlegen, Kontakt speichern) — Rookie weiss nicht ob etwas gespeichert wurde
3. **Kontakte nicht in Hauptnavigation** — /kontakte ist nur über Dashboard oder Direkt-URL erreichbar; fehlt als 5. Nav-Punkt oder Untermenü
4. **Aufnahme-Seite Auto-Refresh** stört Interaktion — Seite lädt alle ~3 Sekunden neu (?rc=N Zähler), was Chat-Nutzung auf dieser Seite unmöglich macht
5. **Zeiterfassung als Schnellaktion** auf Dashboard — für eine Floristin als Erstnutzerin unklarer Begriff; "Stunden erfassen"? Keine Erklärung

---

## Verbesserungsvorschläge (Top 5)

1. **API-Key onboarding** — beim ersten Start der App einen Setup-Wizard anzeigen der API-Key-Einrichtung führt; alternativ Chat-Button deaktivieren/ausblenden wenn kein Key vorhanden
2. **Toast-Meldungen einführen** — nach jeder erfolgreichen Aktion (Speichern, Löschen, Hochladen) kurze grüne Bestätigung oben rechts
3. **Kontakte in Navigation aufnehmen** — entweder als 5. Nav-Punkt oder als Untermenü unter "Projekte"; Nutzerinnen suchen Kontakte intuitiv in der Nav
4. **Aufnahme-Seite verbessern** — Lade-Animation deutlicher machen (Spinner statt Text), oder direkt zur Projektseite weiterleiten mit "Analyse läuft im Hintergrund"-Banner
5. **Schnellaktion-Beschriftungen** für Rookies vereinfachen — "Import" → "Dateien importieren", "Zeiterfassung" → "Arbeitszeit notieren", Icons allein reichen für Erstnutzerinnen nicht

---

## Test-Metadaten
- **App-Version:** http://127.0.0.1:8080 (Port 8080, lokaler Dev-Stack)
- **Browser:** Playwright Chromium (headless)
- **Getestete URLs:** /, /projekt/neu, /projekt/{id}/aufnahme, /projekt/{id}/fokus, /kontakt/neu, /uebersicht
- **Console-Fehler:** 1 (favicon.ico 404 — unkritisch)
- **Erstelltes Test-Projekt:** "Hochzeit Mueller" (ID: 67aa5f5a-c130-4b18-98e1-4b2df1a28b6f)
