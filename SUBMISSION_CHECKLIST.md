# Submission Checklist — Swerve

✅ = done and verified. 🔲 = not done. ⚠️ = partly verified, see note.
Nothing gets ticked on someone's say-so: the published preview is the
evidence. Full evidence: `docs/qa-report.md`.

Preview: https://right-ocelot-077180.framer.app

**Name & spec**

- ⚠️ **Name-collision check:** "Kinetic" was taken, so the template is
  now **Swerve** (D30). The `swerve` Marketplace slug was free and a web
  search found no template called Swerve (2026-12-12). **Re-check on
  submission day** in the Marketplace search (templates, components,
  vectors, plugins); it can't be searched from here.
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
  project titled "Swerve — Motion Portfolio" (renamed 2026-12-12, D30).
- ⚠️ H1 / landmark / contrast floor per gate 9: passes. **GoReview audit
  not run** (needs the Framer editor UI).
- 🔲 Stranger test: preview clicked through logged-out, every page +
  form (automated crawl done; a human pass is still Cory's).

**Gallery & listing**

- ✅ Gallery media in `marketplace/` captured from the published preview
  (`00`–`05` + `demo.mp4`, 22s; all re-captured 2026-12-12 with the amber accent, D30), free-plan badge hidden in capture only
  (D22); video checked at sampled frames, not frame by frame.
- ✅ OG image + favicon set present in `marketplace/` and set in the
  Framer project (favicon, Apple touch icon, social image). OG image
  replaced 2026-12-11: it now calls out the Agent Template (D27).
  Regenerated 2026-12-12 for Swerve and amber, and re-set in the project;
  the live `og:image` checked (D30).
- ✅ Listing copy within limits: name "Swerve" 6 chars (limit 20),
  byline "Agent-ready motion portfolio" 28 chars (limit 34), price Free.
- 🔲 Every listing claim re-checked against the shipped template on
  submission day, especially "no code components" (true at build: none
  in the project).

**Agent Template (Framer guide "How to create an Agent template" and the Agent Template Kit plugin; D27, D28)**

- ✅ Foundations: 9 color styles in the **Color** folder, 16 text styles
  in the **Text** folder (the folder names the Kit plugin checks), 3 link
  styles, all named by role. 81 hardcoded colors replaced with styles.
  The exceptions are gradients, the ARLO outline ink, and one hover tint.
- ✅ Components for every repeated part, filed in the Components folder:
  Section Header, Project Card (Large/Medium/Small), Feature Card
  (Large/Medium/Small), Testimonial, Stat, Numbered Point, Process Step,
  Fact, Button, Nav, Submit Button. Instances are bound to the CMS where
  the content comes from Projects (D28).
- ✅ Named motion patterns: the Home sections are named `Motion/…`, and the
  Design System page has a block per pattern with settings and a live
  example (D28).
- ✅ Every page uses the Site layout template (nav, closing CTA, footer).
- ✅ No unused styles or components (audited 2026-12-11).
- ✅ Layers named: no frames called Frame or Stack on any page, the
  template or the components (re-checked 2026-12-11).
- ✅ Design System page (`/design-system`, noindex): every color and text
  style, every component and variant, layout rules, motion rules plus the
  seven patterns with live examples, and an example section. Live check:
  200, no horizontal overflow at 1280 / 390.
- ✅ Four skills saved in the project (Settings › Skills), on-demand:
  `design-system`, `add-project`, `tone-it-down`, `launch-check`. Each
  description is 77–88 characters (the Kit plugin's limit is 100;
  shortened 2026-12-12 to leave margin). Asset
  links resolve. Copies in `docs/skills/`.
- ✅ `/launch-check` run by hand against the live site (2026-12-11): the
  project page title was missing (now "{Title} — Arlo"), and three
  images had no alt text (closing CTA background and two Design System
  examples). Both are fixed. Titles, descriptions, the social image and
  the 404 are present on every page.
- ✅ Start Here's "Toning it down" section points to /tone-it-down and
  /launch-check, with the same rules as the skill.
- ✅ Listing has a "Ready for the Framer Agent" block naming all four
  skills (MARKETPLACE_LISTING).
- 🔲 **Test with real agent requests in a remix** (Cory: the Framer
  agent can't be driven from the MCP). At least two per skill, see
  `docs/agent-template.md`. Record each request and outcome here:

  | Request | Result | Skill change |
  |---|---|---|
  | | | |

  Wherever the agent guesses, add the rule to the skill and rerun.
- ✅ **Walkthrough video** `marketplace/walkthrough.mp4` (1:50, 1920×1080,
  no audio), with custom cover `marketplace/walkthrough-cover.png` (D29).
  Captioned tour of Home's motion patterns and the Design System page,
  then the four skills, how to use them, /tone-it-down and Start Here.
  Source: `marketplace/walkthrough-src/`.
- ✅ Voice-over mixed in: `marketplace/walkthrough-vo.mp4` (1:50, AAC
  192k). Rebuilt 2026-12-12 on the Swerve video. Cues 1 and 14 were
  re-recorded 2026-12-12 with full Swerve lines (D30), and `vo-03` was
  re-recorded at matching loudness. Built from the 14 clips in
  `marketplace/vo/` and timed to `walkthrough-voiceover.md`. Every clip
  fits its cue window, none starts with silence, all are 48 kHz mono,
  and the remixed walkthrough runs 110.0s at ~-17 LUFS.
  **Attach `walkthrough-vo.mp4`**, not the silent `walkthrough.mp4`.
- 🔲 Watch `walkthrough-vo.mp4` once end to end (Cory) and check that each
  line lands on its picture.
- 🔲 **Optional: a live agent clip** (Cory). Framer's guide suggests
  showing one or two real agent requests and their results. That needs a
  screen recording of the Framer editor, which can't be made from here.
  Record about 20s of `/design-system add a careers page` in a remix, and
  it can be spliced in after the "How to use them" card (about 1:20).
- 🔲 Composer → Agent tab → mark as Agent Template.
- 🔲 Account and creator profile at least 7 days old, and no other new
  template submitted in the last 7 days (Marketplace rule; templates go
  live without review).

**Cory's steps**

- ✅ Confirmed the QA test enquiry arrived (2026-11-30).
- 🔲 Run GoReview; fix anything it flags.
- 🔲 Scroll the published preview end to end, phone + desktop.
- 🔲 Creator → New Template submission (Free).
- 🔲 Optional: Community feed post announcing Swerve, leading with the
  demo video.

**Rebrand and resubmission (D30, MODERATION_REVIEW_2026-12-12)**

- ✅ Renamed to Swerve across the project: title, all four skills, page
  metadata, Start Here, the Design System page, footer, Privacy, Terms.
  No "Kinetic" left in the project tree (checked 2026-12-12).
- ✅ Accent changed to amber `#F2A93B`; link styles and form focus
  borders follow it; the Submit Button error state is red. Published.
- ✅ Start Here's "More from Ignite Bright" block removed; listing ends at
  "Free, as-is." with no promo line.
- ✅ Listing says all imagery is AI-generated for the template, and that
  it was built and published on Framer's free plan.
- ✅ Narration no longer says "Kinetic": cues 1 and 14 were re-recorded
  2026-12-12 with full Swerve lines, vo-03 was re-recorded at matching
  loudness, and `walkthrough-vo.mp4` was remixed (110.0s, ~-17 LUFS;
  `walkthrough-voiceover.md`).
- 🔲 Submit Swerve as a **new template** (Creator → New Template). Do
  not edit or resubmit the removed "Kinetic Motion" listing: Framer's
  removal decision is final for that template, no re-review after
  changes, new submission welcome. No reply to creators@framer.com
  (Cory, 2026-12-12).
- 🔲 Stranger test, GoReview, a remix test in a second account, a real
  phone pass, and the agent tests above, all still open.
