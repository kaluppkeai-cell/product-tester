#!/usr/bin/env python3
"""
extract_requirements.py — Parst eine Markdown-Spec und extrahiert testbare Requirements als JSON.
Usage: python3 scripts/extract_requirements.py <pfad_zur_spec.md>
Output: specs/requirements.json
"""

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

PRIORITY_MAP = {
    "kern": ["rookie", "intermediate", "expert"],
    "wichtig": ["intermediate", "expert"],
    "soll": ["expert"],
    "spaeter": [],
}

PHASE_PATTERNS = {
    "I": re.compile(r"Phase I\b", re.IGNORECASE),
    "II": re.compile(r"Phase II\b", re.IGNORECASE),
    "III": re.compile(r"Phase III\b", re.IGNORECASE),
    "IV": re.compile(r"Phase IV\b", re.IGNORECASE),
}

# Roadmap-Zuordnung aus §11 — welche Funktion (nach Schlüsselwort) gehört zu welcher Phase
ROADMAP_PHASE_KEYWORDS = {
    "I": [
        "navigation", "home", "design-reset", "ai-chat", "chat-fenster", "toast",
        "drag&drop", "kontakt", "zeiterfassung", "feedback-system", "inhaltsverarbeitung",
        "projekt-übersicht", "übersicht", "task-management", "dokument-management",
    ],
    "II": [
        "kanban", "kalender", "gantt", "templates", "reporting", "dashboard",
        "multiple views", "views",
    ],
    "III": [
        "export", "import", "csv", "ics", "vcard", "google calendar", "outlook",
        "google drive", "dropbox", "slack", "teams", "zapier", "mail-pipeline",
        "externe integrationen",
    ],
    "IV": [
        "keyboard", "cmd+k", "budget-tracking", "kunden-portal", "buchhaltung",
        "liste/tabelle",
    ],
}


def infer_phase(text: str) -> str:
    """Weist eine Phase zu, basierend auf Schlüsselwörtern im Text."""
    text_lower = text.lower()
    for phase in ["I", "II", "III", "IV"]:
        for kw in ROADMAP_PHASE_KEYWORDS[phase]:
            if kw in text_lower:
                return phase
    return "I"  # Default: Phase I (Kern-Features)


