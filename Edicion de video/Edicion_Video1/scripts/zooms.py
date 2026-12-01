# -*- coding: utf-8 -*-
# id -> (src, t_probe, cx, cy, scale)  en coordenadas fuente 1280x608
Z = {
 "btn_crear":   ("main",   8.0, 1105, 215, 1.55),
 "pipeline":    ("main",  17.0,  175, 120, 1.70),
 "plantillas":  ("main",  34.0,  520, 185, 1.60),
 "calendario":  ("main",  42.0, 1150,  95, 1.55),
 "stock331090": ("main",  86.0,  480, 420, 1.55),
 "bodegas":     ("main", 107.8,  520, 390, 1.55),
 "pais":        ("main", 136.0,  520, 410, 1.50),
 "fila_nueva":  ("main", 154.6,  700, 400, 1.50),
 "modal_var":   ("main", 193.0,  505, 320, 1.45),
 "modal_item":  ("main", 247.0,  755, 330, 1.45),
 "guardar_bor": ("main", 263.0,  820, 580, 1.55),
 "aviso":       ("main", 300.0,  700, 120, 1.55),
 "motivo":      ("main", 308.0,  620, 140, 1.50),
 "pdf25":       ("main", 481.0,  640, 330, 1.55),
 "fila20":      ("main", 468.0,  700, 130, 1.50),
 "desc_gen":    ("main", 276.0,  700, 165, 1.40),
 "totales":     ("main", 352.0,  640, 350, 1.45),
 "enlace":      ("main", 365.0,  745, 330, 1.45),
 "valor":       ("main", 382.0,  180, 120, 1.60),
 "gen_pdf":     ("main", 507.0, 1060, 130, 1.55),
 "editar_cot":  ("main", 430.5, 1090, 125, 1.55),
 "modal_edit":  ("main", 433.5,  745, 170, 1.50),
 "borr_listo":  ("extra", 20.2,  795, 282, 1.45),
 "web_total":   ("extra", 37.0,  900, 100, 1.35),
}
SW, SH = 1280, 608
def crop_rect(cx, cy, s):
    w, h = SW/s, SH/s
    x = min(max(cx-w/2, 0), SW-w); y = min(max(cy-h/2, 0), SH-h)
    return (x, y, x+w, y+h)
