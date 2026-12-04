"""P03 (S08-E01) riddle #1 vertical build - pipeline test of the updated Video Editor agent.
Hook text card 0-2.5 s, 2-3-word captions with a gold key word, -14 LUFS, stills with slow moves.
"""
import json, os, subprocess, wave
import numpy as np

V = os.environ.get("VDIR","/home/claude/p03/voice"); PFX = os.environ.get("PFX",""); I = os.environ.get("IDIR","/home/claude/p03/img"); O = os.environ.get("ODIR","/home/claude/p03/out"); CLIPS = os.environ.get("CLIPS","")
os.makedirs(O, exist_ok=True)
FPS = 30
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS)]
def run(c): subprocess.run(c, check=True)

SC = [("s1", ["s1"], 0.0), ("s2", ["s2a", "s2b"], 0.0), ("s3", ["s3a", "s3b"], 0.0), ("s4", ["s4a", "s4b"], 0.0),
      ("cd", ["s5a", "s5b"], 1.6), ("s6", ["s6"], 0.4), ("end", ["s7a", "s7b"], 1.2)]
TEXT = {l["id"]: l["text"] for l in json.load(open(os.environ.get("JOB","/home/claude/thinnai-talks-media/jobs/p03/voice.json")))["lines"]}
GOLD = os.environ.get("GOLD","பெட்டி,இளநீர்,தண்ணி,மரத்துல,சொல்லுங்க,விடுகதை").split(",")

# ---- audio: trim each line, place with short gaps
def read(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32); sr = w.getframerate(); w.close()
    nz = np.where(np.abs(a) > 300)[0]
    return a[max(nz[0] - 480, 0): nz[-1] + 2400], sr
audio, lines, scenes, t = [], [], [], 0.25
sr = 48000
audio.append(np.zeros(int(0.25 * sr)))
for name, ids, extra in SC:
    s0 = t
    for k, i in enumerate(ids):
        a, sr = read(f"{V}/{PFX}{i}.wav")
        lines.append((i, t, t + len(a) / sr)); audio.append(a); t += len(a) / sr
        g = 0.3 if k < len(ids) - 1 else 0.45
        audio.append(np.zeros(int(g * sr))); t += g
    audio.append(np.zeros(int(extra * sr))); t += extra
    scenes.append((name, s0 if name != "s1" else 0.0, t))