def build_test_criteria(title: str, description: str, priority: str) -> list[str]:
    """Generiert konkrete, browser-testbare Kriterien aus Titel + Beschreibung."""
    criteria = []
    title_lower = title.lower()
    desc_lower = description.lower()

    # Generische Sichtbarkeits-Kriterien
    criteria.append(f'"{title}"-Element ist auf dem Screen sichtbar')

    # Spezifische Kriterien je nach erkanntem Feature-Typ
    if "mail" in title_lower or "imap" in desc_lower or "scan" in desc_lower:
        criteria += [
            "Mail-Scan-Button ist sichtbar und klickbar",
            "Nach Scan erscheint eine Ergebnis-Liste oder Summary",
            "Ergebnisse sind einem Projekt zugeordnet",
        ]
    elif "chat" in title_lower or "ki" in title_lower or "ai" in title_lower:
        criteria += [
            "Chat-Icon oder Chat-Panel ist sichtbar",
            "Texteingabe ist möglich",
            "Antwort erscheint innerhalb von 10 Sekunden",
        ]
    elif "task" in title_lower or "aufgabe" in title_lower:
        criteria += [
            '"Aufgabe anlegen"-Button oder Shortcut ist erreichbar',
            "Neue Aufgabe erscheint in der Liste nach Anlegen",
            "Titel, Deadline und Priorität sind editierbar",
        ]
    elif "dokument" in title_lower or "upload" in desc_lower or "drag" in desc_lower:
        criteria += [
            "Upload-Bereich oder Drag&Drop-Zone ist sichtbar",
            "Datei kann hochgeladen werden",
            "Hochgeladenes Dokument erscheint in der Projekt-Ansicht",
        ]
    elif "kontakt" in title_lower:
        criteria += [
            '"Kontakt anlegen"-Button ist sichtbar',
            "Kontakt-Liste zeigt angelegte Einträge",
            "Kontakt ist mit Projekt verknüpfbar",
        ]
    elif "kalender" in title_lower or "termin" in desc_lower:
        criteria += [
            "Kalender-View ist erreichbar (Navigation)",
            "Termine erscheinen in der richtigen Zeitreihe",
            "ICS-Export-Button ist sichtbar",
        ]
    elif "gantt" in title_lower:
        criteria += [
            "Gantt-View ist pro Projekt erreichbar",
            "Aufgaben erscheinen als horizontale Balken",
            "Meilensteine sind als Markierungen sichtbar",
        ]
    elif "kanban" in title_lower or "board" in desc_lower:
        criteria += [
            "Kanban-Board zeigt mindestens 3 Spalten (Offen, In Arbeit, Erledigt)",
            "Tasks können per Drag&Drop zwischen Spalten bewegt werden",
            "Quick-Add in Spalte funktioniert",
        ]
    elif "template" in title_lower:
        criteria += [
            "Template-Erstellung via Chat-Eingabe ist möglich",
            "Generiertes Template zeigt Phasen und Aufgaben",
            "Template kann als Vorlage gespeichert werden (nach CEO-Freigabe)",
        ]
    elif "export" in title_lower or "teilen" in title_lower:
        criteria += [
            "Export-Button ist sichtbar",
            "PDF oder CSV wird generiert und heruntergeladen",
            "Public-Link wird erzeugt und ist aufrufbar",
        ]
    elif "import" in title_lower:
        criteria += [
            "Import-Bereich ist erreichbar",
            "CSV/ICS/vCard-Datei kann hochgeladen werden",
            "Importierte Daten erscheinen korrekt in der Ansicht",
        ]
    elif "zeiterfassung" in title_lower or "zeit" in title_lower:
        criteria += [
            "Start/Stopp-Timer ist pro Aufgabe sichtbar",
            "Laufende Zeiterfassung zeigt aktuelle Dauer",
            "Tages-Übersicht der erfassten Zeit ist abrufbar",
        ]
    elif "report" in title_lower or "dashboard" in title_lower:
        criteria += [
            "Dashboard zeigt Fortschritt pro Projekt",
            "Offene vs. erledigte Aufgaben sind visualisiert",
            "Nächste Meilensteine sind sichtbar",
        ]
    elif "feedback" in title_lower or "toast" in title_lower:
        criteria += [
            "Toast-Benachrichtigung erscheint nach Aktion (max 3s sichtbar)",
            "Progress-Indikator erscheint bei längeren Vorgängen",
            "Ergebnis-Summary erscheint nach Abschluss",
        ]
    elif "übersicht" in title_lower or "projekt" in title_lower:
        criteria += [
            "Projekt-Liste zeigt alle Projekte",
            "Handlungsbedarf und nächste Termine sind auf Home sichtbar",
            "Information erscheint in unter 2 Sekunden",
        ]
    elif "view" in title_lower or "darstellung" in title_lower:
        criteria += [
            "Verschiedene View-Modi sind über Navigation wählbar",
            "Daten bleiben beim View-Wechsel konsistent",
        ]

    # Fehlerfall-Kriterium für kern-Features
    if priority == "kern":
        criteria.append("Fehlerfall zeigt verständliche Fehlermeldung (kein leerer Screen)")

    return criteria


def parse_priority_block(lines: list[str]) -> str:
    """Erkennt den aktuellen Prioritäts-Block aus den umgebenden Zeilen."""
    for line in reversed(lines):
        line = line.strip()
        if "KERN" in line.upper():
            return "kern"
        if "WICHTIG" in line.upper():
            return "wichtig"
        if "SOLL" in line.upper():
            return "soll"
        if "SPÄTER" in line.upper() or "SPAETER" in line.upper():
            return "spaeter"
    return "kern"


