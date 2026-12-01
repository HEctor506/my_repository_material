# -*- coding: utf-8 -*-
import math, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, "scripts")
from brand import *

LOGO = Image.open("assets/hubspot_logo.png").convert("RGBA")
SPRO = Image.open("assets/hubspot_sprocket.png").convert("RGBA")

def _fit(img, w):
    return img.resize((int(w), max(1, int(round(w*img.height/img.width)))), Image.LANCZOS)

def _alpha(img, a):
    if a >= .999: return img
    o = img.copy(); o.putalpha(img.getchannel("A").point(lambda v: int(v*a))); return o

def _rot(img, deg):
    return img.rotate(deg, resample=Image.BICUBIC, expand=True)

def base(col=NAVY): return Image.new("RGBA", (W, H), col+(255,))

_BGCACHE = {}
def glow_bg(key, ellipse, col=ORANGE, a=24, blur=120):
    """Fondo azul marino con un halo naranja: se calcula una sola vez."""
    if key not in _BGCACHE:
        im = base()
        g = Image.new("RGBA", (W, H), (0,0,0,0))
        ImageDraw.Draw(g).ellipse(ellipse, fill=col+(a,))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))
        _BGCACHE[key] = im
    return _BGCACHE[key].copy()

# apertura / cierre -----------------------------------------------------
def orange_plate(t, dur, closing=False):
    im = Image.new("RGBA", (W, H), (0,0,0,255))
    bg = clamp01(t/0.45)
    im.alpha_composite(Image.new("RGBA", (W,H), ORANGE+(int(255*bg),)))
    p  = clamp01((t-0.30)/0.50); e = ease_out(p)
    sc = lerp(0.90, 1.00, e)
    lw = 0.3050*W*sc
    lg = _alpha(_fit(LOGO, lw), e)
    im.alpha_composite(lg, (int(0.497*W-lg.width/2), int(0.483*H-lg.height/2)))
    q  = clamp01((t-0.95)/0.55); eq = ease_out(q)
    if q > 0:
        sw = 0.0290*W
        sp = _alpha(_rot(_fit(SPRO, sw), lerp(-22, 0, eq)), eq*0.57)
        im.alpha_composite(sp, (int(W-0.0326*W-sp.width/2), int(H-0.0830*H-sp.height/2)))
    if closing:
        r = clamp01((t-1.05)/0.45)
        if r > 0:
            f = font("lexend", 56, "SemiBold")
            lay = Image.new("RGBA", (W,H), (0,0,0,0)); dl = ImageDraw.Draw(lay)
            dl.text((0.497*W, 0.483*H + lg.height*0.78 + lerp(14,0,ease_out(r))), "Quoteflow",
                    font=f, fill=WHITE+(int(255*ease_out(r)),), anchor="ma")
            im.alpha_composite(lay)
        k = clamp01((t-(dur-0.75))/0.75)
        if k > 0:
            im.alpha_composite(Image.new("RGBA", (W,H), (0,0,0,int(255*ease_io(k)))))
    return im

