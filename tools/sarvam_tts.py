"""Generate a voice track with the Sarvam text-to-speech API.

Usage: python tools/sarvam_tts.py jobs/<batch>/voice.json out_dir
voice.json:
{
  "model": "bulbul:v3",
  "language_code": "ta-IN",
  "sample_rate": 48000,
  "gap_seconds": 0.45,
  "voices": {"paati": {"speaker": "ishita", "pace": 0.9}, "kavin": {"speaker": "advait"}},
  "lines": [{"id": "R1", "who": "paati", "text": "..."}, ...]
}
Writes one WAV per line, voice.wav (all lines joined with gaps) and timings.json
(start/end seconds of every line in voice.wav), so no silence detection is needed later.
"""
import base64, io, json, os, sys, time, wave
import urllib.request

cfg = json.load(open(sys.argv[1]))
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
key = os.environ["SARVAM_API_KEY"]
sr = int(cfg.get("sample_rate", 48000))
gap = float(cfg.get("gap_seconds", 0.45))


def tts(text, voice):
    body = {
        "text": text,
        "language_code": cfg.get("language_code", "ta-IN"),
        "speaker": voice["speaker"],
        "model": voice.get("model", cfg.get("model", "bulbul:v3")),
        "pace": voice.get("pace", 1.0),
        "speech_sample_rate": sr,
        "output_audio_codec": "wav",
    }
    for k in ("pitch", "loudness", "temperature"):
        if k in voice:
            body[k] = voice[k]
    req = urllib.request.Request(
        "https://api.sarvam.ai/text-to-speech",
        data=json.dumps(body).encode(),
        headers={"api-subscription-key": key, "Content-Type": "application/json"},
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return base64.b64decode(json.load(r)["audios"][0])
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:400]
            if e.code in (429, 500, 502, 503) and attempt < 3:
                time.sleep(5 * (attempt + 1)); continue
            if os.environ.get("SKIP_FAILED"):
                print(f"SKIP {voice['speaker']}: {e.code} {msg}"); return None
            raise SystemExit(f"Sarvam error {e.code} on line: {text[:40]}... {msg}")


frames, timings, t = [], [], 0.0
params = None
# Voice modulation: a line may carry "mood" (preset below) and/or its own
# pace / pitch / loudness / temperature, applied on top of the character's voice.
MOODS = {
    "calm":      {"pace": 1.00, "pitch": 0.00, "loudness": 1.0, "temperature": 0.5},
    "curious":   {"pace": 1.05, "pitch": 0.10, "loudness": 1.0, "temperature": 0.8},
    "excited":   {"pace": 1.12, "pitch": 0.20, "loudness": 1.2, "temperature": 0.9},
    "happy":     {"pace": 1.08, "pitch": 0.15, "loudness": 1.1, "temperature": 0.9},
    "surprised": {"pace": 1.10, "pitch": 0.25, "loudness": 1.1, "temperature": 0.9},
    "mystery":   {"pace": 0.94, "pitch": -0.05, "loudness": 0.9, "temperature": 0.6},
    "sad":       {"pace": 0.90, "pitch": -0.10, "loudness": 0.9, "temperature": 0.6},
    "teasing":   {"pace": 1.04, "pitch": 0.08, "loudness": 1.0, "temperature": 0.9},
}


def line_voice(line):
    v = dict(cfg["voices"][line["who"]])
    m = MOODS.get(line.get("mood", ""), None)
    if m:
        v["pace"] = round(v.get("pace", 1.0) * m["pace"], 3)
        v["pitch"] = round(max(-0.75, min(0.75, v.get("pitch", 0.0) + m["pitch"])), 3)
        v["loudness"] = round(v.get("loudness", 1.0) * m["loudness"], 3)
        v.setdefault("temperature", m["temperature"])
    for k in ("pace", "pitch", "loudness", "temperature"):
        if k in line:
            v[k] = line[k]
    return v


for line in cfg["lines"]:
    wav_bytes = tts(line["text"], line_voice(line))
    if wav_bytes is None:
        continue
    open(os.path.join(out, f"{line['id']}.wav"), "wb").write(wav_bytes)
    with wave.open(io.BytesIO(wav_bytes)) as w:
        if params is None:
            params = w.getparams()
        data = w.readframes(w.getnframes())
        dur = w.getnframes() / w.getframerate()
    frames.append(data)
    timings.append({"id": line["id"], "who": line["who"], "start": round(t, 3), "end": round(t + dur, 3)})
    t += dur
    silence = b"\x00" * (int(gap * params.framerate) * params.sampwidth * params.nchannels)
    frames.append(silence)
    t += gap

with wave.open(os.path.join(out, "voice.wav"), "wb") as w:
    w.setparams(params)
    for f in frames:
        w.writeframes(f)
json.dump(timings, open(os.path.join(out, "timings.json"), "w"), ensure_ascii=False, indent=1)
print(f"{len(timings)} lines, {t:.1f} s")
