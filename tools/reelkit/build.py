#!/usr/bin/env python3
"""Dr Vaibhav product-list reel builder (style of @doctorshailya "Top N products").
Usage: python3 build.py config.json   (paths in config are relative to this folder unless absolute)
Config keys:
  out: output mp4 path
  title1, title2: intro heading lines (e.g. "Oily Skin के लिए", "Top 4 Products")
  intro: {"ss":9.4,"dur":3.0,"heading":"top"|"bottom"}   clip from assets/raw_vaibhav.mp4; heading top if hand is UP in that clip, bottom if hand DOWN
  products: [{"cat":"Face Wash","photo":"products/x.png","checks":["...","...","..."],"pip":2.0}]   (3-5 items, 2.6 s each)
  cta: {"ss":13.4,"dur":2.8,"line":"Products के Link चाहिए?","keyword":"LINK","heading":"bottom"}
Raw clip notes (assets/raw_vaibhav.mp4, 26 s, silent, sitting in OPD): 9.4-12.4 finger points UP (heading top);
13.4-16.2 hand at chest pointing to self (heading bottom); other times sitting calmly (good for pip).
"""
import json, sys, os, math, subprocess, numpy as np, cv2, wave
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); P=lambda p: p if os.path.isabs(p) else os.path.join(HERE,p)
C=json.load(open(sys.argv[1])); STILLS=[float(x) for x in sys.argv[2:]]
W,H=1080,1920; FPS=24000/1001
FB=P('assets/Poppins-Bold.ttf'); FM=P('assets/Poppins-Medium.ttf'); RAW=P('assets/raw_vaibhav.mp4')
NAVY=(31,43,74); YEL=(255,214,64); BEIGE=(243,228,218)
def F(p,s): return ImageFont.truetype(p,s,layout_engine=ImageFont.Layout.RAQM)
def ease(t): t=min(max(t,0),1); return t*t*(3-2*t)
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def to_img(s):
    a=np.ndarray((s.get_height(),s.get_width(),4),np.uint8,s.get_data()).copy(); return Image.fromarray(a[:,:,[2,1,0,3]],'RGBA')
def pill(txt,font,fg,bg,padx=34,pady=18,r=30):
    d=ImageDraw.Draw(Image.new('RGBA',(10,10))); bb=d.textbbox((0,0),txt,font=font,anchor='lt'); w=bb[2]-bb[0]+2*padx; h=font.size+2*pady+10
    im=Image.new('RGBA',(w+40,h+40),(0,0,0,0)); sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((20,24,20+w,24+h),r,fill=(0,0,0,90)); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(8)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,20+w,20+h),r,fill=bg); d.text((20+w/2,20+h/2),txt,font=font,fill=fg,anchor='mm'); return im
HANDLE=pill('@dr_vaibhav_moghariya',F(FB,34),NAVY+(255,),(255,255,255,235),padx=26,pady=10,r=26)
def fit_font(txt,path,size,maxw):
    d=ImageDraw.Draw(Image.new('RGBA',(10,10))); f=F(path,size)
    while d.textlength(txt,font=f)>maxw and size>30: size-=2; f=F(path,size)
    return f
def title_card(l1,l2):
    im=Image.new('RGBA',(980,330),(0,0,0,0)); sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((20,30,960,320),40,fill=(0,0,0,120)); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(14)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,960,310),40,fill=(18,18,22,240))
    d.text((490,110),l1,font=fit_font(l1,FB,86,880),fill=YEL+(255,),anchor='mm'); d.text((490,220),l2,font=fit_font(l2,FB,104,880),fill=(255,255,255,255),anchor='mm')
    return im.resize((int(im.width*0.85),int(im.height*0.85)),Image.LANCZOS)