# escena 1 - portada ----------------------------------------------------
def portada(t, dur):
    im = glow_bg("portada", [W*.5-760, -520, W*.5+760, 700], a=26, blur=120)
    d0 = ImageDraw.Draw(im)
    lg = _fit(LOGO, 330)
    im.alpha_composite(_alpha(lg, clamp01(t/0.5)), (int(W/2-lg.width/2), 150))
    e = ease_back(clamp01((t-0.25)/0.7))
    f = font("lexend", 132, "Bold")
    lay = Image.new("RGBA", (W,H), (0,0,0,0)); dl = ImageDraw.Draw(lay)
    dl.text((W/2, 300+lerp(26,0,e)), "QUOTEFLOW", font=f, fill=WHITE+(int(255*clamp01(e)),), anchor="ma")
    im.alpha_composite(lay)
    s = ease_out(clamp01((t-0.75)/0.6))
    lay = Image.new("RGBA", (W,H), (0,0,0,0)); dl = ImageDraw.Draw(lay)
    dl.text((W/2, 470+lerp(18,0,s)), "Cotizaciones dentro de HubSpot  ·  Inducom",
            font=font("inter", 44, "Medium"), fill=GREY+(int(255*s),), anchor="ma")
    im.alpha_composite(lay)
    p = clamp01((t-3.40)/0.65); e2 = ease_out(p)
    if p > 0:
        lines = ["Un proceso completo, de punta a punta,", "dentro de HubSpot"]
        f2 = font("lexend", 58, "SemiBold")
        bw = max(d0.textlength(l, font=f2) for l in lines) + 120
        bh = len(lines)*78 + 64
        x0, y0 = W/2-bw/2, 592+lerp(22,0,e2)
        card(im, (x0, y0, x0+bw, y0+bh), r=26, fill=NAVY_2, outline=NAVY_3, alpha=int(255*e2))
        lay = Image.new("RGBA", (W,H), (0,0,0,0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle([x0+36, y0+32, x0+44, y0+bh-32], radius=4, fill=ORANGE+(int(255*e2),))
        for i, l in enumerate(lines):
            dl.text((x0+76, y0+28+i*78), l, font=f2, fill=WHITE+(int(255*e2),))
        im.alpha_composite(lay)
    k = clamp01((t-(dur-0.45))/0.45)
    if k > 0: im.alpha_composite(Image.new("RGBA",(W,H),NAVY+(int(255*ease_io(k)),)))
    return im

# escena 1 - rueda Quoteflow -------------------------------------------
WHEEL = [("cursor",  "Un clic desde el negocio", "Sin salir del registro"),
         ("flag",    "Plantillas por pais",      "Segun el pipeline"),
         ("search",  "Buscador inteligente",     "Nombre, marca, codigo o patron"),
         ("box",     "Stock por bodega",         "Disponible, en transito, reservado"),
         ("percent", "Descuentos guiados",       "Mas de 25 %: aprobacion"),
         ("doc",     "Publica y comparte",       "Pagina web, enlace y PDF")]
WHEEL = [("cursor",  "Un clic desde el negocio", "Sin salir del registro"),
         ("flag",    "Plantillas por país",      "Según el pipeline"),
         ("search",  "Buscador inteligente",     "Nombre, marca, código o patrón"),
         ("box",     "Stock por bodega",         "Disponible, en tránsito, reservado"),
         ("percent", "Descuentos guiados",       "Más de 25 %: aprobación"),
         ("doc",     "Publica y comparte",       "Página web, enlace y PDF")]
CX, CY, R_IN, R_OUT = 960, 430, 132, 322

def rueda(t, dur):
    im = glow_bg("rueda", [CX-430, CY-430, CX+430, CY+430], a=20, blur=130)
    lay = Image.new("RGBA", (W,H), (0,0,0,0)); d = ImageDraw.Draw(lay)
    t_sec0, step = 5.80, 0.87
    glow = clamp01((t-11.54)/0.8)
    BOX = [CX-R_OUT, CY-R_OUT, CX+R_OUT, CY+R_OUT]
    for i,(ic,tt,ln) in enumerate(WHEEL):
        a0, a1 = -90+i*60, -90+(i+1)*60
        ap = clamp01((t-1.15)/0.45)
        if ap <= 0: continue
        fp = ease_out(clamp01((t-(t_sec0+i*step))/0.5))
        al = int(255*ap)
        d.pieslice(BOX, a0+1, a1-1, fill=NAVY_2+(int(al*0.85),), outline=NAVY_3+(al,), width=3)
        if fp > 0:
            cf = tuple(int(lerp(NAVY_2[k], ORANGE[k], 0.14+0.12*glow)) for k in range(3))
            d.pieslice(BOX, a0+1, a1-1, fill=cf+(int(255*fp*ap),), outline=ORANGE+(int(210*fp),), width=3)
        mid = math.radians((a0+a1)/2)
        ix, iy = CX+math.cos(mid)*238, CY+math.sin(mid)*238
        icol = tuple(int(lerp(GREY[k], WHITE[k], fp)) for k in range(3))
        icon(d, ic, ix, iy, 40, icol, 4)
        tx, ty = CX+math.cos(mid)*(R_OUT+58), CY+math.sin(mid)*(R_OUT+58)
        if math.cos(mid) > 0.1:    anc = "lm"
        elif math.cos(mid) < -0.1: anc = "rm"
        else:
            anc = "ma"; ty += -86 if math.sin(mid) < 0 else 10
        ta = int(255*fp)
        d.text((tx, ty-18), tt, font=font("lexend", 37, "SemiBold"), fill=WHITE+(ta,), anchor=anc)
        d.text((tx, ty+26), ln, font=font("inter", 29, "Regular"),  fill=GREY+(ta,),  anchor=anc)
    lp = ease_io(clamp01((t-0.62)/0.55))
    for i in range(6):
        a = math.radians(-90+i*60)
        d.line([(CX+math.cos(a)*R_IN, CY+math.sin(a)*R_IN),
                (CX+math.cos(a)*lerp(R_IN, R_OUT, lp), CY+math.sin(a)*lerp(R_IN, R_OUT, lp))],
               fill=NAVY+(220,), width=5)
    cp = ease_back(clamp01((t-0.08)/0.47)); rr = R_IN*max(cp, .001)
    d.ellipse([CX-rr, CY-rr, CX+rr, CY+rr], fill=ORANGE+(255,))
    if cp > .6:
        a = int(255*clamp01((cp-.6)/.4))
        d.text((CX, CY-34), "Quoteflow", font=font("lexend", 36, "Bold"), fill=WHITE+(a,), anchor="ma")
        d.text((CX, CY+12), "Cotizaciones", font=font("inter", 22, "Medium"), fill=WHITE+(int(a*.9),), anchor="ma")
        d.text((CX, CY+40), "en HubSpot",   font=font("inter", 22, "Medium"), fill=WHITE+(int(a*.9),), anchor="ma")
    pulse = clamp01((t-13.98)/1.2)
    if 0 < pulse < 1:
        rr2 = R_OUT + 14 + 26*math.sin(pulse*math.pi)
        d.ellipse([CX-rr2, CY-rr2, CX+rr2, CY+rr2], outline=ORANGE+(int(150*math.sin(pulse*math.pi)),), width=4)
    im.alpha_composite(lay)
    k = clamp01((t-(dur-0.50))/0.50)
    if k > 0: im.alpha_composite(Image.new("RGBA",(W,H),NAVY+(int(255*ease_io(k)),)))
    return im

# escena 2 - la cifra ---------------------------------------------------
def cifra(t, dur):
    im = glow_bg("cifra", [W*.5-700,-420,W*.5+700,760], a=22, blur=120)
    cp = ease_out(clamp01(t/0.45))
    bx0, by0, bx1, by1 = 300, 150, 1620, 560
    card(im, (bx0, by0+lerp(20,0,cp), bx1, by1+lerp(20,0,cp)), r=28, alpha=int(255*cp))
    lay = Image.new("RGBA",(W,H),(0,0,0,0)); d = ImageDraw.Draw(lay)
    d.text((bx0+60, by0+44), "ANTES   →   AHORA", font=font("inter", 32, "Bold"), fill=ORANGE+(int(255*cp),))
    BX, BW, BH = bx0+60, 1200, 62
    for i,(lab, frac, col, t0) in enumerate([("Antes", 1.00, (104,126,150), 0.30), ("Ahora", 0.25, ORANGE, 0.95)]):
        y = by0+126+i*132
        d.rounded_rectangle([BX, y, BX+BW, y+BH], radius=14, fill=NAVY+(int(230*cp),))
        p = ease_io(clamp01((t-t0)/0.75))
        if p > 0:
            d.rounded_rectangle([BX, y, BX+max(18, BW*frac*p), y+BH], radius=14, fill=col+(255,))
        d.text((BX+20, y+13), lab, font=font("lexend", 34, "SemiBold"), fill=WHITE+(int(255*cp),))
    im.alpha_composite(lay)
    p = clamp01((t-1.60)/0.7); e = ease_back(p)
    if p > 0:
        lay = Image.new("RGBA",(W,H),(0,0,0,0)); d = ImageDraw.Draw(lay)
        sc = lerp(0.86, 1.0, e); a = int(255*clamp01(p*1.6))
        d.text((W/2, 620), "Un cuarto del tiempo", font=font("lexend", int(112*sc), "Bold"),
               fill=WHITE+(a,), anchor="ma")
        im.alpha_composite(lay)
    p2 = ease_out(clamp01((t-2.97)/0.55))
    if p2 > 0:
        lay = Image.new("RGBA",(W,H),(0,0,0,0)); d = ImageDraw.Draw(lay)
        d.text((W/2, 772+lerp(16,0,p2)), "Nunca fue tan fácil", font=font("inter", 46, "Medium"),
               fill=ORANGE+(int(255*p2),), anchor="ma")
        im.alpha_composite(lay)
    k = clamp01((t-(dur-0.45))/0.45)
    if k > 0: im.alpha_composite(Image.new("RGBA",(W,H),NAVY+(int(255*ease_io(k)),)))
    return im

# escena 10 - cierre ----------------------------------------------------
CARDS = [("check",  "Uno",          "Proceso completo en HubSpot",  "Sin salir del negocio",          3.04),
         ("search", "Dos",          "Buscador inteligente",         "Nombre, marca, código o patrón", 8.06),
         ("box",    "Tres",         "Stock por bodega, sin salir",  "Sin consultar otro sistema",    13.88),
         ("percent","Y por último", "Te guía en cada paso",         "Descuentos y lo que falta",     19.66)]

def cierre(t, dur):
    im = glow_bg("cierre", [W*.5-820,-480,W*.5+820,820], a=20, blur=140)
    fade = ease_io(clamp01((t-23.40)/0.9))
    tp = ease_out(clamp01((t-0.32)/0.6))
    if tp > 0:
        lay = Image.new("RGBA",(W,H),(0,0,0,0)); d = ImageDraw.Draw(lay)
        d.text((W/2, 70+lerp(16,0,tp)), "Razones para cotizar así", font=font("lexend", 60, "Bold"),
               fill=WHITE+(int(255*tp*(1-0.8*fade)),), anchor="ma")
        im.alpha_composite(lay)
    GW, GH, GX, GY, GAP = 800, 268, 128, 180, 34
    for i,(ic, num, tt, sub, t0) in enumerate(CARDS):
        p = ease_out(clamp01((t-t0)/0.55))
        if p <= 0: continue
        a = int(255*p*(1-0.82*fade))
        r, c = divmod(i, 2)
        x0 = GX + c*(GW+GAP); y0 = GY + r*(GH+GAP) + lerp(22, 0, p)
        card(im, (x0, y0, x0+GW, y0+GH), r=24, alpha=a, shadow=(fade < .5))
        lay = Image.new("RGBA",(W,H),(0,0,0,0)); d = ImageDraw.Draw(lay)
        d.rounded_rectangle([x0, y0+26, x0+7, y0+GH-26], radius=4, fill=ORANGE+(a,))
        icon(d, ic, x0+106, y0+GH/2, 46, ORANGE, 4)
        d.text((x0+184, y0+46),  num, font=font("inter", 29, "Bold"),      fill=ORANGE+(a,))
        d.text((x0+184, y0+88),  tt,  font=font("lexend", 40, "SemiBold"), fill=WHITE+(a,))
        d.text((x0+184, y0+156), sub, font=font("inter", 29, "Regular"),   fill=GREY+(a,))
        im.alpha_composite(lay)
    if fade > 0:
        im.alpha_composite(Image.new("RGBA", (W, H), NAVY+(int(215*fade),)))
        lg = _fit(LOGO, 440)
        im.alpha_composite(_alpha(lg, fade), (int(W/2-lg.width/2), 322))
        lay = Image.new("RGBA",(W,H),(0,0,0,0)); d = ImageDraw.Draw(lay)
        d.text((W/2, 520), "Todo en un solo lugar", font=font("lexend", 76, "Bold"),
               fill=WHITE+(int(255*fade),), anchor="ma")
        d.rounded_rectangle([W/2-70, 644, W/2+70, 650], radius=3, fill=ORANGE+(int(255*fade),))
        im.alpha_composite(lay)
    k = clamp01((t-(dur-0.55))/0.55)
    if k > 0: im.alpha_composite(Image.new("RGBA",(W,H),NAVY+(int(255*ease_io(k)),)))
    return im

GFX = {"portada": portada, "rueda": rueda, "cifra": cifra, "cierre": cierre}
