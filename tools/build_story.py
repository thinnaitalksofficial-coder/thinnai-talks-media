"""Thinnai Talks story Short builder (full-frame 9:16).

Scenes come from a JSON plan: each scene = image (or clip), voice line ids, extra hold seconds,
camera mode ("zoom" = slow centred zoom, "pan" = full-height pan from x0 to x1, 0..1 of width),
optional "sfx": "bell", optional "big" text shown large in the middle.
Env: PLAN (json), VDIR (folder with <id>.wav lines), IDIR (images), ODIR (out), CLIPS "scene=path,..."
"""
import json, os, subprocess, wave
import numpy as np

P = json.load(open(os.environ["PLAN"]))
V, I, O = os.environ["VDIR"], os.environ["IDIR"], os.environ["ODIR"]
CLIPMAP = dict(x.split("=", 1) for x in os.environ.get("CLIPS", "").split(",") if x)
os.makedirs(O, exist_ok=True)
FPS, SR = 30, 48000
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS)]
def run(c): subprocess.run(c, check=True)

TEXT = {l["id"]: l["text"] for l in json.load(open(P["voice_job"]))["lines"]}
GOLD = P.get("gold", [])

def read(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32); sr = w.getframerate(); w.close()
    assert sr == SR, sr
    nz = np.where(np.abs(a) > 300)[0]
    return a[max(nz[0] - 480, 0): nz[-1] + 2400]

def bell(t0, n=2):
    out = []
    for k in range(n):
        tt = np.arange(int(0.55 * SR)) / SR
        s = (np.sin(2*np.pi*2093*tt) + 0.5*np.sin(2*np.pi*3136*tt) + 0.25*np.sin(2*np.pi*4186*tt)) * np.exp(-tt*7)
        out.append((t0 + k * 0.45, s * 9000))
    return out

audio, lines, scenes, sfx, t = [np.zeros(int(0.15 * SR))], [], [], [], 0.15
for sc in P["scenes"]:
    s0 = 0.0 if not scenes else t
    if sc.get("sfx") == "bell":
        sfx += bell(t + 0.15)
    for k, i in enumerate(sc.get("lines", [])):
        a = read(f"{V}/{i}.wav")
        lines.append((i, t, t + len(a) / SR, sc.get("sub_margin", 0))); audio.append(a); t += len(a) / SR
        g = 0.25 if k < len(sc["lines"]) - 1 else 0.35
        audio.append(np.zeros(int(g * SR))); t += g
    h = sc.get("hold", 0.0); audio.append(np.zeros(int(h * SR))); t += h
    scenes.append((sc, s0, t))
TOTAL = t + 0.2
voice = np.concatenate(audio + [np.zeros(int(0.4 * SR))])
for st, s in sfx:
    i0 = int(st * SR); voice[i0:i0 + len(s)] += s[: len(voice) - i0]
