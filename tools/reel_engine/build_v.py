#!/usr/bin/env python3
"""Thinnai Talks vertical builder (ffmpeg + libass, no GPU, no browser).
Usage: build_v.py <episode_dir>   (reads <episode_dir>/plan_v.json, writes plan["out"])

plan_v.json
{
 "dur": 31.0, "out": "P05_riddle3_9x16.mp4", "fps": 30,
 "layout": "letterbox" | "full",          # letterbox = 16:9 picture on a blurred copy (riddle look); full = 9:16 cover
 "shots": [ {"t0":0, "t1":5.8, "src":"clips/shot51.mp4", "zoom":[1.0,1.08], "speed":1.0, "layout":"full"(optional)} ],
 "lines": [ {"id":"s1", "t0":0.15, "voice":"voice/s1.wav", "text":"…", "t1":5.8} ],   # bottom subtitle + voice
 "top":   [ {"t0":0, "t1":31, "text":"…"} ],                                        # big text in the top band
 "big":   [ {"t0":21.6, "t1":22.1, "text":"3"} ],                                    # huge centre text (countdown)
 "sfx":   [ {"t":0.0, "kind":"whoosh"|"ting"|"pop"} ],
 "ambience": 0.006
}
src may be an image (png/jpg/webp) or a video clip. Clips shorter than their slot are slowed to fit.
"""
import json, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, 'fonts')
ep = os.path.abspath(sys.argv[1])
P = json.load(open(os.path.join(ep, 'plan_v.json')))
W, H, FPS, SR = 1080, 1920, P.get('fps', 30), 48000
tmp = os.path.join(ep, '_build'); os.makedirs(tmp, exist_ok=True)

def run(cmd):
    subprocess.run(cmd, check=True)

def dur_of(f):
    o = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout
    try: return float(o.strip())
    except ValueError: return 0.0

def probe_wh(f):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout
    w, h = o.strip().split('\n')[0].split(',')[:2]
    return int(w), int(h)

IMG = ('.png', '.jpg', '.jpeg', '.webp')

