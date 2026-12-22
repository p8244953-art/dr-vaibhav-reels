#!/usr/bin/env python3
"""Designed thumbnails for a product reel. Usage: python3 thumb.py cfg.json [out_prefix]
Writes <out>_cover.jpg (1080x1920, Instagram cover; text kept in the 4:5 grid-safe middle) and <out>_yt.jpg (1280x720)."""
import json, sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); P=lambda p: p if os.path.isabs(p) else os.path.join(HERE,p)
FB=P('assets/Poppins-Bold.ttf'); YEL=(255,214,64); NAVY=(31,43,74)
def F(s): return ImageFont.truetype(FB,s,layout_engine=ImageFont.Layout.RAQM)
def fit(t,size,maxw):
    d=ImageDraw.Draw(Image.new('RGB',(5,5)))
    while d.textlength(t,font=F(size))>maxw and size>28: size-=2
    return F(size)
def frame(ss):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',P('assets/raw_vaibhav.mp4'),'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-'],stdout=subprocess.PIPE).stdout
    return Image.fromarray(np.frombuffer(b,np.uint8).reshape(1920,1080,3))
def card(path,w,h):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),int(w*0.12),fill=(255,255,255,255))
    ph=Image.open(P(path)).convert('RGBA'); s=min((w-20)/ph.width,(h-20)/ph.height); ph=ph.resize((max(1,int(ph.width*s)),max(1,int(ph.height*s))),Image.LANCZOS)
    im.alpha_composite(ph,((w-ph.width)//2,(h-ph.height)//2)); return im
def shadow_text(img,xy,t,font,fill,anchor='mm',sw=8):
    ImageDraw.Draw(img).text(xy,t,font=font,fill=fill,anchor=anchor,stroke_width=sw,stroke_fill=(15,18,30))
def pill(img,cx,cy,t,font,fg,bg,padx=36,pady=18):
    d=ImageDraw.Draw(img); w=d.textlength(t,font=font); h=font.size+2*pady
    d.rounded_rectangle((cx-w/2-padx,cy-h/2,cx+w/2+padx,cy+h/2),h/2,fill=bg); d.text((cx,cy),t,font=font,fill=fg,anchor='mm')
def main(cfg_path,out=None):
    C=json.load(open(cfg_path)); out=out or P(C['out'])[:-4]
    cond=C.get('thumb_text') or C['title1'].replace(' के लिए','').strip()
    if not cond.endswith('?') and 'से पहले' not in cond: cond+='?'
    sub=C['title2']; prods=[p['photo'] for p in C['products']]
    fr=frame(C.get('thumb_ss',5.5)).convert('RGBA')  # calm frame, hand down (he asked 22 Dec: no raised hand in thumbnails)
    # --- cover 1080x1920
    cv=fr.copy(); g=np.zeros((1920,1080,4),np.uint8); g[:,:,3]=(np.clip((np.arange(1920)-700)/900,0,1)*200).astype(np.uint8)[:,None]; cv.alpha_composite(Image.fromarray(g,'RGBA'))
    shadow_text(cv,(540,1000),cond.upper() if cond.isascii() else cond,fit(cond.upper() if cond.isascii() else cond,150,1000),YEL+(255,),sw=10)
    pill(cv,540,1160,sub,F(70),(255,255,255),NAVY+(255,))
    n=len(prods); cw=min(230,int((1000-(n-1)*20)/n)); ch=int(cw*1.3); x0=(1080-(n*cw+(n-1)*20))//2
    for i,p in enumerate(prods): cv.alpha_composite(card(p,cw,ch),(x0+i*(cw+20),1260))
    pill(cv,540,1260+ch+70,'@dr_vaibhav_moghariya',F(36),NAVY,(255,255,255,235),padx=26,pady=12)
    cv.convert('RGB').save(out+'_cover.jpg',quality=90)
    # --- YouTube 1280x720
    yt=Image.new('RGBA',(1280,720),(243,228,218,255))
    face=fr.crop((90,230,990,1830)).resize((405,720),Image.LANCZOS); yt.alpha_composite(face,(0,0))
    ImageDraw.Draw(yt).rectangle((405,0,412,720),fill=YEL+(255,))
    t=cond.upper() if cond.isascii() else cond
    shadow_text(yt,(845,110),t,fit(t,110,800),YEL+(255,),sw=8)
    pill(yt,845,230,sub,F(54),(255,255,255),NAVY+(255,))
    m=min(n,4); cw=int((800-(m-1)*16)/m); cw=min(cw,200); ch=int(cw*1.45); x0=845-(m*cw+(m-1)*16)//2
    for i,p in enumerate(prods[:m]): yt.alpha_composite(card(p,cw,ch),(x0+i*(cw+16),300))
    pill(yt,845,300+ch+55,'@dr_vaibhav_moghariya',F(30),NAVY,(255,255,255,235),padx=22,pady=10)
    yt.convert('RGB').save(out+'_yt.jpg',quality=90)
    print('thumbs',out)
if __name__=='__main__': main(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None)