with wave.open(f"{O}/voice.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.clip(voice, -32767, 32767).astype(np.int16).tobytes())
tt = np.arange(int(TOTAL * SR)) / SR  # own soft pad, no copyright
pad = sum(np.sin(2 * np.pi * f * tt) for f in (261.6, 329.6, 392.0)) * 0.02
pad *= np.minimum(1, tt / 1.5) * np.minimum(1, (TOTAL - tt) / 1.5)
with wave.open(f"{O}/pad.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((pad * 32767).astype(np.int16).tobytes())

def seg(sc, dur, out, k):
    n = round(dur * FPS)
    src = CLIPMAP.get(sc["id"])
    x0, x1 = sc.get("x0", 0.5), sc.get("x1", 0.5)
    if src:  # moving clip: scale to full height, crop around x (pan if x0 != x1), slow to fill
        sl = max(1.0, min(1.6, dur / 5.06))
        fc = (f"[0]setpts=PTS*{sl:.3f},fps={FPS},tpad=stop_mode=clone:stop_duration=30,scale=-2:1920,"
              f"crop=1080:1920:'(iw-1080)*({x0}+({x1}-{x0})*n/{n})':0,format=yuv420p,setsar=1")
        run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-frames:v", str(n), *ENC, out]); return
    img = f"{I}/{sc['img']}.png"
    if sc.get("mode") == "pan":
        fc = (f"[0]scale=-2:2016,crop=1134:2016:'(iw-1134)*({x0}+({x1}-{x0})*n/{n})':0,scale=1080:1920,format=yuv420p,setsar=1")
    else:  # slow zoom centred on x0
        z = f"1+0.08*on/{n}" if k % 2 == 0 else f"1.08-0.08*on/{n}"
        fc = (f"[0]scale=-2:1920,crop=1080:1920:'(iw-1080)*{x0}':0,scale=2160:3840,"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={FPS},format=yuv420p,setsar=1")
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", img, "-filter_complex", fc, "-frames:v", str(n), *ENC, out])

segs = []
for k, (sc, a, b) in enumerate(scenes):
    out = f"{O}/seg{k}.mp4"; seg(sc, b - a, out, k); segs.append(out)
open(f"{O}/list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{O}/list.txt", "-c", "copy", f"{O}/video.mp4"])

def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f"{h}:{m:02d}:{s:05.2f}"
ev = [f"Dialogue: 0,{ts(0)},{ts(P.get('hook_seconds', 2.6))},Hook,,0,0,0,,{P['hook']}"]
for sc, a, b in scenes:
    if sc.get("big"): ev.append(f"Dialogue: 0,{ts(a + 0.1)},{ts(b)},Big,,0,0,0,,{sc['big']}")
    for j, txt in enumerate(sc.get("end_text", [])):
        ev.append(f"Dialogue: 0,{ts(a + 0.4 + j * 0.6)},{ts(TOTAL)},End{j+1},,0,0,0,,{txt}")
for i, a, b, mv in lines:
    words = TEXT[i].split(); chunks, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(cur) == 3 or (len(cur) >= 2 and len("".join(cur)) > 14) or len(w_) > 11 or w_[-1] in "!?…,.":
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    total = sum(len("".join(c)) for c in chunks); x = a
    for c in chunks:
        d = (b - a) * len("".join(c)) / total
        txt = " ".join(("{\\c&H0033D7FF&}" + w_ + "{\\c&HFFFFFF&}") if any(g in w_ for g in GOLD) else w_ for w_ in c)
        ev.append(f"Dialogue: 0,{ts(x)},{ts(x + d)},Sub,,0,0,{mv},,{txt}"); x += d
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,Noto Sans Tamil,80,&H0033D7FF,&H00FFFFFF,&H00201460,&H96000000,1,0,0,0,100,100,0,0,1,7,3,8,140,140,640,1
Style: Sub,Noto Sans Tamil,68,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,6,3,2,140,140,520,1
Style: Big,Noto Sans Tamil,120,&H0033D7FF,&H00FFFFFF,&H00201460,&H96000000,1,0,0,0,100,100,0,0,1,9,4,5,140,140,0,1
Style: End1,Noto Sans Tamil,72,&H0033D7FF,&H00FFFFFF,&H00202060,&H96000000,1,0,0,0,100,100,0,0,1,6,3,8,140,140,260,1
Style: End2,Noto Sans Tamil,60,&H00FFFFFF,&H00FFFFFF,&H00202060,&H96000000,1,0,0,0,100,100,0,0,1,5,3,8,140,140,400,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
open(f"{O}/subs.ass", "w").write(ass)
run(["ffmpeg", "-v", "error", "-y", "-i", f"{O}/video.mp4", "-i", f"{O}/voice.wav", "-i", f"{O}/pad.wav",
     "-filter_complex", "[1][2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.8:level=0,aresample=48000[a];"
     f"[0]tpad=stop_mode=clone:stop_duration=1,ass={O}/subs.ass:fontsdir=/root/.fonts[v]",
     "-map", "[v]", "-map", "[a]", *ENC, "-c:a", "aac", "-b:a", "160k", "-t", f"{TOTAL:.3f}", f"{O}/{P['out']}"])
print("scenes", [(sc["id"], round(a, 2), round(b, 2)) for sc, a, b in scenes], "total", round(TOTAL, 2))
