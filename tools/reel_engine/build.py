#!/usr/bin/env python3
"""Thinnai Talks reel engine: plan.json + Canva stills + Sarvam voice lines -> finished vertical Short.
Usage: build.py <episode_dir> [--lib /path/to/lemo-opuscar]
episode_dir holds plan.json, img/<name>.png (1920x1080 Canva exports or 9:16 stills; any size), optional clip frames img/<clip>/0001.jpg.. used by a shot with "seq":{"n","fps","start"}, voice/<line_id>.wav.
plan.json: {"dur":29.5,"shots":[{"t0","t1","img","from":{"x","y","z"},"to":{...}}],
 "lines":[{"id","t0","t1","text","size"}],"bells":[10.9],"rattle":[14.0,3.0],"end":{"t":25,"text":"..."},"out":"name.mp4"}
Voice line i starts at its t0; text shows from t0 to t1 (keep t1 >= t0 + speech + 0.3 s)."""
import json, os, shutil, subprocess, sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ep=os.path.abspath(sys.argv[1])
LIB=sys.argv[sys.argv.index('--lib')+1] if '--lib' in sys.argv else os.environ.get('LIB','')
P=json.load(open(f'{ep}/plan.json')); SR=48000
for f in ('index.html',): shutil.copy(f'{HERE}/{f}', f'{ep}/{f}')
os.makedirs(f'{ep}/fonts',exist_ok=True)
if not os.path.exists(f'{ep}/fonts/NotoSansTamil.ttf'): shutil.copy(f'{HERE}/fonts/NotoSansTamil.ttf', f'{ep}/fonts/NotoSansTamil.ttf')
def wav(f):
    o=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(o,dtype=np.float32).astype(np.float64)
mix=np.zeros(int(SR*P['dur']))
def put(a,t):
    i=int(t*SR); mix[i:i+len(a)]+=a[:max(0,len(mix)-i)]
for l in P['lines']:
    if os.path.exists(f"{ep}/voice/{l['id']}.wav"): put(wav(f"{ep}/voice/{l['id']}.wav"), l['t0'])
for tb in P.get('bells',[]):  # brass bell: Valu's sound logo
    tt=np.arange(int(1.6*SR))/SR; put((np.sin(2*np.pi*1320*tt)+.6*np.sin(2*np.pi*2666*tt)+.3*np.sin(2*np.pi*3960*tt))*np.exp(-tt*3.2)*.18, tb)
if P.get('rattle'):
    t0,dur=P['rattle']; rng=np.random.default_rng(7)
    for k in range(int(dur/0.11)):
        n=int(.05*SR); tt=np.arange(n)/SR; put(rng.normal(0,1,n)*np.exp(-tt*90)*.05+np.sin(2*np.pi*2200*tt)*np.exp(-tt*60)*.03, t0+k*.11+rng.uniform(0,.04))
tt=np.arange(len(mix))/SR; mix+=.004*np.sin(2*np.pi*4300*tt)*(.5+.5*np.sign(np.sin(2*np.pi*14*tt)))*(.5+.5*np.sin(2*np.pi*.3*tt))
subprocess.run(['ffmpeg','-y','-v','error','-f','f64le','-ar',str(SR),'-ac','1','-i','-',f'{ep}/mix.wav'],input=np.clip(mix,-1,1).tobytes(),check=True)
env=dict(os.environ); env.setdefault('PLAYWRIGHT_CHROME','/usr/bin/google-chrome')
subprocess.run(['node','core/render/video.mjs',ep,'--fps','24','--workers','4','--size','1080x1920','--out',f'{ep}/video.mp4'],cwd=LIB,env=env,check=True)
out=f"{ep}/{P.get('out','reel.mp4')}"
subprocess.run(['ffmpeg','-y','-v','error','-i',f'{ep}/video.mp4','-i',f'{ep}/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',
 '-af','loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.8:level=0','-c:a','aac','-b:a','192k','-ar','48000','-shortest',out],check=True)
print(out)
