# Kinetic — a portfolio that moves

A **free** Framer template for creative studios and videographers, built
around motion: layered parallax, sticky-stacking case studies, a
horizontal-scroll gallery, and scroll-linked reveals throughout. Scrolling
the demo *is* the demo.

Kinetic is also an **Agent Template** with four skills: `/design-system`
builds new pages from Kinetic's own layout template, styles, components
and motion patterns; `/add-project` writes case studies into the CMS in
the studio's voice; `/tone-it-down` calms the motion site-wide by a
factor; `/launch-check` audits the site before launch. A **Design
System** page shows every building block, including a live example of
each motion pattern. See `docs/agent-template.md`.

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
- **Design System** (`/design-system`, noindex) — every color style, text
  style and component variant with a note on when to use it, layout and
  motion rules, each named motion pattern with a live example, and an
  example section. The agent's reference page.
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

Built 2026-11-30 in Framer via the Framer MCP: project **Kinetic — Motion
Portfolio**, preview published at https://right-ocelot-077180.framer.app.
All 10 pages (incl. Design System), 6-item CMS, 11 components, 4 agent skills, desktop / tablet / phone. QA evidence:
`docs/qa-report.md`; what's still open: `SUBMISSION_CHECKLIST.md`.
