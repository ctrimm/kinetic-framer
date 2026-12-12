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
- **D12 — Kinetic ships as an Agent Template (Cory, 2026-12-01).** Built agent-template-accessible from the start, per Framer's Agent Template guide (skills + design system page + walkthrough video). Spec lives in `AGENT_TEMPLATE.md`: styles-before-pages build rules, purpose-based style naming, one layout template, motion patterns as named design-system building blocks, four skills (/design-system, /add-project, /tone-it-down, /launch-check), a remix-and-ask test protocol, and Framer's six-point submission check. Rationale: Agent Templates are a browsable Marketplace category with a label and skill count on the listing, and Kinetic's premise (a motion system a remixer can open and learn) maps directly onto skills that teach the agent the same system.
- **D13 — Category is an Option field, not free text (2026-11-30).**
  The spec listed Category as Text. Built as a Framer Option field
  (Film / Brand / Digital) so editors can't mistype a category and the
  Work index can filter natively. Displayed via "option to display name".
- **D14 — Added a Tagline field (2026-11-30).** The stacking cards and
  Work index needed a one-line hook that the two-paragraph Overview can't
  supply without truncation. One plain-text field; `cms/projects.md`
  updated to match.
- **D15 — Final motion values, Home (2026-11-30).** Parallax uses
  Framer Scroll Speed where 100 = normal. Hero: outline ARLO 85, image
  100, headline + badge 115 (Cory asked for a bolder outline at the
  milestone-1 check-in; stroke width 0.18 at 60% bone). Services images
  90. Testimonial columns 92 / 108. Footer CTA background 85. Ticker
  velocity 70 with 40% hover slow-down, plus a scroll-linked skew of
  0 → -8° on the band (§3.2.2: skew kept, not dropped). Reveals: rise
  16–40px over 0.8s, ease-out [0.22, 1, 0.36, 1], starting at 20%
  opacity, never 0, so nothing is hostage to motion (§3.1).
- **D16 — Horizontal gallery = sticky pin + scroll-target transform
  (2026-11-30).** Native build: a 320vh section, a sticky 100vh viewport
  inside it, and a strip whose X runs from 0 to -2176px between two
  scroll targets (section top, last 100vh). Each still's image drifts
  -50 → +50px between the same targets, opposite the strip. Travel is
  in px, tuned for a 1200px viewport; wider screens end with some blank
  space after the last still. Tablet and phone get their own values.
- **D17 — Text stroke width is relative to font size (2026-11-30).**
  Found while building the hero: Framer's `textStrokeWidth` scales with
  the glyph size, so autofit display type needs values like 0.18, not
  pixel values. Noted for remixers in Start Here.
- **D18 — Responsive motion rule (2026-11-30).** Every Scroll Speed is
  scaled toward 100 by half on tablet and a quarter on phone (e.g. 85 →
  93 → 96, 115 → 108 → 104), which applies the §3.1 distance budget
  mechanically. Gallery travel per breakpoint: -2176 / -2054 / -1610px
  (stills 520 / 440 / 300px). The hero badge and scroll cue are hidden on
  phone; the badge's link target is repeated by the stacking cards
  directly below, so no content is lost.
