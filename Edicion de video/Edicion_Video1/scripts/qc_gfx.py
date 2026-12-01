# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "scripts")
import gfx
from PIL import Image

tests = [("open", 0.6, 3.0), ("open", 2.0, 3.0), ("portada", 1.2, 7.90), ("portada", 5.0, 7.90),
         ("rueda", 1.4, 15.97), ("rueda", 7.2, 15.97), ("rueda", 11.2, 15.97), ("rueda", 12.4, 15.97),
         ("cifra", 1.2, 6.33), ("cifra", 3.6, 6.33),
         ("cierre", 9.5, 26.58), ("cierre", 21.0, 26.58), ("cierre", 25.2, 26.58), ("close", 1.9, 3.0)]
ims = []
for name, t, dur in tests:
    if name == "open":    im = gfx.orange_plate(t, dur, False)
    elif name == "close": im = gfx.orange_plate(t, dur, True)
    else:                 im = gfx.GFX[name](t, dur)
    ims.append((f"{name} t={t}", im.convert("RGB")))
cols, tw = 2, 960
rows = (len(ims)+cols-1)//cols
C = Image.new("RGB", (cols*tw, rows*540), (0, 0, 0))
for i, (lab, im) in enumerate(ims):
    r, c = divmod(i, cols)
    C.paste(im.resize((tw, 540), Image.LANCZOS), (c*tw, r*540))
C.save("work/qc_gfx.jpg", quality=86)
print("work/qc_gfx.jpg", C.size)