def cta_card(kw):
    im=Image.new('RGBA',(900,260),(0,0,0,0)); sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((20,30,880,250),40,fill=(0,0,0,120)); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(12)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,880,240),40,fill=YEL+(255,)); d.text((450,82),'Comment करो',font=F(FB,64),fill=(18,18,22,255),anchor='mm'); d.text((450,175),f'"{kw}"',font=fit_font(f'"{kw}"',FB,100,820),fill=(18,18,22,255),anchor='mm'); return im
def check():
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,70,70); c=cairo.Context(s); rr(c,4,4,62,62,12); c.set_source_rgb(0.22,0.72,0.3); c.fill()
    c.set_source_rgb(1,1,1); c.set_line_width(9); c.set_line_cap(1); c.set_line_join(1); c.move_to(18,36); c.line_to(31,49); c.line_to(53,22); c.stroke(); return to_img(s)
CHK=check()
def circ_badge(n):
    im=Image.new('RGBA',(200,200),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((10,10,190,190),fill=(20,20,24,255)); d.text((100,96),str(n),font=F(FB,120),fill=(255,255,255,255),anchor='mm'); return im
def black_bar(txt):
    im=Image.new('RGBA',(690,150),(0,0,0,0)); d=ImageDraw.Draw(im); d.rectangle((0,0,690,115),fill=(20,20,24,255)); d.rectangle((0,132,690,142),fill=(20,20,24,255)); d.text((345,58),txt,font=fit_font(txt,FB,92,640),fill=(255,255,255,255),anchor='mm'); return im
def slide(n,p):
    base=Image.new('RGBA',(W,H),BEIGE+(255,))
    g=np.zeros((H,W,4),np.uint8); g[:,:,:3]=255; g[:,:,3]=(np.clip(1-np.abs(np.arange(H)[:,None]-700)/900,0,1)*90).astype(np.uint8); base.alpha_composite(Image.fromarray(g,'RGBA'))
    L=[]
    ph=Image.open(P(p['photo'])).convert('RGBA'); sc=min(660/ph.width,800/ph.height); ph=ph.resize((int(ph.width*sc),int(ph.height*sc)),Image.LANCZOS)
    card=Image.new('RGBA',(760,880),(0,0,0,0)); sh=Image.new('RGBA',card.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((25,35,735,865),44,fill=(0,0,0,70)); card=Image.alpha_composite(card,sh.filter(ImageFilter.GaussianBlur(16)))
    m=Image.new('L',card.size,0); ImageDraw.Draw(m).rounded_rectangle((20,20,740,850),44,fill=255); card.paste(Image.new('RGBA',card.size,(255,255,255,255)),(0,0),m)
    card.alpha_composite(ph,(380-ph.width//2,435-ph.height//2)); L.append((card,W//2-380,500,0.05,'pop'))
    L.append((circ_badge(n),W//2-100,150,0.0,'pop')); L.append((black_bar(p['cat']),W//2-345,370,0.08,'fade'))
    for i,t in enumerate(p['checks'][:3]):
        row=Image.new('RGBA',(900,90),(0,0,0,0)); row.alpha_composite(CHK,(0,10)); ImageDraw.Draw(row).text((95,45),t,font=fit_font(t,FB,54,790),fill=(25,25,30,255),anchor='lm')
        L.append((row,150,1420+i*100,0.45+0.25*i,'up'))
    return base,L
def rawclip(ss,dur):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(dur+0.2),'-i',RAW,'-vf',f'fps={FPS},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W,3)
def pip(fr):
    sm=cv2.resize(fr,(216,384)); im=Image.fromarray(sm).convert('RGBA'); m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,215,383),28,fill=255); im.putalpha(m)
    out=Image.new('RGBA',(232,400),(0,0,0,0)); ImageDraw.Draw(out).rounded_rectangle((0,0,231,399),34,fill=(255,255,255,255)); out.alpha_composite(im,(8,8)); return out
def anim(base,L,tt):
    for o,x,y,t0,an in L:
        a=ease((tt-t0)/0.3)
        if a<=0: continue
        if an=='pop': s=0.8+0.2*a; o2=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s)))); x2=x+(o.width-o2.width)//2; y2=y+(o.height-o2.height)//2
        else: o2=o; x2=x; y2=y+(int(30*(1-a)) if an=='up' else 0)
        if a<1: o2=o2.copy(); o2.putalpha(Image.fromarray((np.array(o2.split()[3],np.float32)*a).astype(np.uint8)))
        base.alpha_composite(o2,(x2,y2))
    return base
