# -*- coding: utf-8 -*-
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
FF=os.path.abspath("tools/ffmpeg_x/ffmpeg-8.0-essentials_build/bin/ffmpeg.exe")
SH=[("main",8.0,"3 boton crear"),("main",17.0,"3 pipeline"),("main",34.0,"3 plantillas"),("main",42.0,"3 calendario"),
    ("main",86.0,"4 stock 331090"),("main",111.0,"4 bodegas AT80"),("main",136.0,"4 pais"),("main",154.6,"4 fila nueva"),
    ("main",193.0,"4b modal VARIOS1"),("main",247.0,"5 modal item2"),("main",263.0,"5 guardar borrador"),("main",300.0,"6 aviso"),
    ("main",308.0,"6 motivo"),("main",481.0,"6 pdf 25%"),("main",468.0,"6 fila 20%"),("main",276.0,"6 desc general"),
    ("main",352.0,"7 totales"),("main",365.0,"8 enlace"),("main",382.0,"8 valor"),("main",507.0,"8c generando pdf"),
    ("main",430.5,"9 editar cot"),("main",433.5,"9 modal editar"),("extra",21.0,"9 borrador listo"),("extra",37.0,"8b web total")]
os.makedirs("work/zs",exist_ok=True)
for i,(src,t,lab) in enumerate(SH):
    subprocess.run([FF,"-v","error","-y","-ss",str(t),"-i",f"work/{src}_norm.mp4","-frames:v","1",f"work/zs/{i:02d}.png"],check=True)
f1=ImageFont.truetype("assets/fonts/Inter.ttf",17); f1.set_variation_by_name("Bold")
f2=ImageFont.truetype("assets/fonts/Inter.ttf",13); f2.set_variation_by_name("SemiBold")
TW,TH,LAB=640,304,24
for sheet in range(2):
    items=SH[sheet*12:(sheet+1)*12]
    W,H=4*TW,3*(TH+LAB)
    out=Image.new("RGB",(W,H),(15,15,18)); d=ImageDraw.Draw(out)
    for k,(src,t,lab) in enumerate(items):
        idx=sheet*12+k; r,c=divmod(k,4); x,y=c*TW,r*(TH+LAB)
        im=Image.open(f"work/zs/{idx:02d}.png").resize((TW,TH))
        out.paste(im,(x,y+LAB))
        dd=ImageDraw.Draw(out)
        for gx in range(0,1281,100):
            px=x+gx//2
            dd.line([(px,y+LAB),(px,y+LAB+TH)],fill=(255,0,220),width=1)
            if gx%200==0: dd.text((px+2,y+LAB+2),str(gx),fill=(255,0,220),font=f2)
        for gy in range(0,609,100):
            py=y+LAB+gy//2
            dd.line([(x,py),(x+TW,py)],fill=(0,220,255),width=1)
            if gy%200==0: dd.text((x+3,py+1),str(gy),fill=(0,220,255),font=f2)
        d.rectangle([x,y,x+TW,y+LAB],fill=(220,70,40))
        d.text((x+5,y+3),f"#{idx} {lab} (t={t})",fill=(255,255,255),font=f1)
        d.rectangle([x,y,x+TW-1,y+LAB+TH-1],outline=(120,120,125))
    out.save(f"work/zoomsheet_{sheet+1}.jpg",quality=92)
    print(f"work/zoomsheet_{sheet+1}.jpg")
