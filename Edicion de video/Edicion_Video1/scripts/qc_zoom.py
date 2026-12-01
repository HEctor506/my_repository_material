# -*- coding: utf-8 -*-
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,"scripts")
from zooms import Z, crop_rect
FF=os.path.abspath("tools/ffmpeg_x/ffmpeg-8.0-essentials_build/bin/ffmpeg.exe")
os.makedirs("work/qcz",exist_ok=True)
f1=ImageFont.truetype("assets/fonts/Inter.ttf",18); f1.set_variation_by_name("Bold")
TW,TH,LAB=640,304,24
keys=list(Z)
for i,k in enumerate(keys):
    src,t,cx,cy,s = Z[k]
    p=f"work/qcz/{k}.png"
    subprocess.run([FF,"-v","error","-y","-ss",str(t),"-i",f"work/{src}_norm.mp4","-frames:v","1",p],check=True)
rows=(len(keys)+3)//4
out=Image.new("RGB",(4*TW,rows*(TH+LAB)),(15,15,18)); d=ImageDraw.Draw(out)
for i,k in enumerate(keys):
    src,t,cx,cy,s=Z[k]
    im=Image.open(f"work/qcz/{k}.png")
    im=im.crop(tuple(int(round(v)) for v in crop_rect(cx,cy,s))).resize((TW,TH),Image.LANCZOS)
    r,c=divmod(i,4); x,y=c*TW,r*(TH+LAB)
    out.paste(im,(x,y+LAB))
    d.rectangle([x,y,x+TW,y+LAB],fill=(220,70,40))
    d.text((x+5,y+2),f"{k}  x{s}",fill=(255,255,255),font=f1)
    d.rectangle([x,y,x+TW-1,y+LAB+TH-1],outline=(120,120,125))
out.save("work/qc_zoom.jpg",quality=90); print("work/qc_zoom.jpg", out.size)
