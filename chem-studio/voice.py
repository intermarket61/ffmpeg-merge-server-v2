"""Narration with word timestamps from ElevenLabs.

    export ELEVENLABS_API_KEY=...
    python voice.py scripts/001-water.md out/001

Writes out/001/voice.mp3 and out/001/captions.json (phrase cues with start/end seconds).
The captions file is what the caption scenes read, so the keyword flips land on the spoken beat.
Never put the key in this file; it is read from the environment."""
import base64, json, os, re, sys
import requests

VOICE_ID = os.environ.get("ELEVENLABS_VOICE_ID", "JBFqnCBsd6RMkjVDRZzb")  # pick a calm narrator in your account
MODEL_ID = "eleven_multilingual_v2"


def read_script(path):
    """Narration is every line of the script that is not a heading or a [visual cue]."""
    out = []
    for line in open(path, encoding="utf-8"):
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("["):
            continue
        out.append(s)
    return " ".join(out)


def tts_with_timestamps(text, api_key):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps"
    r = requests.post(url, headers={"xi-api-key": api_key, "Content-Type": "application/json"},
                      json={"text": text, "model_id": MODEL_ID,
                            "voice_settings": {"stability": 0.55, "similarity_boost": 0.8, "style": 0.15}},
                      timeout=300)
    r.raise_for_status()
    return r.json()


def phrases_from_alignment(align):
    """Group characters into phrases at , . ; : ? ! and newlines. One phrase = one caption."""
    chars, starts, ends = align["characters"], align["character_start_times_seconds"], align["character_end_times_seconds"]
    cues, buf, t0 = [], [], None
    for c, s, e in zip(chars, starts, ends):
        if t0 is None:
            t0 = s
        buf.append(c)
        if c in ".,;:?!":
            cues.append({"text": "".join(buf).strip(), "start": t0, "end": e})
            buf, t0 = [], None
    if buf:
        cues.append({"text": "".join(buf).strip(), "start": t0, "end": ends[-1]})
    return [c for c in cues if c["text"]]


def main(script_path, out_dir):
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        sys.exit("Set ELEVENLABS_API_KEY in your environment first.")
    os.makedirs(out_dir, exist_ok=True)
    text = read_script(script_path)
    data = tts_with_timestamps(text, key)
    with open(os.path.join(out_dir, "voice.mp3"), "wb") as f:
        f.write(base64.b64decode(data["audio_base64"]))
    cues = phrases_from_alignment(data["alignment"])
    json.dump(cues, open(os.path.join(out_dir, "captions.json"), "w"), indent=1)
    print(f"{len(cues)} caption cues, {cues[-1]['end']:.1f}s of narration")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