def leak(fr,amt):
    if amt<=0: return fr
    ov=np.zeros_like(fr,np.float32); ov[:,:]=(255,140,40); yy=np.linspace(0,1,H)[:,None]; xx=np.linspace(0,1,W)[None,:]
    m=np.exp(-((xx-0.8)**2+(yy-0.2)**2)/0.15)[:,:,None]*amt
    return np.clip(fr*(1-m*0.6)+ov*m*0.6+fr*m*0.3,0,255).astype(np.uint8)
def tick_wav(cuts,dur,path):
    SR=44100; N=int(dur*SR); s=np.zeros(N); t=np.arange(int(0.06*SR))/SR
    tk=(np.sin(2*np.pi*1800*t)*0.6+np.sin(2*np.pi*900*t)*0.4)*np.exp(-t*90)
    for c in cuts:
        i=int(c*SR); e=min(i+len(tk),N); s[i:e]+=tk[:e-i]
    st=np.stack([s,s],1); w=wave.open(path,'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st/ max(1,np.abs(st).max())*0.8*32767).astype(np.int16).tobytes()); w.close()
I=C['intro']; PR=C['products']; CT=C['cta']; NS=len(PR)
SDS=[float(p.get('dur',2.6)) for p in PR]  # per-slide duration (voice-over reels set it from the narration)
ST=[I['dur']+sum(SDS[:i]) for i in range(NS+1)]; SD=max(SDS); PEND=ST[-1]
TOT=PEND+CT['dur']; cuts=ST[:]
tc=title_card(C['title1'],C['title2']); c1=pill(CT['line'],F(FB,60),(255,255,255,255),(18,18,22,235)); c2=cta_card(CT['keyword'])
def ypos(where,h): return 200 if where=='top' else 1300  # top kept below Instagram's 'Reels / Friends' bar (he asked 22 Dec)
intro=rawclip(I['ss'],I['dur']); cta=rawclip(CT['ss'],CT['dur']); slides=[slide(i+1,p) for i,p in enumerate(PR)]; pipc=[rawclip(p.get('pip',2.0+i*3.5),min(SDS[i],3.8)) for i,p in enumerate(PR)]
out_path=P(C['out']); tmp=out_path+'.video.mp4'
enc=None if STILLS else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24000/1001','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
for n in range(int(TOT*FPS)):
    t=n/FPS
    if STILLS and not any(abs(t-s)<0.5/FPS for s in STILLS): continue
    if t<I['dur']:
        hy=ypos(I.get('heading','top'),tc.height); hdy=1720 if I.get('heading','top')=='top' else 110
        im=anim(Image.fromarray(intro[min(n,len(intro)-1)]).convert('RGBA'),[(tc,W//2-tc.width//2,hy,0.2,'pop'),(HANDLE,W//2-HANDLE.width//2,hdy,0,'fade')],t)
    elif t<PEND:
        k=max(i for i in range(NS) if ST[i]<=t); tt=t-ST[k]; base,L=slides[k]; im=anim(base.copy(),L,tt)
        pc=pipc[k]; pf=pip(pc[int(tt*FPS)%len(pc)]); a=ease((tt-0.6)/0.3)
        if a>0: im.alpha_composite(pf,(W-pf.width-30,1000))
    else:
        tt=t-PEND; bot=CT.get('heading','bottom')=='bottom'
        y1,y2,hdy=(1260,1420,110) if bot else (200,360,1720)
        im=anim(Image.fromarray(cta[min(int(tt*FPS),len(cta)-1)]).convert('RGBA'),[(HANDLE,W//2-HANDLE.width//2,hdy,0,'fade'),(c1,W//2-c1.width//2,y1,0.1,'up'),(c2,W//2-c2.width//2,y2,0.4,'pop')],tt)
    out=np.array(im.convert('RGB')); dl=min(abs(t-c) for c in cuts)
    if dl<0.2: out=leak(out,1-dl/0.2)
    if STILLS: cv2.imwrite(os.path.join(os.path.dirname(out_path),f'still_{t:.2f}.jpg'),cv2.cvtColor(out,cv2.COLOR_RGB2BGR)); continue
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
d=os.path.dirname(out_path) or '.'
song=C.get('music')  # own songs (ElevenLabs, he asked 24 Dec: 5 modern Bollywood pop songs (not sad, not bhajan-like), a different one in every reel)
if not song:
    import glob, zlib
    SONGS=sorted(glob.glob(P('assets/music/bw*.mp3')))
    if SONGS:
        # rotate: next song after the one used by the previous reel (assets/music/last.txt)
        lastf=P('assets/music/last.txt'); last=open(lastf).read().strip() if os.path.exists(lastf) else ''
        names=[os.path.basename(x) for x in SONGS]
        i=(names.index(last)+1)%len(SONGS) if last in names else zlib.crc32(C['out'].encode())%len(SONGS)
        song=SONGS[i]; open(lastf,'w').write(names[i])
if song:
    subprocess.run(['ffmpeg','-v','error','-y','-stream_loop','-1','-i',P(song),'-t',f'{D:.3f}','-af',f'afade=t=in:d=0.3,afade=t=out:st={max(D-1.5,0):.3f}:d=1.5','-ar','48000','-ac','2',os.path.join(d,'piano.wav')],check=True)
else:
    subprocess.run(['python3',P('piano.py'),f'{D:.3f}'],cwd=d,check=True)
tick_wav(cuts+[TOT],D,os.path.join(d,'tick.wav'))
VO=C.get('vo')  # his own voice (ElevenLabs clone "Vaibhav voice"), 29 Dec: wav aligned to t=0
if VO:
    subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-i',os.path.join(d,'piano.wav'),'-i',os.path.join(d,'tick.wav'),'-i',P(VO),'-filter_complex','[3:a]aresample=48000,apad,loudnorm=I=-15:TP=-1.5[v];[1:a]volume=0.05[m];[2:a]volume=0.15[t];[v][m][t]amix=inputs=3:normalize=0:duration=shortest,alimiter=limit=0.9[a]','-map','0:v','-map','[a]','-t',f'{D:.3f}','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out_path],check=True)
else:
    subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-i',os.path.join(d,'piano.wav'),'-i',os.path.join(d,'tick.wav'),'-filter_complex','[1:a]volume=0.8[m];[2:a]volume=0.3[t];[m][t]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out_path],check=True)
os.remove(tmp)
# also a <3 MB copy (he asked 21 Dec): 2-pass x264 to ~2.75 MB
small=out_path[:-4]+'_3MB.mp4'; vb=int(2.75*8*1024*1024/D/1000-96)
subprocess.run(['ffmpeg','-v','error','-y','-i',out_path,'-c:v','libx264','-preset','slow','-b:v',f'{vb}k','-pass','1','-passlogfile',small+'.log','-an','-f','null','/dev/null'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',out_path,'-c:v','libx264','-preset','slow','-b:v',f'{vb}k','-pass','2','-passlogfile',small+'.log','-c:a','aac','-b:a','96k','-movflags','+faststart',small],check=True)
for f in os.listdir(d):
    if f.startswith(os.path.basename(small)+'.log'): os.remove(os.path.join(d,f))
# designed thumbnails (he asked 22 Dec: thumbnail in every reel)
import thumb as _th; _th.main(sys.argv[1], out_path[:-4])
print('done',out_path,round(D,2),'small',small,os.path.getsize(small))
