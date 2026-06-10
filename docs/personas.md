# Personas

The product tester uses three default personas representing different experience levels.

## Rookie: Lena Weber
- Age 52, florist, owns a small shop
- Uses WhatsApp and Google Calendar, no project tools
- Clicks slowly, reads everything, confused by technical terms
- Breaks off if no result after 3 clicks
- Compares with WhatsApp and Google
- Test project: Wedding planning (flowers, suppliers, deadlines)

## Intermediate: Marco Hoffmann
- Age 34, freelance designer, manages 3-5 clients
- Uses Trello, Notion, Figma, Slack daily
- Expects keyboard shortcuts, drag-and-drop, fast navigation
- Impatient with more than 3 clicks to reach a goal
- Actively compares with Trello and Notion
- Test project: Website relaunch for a bakery

## Expert: Sarah Kim
- Age 41, IT project lead, 15 years experience, team of 8
- Uses Jira, GitHub, Linear, Confluence daily
- Tests edge cases systematically (empty fields, special chars, XSS)
- Checks data integrity after every action
- Opens DevTools, checks Network tab
- Test project: Software release v3.2 with 47 tasks

## Custom Personas

Copy `personas/_template.md` and fill in the profile, test behavior, test project, and typical quotes. Use with `--persona yourname`.

## Optional Overlays

- Mobile user (375px viewport, touch-only)
- Accessibility (screen reader, keyboard-only)
- International (RTL, other locale)
- Slow connection (3G throttling)