def segment(i, s):
    src = os.path.join(ep, s['src']); L = round(s['t1'] - s['t0'], 3); n = max(1, round(L * FPS))
    lay = s.get('layout', P.get('layout', 'full')); z0, z1 = s.get('zoom', [1.0, 1.06])
    out = os.path.join(tmp, f'seg{i:02d}.mp4')
    is_img = src.lower().endswith(IMG)
    inp = ['-loop', '1', '-framerate', str(FPS), '-t', str(L), '-i', src] if is_img else ['-i', src]
    pre = ''
    if not is_img:
        d = dur_of(src) - s.get('start', 0)
        sp = min(1.0, d / L) if d > 0 else 1.0   # slow down a short clip to fill the slot
        sp = s.get('speed', sp)
        pre = f"trim=start={s.get('start',0)},setpts=(PTS-STARTPTS)/{sp},fps={FPS},"
    # zoom: per-frame rescale (eval=frame), then a fixed-size crop that can pan
    zd = s.get('zoom_dur', L)
    zexpr = f"({z0}+({z1}-{z0})*(1-pow(1-min(t/{zd},1),2)))"  # ease-out
    px, py = s.get('pan', [0.5, 0.5])
    zs = lambda w, h: f"scale=w='trunc({w}*{zexpr}/2)*2':h='trunc({h}*{zexpr}/2)*2':eval=frame:flags=bicubic"
    if lay == 'letterbox':
        sw, sh = probe_wh(src); fg_h = int(round(W * sh / sw / 2) * 2)
        fa = s.get('fg_aspect', P.get('fg_aspect'))  # e.g. 1.2 = crop the sides so faces are bigger
        fsw = int(round(fg_h * sw / sh / 2) * 2)
        if fa: fg_h = int(round(W / fa / 2) * 2); fsw = int(round(fg_h * sw / sh / 2) * 2)
        vf = (f"[0:v]{pre}split=2[a][b];"
              f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=28:2,eq=brightness=-0.12:saturation=0.9[bg];"
              f"[b]scale={max(fsw, W)}:{fg_h},{zs(max(fsw, W), fg_h)},crop={W}:{fg_h}:x='(iw-ow)*{px}':y='(ih-oh)*{py}'[fg];"
              f"[bg][fg]overlay=x=0:y='{s.get('fg_y', 560)}',format=yuv420p,trim=end_frame={n}[v]")
    else:
        vf = (f"[0:v]{pre}scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
              f"{zs(W, H)},crop={W}:{H}:x='(iw-ow)*{px}':y='(ih-oh)*{py}',format=yuv420p,trim=end_frame={n}[v]")
    run(['ffmpeg', '-y', '-v', 'error', *inp, '-filter_complex', vf, '-map', '[v]', '-r', str(FPS), '-an',
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', out])
    return out

def ass_time(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def esc(x):
    return x.replace('\n', '\\N')

def write_ass(path):
    st = P.get('style', {})
    sub_y = st.get('sub_margin', 330); top_y = st.get('top_margin', 250)
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Noto Sans Tamil,{st.get('sub_size',62)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,5,2,2,70,70,{sub_y},1
Style: Top,Noto Sans Tamil,{st.get('top_size',74)},&H0066E6FF,&H0066E6FF,&H00102040,&H64000000,1,0,0,0,100,100,0,0,1,6,3,8,60,60,{top_y},1
Style: Big,Noto Sans Tamil,{st.get('big_size',260)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,10,4,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for l in P.get('lines', []):
        if l.get('text'):
            ev.append(f"Dialogue: 1,{ass_time(l['t0'])},{ass_time(l['t1'])},Sub,,0,0,0,,{{\\fad({0 if l['t0']<0.2 else 80},60)}}{esc(l['text'])}")
    for l in P.get('top', []):
        ev.append(f"Dialogue: 2,{ass_time(l['t0'])},{ass_time(l['t1'])},Top,,0,0,0,,{{\\fad({0 if l['t0']<0.2 else 120},100)}}{esc(l['text'])}")
    for l in P.get('big', []):
        ev.append(f"Dialogue: 3,{ass_time(l['t0'])},{ass_time(l['t1'])},Big,,0,0,0,,{{\\fad(40,80)\\t(0,180,\\fscx118\\fscy118)\\t(180,360,\\fscx100\\fscy100)}}{esc(l['text'])}")
    open(path, 'w', encoding='utf-8').write(hdr + '\n'.join(ev) + '\n')

def wav(f):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(o, dtype=np.float32).astype(np.float64)

def mix_audio(path):
    mix = np.zeros(int(SR * P['dur']) + SR)
    def put(a, t):
        i = int(t * SR); a = a[:max(0, len(mix) - i)]; mix[i:i + len(a)] += a
    for l in P.get('lines', []):
        v = l.get('voice')
        if v and os.path.exists(os.path.join(ep, v)): put(wav(os.path.join(ep, v)) * l.get('gain', 1.0), l['t0'])
    rng = np.random.default_rng(3)
    for e in P.get('sfx', []):
        k = e['kind']; t = np.arange(int(SR * 1.2)) / SR
        if k == 'ting':
            a = (np.sin(2*np.pi*1568*t) + .5*np.sin(2*np.pi*3136*t)) * np.exp(-t*4) * .16
        elif k == 'pop':
            a = np.sin(2*np.pi*(500+900*np.exp(-t*30))*t) * np.exp(-t*25) * .25
        elif k == 'tick':
            a = np.sin(2*np.pi*2400*t) * np.exp(-t*80) * .2
        else:  # whoosh
            nz = rng.normal(0, 1, len(t)); env = np.exp(-((t - .25) / .12) ** 2)
            a = np.convolve(nz, np.ones(30) / 30, 'same') * env * .35
        put(a, e['t'])
    amb = P.get('ambience', 0.006)
    if amb:  # soft village ambience: filtered noise bed + rare bird-like chirps
        nz = np.convolve(rng.normal(0, 1, len(mix)), np.ones(200) / 200, 'same')
        mix += nz / (np.abs(nz).max() + 1e-9) * amb * 3
    mix = mix[:int(SR * P['dur'])]
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', path],
                   input=np.clip(mix, -1, 1).tobytes(), check=True)

segs = [segment(i, s) for i, s in enumerate(P['shots'])]
lst = os.path.join(tmp, 'list.txt')
open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(tmp, 'video.mp4')])
write_ass(os.path.join(tmp, 'text.ass'))
mix_audio(os.path.join(tmp, 'mix.wav'))
out = os.path.join(ep, P.get('out', 'reel_9x16.mp4'))
m = subprocess.run(['ffmpeg', '-hide_banner', '-i', os.path.join(tmp, 'mix.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
LN = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}"
      f":measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true")
ass = os.path.join(tmp, 'text.ass').replace(':', r'\:')
run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(tmp, 'video.mp4'), '-i', os.path.join(tmp, 'mix.wav'),
     '-vf', f"ass='{ass}':fontsdir='{FONT_DIR}':shaping=complex", '-map', '0:v', '-map', '1:a', '-t', str(P['dur']),
     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', str(FPS),
     '-af', LN, '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', out])
print(out)
