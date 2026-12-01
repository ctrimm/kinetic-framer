# Decision Log — Kinetic

Every data-backed decision, dated. Revisit an entry when new evidence
contradicts it; never let an unevidenced call harden into lore.

- **D1 — Motion is the product (Cory, 2026-11-29).** Cory's brief: build a
  free template off his saved inspiration list (jiro.build, motionsites.ai,
  godly.website, header.design, footer.design, cta.gallery, land-book.com,
  landdding.com, fontinlogo.com), and "really lean into motion graphics
  and parallax scroll effects." Parallax depth, stacking, and the
  horizontal gallery are therefore the spec's core (§3), not decoration —
  the inspiration block is carried verbatim in AGENT_INSTRUCTIONS.
- **D2 — Subject: creative-studio portfolio (Cory's pick, 2026-11-29).**
  Three options were put to Cory — motion portfolio for creative studios,
  parallax SaaS/AI landing, parallax travel/outdoor storytelling — and he
  picked the portfolio. Rationale recorded at offer time: broadest reuse
  on the Marketplace, and the subject justifies the effects.
- **D3 — Name "Kinetic" is a working name (2026-11-29).** One word, names
  the motion directly, 7 chars (limit 20); byline "Motion portfolio for
  studios" is 28 chars (limit 34). Formal Marketplace collision check is
  a submission gate. Fallbacks if taken: Scrollcraft, Motionfolio,
  Parallax Studio.
- **D4 — Native Framer motion only; no code components (2026-11-29).**
  The template's buyers are remixers: native Scroll Speed / Scroll
  Transform / Sticky / Ticker / Appear effects stay editable in the
  panel, survive Framer updates, and keep the listing's "open any layer
  and see why it moves" claim true. Anything native tools cannot do is
  approximated natively and logged, never faked (AGENT_INSTRUCTIONS §3).
- **D5 — Free (2026-11-29).** The funnel pattern of the catalog: Waymark,
  Azulitos, Pip, and Snowdrift are free distribution for the paid
  catalog (Turnaround, Nocturne, Groundsmith) plus Framer referral
  income. A paid "Kinetic Pro" (more project layouts, journal, alternate
  hero) is a candidate only if the free version proves installs; not
  scoped now.
- **D6 — Fictional demo studio, AI-generated imagery (2026-11-29).**
  Demo studio "Arlo" and six fictional projects; imagery generated as
  coherent per-project sets. Template work uses fictional personas and
  generated imagery — no real brands, people, or licensed stock, so
  nothing in the template needs a licence and nothing implies an
  endorsement.
- **D7 — One CMS collection drives three surfaces (2026-11-29).** The
  Waymark lesson: content lives once. Projects drive the Work index, the
  Home stacking section (via Featured), and the Project pages — QA gate
  6 tests a single CMS edit propagating to all three.
- **D8 — Motion budgets are gates, not vibes (2026-11-29).** Three
  speeds per scene, per-breakpoint travel budgets, ≤6 moving layers per
  viewport outside the hero, and a motion-off content check (gates 2,
  3, 7, 8). A motion template that janks on a phone or hides content
  behind effects earns 1-star reviews and uninstalls.
- **D9 — Moderation-proofing is in the build spec (2026-11-29).** The
  catalog-wide pass from 2026-11-23 (connected form + success state,
  finished legal pages, custom 404, no dead links / empty CMS, GoReview,
  stranger test) is AGENT_INSTRUCTIONS §7, after Wagesmith's post-publish
  removal showed moderation is the real review.
- **D10 — Build venue: a session with Framer tools (2026-11-29).**
  Unlike code components, a template exists only inside Framer, so the
  build needs the Framer MCP (Studio agent or Claude Code with Framer
  connected). The no-tools fallback is full repo-side prep with an
  honest PR — never a claimed-but-unbuilt project (§2).
- **D11 — Imagery is provided, not build-agent work (2026-11-29).** At
  Cory's word ("add the AI generated art and imagery that this spec
  calls for"), Atlas generated the full set the same day the spec was
  seeded: 28 images (6 projects × hero + 3 gallery, plus home hero,
  studio space, studio team, CTA background) + 6 covers derived as 3:2
  centre crops of the heroes by `assets/organize.py`. Each project set
  shares one grade (Emberline ember-orange, North Pier blue-grey,
  Pulsegrid neon-on-black, Fieldnotes sage, Maison Verre warm amber,
  Low Orbit deep navy). Verified firsthand by Atlas on contact sheets
  (`assets/qa/`) plus a full-resolution check of the one image with
  paper in frame (studio-team: storyboard sketches, no readable text).
  The build agent uploads these files per `assets/ASSETS.md` and does
  not regenerate — the Turnaround D12 pattern, where provided imagery
  superseded the in-spec generation plan. One accepted nit: Low Orbit
  gallery-3's board reads greener than its hero's star map.

## D1 — Kinetic ships as an Agent Template (2026-12-01)

Cory's call, 2026-12-01: Kinetic is built agent-template-accessible from the start, per Framer's Agent Template guide (skills + design system page + walkthrough video). Spec lives in `AGENT_TEMPLATE.md`: styles-before-pages build rules, purpose-based style naming, one layout template, motion patterns as named design-system building blocks, four skills (/design-system, /add-project, /tone-it-down, /launch-check), a remix-and-ask test protocol, and Framer's six-point submission check. Rationale: Agent Templates are a browsable Marketplace category with a label and skill count on the listing, and Kinetic's premise (a motion system a remixer can open and learn) maps directly onto skills that teach the agent the same system.
