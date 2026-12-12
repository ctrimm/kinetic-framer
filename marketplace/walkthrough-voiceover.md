# Swerve walkthrough: voice-over script

> **Status:** narrated and mixed (2026-12-11), then rebuilt for the Swerve
> rename (2026-12-12, D30). The clips are in `vo/`, and the result is
> `walkthrough-vo.mp4`. The mix raises `vo-03` by 5 dB (`volume=5dB`) to
> match the other clips' loudness.
>
> **Cues 1 and 14 are trimmed.** The original `vo-01` and `vo-14` say
> "Kinetic". The mix uses `vo-01-cut.wav` ("A motion portfolio built for
> Framer's agent.") and `vo-14-cut.wav` ("Remix it, then ask the agent for
> the page you're missing."), cut at the natural pause after the name. The
> card on screen shows "Swerve" both times. Re-recording both with the full
> lines below is optional; if you do, use them in place of the cuts.

This is the narration for `marketplace/walkthrough.mp4` (1:50, 1920×1080, no audio).
Read it in order, one cue at a time. Each cue has a start time and a hard end
time, so it lands on the picture it describes.

## Delivery

- **Voice:** one calm, confident narrator. Warm and unhurried, like a
  designer showing a friend their work. No sales energy and no hype.
- **Pace:** about 150 words a minute. Each cue already fits its window at
  that pace. If a cue runs long, speed up slightly. Never cut words, and
  never let a cue run past its end time.
- **Silence is fine.** Gaps between cues are deliberate: the motion on
  screen carries those moments.
- **Accent:** any natural English accent. Keep one accent for the whole
  video.

## Pronunciation

| Write | Say |
|---|---|
| Swerve | SWURV (one syllable) |
| Framer | FRAY-mer |
| `/design-system` | "slash design system" (cue 9 drops the slash) |
| `/tone-it-down 0.5` | "tone it down, point five" |
| CMS | C-M-S (spell it out) |

## Cues

Times are minutes:seconds from the start of the video.

| # | Start | End | On screen | Narration |
|---|---|---|---|---|
| 1 | 0:00.3 | 0:04.3 | Title card | This is Swerve: a motion portfolio built for Framer's agent. |
| 2 | 0:05.0 | 0:19.5 | Home page scrolling | Remix it and you get a complete studio site. Every effect is native Framer, with no code. And each moving section is a named pattern — Parallax Hero, Marquee, Sticky Stack — so you, and the agent, can find it and reuse it. |
| 3 | 0:20.3 | 0:24.3 | "Step 1" card | Step one: open the Design System page. |
| 4 | 0:25.0 | 0:32.8 | Design System page header, then color styles | It's the reference for you, and for the agent. Nine color styles, each named by its role… |
| 5 | 0:33.3 | 0:41.8 | Text styles, then components | …sixteen text styles, each with one job, and eleven components with their variants. The rule is simple: reuse them, never redraw them. |
| 6 | 0:42.2 | 0:46.8 | Project and feature cards | The project cards read straight from the CMS. |
| 7 | 0:47.2 | 0:59.8 | Motion section, Parallax Hero, Marquee, Sticky Stack | Then the motion. Seven patterns, each with its settings and a live example you can copy: the parallax hero… the marquee… the sticky stack… |
| 8 | 1:00.2 | 1:06.3 | Horizontal Gallery example | …the horizontal gallery, pinned while it slides sideways… |
| 9 | 1:06.6 | 1:11.8 | Split Section, then the example section | …and the split section. Last, a section built only from the kit. |
| 10 | 1:12.3 | 1:19.8 | "Four skills" card | Step two. Four skills come with your remix: design system, add project, tone it down, and launch check. |
| 11 | 1:20.3 | 1:29.8 | "How to use them" card | Step three. Open the agent chat, type a slash, then say what you need: a careers page, a new project, or a check before you publish. |
| 12 | 1:30.3 | 1:35.8 | "/tone-it-down 0.5" card | Too much movement? Tone it down, point five, halves it everywhere. |
| 13 | 1:36.3 | 1:44.8 | Start Here page | Start Here maps every pattern, and shows you the same steps by hand if you'd rather do it yourself. |
| 14 | 1:45.3 | 1:49.6 | End card | Swerve. Remix it, then ask the agent for the page you're missing. |

## Audio to deliver

- **One clip per cue:** `vo-01.wav` to `vo-14.wav`. Use WAV, 48 kHz, mono.
  Each clip starts on the first word, with no leading silence.
- Each clip must be no longer than its cue's window (End minus Start).
- Keep the level even across clips, at about −16 LUFS.
- No music and no sound effects.

## Mixing it into the video

When the clips are in `marketplace/vo/`, run this from the repo root. It
places each clip at its cue's start time and writes
`walkthrough-vo.mp4`, leaving the silent original untouched:

```sh
cd marketplace
starts=(0.3 5.0 20.3 25.0 33.3 42.2 47.2 60.2 66.6 72.3 80.3 90.3 96.3 105.3)
inputs=(); filters=""; mix=""
for i in "${!starts[@]}"; do
  n=$(printf "%02d" $((i+1)))
  ms=$(awk "BEGIN{print int(${starts[$i]}*1000)}")
  inputs+=(-i "vo/vo-$n.wav")
  filters+="[$((i+1)):a]adelay=${ms}|${ms}[a$i];"
  mix+="[a$i]"
done
ffmpeg -y -i walkthrough.mp4 "${inputs[@]}" \
  -filter_complex "${filters}${mix}amix=inputs=${#starts[@]}:normalize=0,apad[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k -shortest walkthrough-vo.mp4
```

Then watch `walkthrough-vo.mp4` once from start to finish. Check that each
line matches what's on screen, and that no line is cut off.
