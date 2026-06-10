"""
competitor_research.py — Konkurrenz-Recherche-Strukturgenerator

Generiert Suchbegriffe und Output-Struktur fuer Konkurrenz-Recherche.
Die tatsaechliche Web-Recherche wird vom aufrufenden Claude-Agent durchgefuehrt.
Das Script selbst macht KEINE HTTP-Requests.

Aufruf:
  python3 competitor_research.py --product 'CoveLab Planer' \
      --category 'AI Project Management' \
      --features 'AI-Chat,BYOK,Self-Hosted,Mail-Pipeline,DSGVO'

Output: competitors.json im aktuellen Verzeichnis (oder --output Pfad)
"""

import argparse
import json
import sys
from datetime import date


def build_search_queries(product: str, category: str, features: list[str]) -> list[str]:
    queries = [
        f"{category} tool alternatives",
        f"{category} software comparison",
        f"best {category} tools {date.today().year}",
    ]
    for feature in features[:3]:
        queries.append(f"{category} {feature.lower().replace('-', ' ')} tool")
    queries.append(f"{product} alternatives")
    return queries


def build_empty_competitor(features: list[str]) -> dict:
    return {
        "name": "",
        "url": "",
        "pricing": "",
        "features": {f: False for f in features},
        "strengths": [],
        "weaknesses": [],
    }


def build_output_skeleton(product: str, category: str, features: list[str]) -> dict:
    queries = build_search_queries(product, category, features)
    return {
        "product": product,
        "category": category,
        "research_date": str(date.today()),
        "search_queries_used": queries,
        "competitors": [build_empty_competitor(features) for _ in range(5)],
        "comparison_table": "| Competitor | " + " | ".join(features) + " |\n"
                            + "|---|" + "---|" * len(features) + "\n"
                            + "| (fill in after research) |" + " |" * len(features),
        "_instructions": (
            "Fuehre die search_queries_used mit Web-Suche durch. "
            "Befuelle competitors[] mit realen Daten. "
            "Aktualisiere comparison_table als Markdown-Tabelle."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Konkurrenz-Recherche Strukturgenerator")
    parser.add_argument("--product", required=True, help="Produktname")
    parser.add_argument("--category", required=True, help="Produkt-Kategorie")
    parser.add_argument("--features", required=True, help="Komma-getrennte Feature-Liste")
    parser.add_argument("--output", default="competitors.json", help="Ausgabe-Pfad")
    args = parser.parse_args()

    features = [f.strip() for f in args.features.split(",") if f.strip()]
    if not features:
        print("FEHLER: --features darf nicht leer sein", file=sys.stderr)
        sys.exit(1)

    skeleton = build_output_skeleton(args.product, args.category, features)

    with open(args.output, "w", encoding="utf-8") as fh:
        json.dump(skeleton, fh, ensure_ascii=False, indent=2)

    print(f"Struktur geschrieben nach: {args.output}")
    print(f"Suchbegriffe ({len(skeleton['search_queries_used'])}):")
    for q in skeleton["search_queries_used"]:
        print(f"  - {q}")


if __name__ == "__main__":
    main()
