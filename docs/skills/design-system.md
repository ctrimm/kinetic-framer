# Design system — Kinetic

Use this whenever you build or change a page, section or component in this project. The reference is the [Design System](framer://page/gFI7mDxpm) page: every color, text style, component and motion pattern is on it with a note on when to use it. Look at it before you start and copy from it.

"Must" is a rule. "Prefer" is the default unless the user asks otherwise. "Can" is allowed.

## Always
- You must reuse what exists: color styles, text styles, components and the Motion/ patterns below. Build something new only when nothing on the Design System page fits.
- You must keep component instances linked. Never detach, flatten or redraw a component.
- You must keep CMS bindings, scroll targets and effects on any section you move or copy.
- You must never use a raw hex color or inline font, size or weight.

## Pages
- You must apply the [Site](framer://layout-template/tXY4vIkp1) layout template to every new page. It brings the nav, the closing call to action and the footer, so never add your own.
- You must give every new page a short lowercase path, a title and a meta description in Arlo's voice.
- Prefer [Start Here](framer://page/NRt6B9bJW) as the starting point for a text-led page (duplicate it, then replace the sections), and [Home](framer://page/augiA20Il) for image-led sections.

## Sections and spacing
- Every section must be a full-width frame filled with Color/Background, vertical stack, centered.
- Section padding: 80px 48px on desktop, 64px 32px on tablet, 48px 20px on phone. A page's first section uses 200px top padding on desktop (160px tablet, 128px phone) to clear the nav.
- Inside each section put a frame named "Content": width 100%, max width 1344px, vertical stack, gap 28px, aligned start.
- Body paragraphs cap at 720–760px wide.
- Cards: Color/Surface fill, 1px Color/Border, radius 16px, padding 16–24px. Images sit in a frame with overflow clip.
- You must name every frame for its purpose ("Pricing", "Content", "Card · Film"). Never leave a frame called Frame or Stack.

## Colors
- Backgrounds: [Color/Background](framer://color-style/uhfTqsCiC). Raised surfaces: [Color/Surface](framer://color-style/dfS_eAJ7j).
- Headings and body copy: [Color/Text Primary](framer://color-style/IbPyaa3nC). Labels, meta and secondary copy: [Color/Text Muted](framer://color-style/WzgIolZM7).
- Lines and field borders: [Color/Border](framer://color-style/pSMF7qxyh); stronger outlines: [Color/Border Strong](framer://color-style/wl_oVUCOs).
- [Color/Accent](framer://color-style/iHGsRr6cM) is for one thing per view: the section label, the primary button or a single highlight. Never use it for large fills or body text.
- [Color/Surface Glass](framer://color-style/CsXEeyDoR) and [Color/Overlay](framer://color-style/lKHe1BGYk) belong to the nav and the phone menu only.
- The site is dark only. Do not add light-mode values.

## Typography
- Page title or hero: [Text/Display](framer://text-style/TXOOjaicG), once per page.
- Section heading: [Text/H2](framer://text-style/hOt6NscTS). Card and step titles: [Text/H3](framer://text-style/jZzE1nCaF).
- Paragraphs: [Text/Body](framer://text-style/T5cpGewhD). Captions and meta: [Text/Small](framer://text-style/DlgWNaUth). Field labels and names: [Text/Small Strong](framer://text-style/cLMmxKzLH).
- Section labels: [Text/Label](framer://text-style/fCmNYbxQK) in Color/Accent, written "01 — Topic" and numbered in page order.
- Single-purpose styles stay with their job: Text/Quote, Text/Stat, Text/Marquee, Text/Next Project, Text/Filter, Text/Nav, Text/Logo, Text/Button, Text/Button Large.
- Text styles already step down on tablet and phone. Do not override sizes per breakpoint.

## Components
Set content through the instance controls and pick the variant. Never edit text inside an instance by hand.
- [Section Header](framer://component/ARg7mba4R): every section title (Label + Heading). Width 100%; in a split layout, 38% and Sticky (top 140) on desktop, 100% and not sticky on phone.
- [Button](framer://component/tjuUQIGfb): every button. Primary (one per view), Secondary (next to Primary or quieter), Light (on imagery), Primary Large (closing call to action only).
- [Project Card](framer://component/oihMOLJLP): grid cards bound to the Projects CMS. Large on desktop, Medium on tablet, Small on phone.
- [Feature Card](framer://component/NTiOUEc5e): full-bleed stacking cards bound to Projects. Large, Medium, Small; height at least 520px.
- [Testimonial](framer://component/z3_TEACOX): one quote per card (Quote, Name, Role). Quotes stay under two sentences.
- [Stat](framer://component/WQYs_KThO): a big number and a caption, in a row of three or four.
- [Numbered Point](framer://component/sj3SIs8Yt): numbered beliefs or principles (Number, Title, Body).
- [Process Step](framer://component/FuyHJdemZ): steps with a timing (Title, Timing, Body).
- [Fact](framer://component/IlDvvAGrF): label and value pairs, such as client and year on project pages.
- [Nav](framer://component/Q2D4zdPY7) lives in the layout template. To add a link, edit the component, not a page.
- [Submit Button](framer://component/yQT2dVXcY) is for forms. Copy the Contact page form to build a new one.
- If a part repeats three or more times and isn't listed here, you must make it a component with named variants and add it to the Design System page with a one-line note.

## Motion
Every moving part is one of seven named patterns. You must build new motion by copying a pattern from the Design System page (or the matching Home section of the same name), never by inventing one.
- **Motion/Parallax Hero**: layered hero at the top of a page. Scroll Speed 85 (back), 100 (image), 115 (front). Only in a page's first screen.
- **Motion/Marquee**: Ticker, speed 70 (slows to 40% on hover) in a band that skews to −8° as the page scrolls.
- **Motion/Sticky Stack**: Feature Cards in sticky wrappers (top 104), each opaque so the next covers the last.
- **Motion/Horizontal Gallery**: a tall section (about 320vh) with a pinned viewport; the strip's Scroll Transform X is the travel, and an inner image drifts ±50px the other way.
- **Motion/Split Section**: sticky label column beside clipped images that drift ±36px.
- **Motion/Drift Columns**: two testimonial columns drifting in opposite directions (±40px and ±60px).
- **Reveal**: Appear on scroll, tween 0.8s, ease [0.22, 1, 0.36, 1], y 16–48px, opacity from 0.2, 0.05–0.08s stagger. Copy an existing label, heading and paragraph to get it right.
- Scroll Speed only works near the top of a page. Further down, you must use a Scroll Transform tied to the section: give the section an element ID with Scroll Target on, trigger on that target with viewport End, travel ±30–80px.
- Prefer one signature movement per section. Content must never depend on an effect to be visible.

## What to keep
- Voice: plain, confident, specific. Short sentences. No hype words, no exclamation marks. Write as Arlo, a small motion studio in Lisbon and London.
- Content is fictional: no real brands, people or stock photos. Reuse art in the project, or leave an image slot named for what belongs there.
- Do not change the Site layout template, the color or text styles, or existing components unless asked.

## Done means
- The new page or section uses only the styles, components and patterns above.
- Every frame is named, and every image has alt text.
- You have checked it on desktop, tablet and phone, and it reads correctly with effects off.
- Anything new you made is on the Design System page with a one-line note.
