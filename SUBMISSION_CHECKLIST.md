# Submission Checklist — Kinetic

✅ = done and verified. 🔲 = not done. ⚠️ = partly verified, see note.
Nothing gets ticked on someone's say-so: the published preview is the
evidence. Full evidence: `docs/qa-report.md`.

Preview: https://right-ocelot-077180.framer.app

**Name & spec**

- 🔲 **Name-collision check (formal):** "Kinetic" searched on the
  Marketplace as a template, component, vector set, and plugin name.
  Fallbacks if taken: Scrollcraft, Motionfolio, Parallax Studio
  (DECISION_LOG D3).
- ✅ **Tooling reality check recorded:** built with Framer tools (Framer
  MCP) directly in the project on 2026-11-30, not the repo-only path.

**Motion system (AGENT_INSTRUCTIONS §3, §6)**

- ✅ All 7 signature patterns present in the published preview, with
  screen evidence (`marketplace/00`–`05`, `demo.mp4`; measurements in
  the QA report).
- ✅ Breakpoint budgets hold at desktop / 810 / 390: zero horizontal
  overflow on 9 routes × 3 widths; speeds scaled ½ / ¼ toward 100 (D18).
- ✅ Stacking follows CMS Featured + order with no page edits (gate 4,
  reorder test on the live preview, reverted).
- ✅ Motion-off check reads complete and ordered (gate 8, run on the
  live page instead of a duplicate; see D21).
- ⚠️ ≤6 moving layers per viewport outside the hero, and images
  web-sized: yes. **Phone jank not tested on a real device.**

**Pages, CMS & hygiene (§4, §5, §7)**

- ✅ Pages complete: Home, Work, Project (CMS template), Studio,
  Contact, Start Here, Design System, custom 404, Privacy, Terms.
- ✅ One Projects collection (6 fictional projects) drives Work, Home
  stacking, and Project pages; `cms/projects.md` + `cms/projects.csv`
  match the live fields (gate 6 edit test passed).
- ✅ Contact form connected to cory@ignitebright.com, required fields,
  visible success state: live test showed validation and the success
  state, and Cory confirmed the "QA test (Kinetic build)" enquiry arrived
  (2026-11-30).
- ✅ Every link resolves (14/14); no empty CMS entries; no scratch pages;
  project titled "Kinetic — Motion Portfolio".
- ⚠️ H1 / landmark / contrast floor per gate 9: passes. **GoReview audit
  not run** (needs the Framer editor UI).
- 🔲 Stranger test: preview clicked through logged-out, every page +
  form (automated crawl done; a human pass is still Cory's).

**Gallery & listing**

- ✅ Gallery media in `marketplace/` captured from the published preview
  (`00`–`05` + `demo.mp4`, 20.5s; all re-captured 2026-12-11 after D25/D26), free-plan badge hidden in capture only
  (D22); video checked at sampled frames, not frame by frame.
- ✅ OG image + favicon set present in `marketplace/` and set in the
  Framer project (favicon, Apple touch icon, social image). OG image
  replaced 2026-12-11: it now calls out the Agent Template (D27).
- ✅ Listing copy within limits: name "Kinetic" 7 chars (limit 20),
  byline "Agent-ready motion portfolio" 28 chars (limit 34), price Free.
- 🔲 Every listing claim re-checked against the shipped template on
  submission day, especially "no code components" (true at build: none
  in the project).

**Agent Template (Framer guide "How to create an Agent template"; D27)**

- ✅ Foundations: 9 color styles, 16 text styles, 3 link styles, all named
  by role (`Color/…`, `Text/…`, `Link/…`) and filed in asset folders;
  81 hardcoded colors replaced with styles. The exceptions are gradients,
  the ARLO outline ink, and one hover tint.
- ✅ Components with variants: Button (Primary / Secondary / Light /
  Primary Large, each with a Hover state) replaces every hand-built
  button. Nav and Submit Button were already components.
- ✅ Every page uses the Site layout template (nav, closing CTA, footer).
- ✅ No unused styles or components (audited 2026-12-11).
- ✅ Layers named: no unnamed frames on the main pages, the template or the Nav.
- ✅ Design System page (`/design-system`, noindex): every color and text
  style with its name and when to use it, every Button variant, Nav and
  Submit Button notes, layout and motion rules, an example section.
  Live check: 200, no horizontal overflow at 1280 / 390, no console errors.
- ✅ Skills saved in the project (Settings › Skills): `design-system`
  and `add-project`, both on-demand, with names and descriptions;
  references to pages, styles and components resolve.
- 🔲 **Test with real agent requests in a remix** (Cory: the Framer
  agent can't be driven from the MCP). Suggested: "/design-system add a
  careers page", "/design-system add a pricing section to Studio",
  "/add-project add a film project for a fictional ferry company".
  Check that the agent reuses Button and the styles and applies Site, and
  tighten the skill wherever it guesses.
- 🔲 **Walkthrough video** (Cory): a tour of the design system page,
  opening a skill, and one agent request and its result.
- 🔲 Composer → Agent tab → mark as Agent Template.

**Cory's steps**

- ✅ Confirmed the QA test enquiry arrived (2026-11-30).
- 🔲 Run GoReview; fix anything it flags.
- 🔲 Scroll the published preview end to end, phone + desktop.
- 🔲 Creator → New Template submission (Free).
- 🔲 Add live Kinetic URLs to the cross-reference slots in the other
  catalog listings / Start Here pages (Start Here's "More from Ignite
  Bright" cards are named slots with no links yet).
- 🔲 Optional: Community feed post announcing Kinetic, leading with the
  demo video.
