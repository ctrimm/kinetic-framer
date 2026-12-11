# Kinetic as an Agent Template

Kinetic follows Framer's "How to create an Agent template" guide. Buyers
who remix it get two skills and a reference page. Together they let
Framer's agent build new pages that match the template.

## Skills (Settings › Skills, saved in the project)

| Command | Use it for | Covers |
|---|---|---|
| `/design-system` | Any new page, section or component | Site layout template; section padding (80/48 desktop, 64/32 tablet, 48/20 phone); Content frame max width 1344px; colors by role, with Accent once per view; a text style for every role and never inline type; Button variants, Nav, Submit Button; motion rules (reveal timings, Scroll Speed near the top only, section-bound drift); voice and what to leave alone |
| `/add-project` | Adding or rewriting a case study | Every Projects CMS field, the Film/Brand/Digital categories, keeping three Featured, Arlo's voice, no real brands or stock |

The skill text lives in the Framer project. Edit it there, not here.

## Design System page

`/design-system` is noindexed and uses the Site template. It has six sections:

1. **Color:** nine swatches with name, value and role.
2. **Typography:** sixteen specimens with the style name and when to use it.
3. **Components:** the four Button variants, plus notes on Nav and Submit Button.
4. **Layout:** page, section, content, copy width, card and image rules.
5. **Motion:** reveal, Scroll Speed, drift, sticky and restraint rules.
6. **Example:** a section built only from the kit.

If you change a style or component, update this page and the
`design-system` skill too.

## Testing and video (Cory)

The Framer agent can't be run from the MCP, so this is a manual step in a
fresh remix:
- `/design-system add a careers page`
- `/design-system add a pricing section to Studio`
- `/add-project add a film project for a fictional ferry company`

Check that each result applies Site, uses Button rather than a new frame,
and uses only `Color/…` and `Text/…` styles. If it guesses, add a rule to
the skill. Then record the walkthrough: the page tour, opening a skill,
and one request and its result.