TOTAL = t + 0.3
voice = np.concatenate(audio + [np.zeros(int(0.3 * sr))])
with wave.open(f"{O}/voice.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.clip(voice, -32767, 32767).astype(np.int16).tobytes())

# soft pad (own sound, no copyright): two quiet sine chords with slow fades
tt = np.arange(int(TOTAL * sr)) / sr
pad = sum(np.sin(2 * np.pi * f * tt) for f in (196, 246.9, 293.7)) * 0.025
pad *= np.minimum(1, tt / 2) * np.minimum(1, (TOTAL - tt) / 2)
with wave.open(f"{O}/pad.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((pad * 32767).astype(np.int16).tobytes())

# ---- video segments
def still(img, dur, out, vertical=False, zoom_in=True):
    n = round(dur * FPS)
    if vertical:  # full-frame portrait image, slow pan upward
        vf = (f"scale=1200:-2,crop=1080:1920:60:'(ih-1920)*(1-n/{n})',fps={FPS},format=yuv420p,setsar=1")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", img, "-vf", vf, "-frames:v", str(n), *ENC, out]); return
    z = f"1+0.06*on/{n}" if zoom_in else f"1.06-0.06*on/{n}"
    fc = (f"[0]scale=3413:1920,crop=1080:1920:1166:0,gblur=sigma=28,eq=brightness=-0.22:saturation=0.8[bg];"
          f"[0]scale=2880:1620,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x608:fps={FPS}[fg];"
          f"[bg][fg]overlay=0:560,format=yuv420p,setsar=1")
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", img, "-filter_complex", fc, "-frames:v", str(n), *ENC, out])

def clipseg(clip, dur, out):
    n = round(dur * FPS)
    sl = max(1.0, min(1.6, dur / 5.06))
    fc = (f"[0]setpts=PTS*{sl:.3f},fps={FPS},tpad=stop_mode=clone:stop_duration=30,split[a][b];"
          f"[a]scale=3413:1920,crop=1080:1920:1166:0,gblur=sigma=28,eq=brightness=-0.22:saturation=0.8[bg];"
          f"[b]scale=1080:624,crop=1080:608[fg];[bg][fg]overlay=0:560,format=yuv420p,setsar=1")
    run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-filter_complex", fc, "-frames:v", str(n), *ENC, out])

CLIPMAP = dict(x.split("=") for x in CLIPS.split(",") if x)
segs = []
for k, (name, a, b) in enumerate(scenes):
    out = f"{O}/seg{k}.mp4"
    img = {"s1": "s1", "s2": "s2", "s3": "s3", "s4": "s4", "cd": "s1", "s6": "s6", "end": "s1"}[name]
    if name in CLIPMAP and name != "end":
        clipseg(CLIPMAP[name], b - a, out)
    else:
        still(f"{I}/{img}_up.png", b - a, out, vertical=(name == "s4"), zoom_in=(k % 2 == 0))
    segs.append(out)
open(f"{O}/list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{O}/list.txt", "-c", "copy", f"{O}/video.mp4"])

# ---- subtitles: word cards of 2-3 words, key word gold
def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f"{h}:{m:02d}:{s:05.2f}"
ev = []
cd = next(s for s in scenes if s[0] == "cd")
ev.append(f"Dialogue: 0,{ts(0)},{ts(2.6)},Hook,,0,0,0,," + os.environ.get("HOOK","பச்சைப் பெட்டிக்குள்ள\\Nஎன்ன?"))
for i, (n_, lab) in enumerate([(3, "மூணு"), (2, "ரெண்டு"), (1, "ஒண்ணு")]):
    s5b = next(l for l in lines if l[0] == "s5b")
    st = s5b[1] + i * (s5b[2] - s5b[1]) / 3
    ev.append(f"Dialogue: 0,{ts(st)},{ts(st + (s5b[2] - s5b[1]) / 3 + (0.6 if n_ == 1 else 0))},Count,,0,0,0,,{n_}")
ev.append(f"Dialogue: 0,{ts(cd[1])},{ts(cd[2])},Tag,,0,0,0,,நீங்க சொல்லுங்க!")
end = next(s for s in scenes if s[0] == "end")
ev.append(f"Dialogue: 0,{ts(end[1] + 0.5)},{ts(TOTAL)},End2,,0,0,0,," + os.environ.get("ENDTXT","விடுகதை #2 நாளை!"))
for i, a, b in lines:
    if i == "s5b": continue
    words = TEXT[i].split()
    chunks, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(cur) == 3 or (len(cur) == 2 and len("".join(cur)) > 16) or w_[-1] in "!?…,.":
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    total = sum(len("".join(c)) for c in chunks); x = a
    for c in chunks:
        d = (b - a) * len("".join(c)) / total
        txt = " ".join(("{\\c&H0033D7FF&}" + w_ + "{\\c&HFFFFFF&}") if any(g in w_ for g in GOLD) else w_ for w_ in c)
        ev.append(f"Dialogue: 0,{ts(x)},{ts(x + d)},Sub,,0,0,0,,{txt}"); x += d
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,Noto Sans Tamil,78,&H0033D7FF,&H00FFFFFF,&H00201460,&H96000000,1,0,0,0,100,100,0,0,1,6,3,8,140,140,250,1
Style: Sub,Noto Sans Tamil,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,5,2,8,140,140,1270,1
Style: Tag,Noto Sans Tamil,64,&H0033D7FF,&H00FFFFFF,&H00201460,&H96000000,1,0,0,0,100,100,0,0,1,5,2,8,60,60,300,1
Style: Count,Noto Sans Tamil,260,&H00FFFFFF,&H00FFFFFF,&H00201460,&H96000000,1,0,0,0,100,100,0,0,1,10,4,5,0,0,0,1
Style: End2,Noto Sans Tamil,70,&H0033D7FF,&H00FFFFFF,&H00202060,&H96000000,1,0,0,0,100,100,0,0,1,5,2,8,140,140,300,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
open(f"{O}/p03.ass", "w").write(ass)

run(["ffmpeg", "-v", "error", "-y", "-i", f"{O}/video.mp4", "-i", f"{O}/voice.wav", "-i", f"{O}/pad.wav",
     "-filter_complex", "[1][2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.8:level=0,aresample=48000[a];"
     f"[0]tpad=stop_mode=clone:stop_duration=1,ass={O}/p03.ass:fontsdir=/root/.fonts[v]",
     "-map", "[v]", "-map", "[a]", *ENC, "-c:a", "aac", "-b:a", "160k", "-t", f"{TOTAL:.3f}",
     f"{O}/" + os.environ.get("OUTNAME","P03_S08E01_riddle1_TEST_9x16.mp4")])
print("scenes", [(n, round(a, 2), round(b, 2)) for n, a, b in scenes], "total", round(TOTAL, 2))
