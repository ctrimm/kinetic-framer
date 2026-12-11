# Tone it down — Kinetic

Use this when the user wants Kinetic calmer, subtler or less busy. It is the agent version of the "Toning it down" section on the [Start Here](framer://page/NRt6B9bJW) page; follow the same rules.

## Ask first
- Ask for a factor if the user didn't give one. Default to 0.5 (half as much movement). 0 means still.
- Ask whether it applies to the whole site (default) or one page.

## What to change
Multiply every distance by the factor. Leave timing and easing alone unless asked.
- **Scroll Speed** (Motion/Parallax Hero and project heroes): move each value toward 100. New = 100 + (old − 100) × factor. 85 → 92.5 and 115 → 107.5 at 0.5.
- **Scroll Transforms**: scale each keyframe's offset. Split Section images ±36px → ±18px; Drift Columns ±40 / ±60px → ±20 / ±30px; the Horizontal Gallery's inner image ±50px → ±25px; the Studio hero layers ±30 / ±80px → ±15 / ±40px.
- **Motion/Marquee**: Ticker speed × factor (70 → 35), and band skew × factor (−8° → −4°). At factor 0, remove the skew and keep the ticker slow.
- **Reveal**: scale the Appear y offset (40px → 20px). At factor 0, set y to 0 and keep the fade.
- The same patterns live on the [Design System](framer://page/gFI7mDxpm) page. You must change them there too so it stays the reference.

## What to keep
- You must keep Motion/Sticky Stack and Reveal. They are structure, not decoration.
- You must not change the Horizontal Gallery strip's travel. It moves the strip to the last image; shrinking it hides images. To calm it, shorten the section height instead.
- You must keep component instances, scroll targets, CMS bindings and opacity starting values (reveals start at 20%, never 0).
- Change effects on tablet and phone too: check each breakpoint's own values.

## Done means
- Every value above changed by the same factor, on every breakpoint.
- Nothing is hidden, clipped or cut off: check Home, Studio and a project page on desktop, tablet and phone.
- Tell the user which values changed, old → new, so they can undo it.
