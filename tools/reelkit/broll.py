#!/usr/bin/env python3
"""Dr Vaibhav B-roll + voice-over reel builder (non-product reels, 29 Dec 2026).
Usage: python3 broll.py config.json [still_t ...]
Config:
  out: output mp4
  heading: small top heading shown on B-roll segments (y=200, below the Instagram bar)
  vo: voice-over wav (his ElevenLabs voice), aligned to t=0
  segs: [{"src":"raw" or path to a real (Pexels) clip, "ss":start, "dur":seconds,
          "big":optional big hook text (raw intro), "cap":caption line or list of [t_offset, text],
          "cta":optional keyword -> 'Comment करो "<kw>"' card}]
  thumb: {"ss": raw time with hand DOWN, "l1": big text, "l2": second line}
Raw clips of him are never zoomed (scaled to 1080x1920 only). Heading follows his hand:
raw 9.4-12.4 hand UP -> text top; 13.4-16.2 hand at chest -> card bottom.
"""
import json, sys, os, subprocess, glob, zlib, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); P=lambda p: p if os.path.isabs(p) else os.path.join(HERE,p)
C=json.load(open(sys.argv[1])); STILLS=[float(x) for x in sys.argv[2:]]
W,H=1080,1920; FPS=24000/1001
FB=P('assets/Poppins-Bold.ttf'); RAW=P('assets/raw_vaibhav.mp4')
NAVY=(31,43,74); YEL=(255,214,64)
def F(s): return ImageFont.truetype(FB,s,layout_engine=ImageFont.Layout.RAQM)
def ease(t): t=min(max(t,0),1); return t*t*(3-2*t)
def fitf(txt,size,maxw):
    d=ImageDraw.Draw(Image.new('RGBA',(10,10))); f=F(size)
    while d.textlength(txt,font=f)>maxw and size>30: size-=2; f=F(size)
    return f
def pill(txt,size,fg,bg,padx=34,pady=18,r=30,maxw=960):
    font=fitf(txt,size,maxw-2*padx)
    d=ImageDraw.Draw(Image.new('RGBA',(10,10))); bb=d.textbbox((0,0),txt,font=font,anchor='lt'); w=bb[2]-bb[0]+2*padx; h=font.size+2*pady+10
    im=Image.new('RGBA',(w+40,h+40),(0,0,0,0)); sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((20,24,20+w,24+h),r,fill=(0,0,0,90)); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(8)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,20+w,20+h),r,fill=bg); d.text((20+w/2,20+h/2),txt,font=font,fill=fg,anchor='mm'); return im
HANDLE=pill('@dr_vaibhav_moghariya',34,NAVY+(255,),(255,255,255,235),padx=26,pady=10,r=26)
def bigcard(l1,l2=None):
    im=Image.new('RGBA',(980,330 if l2 else 200),(0,0,0,0)); hh=im.height
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((20,30,960,hh-10),40,fill=(0,0,0,120)); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(14)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,960,hh-20),40,fill=(18,18,22,240))
    if l2: d.text((490,110),l1,font=fitf(l1,92,880),fill=YEL+(255,),anchor='mm'); d.text((490,220),l2,font=fitf(l2,80,880),fill=(255,255,255,255),anchor='mm')
    else: d.text((490,hh//2-10),l1,font=fitf(l1,92,880),fill=YEL+(255,),anchor='mm')
    return im.resize((int(im.width*0.85),int(im.height*0.85)),Image.LANCZOS)
def cta_card(kw):
    if isinstance(kw,list):  # share/follow card: [small line, big line]
        im=Image.new('RGBA',(900,260),(0,0,0,0)); sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((20,30,880,250),40,fill=(0,0,0,120)); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(12)))
        d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,880,240),40,fill=YEL+(255,)); d.text((450,78),kw[0],font=fitf(kw[0],56,820),fill=(18,18,22,255),anchor='mm'); d.text((450,170),kw[1],font=fitf(kw[1],92,820),fill=(18,18,22,255),anchor='mm'); return im
    im=Image.new('RGBA',(900,260),(0,0,0,0)); sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((20,30,880,250),40,fill=(0,0,0,120)); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(12)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,880,240),40,fill=YEL+(255,)); d.text((450,82),'Comment करो',font=F(64),fill=(18,18,22,255),anchor='mm'); d.text((450,175),f'"{kw}"',font=fitf(f'"{kw}"',100,820),fill=(18,18,22,255),anchor='mm'); return im
