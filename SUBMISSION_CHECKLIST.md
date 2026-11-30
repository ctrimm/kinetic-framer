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
  overflow on 9 routes × 3 widths; speeds scaled ½ / ¼ toward 100 (D17).
- ✅ Stacking follows CMS Featured + order with no page edits (gate 4,
  reorder test on the live preview, reverted).
- ✅ Motion-off check reads complete and ordered (gate 8, run on the
  live page instead of a duplicate; see D20).
- ⚠️ ≤6 moving layers per viewport outside the hero, and images
  web-sized: yes. **Phone jank not tested on a real device.**

**Pages, CMS & hygiene (§4, §5, §7)**

- ✅ Pages complete: Home, Work, Project (CMS template), Studio,
  Contact, Start Here, custom 404, Privacy, Terms.
- ✅ One Projects collection (6 fictional projects) drives Work, Home
  stacking, and Project pages; `cms/projects.md` + `cms/projects.csv`
  match the live fields (gate 6 edit test passed).
- ⚠️ Contact form connected to cory@ignitebright.com, required fields,
  visible success state: the live test showed validation and the success
  state. **Delivery unconfirmed:** the address shows as unverified in
  Framer until the confirmation email is clicked, then check the inbox
  for the "QA test (Kinetic build)" enquiry.
- ✅ Every link resolves (14/14); no empty CMS entries; no scratch pages;
  project titled "Kinetic — Motion Portfolio".
- ⚠️ H1 / landmark / contrast floor per gate 9: passes. **GoReview audit
  not run** (needs the Framer editor UI).
- 🔲 Stranger test: preview clicked through logged-out, every page +
  form (automated crawl done; a human pass is still Cory's).

**Gallery & listing**

- ✅ Gallery media in `marketplace/` captured from the published preview
  (`00`–`05` + `demo.mp4`, 19.8s), free-plan badge hidden in capture only
  (D21); video checked at sampled frames, not frame by frame.
- ✅ OG image + favicon set present in `marketplace/` and set in the
  Framer project (favicon, Apple touch icon, social image).
- ✅ Listing copy within limits: name "Kinetic" 7 chars (limit 20),
  byline "Motion portfolio for studios" 28 chars (limit 34), price Free.
- 🔲 Every listing claim re-checked against the shipped template on
  submission day, especially "no code components" (true at build: none
  in the project).

**Cory's steps**

- 🔲 Verify cory@ignitebright.com in Framer, then confirm the QA test
  enquiry arrived.
- 🔲 Run GoReview; fix anything it flags.
- 🔲 Scroll the published preview end to end, phone + desktop.
- 🔲 Creator → New Template submission (Free).
- 🔲 Add live Kinetic URLs to the cross-reference slots in the other
  catalog listings / Start Here pages (Start Here's "More from Ignite
  Bright" cards are named slots with no links yet).
- 🔲 Optional: Community feed post announcing Kinetic, leading with the
  demo video.
