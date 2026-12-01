# -*- coding: utf-8 -*-
import subprocess, os, sys, numpy as np
from PIL import Image
FF=os.path.abspath("tools/ffmpeg_x/ffmpeg-8.0-essentials_build/bin/ffmpeg.exe")
# HubSpot primary button fill ~ #425B76 ; also lavender "Copiar"/"Ver cotizacion" ~ #EAF0F6 outline
TARGETS=[("main",9.3,"crear"),("main",151.3,"agregar"),("main",188.8,"elem_pers"),("main",244.2,"sku"),
         ("main",275.3,"desc_gen_chk"),("main",356.3,"publicar1"),("main",368.6,"copiar"),("main",379.0,"cerrar1"),
         ("main",431.3,"editar_cot"),("main",437.1,"si_retirar"),("main",498.8,"publicar2"),("main",504.6,"cerrar2")]
os.makedirs("work/btn",exist_ok=True)
def blobs(mask, minpx=250):
    from collections import deque
    h,w=mask.shape; seen=np.zeros_like(mask,bool); out=[]
    ys,xs=np.nonzero(mask)
    for sy,sx in zip(ys,xs):
        if seen[sy,sx]: continue
        q=deque([(sy,sx)]); seen[sy,sx]=True; pts=[]
        while q:
            y,x=q.popleft(); pts.append((y,x))
            for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
                ny,nx=y+dy,x+dx
                if 0<=ny<h and 0<=nx<w and mask[ny,nx] and not seen[ny,nx]:
                    seen[ny,nx]=True; q.append((ny,nx))
        if len(pts)>=minpx:
            a=np.array(pts); y0,x0=a.min(0); y1,x1=a.max(0)
            if (x1-x0)>40 and 14<(y1-y0)<60:
                out.append(((x0+x1)//2,(y0+y1)//2,x1-x0+1,y1-y0+1,len(pts)))
    return sorted(out,key=lambda b:-b[4])[:6]
for src,t,name in TARGETS:
    p=f"work/btn/{name}.png"
    subprocess.run([FF,"-v","error","-y","-ss",str(t),"-i",f"work/{src}_norm.mp4","-frames:v","1",p],check=True)
    a=np.asarray(Image.open(p).convert("RGB")).astype(np.int16)
    r,g,b=a[...,0],a[...,1],a[...,2]
    navy=(np.abs(r-66)<30)&(np.abs(g-91)<30)&(np.abs(b-118)<32)
    print(f"--- {name} t={t}")
    for cx,cy,w,h,n in blobs(navy): print(f"    navy btn centre=({cx},{cy}) size={w}x{h}")
