# CoveLab Product Tester

Persona-based product testing skill for Claude Code. Test your software against its specification with simulated users at different experience levels.

## What it does

- **Spec-Validation:** Read your product spec, extract testable requirements, navigate the app with Playwright, check each requirement. Get a compliance report.
- **Explorative Testing:** Simulate days/weeks of usage with realistic personas who create projects, import data, and push boundaries.
- **Phase Testing:** Test only features from a specific development phase.

## Three Personas

| Level | Name | Behavior |
|-------|------|----------|
| Rookie | Lena, 52, Florist | Clicks slowly, reads everything, confused by jargon |
| Intermediate | Marco, 34, Designer | Knows Trello/Notion, expects shortcuts, impatient |
| Expert | Sarah, 41, IT PM | Tests edge cases, checks data integrity, expects APIs |

Create custom personas with the template in `personas/_template.md`.

## Quick Start

```bash
# 1. Clone or install
git clone https://github.com/covelab/product-tester.git

# 2. Add to your Claude Code project
cp -r product-tester /your-project/.claude/skills/

# 3. Extract requirements from your spec
/spec-check --spec /path/to/your/SPEC.md

# 4. Run a test
/product-test --url http://localhost:8080 --persona rookie --mode spec-validation
```

## Requirements

- Claude Code CLI (v2.0+)
- Playwright MCP (for headless mode) or Chrome (for desktop mode)
- A product specification in Markdown format

## Commands

| Command | Description |
|---------|-------------|
| `/product-test` | Run a persona-based product test |
| `/spec-check` | Extract testable requirements from a spec |
| `/phase-test` | Test features from a specific phase |

See `commands/` for full documentation.

## How it works

1. Your product spec is parsed into testable requirements
2. A persona is loaded with specific behavior patterns
3. Playwright navigates your app and checks each requirement
4. Screenshots are taken at key moments
5. A structured report is generated with findings and suggestions

## Example Output

See `demo/demo_report.md` for a real test report from testing a project management app.

## Modes

- **Headless** (default): Playwright, no visible browser, CI/CD-ready
- **Desktop**: Visible Chrome, interactive, good for demos

See `docs/modes.md` for details.

## Project Structure

```
product-tester/
├── SKILL.md              # Main skill definition
├── README.md             # This file
├── personas/             # Persona definitions
├── scenarios/            # Test scenarios (onboarding, daily, advanced, stress)
├── specs/                # Product specifications and extracted requirements
├── scripts/              # Helper scripts (extraction, reporting, research)
├── commands/             # Slash command definitions
├── reports/              # Test output (generated)
├── docs/                 # Documentation
└── demo/                 # Demo spec and report
```

## Customization

See `docs/customization.md` for creating custom personas, scenarios, and CI/CD integration.

## What makes this different

Existing tools test UX surfaces or do market research with personas. None test a product against its own specification with experience-level-driven test paths.

| Feature | product-tester | UX testing tools | Market research tools |
|---------|---------------|-----------------|----------------------|
| Spec validation | Yes | No | No |
| Experience levels | 3 tiers | No | No |
| Browser automation | Playwright | Chrome only | None |
| Competitor comparison | Auto | No | No |
| Phase testing | Yes | No | No |

## License

MIT
