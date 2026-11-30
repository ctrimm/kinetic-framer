# CMS — Projects collection (schema + seed spec)

The build agent creates this collection in Framer exactly as below and
seeds the six projects; this file and the live collection must match
field for field (AGENT_INSTRUCTIONS §5). Update this file in the same PR
as any live change.

## Fields

| Field | Type | Notes |
|---|---|---|
| Title | Text | Project name |
| Slug | Text | URL slug, lowercase-hyphen |
| Client | Text | Fictional client / brand |
| Year | Number | 2024–2026 |
| Category | Text | Film / Brand / Digital |
| Cover | Image | Index + stacking card image (landscape) |
| Hero | Image | Project-page hero (wide) |
| Gallery | Image ×3–5 | Project-page gallery set, one grade per project |
| Overview | Rich text | 2 short paragraphs |
| Services | Text | Comma-separated list, shown in sticky facts |
| Featured | Boolean | Exactly 3 true — drives Home stacking |

## Seed projects (write final copy at build; all fictional)

1. **Emberline** — Film, 2026, Featured — launch film for a fictional
   outdoor-gear brand; ember-orange grade (echoes the template accent).
2. **North Pier** — Brand, 2025, Featured — identity + motion system for
   a fictional coastal coffee roaster; cold blue-grey grade.
3. **Pulsegrid** — Digital, 2026, Featured — interactive product story
   for a fictional music-tech app; neon-on-black grade.
4. **Fieldnotes** — Film, 2024 — short documentary series for a fictional
   conservation trust; muted green grade.
5. **Maison Verre** — Brand, 2025 — campaign for a fictional glassware
   studio; warm minimal grade.
6. **Low Orbit** — Digital, 2024 — site + motion for a fictional
   board-game publisher; deep-space grade.

Imagery: PROVIDED in `assets/projects/<slug>/` — `hero.jpg`,
`cover.jpg` (derived crop of the hero), `gallery-1.jpg`–`gallery-3.jpg`,
one coherent graded set per project. Full manifest: `assets/ASSETS.md`.
Do not regenerate (DECISION_LOG D6, D11).
