"""y2e02 code-made sound (no AI music): gasp sting, scratch, drum loop, hush, pop, chime, boing, birdsong, flute.
Run from the episode work dir: python3 sfx.py  -> writes voice/<name>.wav"""
import numpy as np, subprocess
from scipy.signal import lfilter
SR=48000; rng=np.random.default_rng(21)
def save(name,a,peak=0.9):
    a=a/np.max(np.abs(a))*peak
    subprocess.run(['ffmpeg','-y','-v','error','-f','f64le','-ar',str(SR),'-ac','1','-i','-',f'voice/{name}.wav'],input=a.astype(np.float64).tobytes(),check=True)
def lp(x,a): return lfilter([1-a],[1,-a],x)
def T(d): return np.arange(int(d*SR))/SR
# gasp sting: rising whoosh + bright hit
t=T(0.7); wh=lp(rng.normal(0,1,len(t)),0.9)*np.minimum(1,t/0.25)*np.exp(-np.maximum(0,t-0.25)*9)
hit=sum(np.sin(2*np.pi*f*t)*np.exp(-t*6) for f in (880,1320,1760))*(t>0.22)
save('gasp',wh*0.7+hit*0.4)
# scratch-scratch: 6 short filtered noise bursts over 2 s
n=int(2.0*SR); s=np.zeros(n); x=rng.normal(0,1,n); hi=x-lp(x,0.7)
for k in range(6):
    i=int((0.08+k*0.32)*SR); L=int(0.16*SR); e=np.sin(np.pi*np.arange(L)/L)
    s[i:i+L]+=hi[i:i+L]*e
save('scratch',s,0.6)
# fast drum: 2.2 s of quick toms
n=int(2.2*SR); d=np.zeros(n)
for k in range(int(2.2/0.14)):
    tt=T(0.12); f=110 if k%2 else 150; hitk=np.sin(2*np.pi*f*tt*(1-0.3*tt/0.12))*np.exp(-tt*28)
    i=int(k*0.14*SR); d[i:i+len(tt)]+=hitk[:max(0,n-i)]*(1.0 if k%4==0 else 0.6)
save('drum',d,0.55)
# hush: soft breath noise
t=T(0.9); save('hush',lp(rng.normal(0,1,len(t)),0.75)*np.sin(np.pi*t/0.9)**2,0.35)
# pop + warm chime
t=T(0.25); save('pop',np.sin(2*np.pi*(500-1200*t)*t)*np.exp(-t*30),0.7)
t=T(1.6); save('chime',sum(A*np.sin(2*np.pi*f*t)*np.exp(-t*dd) for f,A,dd in [(1046,1,2.5),(1568,.6,3),(2093,.35,4)]),0.5)
# boing
t=T(0.6); f=220+90*np.sin(2*np.pi*7*t)*np.exp(-t*4); ph=2*np.pi*np.cumsum(f)/SR; save('boing',np.sin(ph)*np.exp(-t*4),0.6)
# birdsong 2 s
n=int(2.0*SR); b=np.zeros(n)
for k in range(7):
    tt=T(0.11); f0=rng.uniform(2600,3800); c=np.sin(2*np.pi*(f0+1500*tt/0.11)*tt)*np.exp(-tt*25)
    i=int(rng.uniform(0,1.8)*SR); b[i:i+len(tt)]+=c
save('birds',b,0.35)
# flute: soft sine melody with vibrato, 8 s (C D E G E D C ...), fade in/out
notes=[523,587,659,784,659,587,523,659,784,880,784,659]; seg=[]
for f in notes:
    t=T(0.66); vib=1+0.004*np.sin(2*np.pi*5*t); env=np.minimum(1,t/0.08)*np.minimum(1,(0.66-t)/0.12)
    seg.append((np.sin(2*np.pi*f*vib*t)+0.25*np.sin(4*np.pi*f*vib*t))*env)
fl=np.concatenate(seg); tt=np.arange(len(fl))/SR; fl*=np.minimum(1,tt/0.6)*np.minimum(1,(tt[-1]-tt)/1.2)
air=lp(rng.normal(0,1,len(fl)),0.6)*0.03; save('flute',fl+air,0.3)
