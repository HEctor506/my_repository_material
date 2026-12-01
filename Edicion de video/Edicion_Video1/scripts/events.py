import sys, os, numpy as np
from PIL import Image
d, fps = sys.argv[1], 4.0
lo, hi = float(sys.argv[2]), float(sys.argv[3])
thr = float(sys.argv[4]) if len(sys.argv)>4 else 2.0
files = sorted(os.listdir(d))
prev=None; out=[]
for i,f in enumerate(files):
    t=i/fps
    if t < lo-0.5 or t > hi+0.5: continue
    a=np.asarray(Image.open(os.path.join(d,f)).convert("L").resize((160,76)),dtype=np.float32)
    if prev is not None:
        v=float(np.abs(a-prev).mean())
        if v>thr: out.append((t,v))
    prev=a
print(" ".join(f"{t:.2f}({v:.0f})" for t,v in out))
