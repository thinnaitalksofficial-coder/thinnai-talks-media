#!/usr/bin/env python3
"""Automatic technical gate (replaces most of Quality Gate F2 by hand). Usage: check.py video.mp4 [--short|--full]
Prints JSON {verdict, items}. A separate review agent still looks at a frame sheet for faces, crop and text."""
import json, re, subprocess, sys
v=sys.argv[1]; full='--full' in sys.argv
def run(a): return subprocess.run(a,capture_output=True,text=True).stderr+subprocess.run(a,capture_output=True,text=True).stdout
pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',v],capture_output=True,text=True).stdout)
vs=[s for s in pr['streams'] if s['codec_type']=='video'][0]; au=[s for s in pr['streams'] if s['codec_type']=='audio']
items=[]
def item(name,ok,val): items.append({'check':name,'ok':bool(ok),'value':val})
w,h=int(vs['width']),int(vs['height']); item('size',(w,h)==((1920,1080) if full else (1080,1920)),f'{w}x{h}')
d=float(pr['format']['duration']); item('length',(60<=d<=300) if full else (15<=d<=60),round(d,2))
item('audio present',len(au)==1,len(au))
if au: item('audio/video length match',abs(float(au[0].get('duration',d))-float(vs.get('duration',d)))<=0.05,[au[0].get('duration'),vs.get('duration')])
e=run(['ffmpeg','-nostats','-i',v,'-af','ebur128=peak=true','-f','null','-'])
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]); pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1])
item('loudness -15..-13 LUFS',-15<=I<=-13,I); item('true peak <= -1 dBTP',pk<=-1.0,pk)
b=run(['ffmpeg','-nostats','-i',v,'-vf','blackdetect=d=0.1:pix_th=0.10','-an','-f','null','-']); item('no black frames','black_start' not in b,b.count('black_start'))
fz=run(['ffmpeg','-nostats','-i',v,'-vf','freezedetect=n=0.003:d=1.5','-an','-f','null','-'])
starts=[float(x) for x in re.findall(r'freeze_start: ([\d.]+)',fz)]; item('no frozen stretch > 1.5 s (except last 5 s)',all(s>d-5 for s in starts),starts)
sil=run(['ffmpeg','-nostats','-i',v,'-af','silencedetect=n=-45dB:d=1.5','-vn','-f','null','-'])
ss=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',sil)]; item('no silence > 1.5 s (except end)',all(s>d-4 for s in ss),ss)
print(json.dumps({'verdict':'PASS' if all(i['ok'] for i in items) else 'FIX','items':items},ensure_ascii=False,indent=1))
