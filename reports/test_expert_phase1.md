# Product Test Report: CoveLab Planer
**Persona:** Sarah Kim (Expert, 41, IT-PL, kennt Jira/GitHub) | **Datum:** 2026-06-10
**URL:** http://127.0.0.1:8080
**Tester:** Claude (automated Playwright)

## Ergebnisse

### Schritt 2 — Startseite (http://127.0.0.1:8080)
**Status:** GELADEN
**Page Title:** "Home — Cockpit"

**Console-Errors:**
- `[ERROR] Failed to load resource: 404 @ /favicon.ico` — Minor; favicon fehlt, kein funktionaler Impact.

**DOM-Struktur:**
- Header: Logo/Brand-Link "Planer", "+ Neu"-Button, DE/EN Sprach-Toggle
- Sidebar-Nav: Home, Projekte, Posteingang, Einstellungen
- Dashboard-Widgets: "3 Überfällige Aufgaben", "6 Aktive Projekte"
- Quick-Actions: Neues Projekt, Neuer Kontakt, Import, Zeiterfassung
- Drag-Drop-Zone: "Dateien hierher ziehen"
- Projektliste: 6 Projekte sichtbar

**Befund B1:** Duplikat-Projektname "Hochzeit Mueller" taucht 2× mit unterschiedlicher UUID auf — kein UI-Schutz gegen Duplikate sichtbar.
**Befund B2:** favicon.ico fehlt → 404 im Browser-Tab.
**Sarah-Kommentar:** "Layout ist übersichtlich. Seitenleiste erinnert an Jira's Projekt-Nav. Die KPI-Widgets auf dem Dashboard sind nützlich. Keine Breadcrumbs sichtbar."

### Schritt 3 — Projekt öffnen ("Website-Relaunch Baeckerei Sonnenschein")
**URL:** /projekt/e514adc2-0e54-48c4-9894-d06870782567/fokus

**Felder vorhanden:**
- H1: Projektname korrekt renderiert ✓
- Status-Badge: "entwurf" ✓
- Offene Entscheidungen: Leer-Zustand mit Meldung ✓
- Aufgaben: "Keine Aufgaben vorhanden." ✓
- Dokumente: Upload-Button + Leer-Meldung ✓
- Aktionen: Bearbeiten, Löschen, Mails scannen ✓
- Back-Navigation: "← Dashboard" ✓

**Fehlende Felder (Sarah-Assessment):**
- Kein Fälligkeitsdatum / Deadline in Fokus-View
- Kein Kontakt/Kunde zugeordnet sichtbar
- Kein Budget/Scope-Feld
- Kein Erstellt-/Geändert-Timestamp

**Befund B3:** Projekt-Detailansicht zeigt keine Metadaten (Datum, Kontakt, Budget) — für IT-PL-Kontext unzureichend.
**Befund B4:** "Erledigte ausblenden"-Button ohne Kontext (keine Aufgaben vorhanden) — redundanter UI-State.
**Sarah-Kommentar:** "In Jira wären hier Assignee, Due Date, Labels sofort sichtbar. Diese Ansicht ist zu karg für professionellen Projekteinsatz."

### Schritt 4 — Edge-Case: Leerzeichen als Projektname
**Input:** "   " (3 Leerzeichen)
**Aktion:** Submit "Aufnahme-Gespräch starten"

**Ergebnis:**
- Seite bleibt auf /projekt/neu ✓
- Validierungs-Meldung: "Noch ein bisschen mehr: Projektname ist Pflichtfeld." ✓
- Console: `400 Bad Request` @ /projekt/neu — Server-seitige Validierung zusätzlich aktiv ✓

**Befund B5:** Whitespace-only-Validierung funktioniert sowohl client- als auch serverseitig. PASS.
**Sarah-Kommentar:** "Gut. Whitespace-Trim ist implementiert. Fehlermeldung ist klar verständlich."

### Schritt 5 — Edge-Case: XSS im Projektnamen
**Input:** `<script>alert(1)</script>`
**Aktion:** Submit

**Ergebnis:**
- Kein `alert()`-Dialog ausgelöst ✓
- Kein Console-Error durch Script-Execution ✓
- Script-Text erscheint als Literal im Input-Feld (`text: <script>alert(1)</script>`) ✓
- Server-Antwort: Validation-Meldung für Beschreibung ("Noch ein bisschen mehr...") — d.h. Projektname wurde akzeptiert, aber Beschreibung fehlte
- Kein Projekt angelegt (kein Redirect) ✓

**Befund B6 (WARNUNG):** Der `<script>`-Tag-Projektname passierte die Namens-Validierung (kein Block auf serverseitiger Ebene für HTML-Tags). Echter XSS-Schutz liegt im Framework-Rendering (Auto-Escaping). Risiko: falls Projektname je in einem `innerHTML`-Kontext gerendert wird, besteht XSS-Gefahr. Sollte mit serverseitigem HTML-Stripping abgesichert werden.
**Befund B7:** Kein explizites Sanitizing/Reject für `<`, `>`, `"` im Projektnamen sichtbar — kein 400/422-Fehler für HTML-Input.
**Sarah-Kommentar:** "Framework-Escaping schützt im Normalfall. Für eine SaaS-Plattform würde ich zusätzlich serverseitiges Input-Sanitizing empfehlen (OWASP Input Validation). GitHub Issues zeigen z.B. explizit nicht-erlaubte Zeichen an."

**KRITISCHER NACHTRAG B6a:** Das XSS-Projekt wurde tatsächlich angelegt! Dashboard zeigt nach dem Test "7 Aktive Projekte" (vorher 6). Der `<script>`-Tag-Name erscheint in der Projektliste als `link "<script>alert(1)</script>"`. Framework-Escaping verhinderte Execution im Listing — aber das Payload ist in der DB gespeichert. Risiko verbleibt für innerHTML-Kontexte.

### Schritt 6 — Chat: Nachricht senden
**Aktion:** AI Chat geöffnet, Nachricht: "Welche Projekte habe ich aktuell offen?"

**Ergebnis:**
- Nachricht wurde gesendet ✓
- Loading-Indikator (3 Punkte / chat-loading) erschien ✓
- AI-Antwort: "KI antwortet nicht — prüfe API-Key in Einstellungen" ✓ (graceful error)
- Kein Crash, kein leerer Zustand ✓
- Chat-Panel war initial außerhalb des Viewports (bei 1280×900 Viewport) — UX-Issue

**Befund B8:** AI-Chat-Fehlerbehandlung ist korrekt implementiert — kein ungünstiger Absturz, lesbare Fehlermeldung.
**Befund B9:** Chat-Panel-Button lag initial außerhalb des Standard-Viewports — Positioning/Z-Index-Problem je nach Bildschirmgröße möglich.
**Sarah-Kommentar:** "Der Fehler-Fallback ist professionell. In Jira-Service-Management gibt es ähnliche 'Integration nicht konfiguriert'-Meldungen. Für Prod-Betrieb muss der API-Key natürlich gesetzt sein."