def clip(src,ss,dur,speed=1.0,w=W,h=H):
    path=RAW if src=='raw' else P(src)
    sp=f'setpts={1/speed:.4f}*PTS,' if speed!=1.0 else ''
    vf=f'{sp}fps={FPS},scale={w}:{h}' if src=='raw' else f'{sp}fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}'
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(dur*speed+0.2),'-i',path,'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    a=np.frombuffer(p.stdout,np.uint8).reshape(-1,h,w,3)
    if len(a)<dur*FPS:  # short clip: hold last frame
        a=np.concatenate([a,np.repeat(a[-1:],int(dur*FPS)-len(a)+2,0)])
    return a
def leak(fr,amt):
    if amt<=0: return fr
    ov=np.zeros_like(fr,np.float32); ov[:,:]=(255,140,40); yy=np.linspace(0,1,H)[:,None]; xx=np.linspace(0,1,W)[None,:]
    m=np.exp(-((xx-0.8)**2+(yy-0.2)**2)/0.15)[:,:,None]*amt
    return np.clip(fr*(1-m*0.6)+ov*m*0.6+fr*m*0.3,0,255).astype(np.uint8)
def put(base,o,x,y,a):
    if a<=0: return
    if a<1: o=o.copy(); o.putalpha(Image.fromarray((np.array(o.split()[3],np.float32)*a).astype(np.uint8)))
    base.alpha_composite(o,(x,y))
