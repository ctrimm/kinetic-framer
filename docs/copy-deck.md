# Copy deck — Kinetic (as built)

Final copy for the pages built after Home. Home, Work, Project, Studio and
Contact copy lives in the Framer project; project copy is in
`cms/projects.md`. Voice: plain, short, confident; no lorem anywhere.

## Start Here (`/start-here`)

**Label:** Start here
**H1:** How Kinetic moves.
**Intro:** Kinetic is a portfolio where scrolling is the demo. Every effect
is built with Framer’s own tools (Scroll Speed, Scroll Transforms, Sticky,
Ticker and Appear effects), so you can select any layer, see why it moves,
and change it in the right-hand panel. No code components, nothing hidden.

### The motion map
Every layer name in the Layers panel says what it does and at what speed.

| # | Pattern | Where | Layers | How to retime or remove |
|---|---|---|---|---|
| 1 | Layered parallax hero | Home › Hero | Layer Back (85) · Hero Image (100) · Layer Front (115) · Badge (115) · Scroll Cue | Select a layer › Effects › Scroll Speed. Keep values between 80 and 120. Delete the effect to freeze a layer. |
| 2 | Velocity-feel marquee | Home › Marquee | Band (skews on scroll) › Ticker | Ticker speed: Ticker › Velocity. Skew: Band › Scroll Transform, set both keyframes to 0° to remove. |
| 3 | Sticky-stacking work | Home › Featured Work | Stack Card (sticky) › Card | Cards come from Projects where Featured is on, in CMS order. Change sticky Top to move where they pin. Remove the Card’s Scroll Transform to stop the scale-and-dim. |
| 4 | Horizontal gallery | Home › Horizontal Gallery | Pinned Viewport › Strip · Image (drifts opposite) · Scroll Targets | Strip › Scroll Transform: the second keyframe’s X is the travel. Section height (320vh) sets how long it stays pinned. |
| 5 | Parallax split sections | Home › Services, Studio › Manifesto and Process | Sticky Label Column · Image Frame (mid speed 90) | Sticky Top on the left column; Scroll Speed on the images. |
| 6 | Reveal system | Every heading, paragraph and image | Appear effects | Headlines rise 40px, body 16px, images scale from 1.06; all 0.8–1.2s ease-out. Change one, then copy-paste the effect to keep them consistent. |
| 7 | Closing CTA | Every page footer (Site layout template) | Background (speed 85) · “Let’s make it move.” | Edit once in the Site layout template; every page updates. |

### Your work, not ours
All projects live in one CMS collection, **Projects**. It drives the Work
index, the stacking cards on Home (turn **Featured** on for three of
them) and every project page. Edit a title once and it changes in all
three places. Drag items in the CMS to reorder the stack.

### Toning it down
- Bring Scroll Speed values closer to 100 for subtler depth.
- Set reveal offsets to 0 and keep only the fade.
- Remove the band skew and keep the ticker.
- Visitors who ask their OS for reduced motion get Framer’s
  reduced-motion handling, and no content depends on an effect to be
  visible: reveals start at 20% opacity, never zero.

### Breakpoints
Desktop (1200), tablet (810) and phone (390). Parallax distances are
halved on tablet and quartered on phone; the horizontal gallery becomes a
swipeable row on phone.

### More from Ignite Bright
- Waymark: free link-in-bio template, ten styles. *(link added on publish)*
- Snowdrift: realistic snow component (free). *(link added on publish)*
- Pip: a tiny pet that lives on your website (free). *(link added on publish)*
- Turnaround: before & after gallery component. *(link added on publish)*
- Nocturne: fine-dining template. *(link added on publish)*

## 404

**H1:** Lost the thread.
**Body:** This page moved, or never existed. The work is still here.
**Button:** Back to work → `/work` · secondary: Home → `/`
**Motion:** the giant outlined “404” behind the text drifts at speed 85.

## Privacy (`/privacy`)

**H1:** Privacy
**Updated:** 30 November 2026

This template’s demo studio, Arlo, is fictional. If you use Kinetic for a
real site, replace this page with a policy that describes what your site
actually does.

**What we collect.** When you send the contact form we receive your
name, email address, company (if given), the service you picked and your
message. We use these only to reply to you.

**How it’s stored.** Form submissions are delivered by Framer to our
inbox. We keep enquiries for up to two years, then delete them.

**Analytics.** We use Framer’s built-in, cookie-free analytics to count
page views. It does not identify you personally.

**Your rights.** You can ask us what we hold about you, ask us to correct
it, or ask us to delete it. Use the contact form and we’ll act within 30
days.

**Changes.** If this policy changes, we’ll update the date above.

## Terms (`/terms`)

**H1:** Terms
**Updated:** 30 November 2026

This template’s demo studio, Arlo, is fictional. If you use Kinetic for a
real site, replace these terms with your own.

**Using this site.** You may browse and share links to this site. Please
don’t copy our work, imagery or text for commercial use without asking.

**Our work.** Project images and films shown here belong to us or our
clients and are shown with permission.

**Enquiries.** Sending the contact form doesn’t create a contract. Any
project starts with a written agreement signed by both sides.

**Liability.** We work hard to keep this site accurate and available, but
it is provided as is, and we aren’t liable for losses from using it.

**Contact.** Questions about these terms? Use the contact form.
