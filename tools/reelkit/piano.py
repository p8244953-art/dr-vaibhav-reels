import numpy as np, wave, sys
from scipy.signal import fftconvolve, butter, sosfilt
SR=44100; DUR=float(sys.argv[1]); N=int((DUR+0.5)*SR)
rng=np.random.default_rng(3); out=np.zeros(N)
def hz(m): return 440*2**((m-69)/12)
def piano(m,t0,dur,amp):
    s=int(t0*SR); n=min(int((dur+2.5)*SR),N-s)
    if n<=0: return
    t=np.arange(n)/SR; f=hz(m); sig=np.zeros(n)
    for k,a in enumerate([1,0.5,0.28,0.16,0.09,0.05],1):
        fk=f*k*np.sqrt(1+0.0004*k*k); sig+=a*np.sin(2*np.pi*fk*t)*np.exp(-t*(1.2+0.9*k))
    att=np.minimum(1,t/0.006); rel=np.where(t>dur,np.exp(-(t-dur)*4),1)
    out[s:s+n]+=amp*sig*att*rel
def pad(ms,t0,dur,amp):
    s=int(t0*SR); n=min(int(dur*SR),N-s); t=np.arange(n)/SR
    env=np.minimum(1,t/1.2)*np.minimum(1,(dur-t)/1.2)
    sig=sum(np.sin(2*np.pi*hz(m)*t*(1+d))+0.0 for m in ms for d in (-0.002,0.002))
    out[s:s+n]+=amp*env*sig
BPM=68; B=60/BPM; bar=4*B
# E minor: Em - C - G - D  (original melody)
ch=[(52,[64,67,71]),(48,[64,67,72]),(55,[62,67,71]),(50,[62,66,69])]
mel=[[(0,71,1),(1,72,0.5),(1.5,71,0.5),(2,69,1),(3,67,1)],
     [(0,67,1.5),(1.5,69,0.5),(2,71,2)],
     [(0,74,1),(1,72,0.5),(1.5,71,0.5),(2,69,1.5),(3.5,67,0.5)],
     [(0,69,2),(2,66,1),(3,67,1)]]
t=0;k=0
while t<DUR:
    bass,tri=ch[k%4]
    piano(bass-12,t,bar,0.22); piano(bass,t+2*B,2*B,0.12)
    for j in range(8):  # soft broken chord
        n=tri[[0,1,2,1][j%4]]-12
        piano(n,t+j*B/2,B,0.07)
    if k>=1:
        for (b,m,d) in mel[k%4]: piano(m,t+b*B,d*B,0.16)
    pad([bass,tri[0],tri[2]],t,bar+0.6,0.018)
    t+=bar;k+=1
sos=butter(4,4500,'lp',fs=SR,output='sos'); out=sosfilt(sos,out)
ir_t=np.arange(int(2.6*SR))/SR; L=rng.standard_normal(len(ir_t))*np.exp(-ir_t*2.4); R=rng.standard_normal(len(ir_t))*np.exp(-ir_t*2.4)
L/=np.abs(L).sum()/30; R/=np.abs(R).sum()/30
wl=fftconvolve(out,L)[:N]; wr=fftconvolve(out,R)[:N]
st=np.stack([out*0.75+wl*0.45,out*0.75+wr*0.45],1)[:int(DUR*SR)]
fade=int(1.2*SR); st[-fade:]*=np.linspace(1,0,fade)[:,None]; st[:int(0.05*SR)]*=np.linspace(0,1,int(0.05*SR))[:,None]
st/=np.abs(st).max()/0.8
w=wave.open('piano.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
