# Kinetic — a portfolio that moves

A **free** Framer template for creative studios and videographers, built
around motion: layered parallax, sticky-stacking case studies, a
horizontal-scroll gallery, and scroll-linked reveals throughout. Scrolling
the demo *is* the demo.

## Why this exists

Most free Framer portfolios are static grids with a fade-in. Studios whose
work is film, animation, and interactive get judged on movement — a template
that sits still undersells exactly the people it is for. Kinetic makes the
page itself the proof of craft, using only Framer's native motion tools
(scroll speed, scroll transforms, sticky, tickers, appear effects), so
anyone who remixes it can open a layer, see why it moves, and retime it.
No code components, no black boxes.

Free on the Framer Marketplace — a funnel product for the Ignite Bright
catalog, in the lane of Waymark, Pip, and Snowdrift.

## The template

- **Home** — a long, chaptered scroll experience: 3-speed parallax hero,
  scroll-velocity marquee, sticky-stacking featured work, horizontal-scroll
  gallery, parallax services and testimonials, oversized closing CTA.
- **Work** — CMS-driven index; **Project** — a CMS template page with a
  parallax hero and sticky project facts.
- **Studio** — about page with layered parallax portraits and a sticky
  manifesto. **Contact** — a working form with a success state.
- **Start Here** — an in-template guide to every motion pattern used, where
  it lives, and how to tone it down.
- One CMS collection (**Projects**, 6 fictional projects) drives the index,
  the home stacking section, and the project pages from the same content.
- Desktop, tablet, and phone breakpoints; parallax distances shrink on
  small screens, and content is never hidden behind an effect.

Demo studio is fictional — **Arlo**, a creative studio — with AI-generated
project imagery. No real brands, no real people, nothing to license.

## Repo map

- `AGENT_INSTRUCTIONS.md` — the build spec. Start here.
- `MARKETPLACE_LISTING.md` — paste-ready listing copy.
- `SUBMISSION_CHECKLIST.md` — what "done" means, gate by gate.
- `DECISION_LOG.md` — every data-backed decision, dated.
- `cms/` — CMS collection schemas and seed content (written at seed/build).
- `marketplace/` — OG image, favicons, gallery media.

## Status

Seeded 2026-11-29, with the full imagery set generated and verified the
same day: 28 AI images + 6 derived covers under `assets/` (manifest at
`assets/ASSETS.md`) — the build uploads them as-is. Not yet built in
Framer. The build runs in a session with Framer tools (Framer MCP) from
`AGENT_INSTRUCTIONS.md`; see that file §2 for the environment rules and
the no-Framer-tools fallback path.
