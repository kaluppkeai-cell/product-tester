#!/usr/bin/env python3
"""
run_test.py — Test-Orchestrator fuer den Product-Tester-Skill.

Liest Spec, Persona und Szenario und erzeugt eine test_plan.json
die der Playwright-Agent abarbeiten kann.

Aufruf-Beispiel:
  python3 scripts/run_test.py \
    --spec specs/requirements.json \
    --persona personas/rookie_default.md \
    --scenario scenarios/onboarding.md \
    --url http://127.0.0.1:8080 \
    --mode spec-validation \
    --output reports/
"""

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Product-Tester Orchestrator")
    parser.add_argument("--spec", required=True, help="Pfad zur requirements.json")
    parser.add_argument("--persona", required=True, help="Pfad zur Persona-Datei (.md)")
    parser.add_argument("--scenario", required=True, help="Pfad zur Szenario-Datei (.md)")
    parser.add_argument("--url", required=True, help="Basis-URL der zu testenden App")
    parser.add_argument(
        "--mode",
        required=True,
        choices=["spec-validation", "explorativ", "phase-test"],
        help="Test-Modus",
    )
    parser.add_argument(
        "--phase",
        default=None,
        help="Phase-Filter (nur bei --mode phase-test, z.B. 'I')",
    )
    parser.add_argument("--output", default="reports/", help="Output-Verzeichnis")
    return parser.parse_args()


# ---------------------------------------------------------------------------
# Parser-Helfer
# ---------------------------------------------------------------------------

def load_json(path: Path) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def parse_persona(path: Path) -> dict:
    """Extrahiert name und level aus einer Persona-Markdown-Datei."""
    text = path.read_text(encoding="utf-8")
    name = "unknown"
    level = "unknown"
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("# "):
            name = line.lstrip("# ").strip()
        m = re.search(r"level[:\s]+(\w+)", line, re.IGNORECASE)
        if m:
            level = m.group(1).lower()
    return {"name": name, "level": level}


def parse_scenario(path: Path) -> list[dict]:
    """Parst Szenario-Markdown und gibt eine Liste von Schritten zurueck."""
    text = path.read_text(encoding="utf-8")
    steps: list[dict] = []
    current: dict | None = None

    for line in text.splitlines():
        line = line.rstrip()

        # ### S1: Schritt-Name
        m = re.match(r"^###\s+(S\d+):\s+(.+)$", line)
        if m:
            if current:
                steps.append(current)
            current = {
                "step_id": m.group(1),
                "action": m.group(2).strip(),
                "checks": [],
                "screenshot": False,
            }
            continue

        if current is None:
            continue

        stripped = line.strip().lstrip("- ").strip()
        if not stripped:
            continue

        if stripped.lower().startswith("pruefe:"):
            current["checks"].append(stripped[7:].strip())
        elif stripped.lower().startswith("screenshot:"):
            current["screenshot"] = True

    if current:
        steps.append(current)

    return steps


def filter_requirements(requirements: list[dict], phase: str | None) -> list[dict]:
    """Filtert Requirements nach Phase (falls angegeben)."""
    if not phase:
        return requirements
    return [r for r in requirements if r.get("phase") == phase]


def map_steps_to_requirements(requirements: list[dict], steps: list[dict]) -> list[dict]:
    """Ordnet Szenario-Schritte den Requirements zu (einfaches Keyword-Matching)."""
    step_ids = [s["step_id"] for s in steps]
    result = []
    for req in requirements:
        result.append({
            "req_id": req.get("id", "REQ-???"),
            "title": req.get("title", ""),
            "test_criteria": req.get("acceptance_criteria", []),
            "scenario_steps": step_ids,  # konservativ: alle Schritte verknuepft
        })
    return result


# ---------------------------------------------------------------------------
# Haupt-Logik
# ---------------------------------------------------------------------------

def main() -> None:
    args = parse_args()

    spec_path = Path(args.spec)
    persona_path = Path(args.persona)
    scenario_path = Path(args.scenario)
    output_dir = Path(args.output)

    # Eingabe-Validierung
    for p in (spec_path, persona_path, scenario_path):
        if not p.exists():
            print(f"FEHLER: Datei nicht gefunden: {p}", file=sys.stderr)
            sys.exit(1)

    output_dir.mkdir(parents=True, exist_ok=True)

    # Daten laden
    spec = load_json(spec_path)
    persona = parse_persona(persona_path)
    scenario_steps = parse_scenario(scenario_path)

    requirements_raw: list[dict] = spec.get("requirements", [])
    requirements = filter_requirements(requirements_raw, args.phase)
    requirements_to_test = map_steps_to_requirements(requirements, scenario_steps)

    # Test-Plan zusammenbauen
    test_plan = {
        "test_plan": {
            "persona": persona,
            "url": args.url,
            "mode": args.mode,
            "phase_filter": args.phase,
            "requirements_to_test": requirements_to_test,
            "scenario_steps": scenario_steps,
        }
    }

    # Output-Dateiname
    persona_slug = re.sub(r"\W+", "_", persona["name"].lower())
    today = date.today().isoformat()
    output_file = output_dir / f"test_plan_{persona_slug}_{today}.json"

    with open(output_file, "w", encoding="utf-8") as fh:
        json.dump(test_plan, fh, ensure_ascii=False, indent=2)

    print(f"test_plan geschrieben: {output_file}")


if __name__ == "__main__":
    main()
