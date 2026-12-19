# Code-made sound for y3e02: horn (train horn, far), rumble (distant train), ting, pad. No AI music.
import numpy as np, subprocess, sys
from scipy.signal import lfilter
SR=48000; rng=np.random.default_rng(23); out=sys.argv[1] if len(sys.argv)>1 else 'voice'
def save(name,a):
    a=a/np.max(np.abs(a))*0.9
    subprocess.run(['ffmpeg','-y','-v','error','-f','f64le','-ar',str(SR),'-ac','1','-i','-',f'{out}/{name}.wav'],input=a.astype(np.float64).tobytes(),check=True)
lp=lambda x,a: lfilter([1-a],[1,-a],x)
t=np.arange(int(0.6*SR))/SR
env=np.minimum(1,t/0.04)*np.minimum(1,(0.6-t)/0.12)
horn=sum(A*np.sign(np.sin(2*np.pi*f*t))*0.3+A*np.sin(2*np.pi*f*t) for f,A in [(311,1),(370,.8),(466,.6)])
save('horn',lp(horn*env,0.6))
n=int(6*SR); tt=np.arange(n)/SR
r=lp(rng.normal(0,1,n),0.996)*(1+0.3*np.sin(2*np.pi*2.2*tt))*np.minimum(1,tt/1.5)*np.minimum(1,(6-tt)/1.5); save('rumble',r)
t=np.arange(int(1.2*SR))/SR
save('ting',sum(A*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,A,d in [(1760,1,4),(2640,.4,6),(3520,.2,8)]))
n=int(5.5*SR); tt=np.arange(n)/SR
pad=sum(np.sin(2*np.pi*f*tt)*A for f,A in [(220,1),(277.2,.7),(329.6,.6),(440,.25)])*np.minimum(1,tt/1.2)*np.minimum(1,(5.5-tt)/1.5)
save('pad',pad*0.6)
