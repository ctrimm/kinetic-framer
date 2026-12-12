# Kinetic as an Agent Template

Kinetic follows Framer's "How to create an Agent template" guide and the
Agent Template Kit plugin's checks. Buyers who remix it get four skills
and a reference page. Together they let Framer's agent build new pages
that match the template, calm the motion, and check a site before launch.

## Skills (Settings › Skills, saved in the project)

Each skill has a lowercase name, a description of 100 characters or
fewer (the Kit plugin's limit) and on-demand instructions. The
instructions use "must / prefer / can" wording, say what to protect,
and end with a "Done means" list, as Framer Academy's skill guidance
recommends.

| Command | Description (as saved) | Covers |
|---|---|---|
| `/design-system` | Build or restyle any page, section or component so it matches Kinetic's styles, parts and motion. | Site layout template; section padding (80/48 desktop, 64/32 tablet, 48/20 phone); Content max width 1344px; colors by role, Accent once per view; a text style for every role; all ten components and when to use each; the seven Motion/ patterns with their default settings; what to protect; what "done" means |
| `/add-project` | Add or rewrite a case study in the Projects CMS in Arlo's voice, with every field and image filled. | Every Projects CMS field, the Film/Brand/Digital categories, keeping three Featured, Arlo's voice, no real brands or stock |
| `/tone-it-down` | Make Kinetic's motion quieter across the site by a factor, keeping sticky stacks and reveals. | Scroll Speed toward 100, transform offsets, ticker speed and band skew, and reveal offsets, all scaled by one factor (default 0.5); keeps Sticky Stack, Reveal and the gallery's travel; matches Start Here's "Toning it down" section |
| `/launch-check` | Audit Kinetic before launch: pages, SEO, styles, form, links, three breakpoints, reduced motion. | Layout template on every page; titles, descriptions, social image, alt text; no raw colors or inline type; unused assets; links, mailto/tel; form destination and success state; three breakpoints; reduced motion. Reports passed / fixed / needs the user |

The project is the source of truth. `docs/skills/` holds copies of the
`design-system`, `tone-it-down` and `launch-check` instructions as saved
on 2026-12-11, for review. If you edit a skill in Framer, update the copy.

## Components

Filed in the Components asset folder and shown on the Design System page:

| Component | Variants | Controls | Used on |
|---|---|---|---|
| Section Header | — | Label, Heading | Home (4), Studio (2, sticky) |
| Project Card | Large / Medium / Small | Category, Image, Title, Year, Tagline | Work index (CMS) |
| Feature Card | Large / Medium / Small | Link, Cover, Category, Year, Title, Tagline | Home stacking cards (CMS) |
| Testimonial | — | Quote, Name, Role | Home drift columns |
| Stat | — | Value, Caption | Studio |
| Numbered Point | — | Number, Title, Body | Studio beliefs |
| Process Step | — | Title, Timing, Body | Studio process |
| Fact | — | Label, Value | Project page (CMS) |
| Button | Primary / Secondary / Light / Primary Large, each with Hover | Label, Link | Every page |
| Nav | Desktop / Phone / Phone Open | — | Site layout template |
| Submit Button | Default / Pending / Success / Error | — | Contact form |

The Home horizontal gallery tiles are not a component: their scroll
transforms target page-level markers, which a component can't reference.

## Motion patterns

The seven moving parts each have a name. The Home sections carry the
same names (`Motion/Parallax Hero`, `Motion/Marquee`, `Motion/Sticky
Stack`, `Motion/Horizontal Gallery`, `Motion/Split Section`,
`Motion/Drift Columns`, and `Motion/Closing CTA` in the Site template).
The Design System page has a block per pattern with its default
settings and a live, working example. Reveal is the seventh pattern, and
Drift Columns is shown live on Home.

## Design System page

`/design-system` is noindexed and uses the Site template. It has six sections:

1. **Color:** nine swatches with name, value and role.
2. **Typography:** sixteen specimens with the style name and when to use it.
3. **Components:** every component above with its variants and a note.
4. **Layout:** page, section, content, copy width, card and image rules.
5. **Motion:** the rules, then each Motion/ pattern with notes and a live example.
6. **Example:** a section built only from the kit.

If you change a style, component or pattern, update this page and the
`design-system` skill too.

## What Framer checks (research, 2026-12-11)

- **Agent Template Kit plugin:** color styles in a folder named "Color",
  text styles in a folder named "Text", sections with real names (no
  Frame or Stack), a design system page, components for repeated parts,
  and skills with a name and a description of 100 characters or fewer.
  Kinetic passes each check.
- **Framer's guide checklist:** styles and components cover the
  template; every page uses the layout template; the design system page
  is complete; each skill has a clear name, description and command;
  skills tested with real requests; a walkthrough video; the template
  marked in the composer's Agent tab. The last three are Cory's.
- **Listings that pass:** agent templates on the Marketplace list their
  skills as `/command: what it does` under a heading such as "Ready for
  the Agent", and show a walkthrough video. Kinetic's listing follows
  that pattern.
- **General template rules that still apply:** a custom 404, a title and
  description on every page, alt text, no lorem ipsum, accurate preview
  images, and a custom cover image on the demo video.

## Testing and video (Cory)

The Framer agent can't be run from the MCP, so this is a manual step in a
fresh remix. Use at least two realistic requests per skill:
- `/design-system add a careers page`
- `/design-system add a pricing section to Studio`
- `/add-project add a film project for a fictional ferry company`
- `/tone-it-down 0.5 across the site`
- `/launch-check`

Check that each result applies Site, reuses the components rather than
new frames, uses only `Color/…` and `Text/…` styles, and copies a
Motion/ pattern rather than inventing one. Where the agent guesses, add
the rule to the skill and run the request again. Record the requests and
outcomes in SUBMISSION_CHECKLIST.

## Walkthrough video

`marketplace/walkthrough.mp4` (1:50, 1920×1080, captions, no audio), with
`marketplace/walkthrough-cover.png` as its cover:

| Time | Shows |
|---|---|
| 0:00 | Title card |
| 0:04 | Home: the named motion patterns in action |
| 0:20 | Step 1: the Design System page (colors, type, components, each motion pattern with its live example, the example section) |
| 1:12 | Step 2: the four skills |
| 1:20 | Step 3: how to use them (open the agent chat, type a slash, the requests to try) |
| 1:30 | Step 4: /tone-it-down, then Start Here's "Toning it down" section |
| 1:45 | End card |

It is rebuilt from `marketplace/walkthrough-src/`: `cards.js` renders the
cards from `cards.html`, and `rec.js` records the captioned scrolls from the
published site with Playwright, which ffmpeg then joins. It shows the published site, not the
Framer editor, so a live agent clip can be spliced in at 1:30 if you
record one.
