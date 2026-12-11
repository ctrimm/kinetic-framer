# Agent Template — Kinetic

Kinetic ships as a Framer **Agent Template**, not just a template.
This file is the spec for that layer. It sits on top of
`AGENT_INSTRUCTIONS.md` — the build follows that file as written, with
the additions and naming rules below. Where the two files conflict on
the agent layer, this file wins; log the conflict in `DECISION_LOG.md`.

Source: Framer Help, "How to create an Agent Template for the Framer
Marketplace" (framer.com/help/articles/how-to-create-an-agent-template/,
guide updated 2026-10-01; Agent Templates launched 2026-11-03).
Reviewed by Atlas 2026-12-01 at Cory's direction.

## 1. What an Agent Template is

A Marketplace template built to work with Framer's agent. Next to the
site itself, each one includes three things:

- **Skills** — saved instructions the agent follows when a buyer
  invokes them in the agent chat (e.g. `/design-system`). The agent
  builds new pages and sections by following the skills and reusing
  the project's styles and components, so the result still looks like
  the template.
- **A design system page** — one page that shows every building block:
  color styles, text styles, components with their variants, and
  example sections, each labelled with when to use it. Buyers scan it;
  the agent reads it as its reference.
- **A walkthrough video** — a short video showing how the template,
  the design system page, and the skills fit together.

Marketplace listings carry an "Agent Template" label and a skill
count, and buyers can browse the category directly. Framer's own
guidance: an Agent Template does not need many pages — buyers ask the
agent for the pages they need, so strong building blocks and clear
rules beat page count. A small, well-structured template often works
better than a big one. (Framer's example, Sift, is one home page plus
a design system page and a single skill.)

For Kinetic this is a natural fit, not a retrofit: the template's
whole premise is that a remixer opens layers and learns the motion
system. The agent layer makes that system addressable — the skills
below teach the agent the same rules the Start Here page teaches a
human.

## 2. Build rules the agent layer adds

The agent reuses only what it can find: color styles, text styles,
components, and layout templates. Anything one-off or hardcoded is
harder for it to match. Kinetic's build therefore adds these rules
to `AGENT_INSTRUCTIONS.md` §3–§5:

- **Styles before pages.** Create the color and text styles first and
  build every page from them from the first section. No hardcoded
  colors anywhere; no inline type styling anywhere.
- **Name by purpose, never by value.** Color styles like
  `Color/Background`, `Color/Text Primary`, `Color/Border`,
  `Color/Accent`. Text styles by hierarchy: `Text/Hero`, `Text/H1`,
  `Text/H2`, `Text/Body`, `Text/Caption`, `Text/Button`. Skills point
  to styles by name, so the name must describe the role.
- **Components with descriptive variants.** Every repeated element —
  buttons, project cards, badges, section headers, testimonial blocks
  — is a component with named variants (`Button` / `Primary`,
  `Secondary`), never a copied frame.
- **One layout template.** Navigation and footer live in a layout
  template applied to every page, including the design system page.
- **Rename generic layers** (`Frame 12` and friends) in every section
  a skill references — the motion sections especially, since skills
  will name them.
- **Delete anything unused** — styles, components, pages — before
  submission, so the agent never picks up a dead end.
- **Motion is part of the design system.** Kinetic's effects (Scroll
  Speed parallax, Scroll Transform, sticky stacking, horizontal
  scroll, tickers, appear effects) are named, reusable section
  patterns, not per-page improvisation. Each pattern gets a name the
  skills can invoke (e.g. `Motion/Parallax Hero`, `Motion/Sticky
  Stack`, `Motion/Horizontal Gallery`) and documented settings:
  effect type, distance/transform ranges per breakpoint, and the
  reduced-motion behaviour. Content is never hidden behind an effect
  (already a Kinetic rule; the skills restate it as an agent rule).

## 3. The design system page

Add a **Design System** page to the page list in `AGENT_INSTRUCTIONS.md`
§4. It is a real page in the project, built from the layout template,
and it shows:

- Every color style and text style, displayed with its name.
- Every component, placed with each of its variants.
- Example sections that combine the parts the intended way —
  including one example of each named motion pattern, at its default
  settings.
- A short "when to use this" note beside each part.

Keep it current: any later change to a component, style, or motion
pattern updates this page in the same pass (same rule as the README
experiment index — no follow-up debt).

