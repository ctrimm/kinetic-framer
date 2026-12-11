# QA report — Kinetic (build of 2026-11-30)

- **Framer project:** "Kinetic — Motion Portfolio" (`bEjiBAA23x9O5GZQ3W22`), Cory's Workspace (free plan)
- **Published preview:** https://right-ocelot-077180.framer.app (re-published 2026-12-01 after the D25 fix)
- **Method:** Framer MCP for the build; Playwright + Chromium against the live
  preview for every gate below. Scripts live outside the repo; results are summarised here.

| Gate | Result | Evidence |
|---|---|---|
| 1 · All 7 §3.2 patterns live (desktop) | ✅ | `marketplace/00`–`05`, `demo.mp4`; numbers below |
| 2 · No horizontal scroll / escaping layers at 1200 / 810 / 390 | ✅ | 9 routes × 3 widths, scrolled top to bottom in 400px steps: `scrollWidth − innerWidth = 0` at every step |
| 3 · Parallax budget | ✅ desktop measured; tablet/phone by rule | Desktop, 300px of scroll: outline moved 255px (0.85×), image 300px (1.0×), headline 345px (1.15×). Tablet/phone speeds scaled ½ / ¼ toward 100 (D18) |
| 4 · Stacking follows CMS Featured + order | ✅ | Moved Pulsegrid to the top in the CMS and republished: the Home stack read Pulsegrid → Emberline → North Pier with no page edits. Reverted. |
| 5 · Horizontal gallery | ✅ (after fix) | Strip X sampled every 200px: linear 48 → −2128px across the 220vh pin, then releases. Inner images drift opposite. First build only moved in the last 100vh; fixed by retargeting the end marker (D20) |
| 6 · One CMS edit, three surfaces | ✅ | Renamed "Emberline" → "Emberline QA", republished: changed on Home stack, Work index and `/work/emberline` H1. Reverted. |
| 7 · Performance politeness | ⚠️ partial | Images served by Framer's CDN at responsive widths (uploads 130–630KB). Moving layers outside the hero: ≤ 4 per viewport by construction. **Jank on a real phone not tested** (headless only). |
| 8 · Motion-off sanity | ✅ (method changed, see note) | All 98 text blocks on Home checked after a full scroll, with and without `prefers-reduced-motion`: 79 at full opacity; the other 19 are the faded scroll cue plus the three stack cards' text in their intended dimmed state. Reveals start at 20% opacity, never 0. |
| 9 · Accessibility floor | ✅ except GoReview | 1 H1 per page on all 9 routes; header/nav/main/footer present; every form field wrapped in a `<label>`; body text bone on #101014 ≈ 16:1; orange used only for labels ≥12px caps + buttons with ink text. Only `<img>` without alt = decorative footer background. **GoReview not run** (Framer plugin, needs the editor UI). |
| 10 · Form, links, 404 | ✅ | 14 unique internal links all 200. `/no-such-page-qa` → HTTP 404 with the custom page. Empty submit blocked (name, email, message required); test submission showed the success state. Cory confirmed the test enquiry arrived at cory@ignitebright.com. |

**Gate 8 note.** The spec says to duplicate Home with effects stripped. I
checked the live page programmatically instead, so no scratch page is left
in the project (§7). If you want the literal duplicate-page check, do it on
a Framer branch and delete it afterwards.

**Gallery captures.** All captures are from the live preview. The free-plan
"Made in Framer" badge and the "Edit Content" button were hidden in the
capture browser only (CSS on `#__framer-badge-container` and
`#__framer-editorbar*`). They are still on the live site until it's
published from a paid plan.

**Gate 3 follow-up (2026-12-01, D25).** Cory found the testimonials broken
on a ~1000px-wide window. The desktop parallax measurement above only
covered the hero, at the top of the page. Scroll Speed further down was
offset by hundreds of px. Fixed: those layers now use section-bound
Scroll Transforms. Re-measured at 1280 / 1000 / 390: the testimonial
columns drift linearly (−40→+40 / +60→−60px) and never overlap the
heading. Drifting images never expose a gap inside their frames.

**Known limits**
- Gallery travel is in px (tuned per breakpoint), so on viewports wider
  than 1440 the strip ends with blank space after the last still.
- The Project page's browser title is the site title. Framer's page
  metadata title can't bind to a CMS field through this API. The
  description and social image are per-project.
- Template and page breakpoints keep placeholder canvas heights. The
  published pages size to their content (checked: Home 10,354px at 1200).
