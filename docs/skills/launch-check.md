# Launch check — Kinetic

Use this before the user publishes or connects a domain. Check every item, fix what you safely can, and report the rest as a list: passed, fixed, needs the user.

## Pages
- Every page must use the [Site](framer://layout-template/tXY4vIkp1) layout template.
- Every page must have a title and meta description in Arlo's voice, and the site must have a social image. Check the [404](framer://page/pLQRsJtm5) page too.
- Every image must have alt text describing it. Decorative layers can be empty.
- No placeholder text, lorem ipsum, or broken image slots.
- Keep the [Design System](framer://page/gFI7mDxpm) page set to no-index, and out of the nav.

## Styles and components
- No raw hex colors or inline type: every fill and text uses a color or text style.
- Every repeated part is a component instance, and every new style or component is on the Design System page.
- Delete unused color styles, text styles, components and images, and any scratch or test pages. Ask before deleting anything you didn't create.
- No frames named Frame or Stack.

## Links and forms
- Nav links, buttons, footer links and project cards each go somewhere real. Email links use mailto: and phone links use tel:.
- The Contact form must have a destination (email or webhook) and show the Submit Button Success state after sending. Tell the user to send a test.
- Any link still marked as a placeholder needs the user's real URL. Never guess one.

## Motion
- Check Home, Work, Studio, a project page and Contact on desktop (1200), tablet (810) and phone (390).
- Nothing overlaps, clips text, or scrolls sideways. Sticky stacks cover cleanly; the Horizontal Gallery reaches its last image.
- Turn on reduced motion (or imagine every effect off): every page must still read and every element must be visible.

## Done means
- You have reported every item as passed, fixed or needs the user, with the page name for each problem.
