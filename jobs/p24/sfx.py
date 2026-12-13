import numpy as np, subprocess
SR=48000; rng=np.random.default_rng(11)
def save(name,a):
    a=a/np.max(np.abs(a))*0.9
    subprocess.run(['ffmpeg','-y','-v','error','-f','f64le','-ar',str(SR),'-ac','1','-i','-',f'voice/{name}.wav'],input=a.astype(np.float64).tobytes(),check=True)
def lp(x,a):  # one-pole lowpass
    y=np.zeros_like(x); v=0
    from scipy.signal import lfilter
    return lfilter([1-a],[1,-a],x)
# bell: brass ting
t=np.arange(int(0.9*SR))/SR
bell=sum(A*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,A,d in [(2650,1,7),(4090,.5,10),(6230,.25,14),(1320,.15,6)])
save('bell',bell)
# wind 0..12 s: lowpassed noise with gusts
n=int(12*SR); tt=np.arange(n)/SR
w=lp(rng.normal(0,1,n),0.985)*(0.55+0.45*np.sin(2*np.pi*0.23*tt)**2)
w*=np.minimum(1,tt/0.3)*np.minimum(1,(12-tt)/0.8); save('wind',w)
# thunder 3.5 s: crack then rumble
n=int(3.5*SR); tt=np.arange(n)/SR
crack=rng.normal(0,1,n)*np.exp(-tt*9)
rumble=lp(rng.normal(0,1,n),0.997)*np.exp(-tt*0.9)*(1+0.6*np.sin(2*np.pi*3.1*tt))*8
save('thunder',lp(crack,0.8)*0.6+rumble)
# rain 13 s: hiss (high band) + patter
n=int(13*SR); tt=np.arange(n)/SR
x=rng.normal(0,1,n); hi=x-lp(x,0.6); r=lp(hi,0.3)
pat=np.zeros(n); idx=rng.integers(0,n,4000); pat[idx]=rng.uniform(0.3,1,4000)*np.sign(rng.normal(0,1,4000))
r=r+lp(pat,0.5)*0.8
r*=np.minimum(1,tt/0.4)*np.minimum(1,(13-tt)/1.0); save('rain',r)
