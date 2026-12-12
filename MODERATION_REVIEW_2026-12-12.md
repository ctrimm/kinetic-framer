# Moderation review: why the listing was flagged, and what to fix before resubmitting

2026-12-12. Written after the Marketplace listing ("Kinetic Motion") was
live for about 8 hours and then flagged by a community member. The listing
page (framer.com/marketplace/templates/74987/) now reads "Template
unavailable" and gives no reason.

## How Marketplace moderation works now

Sources: Framer's help centre and legal pages, read 2026-12-12 (listed at
the end), plus our own Nocturne and Wagesmith history.

- **There is no review before publishing.** Templates go live as soon as
  they're submitted. Framer's best-practices FAQ: "Will Framer review my
  template? No." The checklist is officially "not required".
- **Moderation happens after publishing, and it runs on reports.**
  Community reports, then Framer's discretion. The Community terms (s.5.2)
  let Framer "remove, suspend, reject, place limitations on, and/or place
  on hold" content. The Acceptable Use Policy (s.4) says its decisions are
  "final and binding". In practice, the checklist is the yardstick a
  reporter or moderator measures against.
- **It has happened to us before.** Wagesmith was removed hours after
  publishing (2026-11-22). That is why Nocturne got a full moderation pass
  before it went live (`ctrimm/nocturne-framer`,
  `MODERATION_PASS_INSTRUCTIONS.md`), and Nocturne has stayed up.
- **The hard rules a reporter can cite** (as opposed to recommendations):
  - AUP 3.2: "Do not duplicate another user's work and republish/share
    without meaningful modification."
  - AUP 3.3: no deceptive or misleading content.
  - AUP 3.6: no content you know isn't correct and current.
  - AUP 3.1: no infringing third-party rights.
  - Trademark guidelines: no "Framer" in a product name.
- **Publishing limits:** the account and creator profile must each be at
  least 7 days old, and you can publish one *new* template every 7 days.
  Editing an existing listing, or publishing a new version of it, doesn't
  count toward that limit.

## Likely reasons it was flagged, most likely first

### 1. The name, plus a similar look to a live paid template (high)

