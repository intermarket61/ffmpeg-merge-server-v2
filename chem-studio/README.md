# chem-studio · production kit for the chemistry channel

Everything on screen is generated from code in this folder, so the look stays identical across
hundreds of videos. The design decisions live in `brand.py`; the reusable drawing parts in
`scenes/library.py`; each video is a script in `scripts/` plus a handful of scenes.

The visual brief this implements: https://claude.ai/artifact/W7wA1KySTPYHb7KGhAxUsS

---

## Step 1 · Set up the channel (30 minutes, once)

1. **Create the channel** at youtube.com → profile → Create a channel. Use a brand account, not your
   personal one, so you can add an editor later.
2. **Name and handle.** The model uses "Studio name - Subject". Pick a name you can own as a word and
   check the handle is free on YouTube, Instagram and TikTok at the same time.
3. **Avatar.** One rendered molecule on black (the kit's water molecule works), 800×800, no text.
4. **Banner.** Black field, the channel name in the serif title voice, one line of promise
   ("Chemistry explained properly, no fluff"), 2560×1440 with the safe area 1546×423 centred.
5. **About text.** Three lines: what, for whom, cadence. Add a business email.
6. **Upload defaults** (Settings → Upload defaults): category Education, licence standard,
   "Altered or synthetic content" set honestly if you use a synthetic voice, comments on,
   language English, and a default description with the sources line and a chapters block.
7. **Monetisation prerequisites.** 1,000 subscribers and 4,000 public watch hours. Every upload is
   over 8 minutes so mid-rolls are available from day one of monetisation.

## Step 2 · Install the toolchain (20 minutes, once)

Manim needs Python 3.12 (3.13 currently fails on one dependency), Cairo, Pango and FFmpeg.

**macOS**
```bash
brew install python@3.12 cairo pango pkg-config ffmpeg
```
**Ubuntu / Debian**
```bash
sudo apt-get install -y python3.12 python3.12-venv libcairo2-dev libpango1.0-dev pkg-config ffmpeg
```
**Windows**: install Python 3.12 from python.org and FFmpeg from gyan.dev, then the pip step below
works without the Cairo and Pango packages (wheels are prebuilt).

Then, from this folder:
```bash
python3.12 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
Install the Manrope font from Google Fonts so captions match the brief (Manim falls back to the
system sans if it is missing; nothing breaks).

Smoke test, about 40 seconds:
```bash
manim -ql scenes/opener.py Opener
```
The file lands in `media/videos/opener/480p15/Opener.mp4`. If it plays, the pipeline works.

## Step 3 · Narration (per video, 5 minutes)

Get an ElevenLabs API key (Profile → API keys) and choose a voice. Set them in your shell, never in a file:
```bash
export ELEVENLABS_API_KEY=your_key
export ELEVENLABS_VOICE_ID=the_voice_id
```
```bash
python voice.py scripts/001-water.md out/001
```
This writes `out/001/voice.mp3` and `out/001/captions.json`, phrase-level cues with start and end
seconds. The cues are what keep the keyword colour flips on the spoken beat.

## Step 4 · Write the script (per video, the real work)

Copy `scripts/001-water.md` and follow its beat sheet. The timings are the model's, measured:

| Minute | Beat |
|---|---|
| 0:00 | Paradox hook: one sentence the viewer thinks they understand |
| 0:30 | Promise: name the single tool the proof uses |
| 0:50 | A person and a daydream: the history carries five minutes |
| 2:20 | The clue that does not fit |
| 4:15 | Subscribe ask, twenty seconds, after the first payoff |
| 4:45 | Two rules: the whole argument as two premises |
| 6:05 | The visual proof, turned up step by step |
| 9:55 | The deeper picture: a second model that explains the first |
| 13:40 | The companion effect: the other side of the coin |
| 15:15 | What your teacher simplified |
| 17:10 | Why can't we? The real-world ceiling |
| 19:00 | The twist in the title, never earlier |
| 20:05 | Recap, one thought to leave with, two videos to watch next |

Rules: every section ends with a question the next one answers; a visual cue in `[brackets]`
at least every 15 seconds of narration; about 145 words per minute, so 21 minutes is 3,000 words.

## Step 5 · Scenes (per video, 1 to 3 hours)

Each video is a list of scenes in `build.sh`. Reuse what exists:

| Part | Where | What it gives you |
|---|---|---|
| `Opener` | `scenes/opener.py` | The zoom ladder (glass → drop → molecule → bond → electron) and the title card |
| `Ledger` | `scenes/ledger.py` | Energy diagram draw-on, Ea marker, catalyst transform, term-by-term equation |
| `Counter` | `scenes/counter.py` | Number roll |
| `water()`, `atom()`, `bond()` | `scenes/library.py` | CPK-coloured ball-and-stick, real bond angles |
| `caption()`, `swap_caption()` | `scenes/library.py` | Spoken captions with the keyword in an accent colour |
| `title_card()` | `scenes/library.py` | Serif-voice chapter card with the red underline |

Write a new scene by copying `ledger.py`, keeping the imports and `self.camera.background_color`.
Preview any scene fast with `-ql`; `-qh` is the 1080p60 delivery render.

## Step 6 · Build and mux (per video, 10 to 40 minutes of render)

```bash
QUALITY=l ./build.sh 001     # fast preview of the whole cut
./build.sh 001               # 1080p60 delivery
```
It renders every scene in order, concatenates them, and lays `out/001/voice.mp3` under the picture
(plus `assets/drone.mp3` at -14 dB if you add one). Output: `out/001/final.mp4`.

The last comment in `build.sh` shows the one-line swap to send the mux to your deployed
FFmpeg merge server instead of running FFmpeg locally.

## Step 7 · Thumbnail and upload (per video, 20 minutes)

1. Render the hero molecule once at thumbnail size (a `Scene` with just the molecule, `-s` saves a PNG).
2. Composite the text in either template: serif question with a red underline under the key noun,
   or one-line all-caps shout. At most four words. Text in the top third, never over the molecule.
3. Upload at the same slot every time (the model uses 15:00 UTC). Add chapters in the description
   from the beat sheet timings. Two thumbnail variants for YouTube's A/B test.

## Cadence

Two videos a week at this standard beats three at the model's. Batch: write two scripts on day 1,
voice both on day 2, build scenes on days 3 and 4, render overnight, thumbnails on day 5.

## Decisions still open

- Channel name and handle.
- Narrator voice: synthetic (ElevenLabs), licensed human, or your own.
- Real reaction footage: film on a black cloth with one lamp, license it, or add it after video 10.
