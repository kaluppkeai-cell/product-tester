#!/usr/bin/env python3
"""
generate_report.py — Generiert einen Markdown-Test-Report aus einer results.json-Datei.
Usage: python3 scripts/generate_report.py <results.json> [output.md]
Output: reports/<datum>_<persona>_<modus>.md  (oder angegebener Pfad)
"""

import json
import sys
from datetime import datetime
from pathlib import Path


STATUS_EMOJI = {
    "pass": "✅",
    "fail": "❌",
    "partial": "⚠️",
    "skip": "⏭️",
}

STATUS_LABEL = {
    "pass": "Bestanden",
    "fail": "Nicht bestanden",
    "partial": "Teilweise",
    "skip": "Nicht getestet",
}


def load_results(path: Path) -> dict:
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def compute_summary(results: list[dict]) -> dict:
    total = len(results)
    counts = {"pass": 0, "fail": 0, "partial": 0, "skip": 0}
    for r in results:
        status = r.get("status", "skip")
        counts[status] = counts.get(status, 0) + 1

    def pct(n):
        return f"{round(n / total * 100)}%" if total else "0%"

    return {
        "total": total,
        "pass": counts["pass"],
        "fail": counts["fail"],
        "partial": counts["partial"],
        "skip": counts["skip"],
        "pass_pct": pct(counts["pass"]),
        "fail_pct": pct(counts["fail"]),
        "partial_pct": pct(counts["partial"]),
        "skip_pct": pct(counts["skip"]),
    }


def phase_coverage(results: list[dict]) -> dict[str, dict]:
    """Gruppiert Ergebnisse nach Phase (req_id: REQ-001 → Phase aus Konvention oder finding)."""
    phases: dict[str, dict] = {}
    for r in results:
        phase = r.get("phase", "?")
        if phase not in phases:
            phases[phase] = {"total": 0, "pass": 0}
        phases[phase]["total"] += 1
        if r.get("status") == "pass":
            phases[phase]["pass"] += 1
    return phases


def render_report(data: dict) -> str:
    product = data.get("product", "Unbekannt")
    persona = data.get("persona", {})
    persona_name = persona.get("name", "—")
    persona_level = persona.get("level", "—")
    mode = data.get("mode", "—")
    date = data.get("date", datetime.now().date().isoformat())
    results = data.get("results", [])
    feedback = data.get("feedback", "")
    suggestions = data.get("suggestions", [])

    summary = compute_summary(results)
    phases = phase_coverage(results)

    # Critical findings: alle fail + partial, sortiert nach fail zuerst
    critical = [r for r in results if r.get("status") in ("fail", "partial")]
    critical.sort(key=lambda r: 0 if r.get("status") == "fail" else 1)

    # Screenshots
    screenshots = [r for r in results if r.get("screenshot")]

    lines = []

    # Header
    lines += [
        f"# Product Test Report: {product}",
        "",
        f"**Persona:** {persona_name} ({persona_level}) | **Modus:** {mode} | **Datum:** {date}",
        "",
        "---",
        "",
        "## Zusammenfassung",
        "",
        f"- Getestete Anforderungen: {summary['total']}",
        f"- Bestanden: {summary['pass']} ({summary['pass_pct']})",
        f"- Nicht bestanden: {summary['fail']} ({summary['fail_pct']})",
        f"- Teilweise: {summary['partial']} ({summary['partial_pct']})",
        f"- Nicht getestet: {summary['skip']} ({summary['skip_pct']})",
        "",
        "---",
        "",
    ]

    # Critical findings
    lines.append("## Kritische Findings")
    lines.append("")
    if critical:
        for i, r in enumerate(critical, 1):
            req_id = r.get("req_id", "—")
            finding = r.get("finding", "—")
            expected = r.get("expected", "Laut Spec funktionsfähig")
            actual = r.get("actual", "Nicht ermittelt")
            recommendation = r.get("recommendation", "Bitte prüfen und beheben.")
            status = r.get("status", "fail")
            emoji = STATUS_EMOJI.get(status, "")
            lines += [
                f"### {i}. {emoji} {req_id}",
                "",
                f"**Beschreibung:** {finding}",
                f"**Erwartet:** {expected}",
                f"**Tatsächlich:** {actual}",
                f"**Empfehlung:** {recommendation}",
                "",
            ]
    else:
        lines += ["*Keine kritischen Findings.*", ""]

    lines += ["---", ""]

    # Persona-Feedback
    lines += [
        "## Persona-Feedback",
        "",
        feedback if feedback else "*Kein Feedback erfasst.*",
        "",
        "---",
        "",
    ]

    # Verbesserungsvorschläge
    lines += ["## Verbesserungsvorschläge (Top 5)", ""]
    if suggestions:
        for i, s in enumerate(suggestions[:5], 1):
            lines.append(f"{i}. {s}")
    else:
        lines.append("*Keine Vorschläge erfasst.*")
    lines += ["", "---", ""]

    # Alle Ergebnisse
    lines += ["## Alle Testergebnisse", ""]
    lines += ["| Req-ID | Titel | Status | Finding |", "|--------|-------|--------|---------|"]
    for r in results:
        req_id = r.get("req_id", "—")
        title = r.get("title", "—")
        status = r.get("status", "skip")
        finding = r.get("finding", "—").replace("|", "/")
        emoji = STATUS_EMOJI.get(status, "")
        label = STATUS_LABEL.get(status, status)
        lines.append(f"| {req_id} | {title} | {emoji} {label} | {finding} |")
    lines += ["", "---", ""]

    # Spec-Coverage nach Phase
    lines += ["## Spec-Coverage nach Phase", ""]
    lines += ["| Phase | Total | Bestanden | Quote |", "|-------|-------|-----------|-------|"]
    for phase in sorted(phases.keys()):
        p = phases[phase]
        total = p["total"]
        passed = p["pass"]
        pct = f"{round(passed / total * 100)}%" if total else "—"
        lines.append(f"| Phase {phase} | {total} | {passed} | {pct} |")
    lines += ["", "---", ""]

    # Screenshots
    lines += ["## Screenshots", ""]
    if screenshots:
        for r in screenshots:
            req_id = r.get("req_id", "—")
            screenshot = r.get("screenshot", "")
            lines.append(f"- **{req_id}:** `{screenshot}`")
    else:
        lines.append("*Keine Screenshots erfasst.*")
    lines += [""]

    return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 generate_report.py <results.json> [output.md]")
        sys.exit(1)

    results_path = Path(sys.argv[1])
    if not results_path.exists():
        print(f"ERROR: Datei nicht gefunden: {results_path}")
        sys.exit(1)

    data = load_results(results_path)

    # Output-Pfad bestimmen
    if len(sys.argv) >= 3:
        out_path = Path(sys.argv[2])
    else:
        date = data.get("date", datetime.now().date().isoformat()).replace("-", "")
        persona_name = data.get("persona", {}).get("name", "persona").lower()
        mode = data.get("mode", "test").replace("-", "_")
        out_dir = Path(__file__).parent.parent / "reports"
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / f"{date}_{persona_name}_{mode}.md"

    report = render_report(data)
    out_path.write_text(report, encoding="utf-8")
    print(f"OK: Report generiert -> {out_path}")


if __name__ == "__main__":
    main()
