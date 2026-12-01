# -*- coding: utf-8 -*-
"""Render de control: muestrea instantes concretos de la linea de tiempo."""
import sys, os
sys.path.insert(0, "scripts")
from PIL import Image
from brand import *
import build as B, gfx, subs
from timeline import SHOTS, OPEN_D

TIMES = [float(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else \
        [32.0, 36.5, 41.0, 46.0, 64.5, 75.5, 80.0, 91.5, 96.5, 104.0, 110.0, 117.0,
         122.0, 126.0, 133.5, 139.0, 146.5, 152.5, 160.0, 166.0, 172.0, 180.0,
         187.0, 190.5, 198.0, 203.0, 212.5, 217.5, 221.5, 225.0, 227.2, 230.2]

cues, _, _ = subs.build()

def render_at(at):
    sh = next((s for s in SHOTS if s["a0"] <= at < s["a1"]), SHOTS[-1])
    dur = sh["a1"]-sh["a0"]; tl = at-sh["a0"]
    if "gfx" in sh:
        im = gfx.GFX[sh["gfx"]](tl, dur)
    else:
        if sh.get("still"):   fr = B.grab_still(*sh["still"])
        elif sh.get("hold"):  fr = B.grab_still("main", 172.0)
        else:
            spd = (sh["s1"]-sh["s0"])/dur
            fr = B.read_clip(sh["src"], sh["s0"]+tl*spd, sh["s0"]+tl*spd+0.2, 1, 1.0)[0]
        rect = B.FULL if sh.get("hold") else B.zoom_rect(sh, tl, dur)
        im = Image.new("RGBA", (W, H), NAVY+(255,))
        im.paste(B.stage(fr, rect), (0, 0))
        from PIL import ImageDraw
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for (ct, cx, cy) in sh.get("clicks", []):
            p = (tl-ct)/0.75
            if 0 <= p <= 1:
                sx, sy = B.to_stage(rect, cx, cy); B.draw_click(d, sx, sy, p)
        im.alpha_composite(lay)
    for (t0, t1, ti, su, po) in sh.get("texto", []):
        if t0 <= tl <= t1+0.4:
            B.draw_texto(im, ti, su, po, clamp01((tl-t0)/0.45), clamp01((tl-t1)/0.4))
    if sh.get("aprob"):
        t0, t1 = sh["aprob"]
        if t0 <= tl <= t1+0.4:
            B.draw_aprob(im, at, clamp01((tl-t0)/0.45), clamp01((tl-t1)/0.4))
    cue = next((c for c in cues if c["start"] <= at <= c["end"]), None)
    B.draw_band(im, cue, at)
    return im.convert("RGB"), sh["sc"]

cols, tw = 2, 1000
th = int(tw*H/W)
rows = (len(TIMES)+cols-1)//cols
C = Image.new("RGB", (cols*tw, rows*th), (0, 0, 0))
for i, at in enumerate(TIMES):
    im, sc = render_at(at)
    r, c = divmod(i, cols)
    C.paste(im.resize((tw, th), Image.LANCZOS), (c*tw, r*th))
    print(f"{at:7.2f}  e{sc}", flush=True)
C.save("work/qc_comp.jpg", quality=84)
print("work/qc_comp.jpg", C.size)
