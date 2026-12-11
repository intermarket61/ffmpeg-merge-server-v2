# Launch plan · chemistry channel

Format locked: faceless animated explainers, 21 minutes, two a week, in the decoded style of
Carter Studios - Physics, with seven upgrades: computed chemistry, multi-language audio,
series map, Shorts from the same renders, a silent mascot, macro slow-motion, and Case Files.

Team: you (decisions, accounts, filming, uploads, community) and Claude in this repo
(kit code, scene building, script drafts, thumbnail text, weekly breakout scan).

Success gates are at the end. Everything else is sequencing.

---

## Phase 0 · Decisions (this week)

| # | Decision | Default if you do not choose |
|---|---|---|
| 1 | Channel name and handle (check YouTube, Instagram, TikTok) | none, this one is yours |
| 2 | Narrator: ElevenLabs voice id, licensed human, or you | ElevenLabs, calm, neutral accent |
| 3 | Mascot: a cyan electron with two expressions (curious, alarmed) | yes, as described |
| 4 | Filming rig: phone with 240 fps, clip-on macro lens, one lamp, black cloth | buy this week, under $120 |

Accounts to open: ElevenLabs (Creator tier covers two videos a week with dubs later),
a YouTube brand account, Instagram and TikTok under the same handle.

## Phase 1 · Build the kit (weeks 1 to 2)

Claude, in `chem-studio/`:
- [ ] `mascot.py`: the electron, two poses, three reusable actions (ride, flinch, settle)
- [ ] vertical render target (`--resolution 1080,1920`) and a `shorts/` scene template
- [ ] `seriesmap.py`: the periodic-table map that lights one cell per video, used in every outro
- [ ] computed chemistry, stage one: RDKit geometry feeding `atom()` and `bond()` so every
      molecule is drawn from real coordinates; stage two (orbitals via PySCF) in season one
- [ ] thumbnail renderer: hero molecule PNG plus the two text templates, two variants per video
- [ ] avatar and banner rendered from the kit once the name is chosen
- [ ] Case Files variant of the title card and warm tint preset

You:
- [ ] film the first ten macro shots (ink in water, salt dissolving, flame tests, crystal growth,
      candle smoke, rust time-lapse, soap breaking surface tension, sugar caramelising)
- [ ] YouTube channel created with upload defaults set (README step 1)
- [ ] toolchain installed and the smoke test rendered on your machine (README step 2)

## Phase 2 · Pre-launch bank (weeks 3 to 5)

Produce six finished videos before the first upload, so the cadence never slips.

| Ep | Title | Strand |
|---|---|---|
| 001 | Why Is Water Wet? (It Was Never About Water) | core |
| 002 | Fire Was NEVER About Burning. It's About... | core |
| 003 | Salt Is a Crime Scene: What Sodium Does to Chlorine | core |
| 004 | The Chemistry That Almost Killed a Generation (leaded petrol) | Case Files |
| 005 | Where Does Heat Go When Your Coffee Cools? | core |
| 006 | Nobody Explained the Periodic Table Like THIS | core |

Per video: Claude drafts the script to the beat sheet, you approve, voice is generated,
Claude builds scenes, renders overnight, you review, Claude cuts three Shorts, thumbnails
in two variants. Eighteen Shorts banked alongside.

## Phase 3 · Launch (week 6)

- Long videos Tuesday and Friday at the fixed slot (15:00 UTC to match the model, or your
  audience's evening once you have data).
- Shorts Monday, Wednesday, Saturday.
- Every video: chapters in the description, sources line, series map in the outro, end screen
  pointing to the two most related videos.
- Reply to every comment in the first 48 hours; pin a question that invites a correction.

## Phase 4 · Season one (weeks 6 to 14, episodes 1 to 16)

- Keep the bank at three videos ahead at all times.
- Case Files every fourth upload.
- Episode 10: start the 72-hour response engine. Claude runs the weekly vidIQ breakout scan
  every Monday and proposes one fast topic; you pick or pass.
- Episode 12: first ninety-minute mega-cut from the six energy-themed episodes.
- First video past 100K views: dub it into Spanish, Hindi and Portuguese as extra audio
  tracks, with localised titles and thumbnail text. Dub every later hit the same way.
- Multi-language only after a hit, never before; dubbing costs money per minute.

## Phase 5 · Review (end of week 14)

Decide season two on the gates below, not on feel.

## Weekly rhythm once running

| Day | You | Claude |
|---|---|---|
| Mon | approve script A, film one macro shot | breakout scan, draft script A, cut Shorts from last video |
| Tue | upload long video, voice script A | build scenes A |
| Wed | approve script B, review render A | draft script B, thumbnails A |
| Thu | voice script B | build scenes B, render A final |
| Fri | upload long video, review render B | render B, thumbnails B |
| Sat | Shorts upload, comments | assemble next mega-cut material |
| Sun | off | off |

## Budget

| Item | Cost |
|---|---|
| ElevenLabs Creator | about $22 a month; Pro when dubbing starts |
| Macro lens, lamp, cloth | under $120 once |
| vidIQ | already have |
| Manim, RDKit, PySCF, Blender | free |
| Optional: licensed human narrator | $150 to $400 per episode |

## Success gates

Measured on the first ten long videos.

| Metric | Gate | If below |
|---|---|---|
| Thumbnail click-through | above 5% | change template rotation, test shout vs question |
| Average view duration | above 40% (8.5 min of 21) | tighten beats 2 to 4, move subscribe ask |
| First-hour views on upload | rising week over week | Shorts cadence up, upload slot test |
| One video above 20x the median | by episode 10 | more Case Files, more kitchen-object hooks |
| Subscribers per 1,000 views | above 10 | mascot more present, series map stronger |

Hit three of five by episode ten and season two is a go at the same cadence.
Hit all five and add the third weekly long video.
