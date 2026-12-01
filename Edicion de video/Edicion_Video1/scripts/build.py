# -*- coding: utf-8 -*-
"""Monta el video completo: graficos + grabacion + zooms + clics + textos + subtitulos."""
import os, sys, math, subprocess, argparse
sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw, ImageFilter
from brand import *
import gfx, subs
from zooms import Z, crop_rect
from timeline import SHOTS, OPEN_D, CLOSE_D, AEND, APROB

FF = os.path.abspath("tools/ffmpeg_x/ffmpeg-8.0-essentials_build/bin/ffmpeg.exe")
SRC = {"main": "work/main_norm.mp4", "extra": "work/extra_norm.mp4"}
FRAMEBYTES = SRC_W*SRC_H*3

# ───────────────────────────── lectura de la grabacion ─────────────────────────────
def read_clip(src, s0, s1, nframes, speed):
    """Devuelve exactamente nframes imagenes 1280x608; congela el ultimo si falta."""
    vf = f"setpts=PTS/{speed:.6f},fps={FPS}" if abs(speed-1) > 1e-6 else f"fps={FPS}"
    cmd = [FF, "-v", "error", "-ss", f"{s0:.4f}", "-t", f"{max(s1-s0,0.04):.4f}", "-i", SRC[src],
           "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    out, last = [], None
    while len(out) < nframes:
        buf = p.stdout.read(FRAMEBYTES)
        if not buf or len(buf) < FRAMEBYTES: break
        last = Image.frombytes("RGB", (SRC_W, SRC_H), buf)
        out.append(last)
    try: p.stdout.close(); p.wait(timeout=10)
    except Exception: p.kill()
    if not out:
        out = [Image.new("RGB", (SRC_W, SRC_H), (255, 255, 255))]; last = out[0]
    while len(out) < nframes: out.append(last)          # congela el ultimo fotograma
    return out[:nframes]

def grab_still(src, t):
    return read_clip(src, t, t+0.2, 1, 1.0)[0]

# ───────────────────────────── escenario + zoom ─────────────────────────────
FULL = (0.0, 0.0, float(SRC_W), float(SRC_H))

def zoom_rect(shot, tl, dur):
    """Rectangulo de recorte en coordenadas fuente para el instante tl."""
    if shot.get("pushin"):
        key, s_a, s_b = shot["pushin"]
        _, _, cx, cy, _ = Z[key]
        p = ease_io(clamp01(tl/max(dur-0.25, .1)))
        s = lerp(s_a, s_b, p)
        r = crop_rect(cx, cy, s)
        f = clamp01((s-1.0)/max(s_b-1.0, 1e-6))
        return tuple(lerp(FULL[i], r[i], f) for i in range(4))
    if not shot.get("zoom"): return FULL
    key, t0, t1 = shot["zoom"]
    _, _, cx, cy, s = Z[key]
    tgt = crop_rect(cx, cy, s)
    IN, OUT = 0.55, 0.50
    if tl <= t0 or tl >= t1: p = 0.0
    elif tl < t0+IN:         p = ease_io((tl-t0)/IN)
    elif tl > t1-OUT:        p = ease_io((t1-tl)/OUT)
    else:                    p = 1.0
    if p <= 0: return FULL
    return tuple(lerp(FULL[i], tgt[i], p) for i in range(4))

def to_stage(rect, x, y):
    x0, y0, x1, y1 = rect
    return ((x-x0)*W/(x1-x0), (y-y0)*STAGE_H/(y1-y0))

def stage(img, rect):
    box = tuple(int(round(v)) for v in rect)
    box = (max(0, box[0]), max(0, box[1]), min(SRC_W, box[2]), min(SRC_H, box[3]))
    return img.crop(box).resize((W, STAGE_H), Image.LANCZOS)

# ───────────────────────────── sobreimpresos ─────────────────────────────
def draw_click(d, sx, sy, p):
    """Circulo animado de clic; p en 0..1"""
    e = ease_out(p)
    r = lerp(16, 78, e); a = int(220*(1-e))
    d.ellipse([sx-r, sy-r, sx+r, sy+r], outline=ORANGE+(a,), width=max(2, int(7*(1-e)+2)))
    r2 = lerp(10, 26, ease_out(clamp01(p*2.2)))
    a2 = int(190*(1-clamp01((p-0.45)/0.45)))
    if a2 > 0:
        d.ellipse([sx-r2, sy-r2, sx+r2, sy+r2], fill=ORANGE+(int(a2*0.38),), outline=ORANGE+(a2,), width=3)

POS = {"bl": (64, None), "cc": None, "br": (None, 64)}

def draw_texto(im, title, sub, pos, p, pout):
    f1 = font("lexend", 46, "SemiBold"); f2 = font("inter", 32, "Regular")
    dm = ImageDraw.Draw(im)
    tw = dm.textlength(title, font=f1)
    sw = dm.textlength(sub, font=f2) if sub else 0
    bw = max(tw, sw) + 112
    bh = 108 + (46 if sub else 0)
    if pos == "cc":
        x0, y0 = W/2-bw/2, STAGE_H/2-bh/2
    elif pos == "br":
        x0, y0 = W-bw-64, STAGE_H-bh-56
    else:
        x0, y0 = 64, STAGE_H-bh-56
    e = ease_out(p); a = int(255*min(e, 1-pout))
    if a <= 2: return
    y0 += lerp(22, 0, e)
    card(im, (x0, y0, x0+bw, y0+bh), r=22, fill=NAVY_2, outline=NAVY_3, alpha=int(a*0.97))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([x0+34, y0+26, x0+42, y0+bh-26], radius=4, fill=ORANGE+(a,))
    d.text((x0+68, y0+26), title, font=f1, fill=WHITE+(a,))
    if sub: d.text((x0+68, y0+84), sub, font=f2, fill=GREY+(a,))
    im.alpha_composite(lay)

def draw_aprob(im, at, p, pout):
    """Tarjeta con los tres escalones de aprobacion (la grabacion solo muestra 35 % / Subgerencia)."""
    f0 = font("inter", 27, "Bold"); f1 = font("lexend", 34, "SemiBold"); f2 = font("inter", 28, "Medium")
    bw, rh = 636, 70
    bh = 74 + len(APROB)*rh + 18
    x0, y0 = W-bw-64, STAGE_H-bh-56
    e = ease_out(p); a = int(255*min(e, 1-pout))
    if a <= 2: return
    y0 += lerp(22, 0, e)
    card(im, (x0, y0, x0+bw, y0+bh), r=22, fill=NAVY_2, outline=NAVY_3, alpha=int(a*0.97))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((x0+36, y0+26), "QUIÉN LO APRUEBA", font=f0, fill=ORANGE+(a,))
    for i, (rng, who, t_on) in enumerate(APROB):
        y = y0+76+i*rh
        on = clamp01((at-t_on)/0.45); oe = ease_out(on)
        aa = int(a*(0.26+0.74*oe))
        if on > 0:
            d.rounded_rectangle([x0+26, y+2, x0+bw-26, y+rh-8], radius=12,
                                fill=NAVY+(int(a*0.55*oe),))
            d.rounded_rectangle([x0+26, y+2, x0+30, y+rh-8], radius=2, fill=ORANGE+(int(a*oe),))
        d.text((x0+44, y+12), rng, font=f1, fill=WHITE+(aa,))
        d.text((x0+300, y+16), who, font=f2, fill=(GREY if on < .5 else OFFWHITE)+(aa,))
    im.alpha_composite(lay)

def draw_band(im, cue, t):
    """Banda inferior azul marino + subtitulo quemado."""
    d = ImageDraw.Draw(im)
    d.rectangle([0, BAND_Y, W, H], fill=NAVY+(255,))
    d.rectangle([0, BAND_Y, W, BAND_Y+3], fill=NAVY_3+(255,))
    if not cue: return
    lines = cue["lines"]
    f = font("inter", 46, "SemiBold")
    lh = 58
    tw = max(d.textlength(l, font=f) for l in lines)
    bh = len(lines)*lh + 26
    bw = tw + 60
    x0 = W/2-bw/2
    y0 = BAND_Y + (H-BAND_Y-bh)/2
    fade = min(clamp01((t-cue["start"])/0.14), clamp01((cue["end"]-t)/0.14))
    a = int(255*fade)
    if a <= 2: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([x0, y0, x0+bw, y0+bh], radius=14, fill=(14, 26, 41, int(205*fade)))
    for i, l in enumerate(lines):
        dl.text((W/2, y0+13+i*lh), l, font=f, fill=WHITE+(a,), anchor="ma")
    im.alpha_composite(lay)

# ───────────────────────────── montaje ─────────────────────────────
def build(out_path, preview=False, limit=None):
    cues, m, tot = subs.build()
    print(f"subtitulos: {len(cues)} cues, {100*m/tot:.1f} % alineado", flush=True)

    total_f = int(round((OPEN_D+AEND+CLOSE_D)*FPS))
    enc = [FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "medium" if not preview else "veryfast",
           "-crf", "17" if not preview else "21", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", out_path]
    proc = subprocess.Popen(enc, stdin=subprocess.PIPE)

    def emit(im):
        proc.stdin.write(im.convert("RGB").tobytes())

    written = 0
    prev_stage = None

    # apertura
    n = int(round(OPEN_D*FPS))
    for i in range(n):
        emit(gfx.orange_plate(i/FPS, OPEN_D, False)); written += 1
    print(f"apertura {n} f", flush=True)

    for si, sh in enumerate(SHOTS):
        dur = sh["a1"]-sh["a0"]
        n = int(round(sh["a1"]*FPS)) - int(round(sh["a0"]*FPS))
        if n <= 0: continue
        frames = None
        if "gfx" in sh:
            pass
        elif sh.get("hold"):
            frames = [prev_stage]*n                      # congela el plano anterior ya escalado
        elif sh.get("still"):
            frames = [grab_still(*sh["still"])]*n
        else:
            spd = (sh["s1"]-sh["s0"])/dur
            frames = read_clip(sh["src"], sh["s0"], sh["s1"], n, max(spd, 0.05))

        for i in range(n):
            tl = i/FPS
            at = sh["a0"]+tl                              # tiempo de audio
            vt = OPEN_D+at                                # tiempo de video
            if "gfx" in sh:
                im = gfx.GFX[sh["gfx"]](tl, dur)
                st = None
            else:
                if sh.get("hold"):
                    st = frames[i]
                else:
                    rect = zoom_rect(sh, tl, dur)
                    st = stage(frames[i], rect)
                im = Image.new("RGBA", (W, H), NAVY+(255,))
                im.paste(st, (0, 0))
                prev_stage = st
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
                for (ct, cx, cy) in sh.get("clicks", []):
                    p = (tl-ct)/0.75
                    if 0 <= p <= 1:
                        r = FULL if sh.get("hold") else zoom_rect(sh, tl, dur)
                        sx, sy = to_stage(r, cx, cy)
                        draw_click(d, sx, sy, p)
                if sh.get("flash"):
                    p = clamp01(tl/sh["flash"])
                    if p < 1: d.rectangle([0, 0, W, STAGE_H], fill=WHITE+(int(60*(1-p)),))
                im.alpha_composite(lay)
            for (t0, t1, ti, su, po) in sh.get("texto", []):
                if t0 <= tl <= t1+0.4:
                    draw_texto(im, ti, su, po, clamp01((tl-t0)/0.45), clamp01((tl-t1)/0.4))
            if sh.get("aprob"):
                t0, t1 = sh["aprob"]
                if t0 <= tl <= t1+0.4:
                    draw_aprob(im, at, clamp01((tl-t0)/0.45), clamp01((tl-t1)/0.4))
            cue = None
            for c in cues:
                if c["start"] <= at <= c["end"]: cue = c; break
            draw_band(im, cue, at)
            emit(im); written += 1
            if limit and written >= limit:
                proc.stdin.close(); proc.wait(); print("PARADA DE PRUEBA", written); return
        print(f"  e{sh['sc']:<3} {sh['a0']:7.2f}-{sh['a1']:7.2f}  {n:4d} f   {written:5d}/{total_f}", flush=True)

    n = int(round(CLOSE_D*FPS))
    for i in range(n):
        emit(gfx.orange_plate(i/FPS, CLOSE_D, True)); written += 1
    proc.stdin.close(); proc.wait()
    print(f"listo: {out_path}  {written} fotogramas  ({written/FPS:.2f} s)", flush=True)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="work/master_mudo.mp4")
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--limit", type=int, default=None)
    a = ap.parse_args()
    build(a.out, a.preview, a.limit)
