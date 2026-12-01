import sys, os, numpy as np
from PIL import Image
d = sys.argv[1]
files = sorted(os.listdir(d))
prev=None; rows=[]
for i,f in enumerate(files):
    im = Image.open(os.path.join(d,f)).convert("L").resize((160,90))
    a = np.asarray(im, dtype=np.float32)
    if prev is None: diff=0.0
    else: diff = float(np.abs(a-prev).mean())
    prev=a
    rows.append((i, diff))
# print compact: second: diff
for i,v in rows:
    print(f"{i}\t{v:.2f}")