def extract_functions(content: str) -> list[dict]:
    """Extrahiert nummerierte Pflicht-Funktionen aus §1.2 der Spec."""
    # Regex: Zeile mit Nummer + Fettschrift-Titel + Beschreibung
    pattern = re.compile(
        r"^(\d+)\.\s+\*\*([^*]+)\*\*\s*[—–-]\s*(.+)$",
        re.MULTILINE,
    )

    lines = content.split("\n")
    results = []
    current_priority = "kern"

    for i, line in enumerate(lines):
        line_stripped = line.strip()

        # Prioritäts-Block-Erkennung
        if "KERN" in line_stripped.upper() and "ohne das" in line_stripped.lower():
            current_priority = "kern"
        elif "WICHTIG" in line_stripped.upper() and ("differenzierung" in line_stripped.lower() or "Nutzerbindung" in line_stripped.lower() or line_stripped.startswith("**WICHTIG")):
            current_priority = "wichtig"
        elif line_stripped.startswith("**SOLL"):
            current_priority = "soll"
        elif "SPÄTER" in line_stripped.upper() or "SPAETER" in line_stripped.upper():
            current_priority = "spaeter"

        m = pattern.match(line_stripped)
        if m:
            num = int(m.group(1))
            title = m.group(2).strip()
            description = m.group(3).strip()

            # CEO-Notizen aus Beschreibung extrahieren und bereinigen
            ceo_note = ""
            ceo_match = re.search(r"\(CEO[^)]*\)", description)
            if ceo_match:
                ceo_note = ceo_match.group(0)
                description = description.replace(ceo_note, "").strip()

            phase = infer_phase(title + " " + description)
            criteria = build_test_criteria(title, description, current_priority)
            persona_levels = PRIORITY_MAP.get(current_priority, ["rookie", "intermediate", "expert"])

            results.append({
                "num": num,
                "title": title,
                "description": description + (" " + ceo_note if ceo_note else ""),
                "priority": current_priority,
                "phase": phase,
                "criteria": criteria,
                "persona_levels": persona_levels,
            })

    return results


def build_requirements(functions: list[dict]) -> list[dict]:
    """Baut das finale Requirements-Format auf."""
    reqs = []
    for f in functions:
        req_id = f"REQ-{f['num']:03d}"
        reqs.append({
            "req_id": req_id,
            "title": f["title"],
            "description": f["description"],
            "test_criteria": f["criteria"],
            "priority": f["priority"],
            "phase": f["phase"],
            "persona_levels": f["persona_levels"],
        })
    return reqs


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 extract_requirements.py <spec.md>")
        sys.exit(1)

    spec_path = Path(sys.argv[1])
    if not spec_path.exists():
        print(f"ERROR: Datei nicht gefunden: {spec_path}")
        sys.exit(1)

    content = spec_path.read_text(encoding="utf-8")
    functions = extract_functions(content)

    if not functions:
        print("WARNING: Keine nummerierten Pflicht-Funktionen gefunden.")

    requirements = build_requirements(functions)

    output = {
        "spec_source": spec_path.name,
        "spec_path": str(spec_path),
        "extracted_at": datetime.now(timezone.utc).isoformat(),
        "total_requirements": len(requirements),
        "priority_summary": {
            p: sum(1 for r in requirements if r["priority"] == p)
            for p in ["kern", "wichtig", "soll", "spaeter"]
        },
        "phase_summary": {
            ph: sum(1 for r in requirements if r["phase"] == ph)
            for ph in ["I", "II", "III", "IV"]
        },
        "requirements": requirements,
    }

    out_dir = Path(__file__).parent.parent / "specs"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "requirements.json"
    out_file.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"OK: {len(requirements)} Requirements extrahiert -> {out_file}")
    for p in ["kern", "wichtig", "soll", "spaeter"]:
        count = output["priority_summary"][p]
        if count:
            print(f"  {p}: {count}")
    for ph in ["I", "II", "III", "IV"]:
        count = output["phase_summary"][ph]
        if count:
            print(f"  Phase {ph}: {count}")


if __name__ == "__main__":
    main()