"Kinetic" is a live $79 template by Gabriel Alves
(framer.com/marketplace/templates/kinetic/). It's a gym and fitness
template, described as a black canvas with huge condensed type and a
single orange accent, "loud on purpose". Ours is a black canvas with huge
type and a single orange accent (#FF5A26), and it was listed as "Kinetic
Motion". Other names in the same space are also taken: "Kinetic UI",
"Kinetik" and "Kinetiq".

Layouts, audience and content are all different. But a community member
who saw a black-and-orange "Kinetic …" can easily read it as a knock-off
(AUP 3.2), or as trading on someone else's name (AUP 3.3). This is the
most likely trigger, and the cheapest to remove.

**Fix:**
- A new name with no "Kinetic" in it. Check it on the Marketplace
  yourself first: web search misses listings.
- Optionally, a different accent color. It's one color style
  (`Color/Accent`), so the template changes in one place. The gallery
  stills, OG image, cover and video would need re-capturing.

### 2. A promotion block inside the template (high)

The Start Here page has a section "05 — More from Ignite Bright: Other
things we make." It has five product cards (Waymark, Snowdrift, Pip,
Turnaround, Nocturne), each saying "On the Framer Marketplace" **with no
link**. That conflicts with two best-practice items:
- "Advertisements and unrelated promotions have been removed"
- "Broken or inactive links have been removed" (the cards look clickable
  and aren't)

Buyers would also remix an ad for our catalog into their own site.

The listing description ends the same way: "Check out Ignite Bright for
more Framer templates, components and vectors."

**Fix:**
- Delete the Start Here section.
- End the description at "Free, as-is." Your creator profile already
  links your other work.

### 3. Agent Template claims that haven't been tested (medium)

The listing says the template is "Ready for the Framer Agent" and names
four skills. None of them has been run through Framer's agent yet: the
test table in SUBMISSION_CHECKLIST is empty. If a buyer's
`/design-system` request comes out wrong, that's a "not correct" report
(AUP 3.6) waiting to happen.

**Fix:** run the remix tests in SUBMISSION_CHECKLIST before resubmitting,
at least two requests per skill, and fix the skills wherever the agent
guesses.

### 4. Pre-launch gates still open (medium)

These are the checks the Nocturne pass made before it published, and the
reasons Wagesmith was removed:
- GoReview audit: not run.
- Stranger test, logged out, every page and link: not done.
- Remix link opened from a second account: not done.
- Real-phone scroll: not done.

**Fix:** run all four. Fix every GoReview error, and write down any
warning you leave and why.

### 5. Plan limits not stated (low–medium)

The best practices ask that "setup requirements and limitations are
clearly communicated". The template has 10 pages, a CMS collection and a
form. The listing doesn't say which Framer plan a buyer needs to publish
it.

**Fix:** check those three against Framer's current plan limits on the
pricing page, then add one line to the description.

### 6. AI imagery not stated plainly (low)

All imagery is AI-generated for this template (D6, D11), which is
allowed. The listing says "imagery made for this template", which could
read as evasive if someone asks.

**Fix:** say "AI-generated imagery made for this template".

### 7. Gallery stills hide the free-plan badge (low)

The gallery was captured with the "Made in Framer" badge hidden (D22).
That's normal practice, and it isn't what a buyer remixes. It's low risk,
but the stills must otherwise match the live template exactly, and they
will need re-capturing anyway after fixes 1 and 2.

## Already in good shape

Checked against Framer's best-practices list:

- Custom 404, a title and description on every page, a social image, and
  alt text on every image (re-checked on the live site 2026-12-11).
- No lorem ipsum. No horizontal overflow at 1280 or 390.
- The contact form is connected and has a success state.
- Privacy and Terms pages are finished.
- Shared color and text styles, components for every repeated part, and
  every layer named.
- Native effects only: no code components or embeds.
- Demo video has a custom cover. No "Framer" in the product name.

## Resubmitting

1. **Find out what was reported before you resubmit.** Check your email
   and the creator dashboard for a notice from Framer's Community team. If
   there isn't one, ask creators@framer.com which listing was reported and
   why, naming the template and its URL. Don't create a second listing
   while the first is held: a duplicate can look like dodging moderation,
   and it uses up your one new template per 7 days.
2. Make fixes 1–6. Republish the preview, re-run the live checks, and
   re-capture the gallery, OG image, cover and video. If the name
   changes, two narration clips need re-recording (cues 1 and 14 say the
   name).
3. **If the held listing can be edited,** update it in place with the new
   name, copy and media. Edits don't count toward the 7-day limit.
   **If it can't,** resubmit as new once 7 days have passed since the
   flagged submission.
4. Post in the Community feed when it's live, with a short personal note.
   Framer's publish guide suggests this, and it gives a human context
   before anyone reaches for "report".

## Sources

- Template best practices (updated 2026-11-25):
  framer.com/help/articles/template-best-practices/
- How to publish a template (updated 2026-12-10):
  framer.com/help/articles/how-to-publish-a-template/
- Community terms, v1.0, effective 2026-06-01:
  framer.com/legal/community-terms
- Acceptable use policy, v2.0, effective 2026-04-09:
  framer.com/legal/acceptable-use-policy/
- Trademark guidelines, v1.0, effective 2026-02-06:
  framer.com/legal/trademark-guidelines/
- "Kinetic" by Gabriel Alves (live):
  framer.com/marketplace/templates/kinetic/
- The flagged listing (now unavailable):
  framer.com/marketplace/templates/74987/
- Our earlier history: `ctrimm/nocturne-framer`
  (`MODERATION_PASS_INSTRUCTIONS.md`, `SOURCES.md`,
  `VISIBILITY_AUDIT_2026-11-30.md`), and D9 in this repo's DECISION_LOG.

Not found anywhere public: the wording of Framer's takedown notices, or an
official appeal process. Two Framer Community help posts about flagged
items wouldn't load without signing in. abuse@framer.com is for
*reporting* violations, not appealing them.
