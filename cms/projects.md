# CMS — Projects collection (schema + seed content)

This file and the live Framer collection ("Projects" in *Kinetic — Motion
Portfolio*) match field for field (AGENT_INSTRUCTIONS §5). Update this
file in the same PR as any live change. CSV-ready version:
`cms/projects.csv`.

## Fields (as built, 2026-11-30)

| Field | Framer type | Notes |
|---|---|---|
| Title | Plain text | Project name |
| Slug | Slug (from Title) | URL: `/work/<slug>` |
| Client | Plain text | Fictional client / brand |
| Year | Number | 2024–2026 |
| Category | Option | Film / Brand / Digital (D12: option, not free text) |
| Tagline | Plain text | One line; stacking cards + Work index (D13) |
| Cover | Image | 3:2 crop of the hero; Work index + stacking cards |
| Hero | Image | Project-page hero, horizontal gallery stills |
| Gallery | List of Image | 3 frames, one grade per project |
| Overview | Formatted text | 2 short paragraphs |
| Services | Plain text | Comma-separated; shown in sticky facts |
| Featured | Toggle | Exactly 3 on; drives Home stacking (CMS order) |

Order in the CMS = order on the site: Emberline, North Pier, Pulsegrid,
Fieldnotes, Maison Verre, Low Orbit. Images: `assets/projects/<slug>/`,
uploaded as-is (D11); every image carries alt text (below).

## Seed content (live, final copy; all fictional)

### Emberline
- Client: Emberline Outfitters · Year: 2026 · Category: Film · Featured
- Tagline: A launch film shot in the last ten minutes of light.
- Services: Creative direction, Film, Colour grade, Sound design
- Overview:
  - Emberline Outfitters wanted their first technical shell to launch with a film, not a spec sheet. We wrote a ninety-second story about a single climb, shot it across four dusks in the high ridges, and cut it to the rhythm of breath and boots on rock.
  - The grade carries the brand: ember orange in the sky, cold teal in the valleys, nothing in between. The film ran as the launch hero, in six cut-downs for social, and as a looping still on the product page.
- Alt: hero/cover "A lone climber silhouetted on a ridge under an orange dusk sky"; g1 "A glowing orange tent in a dark pine forest"; g2 "An orange backpack beside a campfire, gloved hands"; g3 "Aerial view of a mountain trail dotted with headlamps at dusk"

### North Pier
- Client: North Pier Coffee Roasters · Year: 2025 · Category: Brand · Featured
- Tagline: An identity that smells like salt and roasted beans.
- Services: Brand identity, Motion system, Packaging, Art direction
- Overview:
  - North Pier roasts at the end of a working pier, and their old brand looked like it came from anywhere. We built a new identity from the place itself: fog greys, copper from the roaster, and a wordmark that rolls like a slow tide.
  - The motion system gives every touchpoint the same calm pace, from the menu screens behind the counter to the bag reveal in their launch reel. Nothing moves faster than a wave.
- Alt: hero/cover "A copper coffee roaster inside a pier-side roastery at dawn"; g1 "A barista pouring coffee with a foggy sea behind"; g2 "Coffee beans, a copper scoop and a plain kraft bag"; g3 "A pier cabin at dawn with one warm window"

### Pulsegrid
- Client: Pulsegrid · Year: 2026 · Category: Digital · Featured
- Tagline: A product story you can play with.
- Services: Interactive design, Motion, Web development, Launch film
- Overview:
  - Pulsegrid is a pocket sequencer for live performers. The launch site needed to show how it feels on stage, so we turned the product story into an interactive grid that answers scroll and touch the way the app answers a beat.
  - Every section runs on the same four-bar loop. The neon palette came straight from the app’s own interface, pushed brighter for the dark of a club.
- Alt: hero/cover "A music producer silhouetted against a neon light grid"; g1 "A phone resting on a DJ mixer under neon waveform light"; g2 "A concert crowd with sweeping light trails"; g3 "A producer’s desk with waveform monitors and neon underglow"

### Fieldnotes
- Client: Marrow Fen Trust · Year: 2024 · Category: Film
- Tagline: Five short films about slow, patient work.
- Services: Documentary, Direction, Edit, Colour grade
- Overview:
  - The Marrow Fen Trust restores wetlands one season at a time. We followed their field team for a year and made five short films, each built around a single task: counting birds, mapping water, planting willow in the fog.
  - We kept the camera still and the grade quiet, letting sage greens and soft dawn light do the work. The series now opens every volunteer induction the Trust runs.
- Alt: hero/cover "A wetland at dawn with a researcher and tripod in silhouette"; g1 "Hands holding a blank notebook among marsh grass"; g2 "Aerial view of a winding river delta"; g3 "Hands planting a sapling in fog"

### Maison Verre
- Client: Maison Verre · Year: 2025 · Category: Brand
- Tagline: A campaign that lets the light do the talking.
- Services: Campaign, Art direction, Photography, Motion
- Overview:
  - Maison Verre blows every vessel by hand in a small studio. Their spring campaign needed to feel as slow and warm as the work, so we shot everything in window light and built the motion around refraction, not cuts.
  - Amber glass, cream linen and long shadows became the whole palette. The campaign ran in print, in store and as a set of six-second loops that never feel like ads.
- Alt: hero/cover "Amber glassware on linen in soft window light"; g1 "A glassblower shaping a molten vessel"; g2 "Close-up of amber vases on a cream surface"; g3 "An evening table with light refracting through glassware"

### Low Orbit
- Client: Low Orbit Games · Year: 2024 · Category: Digital
- Tagline: A website for a board game set among the stars.
- Services: Web design, Motion, Illustration direction, Development
- Overview:
  - Low Orbit Games publishes strategy games about small crews in big space. For their flagship title we designed a site that plays like opening the box: planets drift into place, the board unfolds, and the rules arrive one move at a time.
  - We built it around deep navy and warm table light, the colours of a game night that runs past midnight. Pre-orders sold out in the first week.
- Alt: hero/cover "Planet miniatures arranged on a star-map game board"; g1 "Close-up of planet tokens and dice"; g2 "Players seen from behind under string lights"; g3 "A miniature rocket against a nebula backdrop"