- **D19 — Contact form destination (2026-11-30).** Framer email
  destination set to cory@ignitebright.com (subject "New project enquiry
  — Arlo (Kinetic demo)"). Framer reports the address as unverified
  until the confirmation email is clicked. Gate 10 stays open until a
  test submission lands.
- **D20 — Scroll-target transforms progress over the target's own height
  (2026-11-30).** Measured on the live preview: with targets at the
  section top and bottom, the gallery strip only moved while the end
  target crossed the viewport. Fix: both targets start at the section
  top, and the end target is 220vh tall (the pinned span). Re-measured
  linear travel across the whole pin. Documented in Start Here for
  remixers.
- **D21 — Motion-off gate checked on the live page, not a duplicate
  (2026-11-30).** §7 forbids scratch pages, so gate 8 ran in Playwright
  (opacity audit of every text block after a full scroll, with and
  without reduced motion) instead of a stripped duplicate of Home. Site
  setting "reduced motion" is on.
- **D22 — Gallery captures hide free-plan chrome (2026-11-30).** The
  preview is on the free plan, so the "Made in Framer" badge and the
  "Edit Content" button were hidden in the capture browser only. All
  pixels are otherwise the live preview.
- **D23 — Gate 10 closed (2026-11-30).** Cory confirmed the live test
  enquiry arrived at cory@ignitebright.com, closing D19's open item.
- **D24 — Inspiration-site review (2026-11-30).** Cory's reference list
  was reviewed against the shipped build. motionsites.ai /
  studio.motionsites.ai and jiro.build are paid prompt libraries that
  output code components, so they conflict with D4 and were not used.
  godly.website now redirects to recent.design (nothing studio-specific).
  land-book.com blocked automated access (403). landdding.com is
  paywalled after the first rows. fontinlogo.com gave no reason to change
  Space Grotesk + Inter. footer.design, header.design and cta.gallery
  gave five native-Framer candidates: (1) edge-to-edge ARLO wordmark
  footer rising on scroll, (2) an Outcome CMS field on stacking cards and
  project facts, (3) a hero availability chip, (4) a secondary "See the
  work" CTA with sliding-arrow pills, (5) a nav that hides on scroll down
  and returns on scroll up. **None applied yet.** The build stays as
  published (`f910730d8`) until Cory picks which candidates to apply.
- **D25 — Scroll Speed only near the top of a page (2026-12-01).** Cory
  reported that "Clients, in their words." had no motion and looked
  broken. Measured on the live preview: Framer's Scroll Speed offsets a
  layer by `scrollY × (1 − speed/100)`, counted from the top of the page.
  So at about 8,000px the testimonial columns (92 / 108) were shifted
  about ±600px: the right column covered the heading and the left one was
  pushed out of the clipped section. Fix: layers further down the page
  now use a Scroll Transform with `onScrollTarget` and viewport `end`. The
  start target is a 1px marker at the top of the section, and the end
  target is the section itself, so the drift is bounded and runs while
  the section comes into view.
  - Testimonial columns: −40→+40 and +60→−60px; no motion on phone,
    where the columns stack.
  - Services images: ±36px, within the 40px overscan.
  - Studio layered imagery: back ±30px, front +80→−80px.
  - Footer background: the transform did not progress inside the layout
    template (stuck at its first keyframe), so it is static now.
  - Work grid thumbs: kept Scroll Speed, because a CMS list can't hold
    unique scroll targets. Set to 98 (99 on phone) so the offset stays
    within the 48px overscan.
  The hero, Project title and 404 keep Scroll Speed (offset is 0 at load).
  Live check at 1280 / 1000 / 390: no image gaps, and the columns never
  reach the heading or the section clip.
- **D26 — Stacking cards: no page-scroll dim; gallery re-captured
  (2026-12-11).** The Card's "scale + dim" Scroll Transform used trigger
  `onScroll` with no targets. That ties it to whole-page progress, so all
  three cards sat at about 0.88 opacity together. The incoming card was
  see-through, and the previous card's title showed through it. This is
  visible in the 2026-11-30 `02-stacking.png`. A CMS list can't give each
  card its own scroll target, so the effect was removed. The cards are
  opaque and slide over each other on sticky alone (layer renamed
  "Card"). Start Here row 3 updated. All six stills and `demo.mp4`
  re-captured from the current preview at 1600×1000:
  - `01` is now a 1600×1000 diptych (scroll 0 / 380px), not 3224px wide.
  - `demo.mp4` is 20.5s and checked at 1s samples. The frame-by-frame
    check before submitting is still Cory's.
- **D27 — Agent Template setup (2026-12-11).** Followed Framer's "How to
  create an Agent template" guide:
  - **Foundations and naming.** Color styles renamed by role
    (`Color/Background`, `Surface`, `Text Primary`, `Text Muted`,
    `Border`, `Accent`). Three added: `Border Strong`, `Surface Glass`,
    `Overlay`.
  - **Text styles.** Renamed by hierarchy (`Text/Display`, `H2`, `H3`,
    `Body`, `Small`, `Label`). Ten added for roles that had inline type:
    `Quote`, `Marquee`, `Stat`, `Filter`, `Small Strong`, `Nav`, `Logo`,
    `Next Project`, `Button`, `Button Large`. They are applied in place of
    the inline sizes.
  - **Button component.** Four variants, each with a Hover state. It
    replaced six hand-built buttons, with the same look.
  - **Cleanup.** 99 generic frames renamed. New styles and the component
    filed in asset folders.
  - **Design System page.** `/design-system`, noindex, built on the Site
    template.
  - **Skills.** `design-system` covers pages, sections and widths, colors
    with accent frequency, typography (never inline), components, motion
    rules (including the Scroll Speed caveat from D25) and what to keep.
    `add-project` covers CMS fields and the studio's voice. Both are
    on-demand.
  - **Why only two skills.** The guide says to keep skills focused, and
    the motion rules belong in `design-system` because every new section
    needs them.
  - **Not done here.** Real agent testing in a remix and the walkthrough
    video need the Framer editor, so they are Cory's
    (SUBMISSION_CHECKLIST).
  - **Marketing.** OG image remade to call out the Agent Template
    (`marketplace/og-image.html` source) and set as the site's social
    image. Byline is now "Agent-ready motion portfolio" (28/34). Listing
    and README describe the skills. Start Here intro points to
    /design-system.
  - **Gallery.** The six gallery stills are unchanged: the Button swap looked the same in
    side-by-side screenshots (not re-captured).
- **D28 — Agent Template: components, motion patterns, four skills (2026-12-11).**
  Closes the gaps between the build and `AGENT_TEMPLATE.md` (D12), and
  checks the template against what Framer itself asks for.
  - **Research.** Sources: Framer's "How to create an Agent template"
    guide and checklist; the Agent Template Kit plugin's checks; Framer
    Academy's guidance on writing skills; Marketplace submission rules;
    and three live agent-template listings. Findings that changed the
    build:
    - The Kit plugin looks for folders named "Color" and "Text", so the
      asset folders were renamed from Colors and Text Styles.
    - The plugin wants skill descriptions of 100 characters or fewer, so
      all four were rewritten (93–99 characters).
    - Academy recommends "must / prefer / can" wording, saying what to
      protect, and a definition of done, so `design-system` was
      rewritten that way.
    - Listings that pass name each skill as `/command: what it does`
      under an "agent ready" heading, so the listing does the same.
  - **Components.** Section Header, Project Card, Feature Card,
    Testimonial, Stat, Numbered Point, Process Step and Fact were made
    from the existing frames, with no change in look. Card instances are
    bound to the Projects CMS, and the variants switch by breakpoint.
    All eleven components are filed in the Components folder. The Home
    gallery tiles stay as frames, because their scroll transforms target
    page-level markers.
  - **Motion patterns.** The Home sections are named `Motion/Parallax
    Hero`, `Motion/Marquee`, `Motion/Sticky Stack`, `Motion/Horizontal
    Gallery`, `Motion/Split Section`, `Motion/Drift Columns`, and
    `Motion/Closing CTA` in the template. The Design System page gives
    each one a block with its default settings and a working example:
    - The parallax example uses section-bound transforms rather than
      Scroll Speed, which drifts this far down a page (D25).
    - The gallery example uses its own pinned viewport and markers.
  - **Feature Card minimum height.** The card keeps a 520px minimum for
    the Home stack. The examples on the Design System page are set to
    520–560px so they don't overlap.
  - **Skills.**
    - `tone-it-down` scales every distance by one factor and keeps
      Sticky Stack, Reveal and the gallery strip's travel. Shrinking the
      travel would hide the last images.
    - `launch-check` audits pages, SEO, styles, links, the form, three
      breakpoints and reduced motion.
    - Start Here's "Toning it down" section now points to both skills.
  - **Launch-check, run by hand.** It found:
    - the project page had no title of its own (now "{Title} — Arlo");
    - three images had no alt text: the closing CTA background and two
      Design System examples.

    Both are fixed and published, then re-checked live.
  - **Still Cory's.** Real agent tests in a remix, the walkthrough video
    (with a custom cover), and the Agent tab in the composer.
- **D29 — Walkthrough video; Project Card drops Scroll Speed (2026-12-11).**
  - **Video.** Framer asks for a walkthrough video showing how to use the
    template. `marketplace/walkthrough.mp4` (1:50, 1920×1080) is
    recorded from the published site with captions, following Framer's
    outline: a tour of the Design System page, the four skills, how to
    run them, and /tone-it-down. It has a custom cover, because Framer
    asks for one rather than an auto-picked frame.
    - It can't show the Framer editor or a live agent run, because
      neither can be driven from here.
    - A ~20s clip Cory records can be spliced in at 1:30.
  - **Project Card fix.** Recording the video showed the Design System
    page's gallery example with its images pushed out of their frames.
    Project Card's image used Scroll Speed (98, and 99 on Small), which
    measures from the page top (D25). That was harmless near the top of
    Work, but broke the card deep in a page, and would break it on any
    page the agent builds. Scroll Speed was removed and the image fills
    its frame. The hover zoom stays, and the Work page looks the same.
- **D30 — Rename to Swerve; amber accent; promo removed (2026-12-12).**
  - **Why.** The first listing ("Kinetic Motion") was flagged by a
    community member about 8 hours after going live. The likely causes
    are in `MODERATION_REVIEW_2026-12-12.md`. The main one: another
    Marketplace template is already called "Kinetic" (Gabriel Alves, a
    gym template) and is also black with an orange accent and an orange
    marquee band. A buyer scanning the grid could read ours as a copy.
  - **Name.** "Swerve". Rejected after checks: Kinetic Motion, Tracking
    Shot (Cory: no), and around 25 names already taken or too close to
    an existing template. The `swerve` Marketplace slug was free and a
    web search found no template of that name (2026-12-12). This
    replaces D3's working name. Past entries keep "Kinetic" as written.
  - **Accent.** `Color/Accent` changed from signal orange `#FF5A26` to
    amber `#F2A93B`. Teal `#33D6C2` was tried first and published
    briefly, but it clashed with the warm imagery. Amber keeps the warm
    palette and still reads clearly as gold, not orange, next to the
    other template. The link styles and the form's focus borders follow
    the accent. The Submit Button error state is red (`rgb(255, 99, 88)`)
    so it never matches the accent.
  - **Promo removed.** Start Here's "More from Ignite Bright" block (cards
    with no links) is gone, and so is the Ignite Bright line at the end
    of the listing. Framer's guidelines ask for no unrelated promotion
    and no inactive links.
  - **Listing.** It now says plainly that all imagery is AI-generated
    for the template, and that the template was built and published on
    Framer's free plan.
  - **Regenerated.** Favicon set and OG image (amber "S"; `og-image.html`
    says "Swerve"), all gallery stills, `demo.mp4`, the walkthrough
    cards and video, and the narrated cut. The site's social image,
    favicon and Apple touch icon point to the new files. Project title:
    "Swerve — Motion Portfolio". All four skills, page metadata, Start
    Here, the Design System page, the footer, and Privacy/Terms say
    Swerve.
  - **Narration.** `vo-01` and `vo-14` said "Kinetic". Each is trimmed
    at the pause after the name (`vo-01-cut`, `vo-14-cut`), so the title
    and end cards still have narration while showing "Swerve".
    Re-recording them is optional.
  - The repository keeps its `kinetic-framer` name.
- **D31 — Final narrated walkthrough (2026-12-12).**
  - Cory re-recorded `vo-01` and `vo-14` with the full Swerve lines, and
    `vo-03` at matching loudness. The trimmed `-cut` clips from D30 are
    gone, and so is the mix's 5 dB lift on `vo-03`.
  - `marketplace/walkthrough-vo.mp4` is the final video: the Swerve
    walkthrough picture with all 14 clips. Checked: every clip fits its
    cue window, every line starts on its cue, and the mix is −17.0 LUFS
    with a −3.4 dBFS peak.