def tick_wav(cuts,dur,path):
    import wave
    SR=44100; N=int(dur*SR); s=np.zeros(N); t=np.arange(int(0.06*SR))/SR
    tk=(np.sin(2*np.pi*1800*t)*0.6+np.sin(2*np.pi*900*t)*0.4)*np.exp(-t*90)
    for c in cuts:
        i=int(c*SR); e=min(i+len(tk),N); s[i:e]+=tk[:e-i]
    st=np.stack([s,s],1); w=wave.open(path,'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st/max(1,np.abs(st).max())*0.8*32767).astype(np.int16).tobytes()); w.close()

SG=C['segs']; ST=[sum(s['dur'] for s in SG[:i]) for i in range(len(SG)+1)]; TOT=ST[-1]; cuts=ST[:-1]
HEAD=pill(C['heading'],50,(255,255,255,255),(18,18,22,230)) if C.get('heading') else None
CL=[clip(s['src'],s['ss'],s['dur'],s.get('speed',1.0)) for s in SG]
# his clip small at the bottom (he asked 29 Dec: no lip-sync, so never full screen; small box in between)
PW,PH=300,533
def pipmask():
    m=Image.new('L',(PW,PH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,PW-1,PH-1),34,fill=255); return m
PM=pipmask(); PIPS=[clip('raw',s['pip'],s['dur'],1.0,PW,PH) if s.get('pip') is not None else None for s in SG]
def pipframe(a):
    fr=Image.new('RGBA',(PW+16,PH+16),(0,0,0,0)); ImageDraw.Draw(fr).rounded_rectangle((0,0,PW+15,PH+15),40,fill=(255,255,255,255))
    im=Image.fromarray(a).convert('RGBA'); fr.paste(im,(8,8),PM); return fr
def caps(s):
    c=s.get('cap')
    if not c: return []
    if isinstance(c,str): c=[[0.15,c]]
    return [(t,pill(x,58,(20,20,24,255),(255,255,255,245))) for t,x in c]
CAPS=[caps(s) for s in SG]; BIG=[bigcard(*s['big']) if s.get('big') else None for s in SG]; CTA=[cta_card(s['cta']) if s.get('cta') else None for s in SG]
out_path=P(C['out']); tmp=out_path+'.video.mp4'; d=os.path.dirname(out_path)
enc=None if STILLS else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24000/1001','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
for n in range(int(TOT*FPS)):
    t=n/FPS
    if STILLS and not any(abs(t-s)<0.5/FPS for s in STILLS): continue
    k=max(i for i in range(len(SG)) if ST[i]<=t); tt=t-ST[k]; s=SG[k]
    im=Image.fromarray(CL[k][min(int(tt*FPS),len(CL[k])-1)]).convert('RGBA')
    raw=s['src']=='raw'
    if raw:
        top=s.get('text','top')=='top'
        if BIG[k]: put(im,BIG[k],W//2-BIG[k].width//2,200 if top else 1300,ease((tt-0.15)/0.3))
        if CTA[k]:
            c1=CAPS[k][0][1] if CAPS[k] else None
            if c1: put(im,c1,W//2-c1.width//2,1260,ease((tt-0.1)/0.3))
            put(im,CTA[k],W//2-CTA[k].width//2,1420,ease((tt-0.4)/0.3))
        elif CAPS[k] and not BIG[k]:
            for t0,cp in CAPS[k]: pass
        put(im,HANDLE,W//2-HANDLE.width//2,1720 if top else 110,1)
        if BIG[k] and CAPS[k]:
            cur=[cp for t0,cp in CAPS[k] if tt>=t0]
            if cur: cp=cur[-1]; put(im,cp,W//2-cp.width//2,500 if top else 1560,ease((tt-[t0 for t0,c in CAPS[k] if c is cp][0])/0.25))
    else:
        if s.get('zoom'):
            z=1+s['zoom']*min(tt/s['dur'],1); zw,zh=int(W/z),int(H/z); im=im.crop(((W-zw)//2,(H-zh)//2,(W-zw)//2+zw,(H-zh)//2+zh)).resize((W,H),Image.BILINEAR)
        if BIG[k]:
            put(im,BIG[k],W//2-BIG[k].width//2,200,ease((tt-0.05)/0.25))
        elif HEAD: put(im,HEAD,W//2-HEAD.width//2,200,1)
        low=PIPS[k] is not None or CTA[k] is not None
        cur=[(t0,cp) for t0,cp in CAPS[k] if tt>=t0]
        if cur:
            t0,cp=cur[-1]; a=ease((tt-t0)/0.25); put(im,cp,W//2-cp.width//2,(880 if CTA[k] else 1150 if low else 1330)+int(25*(1-a)),a)
        if CTA[k]: put(im,CTA[k],W//2-CTA[k].width//2,990,ease((tt-0.4)/0.3))
        if PIPS[k] is not None:
            pf=pipframe(PIPS[k][min(int(tt*FPS),len(PIPS[k])-1)]); a=ease(tt/0.25)*ease((s['dur']-tt)/0.25); put(im,pf,W-pf.width-36,1330+int(40*(1-a)),a)
            put(im,HANDLE,40,1760,1)
        else: put(im,HANDLE,W//2-HANDLE.width//2,1720,1)
    out=np.array(im.convert('RGB')); dl=min(abs(t-c) for c in cuts)
    if dl<0.2: out=leak(out,1-dl/0.2)
    if STILLS: cv2.imwrite(os.path.join(d,f'still_{t:.2f}.jpg'),cv2.cvtColor(out,cv2.COLOR_RGB2BGR)); continue
    enc.stdin.write(out.tobytes())
if STILLS: sys.exit()
p2=subprocess.Popen(['ffmpeg','-v','error','-i',P('assets/endcard.mp4'),'-vf',f'fps={FPS}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); m=0; last=None
while True:
    b=p2.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    last=np.frombuffer(b,np.uint8).reshape(H,W,3); enc.stdin.write((leak(last,1-m/5) if m<5 else last).tobytes()); m+=1
for _ in range(int(1.5*FPS)): enc.stdin.write(last.tobytes())
enc.stdin.close(); enc.wait()
D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',tmp]))
SONGS=sorted(glob.glob(P('assets/music/bw*.mp3'))); lastf=P('assets/music/last.txt'); lastn=open(lastf).read().strip() if os.path.exists(lastf) else ''
names=[os.path.basename(x) for x in SONGS]; i=(names.index(lastn)+1)%len(SONGS) if lastn in names else zlib.crc32(C['out'].encode())%len(SONGS)
song=SONGS[i]; open(lastf,'w').write(names[i])
subprocess.run(['ffmpeg','-v','error','-y','-stream_loop','-1','-i',song,'-t',f'{D:.3f}','-af',f'afade=t=in:d=0.3,afade=t=out:st={max(D-1.5,0):.3f}:d=1.5','-ar','48000','-ac','2',os.path.join(d,'piano.wav')],check=True)
tick_wav(cuts+[TOT],D,os.path.join(d,'tick.wav'))
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-i',os.path.join(d,'piano.wav'),'-i',os.path.join(d,'tick.wav'),'-i',P(C['vo']),'-filter_complex','[3:a]aresample=48000,highpass=f=120,lowpass=f=12000,afftdn=nr=30:nf=-45:tn=1,agate=threshold=0.02:ratio=10:range=0.03:attack=3:release=150,loudnorm=I=-15:TP=-1.5:linear=true,apad[v];[1:a]volume=0.05[m];[2:a]volume=0.15[t];[v][m][t]amix=inputs=3:normalize=0:duration=shortest,alimiter=limit=0.9[a]','-map','0:v','-map','[a]','-t',f'{D:.3f}','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out_path],check=True)
os.remove(tmp)
small=out_path[:-4]+'_3MB.mp4'; vb=int(2.75*8*1024*1024/D/1000-96)
subprocess.run(['ffmpeg','-v','error','-y','-i',out_path,'-c:v','libx264','-preset','slow','-b:v',f'{vb}k','-pass','1','-passlogfile',small+'.log','-an','-f','null','/dev/null'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',out_path,'-c:v','libx264','-preset','slow','-b:v',f'{vb}k','-pass','2','-passlogfile',small+'.log','-c:a','aac','-b:a','96k','-movflags','+faststart',small],check=True)
for f in os.listdir(d):
    if f.startswith(os.path.basename(small)+'.log'): os.remove(os.path.join(d,f))
# thumbnails: his calm frame (hand DOWN, never zoomed) + big text; cover 1080x1920 and YouTube 1280x720
T=C['thumb']; fr=clip(T.get('src','raw'),T['ss'],0.1)[0]; base=Image.fromarray(fr).convert('RGBA')
g=np.zeros((H,W,4),np.uint8); g[:,:,3]=(np.clip((np.arange(H)[:,None]-900)/700,0,1)*200).astype(np.uint8); base.alpha_composite(Image.fromarray(g,'RGBA'))
dr=ImageDraw.Draw(base); f1=fitf(T['l1'],150,1000); dr.text((W//2,1080),T['l1'],font=f1,fill=YEL+(255,),anchor='mm',stroke_width=8,stroke_fill=(18,18,22,255))
l2=pill(T['l2'],80,(255,255,255,255),NAVY+(255,)); base.alpha_composite(l2,(W//2-l2.width//2,1190)); base.alpha_composite(HANDLE,(W//2-HANDLE.width//2,1620))
base.convert('RGB').save(out_path[:-4]+'_cover.jpg',quality=92)
yt=Image.new('RGB',(1280,720),(18,18,22)); ph=Image.fromarray(fr).resize((405,720)); yt.paste(ph,(875,0)); dy=ImageDraw.Draw(yt)
dy.text((440,300),T['l1'],font=fitf(T['l1'],110,800),fill=YEL,anchor='mm'); dy.text((440,430),T['l2'],font=fitf(T['l2'],72,800),fill=(255,255,255),anchor='mm')
yt.save(out_path[:-4]+'_yt.jpg',quality=92)
print('done',out_path,round(D,2),'small',small,os.path.getsize(small))
