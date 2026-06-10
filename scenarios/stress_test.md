# Szenario: Stress-Test (Edge Cases)

Gezieltes Testen von Grenzfaellen und Fehlerverhalten. Primaer fuer Expert-Persona.

## Schritte

### S1: Leere Eingaben
- Versuche Projekt ohne Namen anzulegen
- Versuche Kontakt ohne Pflichtfelder zu speichern
- Versuche Aufgabe ohne Titel anzulegen
- Pruefe: Gibt es Validierungs-Meldungen?
- Pruefe: Wird nichts Leeres gespeichert?
- Screenshot: Validierungsfehler

### S2: Sonderzeichen und Umlaute
- Lege Projekt an mit: 'Büro Müller & Söhne — Test #1 <script>alert(1)</script>'
- Lege Kontakt an mit: Ñoño, O'Brien, Straße 42
- Pruefe: Werden Sonderzeichen korrekt angezeigt?
- Pruefe: Kein XSS moeglich?
- Screenshot: Sonderzeichen-Anzeige

### S3: Grosse Datenmengen
- Lege 20+ Aufgaben in einem Projekt an
- Pruefe: Ladezeit unter 3 Sekunden?
- Pruefe: Scroll-Verhalten fluessig?
- Pruefe: Paginierung oder Lazy-Loading vorhanden?
- Screenshot: Lange Aufgabenliste

### S4: Doppelte Aktionen
- Klicke schnell doppelt auf 'Projekt anlegen'
- Klicke schnell doppelt auf 'Kontakt speichern'
- Pruefe: Werden Duplikate verhindert?
- Screenshot: Doppel-Klick-Verhalten

### S5: Navigation-Konsistenz
- Oeffne Seite, klicke Browser-Zurueck
- Pruefe: Kommt man zur richtigen Seite zurueck?
- Oeffne Seite in neuem Tab
- Pruefe: Funktioniert Deep-Linking?
- Screenshot: Browser-Navigation

### S6: Responsive Verhalten
- Setze Viewport auf 375px (Mobile)
- Pruefe: Ist alles lesbar und bedienbar?
- Pruefe: Touch-Targets mindestens 44px?
- Pruefe: Keine horizontale Scrollbar?
- Setze Viewport auf 1920px (Desktop)
- Pruefe: Keine Darstellungsfehler?
- Screenshot: Mobile + Desktop

### S7: Fehlerverhalten
- Rufe nicht-existierende URL auf (/xyz)
- Pruefe: Gibt es eine 404-Seite oder Weiterleitung?
- Unterbreche Netzwerk waehrend Aktion
- Pruefe: Gibt es Timeout-Handling?
- Screenshot: Fehlerseiten

### S8: Browser-Refresh
- Fuelle Formular aus, refreshe Seite
- Pruefe: Sind ungespeicherte Daten weg? Gibt es eine Warnung?
- Erstelle Projekt, refreshe
- Pruefe: Ist das Projekt noch da?
- Screenshot: Refresh-Verhalten
