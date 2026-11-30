# Submission Checklist — Kinetic

✅ = done and verified. 🔲 = not done. Nothing gets ticked on someone's
say-so — the published preview is the evidence.

**Name & spec**

- 🔲 **Name-collision check (formal):** "Kinetic" searched on the
  Marketplace as a template, component, vector set, and plugin name.
  Fallbacks if taken: Scrollcraft, Motionfolio, Parallax Studio
  (DECISION_LOG D3).
- 🔲 **Tooling reality check recorded:** whether the build session had
  Framer tools and built in the project, or took the repo-side prep
  path (AGENT_INSTRUCTIONS §2) — stated plainly in the build PR.

**Motion system (AGENT_INSTRUCTIONS §3, §6)**

- 🔲 All 7 signature patterns present in the published preview:
  layered parallax hero, marquee, sticky-stacking work, horizontal
  gallery with inner-image parallax, parallax split sections, reveal
  system, closing CTA — with screen evidence per pattern.
- 🔲 Breakpoint budgets hold at desktop / 810 / 390: no horizontal
  scroll, no escaping layers, distances halved / quartered per §3.1.
- 🔲 Stacking follows CMS Featured + order with no page edits (gate 4).
- 🔲 Motion-off duplicate page reads complete and ordered (gate 8).
- 🔲 Phone preview scrolls without visible jank; ≤6 moving layers per
  viewport outside the hero; images web-sized (gate 7).

**Pages, CMS & hygiene (§4, §5, §7)**

- 🔲 Pages complete: Home, Work, Project (CMS template), Studio,
  Contact, Start Here, custom 404, Privacy, Terms.
- 🔲 One Projects collection (6 fictional projects) drives Work, Home
  stacking, and Project pages; `cms/` in repo matches live fields.
- 🔲 Contact form connected to cory@ignitebright.com, required fields,
  visible success state — tested end to end.
- 🔲 Every link resolves; no empty CMS entries; no scratch pages;
  project titled "Kinetic — Motion Portfolio".
- 🔲 GoReview audit run, 0 critical issues; H1/landmark/contrast floor
  per gate 9.
- 🔲 Stranger test: preview clicked through logged-out, every page +
  form.

**Gallery & listing**

- 🔲 Gallery media in `marketplace/` are captures of the actual
  published preview, badge-free (`00`–`05` + `demo.mp4` per
  MARKETPLACE_LISTING); demo video checked frame by frame at every
  transition.
- 🔲 OG image + favicon set present in `marketplace/` (supplied with
  the seed repo) and set in the Framer project.
- 🔲 Listing copy within limits: name "Kinetic" 7 chars (limit 20),
  byline "Motion portfolio for studios" 28 chars (limit 34), price Free.
- 🔲 Every listing claim re-checked against the shipped template on
  submission day — "no code components" especially.

**Cory's steps**

- 🔲 Scroll the published preview end to end, phone + desktop.
- 🔲 Creator → New Template submission (Free).
- 🔲 Add live Kinetic URLs to the cross-reference slots in the other
  catalog listings / Start Here pages.
- 🔲 Optional: Community feed post announcing Kinetic, leading with the
  demo video.
