# -*- coding: utf-8 -*-
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H       = 1920, 1080
STAGE_H    = 912                 # zona de contenido
BAND_Y     = STAGE_H             # banda de subtítulos 912..1080
SRC_W, SRC_H = 1280, 608
FPS        = 30

ORANGE   = (246, 92, 57)         # exacto de la imagen de referencia
ORANGE_D = (214, 71, 40)
NAVY     = (21, 36, 54)          # fondo
NAVY_2   = (33, 53, 76)          # tarjetas
NAVY_3   = (46, 71, 99)          # bordes
WHITE    = (255, 255, 255)
OFFWHITE = (238, 242, 246)
GREY     = (158, 174, 190)
GREEN    = (0, 189, 165)

_FC = {}
def font(name="lexend", size=40, weight="SemiBold"):
    key = (name, size, weight)
    if key not in _FC:
        p = "assets/fonts/LexendDeca.ttf" if name == "lexend" else "assets/fonts/Inter.ttf"
        f = ImageFont.truetype(p, size)
        try: f.set_variation_by_name(weight)
        except Exception: pass
        _FC[key] = f
    return _FC[key]

# ---------- easing ----------
def clamp01(x): return 0.0 if x < 0 else (1.0 if x > 1 else x)
def ease_io(x):                       # cubic ease-in-out
    x = clamp01(x)
    return 4*x*x*x if x < .5 else 1 - pow(-2*x+2, 3)/2
def ease_out(x):  return 1 - pow(1-clamp01(x), 3)
def ease_back(x):                     # rebote leve
    x = clamp01(x); c1, c3 = 1.25, 2.25
    return 1 + c3*pow(x-1, 3) + c1*pow(x-1, 2)
def lerp(a, b, t): return a + (b-a)*t

# ---------- dibujo ----------
def rrect(d, box, r, fill=None, outline=None, width=2):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

_SHCACHE = {}
def _shadow(w, h, r):
    k = (w, h, r)
    if k not in _SHCACHE:
        sh = Image.new("RGBA", (w+80, h+80), (0,0,0,0))
        ImageDraw.Draw(sh).rounded_rectangle([40,40,w+40,h+40], radius=r, fill=(0,0,0,110))
        _SHCACHE[k] = sh.filter(ImageFilter.GaussianBlur(18))
    return _SHCACHE[k]

def card(img, box, r=22, fill=NAVY_2, outline=NAVY_3, shadow=True, alpha=255):
    x0, y0, x1, y1 = [int(v) for v in box]
    if shadow:
        img.alpha_composite(_shadow(x1-x0, y1-y0, r), (x0-40, y0-34))
    lay = Image.new("RGBA", (x1-x0, y1-y0), (0,0,0,0))
    dd = ImageDraw.Draw(lay)
    dd.rounded_rectangle([0,0,x1-x0-1,y1-y0-1], radius=r, fill=fill+(alpha,),
                         outline=outline+(alpha,) if outline else None, width=2)
    img.alpha_composite(lay, (x0, y0))

def text(d, xy, s, f, fill=WHITE, anchor="la", alpha=255):
    d.text(xy, s, font=f, fill=fill+(alpha,) if len(fill)==3 else fill, anchor=anchor)

def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur+" "+w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

# ---------- iconos lineales propios ----------
def icon(d, kind, cx, cy, s, col=WHITE, w=3):
    """iconos de trazo, dibujados a mano: nada de los Hubs de HubSpot"""
    def E(box, **k): d.ellipse(box, **k)
    def L(p, **k):   d.line(p, fill=col, width=w, joint="curve", **k)
    if kind == "cursor":
        L([(cx-s*.45,cy-s*.55),(cx-s*.45,cy+s*.5),(cx-s*.12,cy+s*.17),
           (cx+s*.08,cy+s*.62),(cx+s*.3,cy+s*.52),(cx+s*.1,cy+s*.08),(cx+s*.45,cy+s*.05),(cx-s*.45,cy-s*.55)])
    elif kind == "flag":
        L([(cx-s*.45,cy-s*.6),(cx-s*.45,cy+s*.62)])
        L([(cx-s*.45,cy-s*.52),(cx+s*.5,cy-s*.3),(cx-s*.45,cy+s*.02)])
    elif kind == "search":
        E([cx-s*.6,cy-s*.6,cx+s*.22,cy+s*.22], outline=col, width=w)
        L([(cx+s*.16,cy+s*.16),(cx+s*.58,cy+s*.58)])
    elif kind == "box":
        L([(cx-s*.6,cy-s*.22),(cx,cy-s*.56),(cx+s*.6,cy-s*.22),(cx+s*.6,cy+s*.42),(cx,cy+s*.74),(cx-s*.6,cy+s*.42),(cx-s*.6,cy-s*.22)])
        L([(cx-s*.6,cy-s*.22),(cx,cy+s*.1),(cx+s*.6,cy-s*.22)]); L([(cx,cy+s*.1),(cx,cy+s*.74)])
    elif kind == "percent":
        E([cx-s*.58,cy-s*.58,cx-s*.16,cy-s*.16], outline=col, width=w)
        E([cx+s*.16,cy+s*.16,cx+s*.58,cy+s*.58], outline=col, width=w)
        L([(cx+s*.55,cy-s*.55),(cx-s*.55,cy+s*.55)])
    elif kind == "doc":
        L([(cx-s*.42,cy-s*.66),(cx+s*.16,cy-s*.66),(cx+s*.46,cy-s*.34),(cx+s*.46,cy+s*.66),(cx-s*.42,cy+s*.66),(cx-s*.42,cy-s*.66)])
        L([(cx+s*.14,cy-s*.64),(cx+s*.14,cy-s*.32),(cx+s*.46,cy-s*.32)])
        L([(cx-s*.22,cy+s*.06),(cx+s*.26,cy+s*.06)]); L([(cx-s*.22,cy+s*.34),(cx+s*.26,cy+s*.34)])
    elif kind == "link":
        L([(cx-s*.1,cy-s*.12),(cx-s*.45,cy+s*.22)]); L([(cx+s*.1,cy+s*.12),(cx+s*.45,cy-s*.22)])
        L([(cx-s*.28,cy+s*.05),(cx+s*.28,cy-s*.05)])
        E([cx-s*.62,cy+s*.05,cx-s*.28,cy+s*.39], outline=col, width=w)
        E([cx+s*.28,cy-s*.39,cx+s*.62,cy-s*.05], outline=col, width=w)
    elif kind == "check":
        E([cx-s*.62,cy-s*.62,cx+s*.62,cy+s*.62], outline=col, width=w)
        L([(cx-s*.28,cy+s*.02),(cx-s*.06,cy+s*.26),(cx+s*.32,cy-s*.26)])
    elif kind == "clock":
        E([cx-s*.62,cy-s*.62,cx+s*.62,cy+s*.62], outline=col, width=w)
        L([(cx,cy-s*.34),(cx,cy+s*.06),(cx+s*.3,cy+s*.24)])