## 4. Skills Kinetic ships

Skills are created in the Framer project (Settings → Skills): a short
name, a description that says when to use it, and the instructions.
Each skill covers one task. Kinetic ships four:

### `/design-system` — the core skill (required)

The one buyers use most: build new pages and sections that look like
Kinetic. Its instructions cover, per Framer's guide:

- **Pages:** apply the site layout template; section width and
  content max-width; the page rhythm (chaptered long-scroll, as on
  Home).
- **Colors:** which color styles map to backgrounds, headings, body
  text, borders, and accent — and how sparingly the accent is used.
- **Typography:** which text style serves each role, hero to button
  label; never use inline type styles.
- **Components:** reuse the named components and variants instead of
  building new ones; where each belongs.
- **Motion:** build new sections from the named motion patterns at
  their documented settings; shrink distances on tablet/phone per
  the pattern spec; honour reduced-motion; never hide content behind
  an effect.
- **What to keep:** spacing scale, copy tone (the Arlo voice), and
  anything else the agent must leave unchanged.

### `/add-project`

Add a project to the Projects CMS exactly as `cms/projects.md`
specifies: every field filled, the cover/hero/gallery image pattern,
and the project appearing correctly in the Work index, the home
stacking section, and its detail page — the three surfaces the one
collection drives.

### `/tone-it-down`

Retune the motion system globally for buyers who want Kinetic
quieter: reduce parallax distances and transform ranges by a stated
factor, slow the marquee, keep sticky stacking and reveals (they are
structure, not decoration), and re-check that nothing ends up hidden
or mistimed. This is the agent version of the Start Here page's
"how to tone it down" guidance — the two must agree.

### `/launch-check`

Pre-launch audit in Kinetic's terms: layout template on every page,
no hardcoded colors or inline type, form connected with a success
state, design system page current, unused styles/components deleted,
motion checked at all three breakpoints with reduced-motion on.

Further skills only if testing (§5) shows buyers repeating a task
these four miss. Skill count is displayed on the listing; four sharp
skills beat ten vague ones.

## 5. Testing — remix it like a buyer

Per Framer's guide, the test is asking the agent for pages the
template does not include yet. Before submission:

1. Remix Kinetic into a clean workspace.
2. Invoke `/design-system` and ask for pages Kinetic does not ship —
   a services page, a pricing page, a journal index — plus a new
   hero section on an existing page.
3. Check the results against the originals: the agent reused the
   named components (not new one-offs), the color and text styles,
   the layout template, and the motion patterns at their documented
   settings.
4. Run `/add-project` and `/tone-it-down` end to end.
5. Wherever the agent makes an unexpected choice, add the clearer
   rule, default, or example to the skill — do not just fix the
   output. Repeat until common requests give results we would ship.

Record the test requests and outcomes in `SUBMISSION_CHECKLIST.md`.

## 6. Walkthrough video

Short, recorded by Cory at submission time (same gate as the other
templates' demo videos). Outline, per Framer's guide:

1. Quick tour of the Design System page.
2. Open `/design-system` and show what it controls.
3. Run one or two live agent requests — build a page Kinetic does
   not ship, and `/tone-it-down` on the home page — and show the
   results.
4. Keep it focused on what a buyer needs to get started.

## 7. Submission

Framer's final check, applied to Kinetic:

1. Color styles, text styles, and components cover the whole template.
2. Every page uses the layout template.
3. The design system page is complete and up to date.
4. Each skill has a clear name, description, and command.
5. The skills were tested with real agent requests (§5).
6. The walkthrough video is recorded.

Then submit to the Marketplace **as an Agent Template**. The listing
copy in `MARKETPLACE_LISTING.md` gains a "Ready for the Framer Agent"
block naming the four skills and what each does — the pattern every
live Agent Template listing uses — inside the same 2,000-character
description limit.

## 8. What this does not change

- Kinetic stays free, stays a funnel product, and keeps its page
  list, CMS, and motion spec from `AGENT_INSTRUCTIONS.md`.
- No code components: the agent layer is styles, components, pages,
  and skills only — consistent with Kinetic's "no black boxes" rule.
- Submission, preview publishing beyond QA, and the video recording
  remain Cory's steps, as everywhere else in this repo.
