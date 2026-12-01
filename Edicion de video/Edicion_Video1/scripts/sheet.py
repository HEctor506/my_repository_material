import sys, os
from PIL import Image, ImageDraw, ImageFont
src, outpat = sys.argv[1], sys.argv[2]
step  = int(sys.argv[3]); cols = int(sys.argv[4]); rows = int(sys.argv[5])
tw    = int(sys.argv[6])
start = int(sys.argv[7]) if len(sys.argv)>7 else 0
end   = int(sys.argv[8]) if len(sys.argv)>8 else 10**9
files = sorted(os.listdir(src))
idxs  = [i for i in range(0, len(files), step) if start <= i <= end]
th = int(tw*9/16); lab = 26
per = cols*rows
try: font = ImageFont.truetype("arialbd.ttf", 22)
except: font = ImageFont.load_default()
n=0
for c in range(0, len(idxs), per):
    chunk = idxs[c:c+per]
    W, H = cols*tw, rows*(th+lab)
    sheet = Image.new("RGB",(W,H),(20,20,24)); d=ImageDraw.Draw(sheet)
    for k,i in enumerate(chunk):
        r,cc = divmod(k, cols)
        x,y = cc*tw, r*(th+lab)
        im = Image.open(os.path.join(src, files[i])).resize((tw,th))
        sheet.paste(im,(x,y+lab))
        d.rectangle([x,y,x+tw,y+lab], fill=(220,70,40))
        d.text((x+6,y+2), f"t={i}s", fill=(255,255,255), font=font)
        d.rectangle([x,y,x+tw-1,y+lab+th-1], outline=(90,90,95))
    n+=1
    p = outpat % n
    sheet.save(p, quality=88)
    print(p, chunk[0], "->", chunk[-1])
