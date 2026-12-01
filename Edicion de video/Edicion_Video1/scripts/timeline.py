# -*- coding: utf-8 -*-
"""Linea de tiempo final. Tiempos en segundos de AUDIO (el video = audio + 3 s de apertura)."""

OPEN_D, CLOSE_D, AEND = 3.0, 3.0, 258.22

# zoom: (clave_en_zooms.Z, t_ini_local, t_fin_local)
# clics: [(t_local, x_fuente, y_fuente)]
# texto: [(t_local_ini, t_local_fin, titulo, subtitulo|None, posicion)]
SHOTS = [
 # ---------------- escena 1 ----------------
 dict(sc="1",  a0=  0.00, a1=  7.90, gfx="portada"),
 dict(sc="1",  a0=  7.90, a1= 23.87, gfx="rueda"),
 # ---------------- escena 2 ----------------
 dict(sc="2",  a0= 23.87, a1= 30.20, gfx="cifra"),
 # ---------------- escena 3 ----------------
 dict(sc="3",  a0= 30.20, a1= 34.28, src="main", s0=  6.60, s1= 11.10,
      zoom=("btn_crear", 0.15, 2.60), clicks=[(2.65, 1108, 222)],
      texto=[(0.45, 3.95, "Un clic para empezar", None, "bl")]),
 dict(sc="3",  a0= 34.28, a1= 38.48, src="main", s0= 14.00, s1= 20.00,
      zoom=("pipeline", 0.20, 3.60)),
 dict(sc="3",  a0= 38.48, a1= 44.08, src="main", s0= 30.00, s1= 37.60,
      zoom=("plantillas", 0.30, 4.90),
      texto=[(0.30, 5.40, "Pipeline: las plantillas de tu país", None, "bl")]),
 dict(sc="3",  a0= 44.08, a1= 49.36, src="main", s0= 38.60, s1= 46.60,
      zoom=("calendario", 0.25, 4.30)),
 dict(sc="3",  a0= 49.36, a1= 54.42, src="main", s0= 46.60, s1= 51.70),
 # ---------------- escena 4 ----------------
 dict(sc="4",  a0= 54.42, a1= 56.12, src="main", s0= 51.70, s1= 54.30),
 dict(sc="4",  a0= 56.12, a1= 58.12, src="main", s0= 56.60, s1= 60.60),   # tecleo x2
 dict(sc="4",  a0= 58.12, a1= 59.60, src="main", s0= 62.00, s1= 63.60),
 dict(sc="4",  a0= 59.60, a1= 61.60, src="main", s0= 79.00, s1= 83.00),   # tecleo x2
 dict(sc="4",  a0= 61.60, a1= 68.20, src="main", s0= 83.60, s1= 90.20,
      zoom=("stock331090", 1.10, 6.30)),
 dict(sc="4",  a0= 68.20, a1= 70.70, src="main", s0=102.60, s1=106.60),   # tecleo A.T%80
 dict(sc="4",  a0= 70.70, a1= 73.20, src="main", s0=106.40, s1=108.90),
 dict(sc="4",  a0= 73.20, a1= 78.60, still=("main", 108.70),              # congelado + push lento
      pushin=("bodegas", 1.12, 1.70),
      texto=[(0.35, 5.40, "Stock por bodega, sin salir", "Disponible · en tránsito · reservado", "bl")]),
 dict(sc="4",  a0= 78.60, a1= 81.92, src="main", s0=134.50, s1=137.82,
      zoom=("pais", 0.25, 2.90)),
 dict(sc="4",  a0= 81.92, a1= 86.22, src="main", s0=166.00, s1=170.30),
 dict(sc="4",  a0= 86.22, a1= 89.12, src="main", s0=170.30, s1=173.20),
 dict(sc="4",  a0= 89.12, a1= 94.13, hold=True,
      texto=[(0.30, 4.80, "Más trucos de búsqueda", "en el video 2", "cc")]),
 dict(sc="4",  a0= 94.13, a1= 98.00, src="main", s0=147.00, s1=151.80,
      clicks=[(3.55, 1115, 376)]),
 dict(sc="4",  a0= 98.00, a1=101.74, src="main", s0=151.80, s1=155.50,
      zoom=("fila_nueva", 1.90, 3.60)),
 # ---------------- escena 4b ----------------
 dict(sc="4b", a0=101.74, a1=106.40, src="main", s0=184.80, s1=189.30,
      clicks=[(4.05, 1102, 217)],
      texto=[(0.40, 4.30, "¿No está en catálogo?", "Elemento personalizado", "bl")]),
 dict(sc="4b", a0=106.40, a1=114.90, src="main", s0=189.30, s1=197.80,
      zoom=("modal_var", 0.45, 8.20)),
 # ---------------- escena 5 ----------------
 dict(sc="5",  a0=114.90, a1=119.54, src="main", s0=240.50, s1=244.90,
      clicks=[(3.75, 496, 366)],
      texto=[(0.40, 4.20, "Una ventana, todo el ítem", None, "bl")]),
 dict(sc="5",  a0=119.54, a1=124.76, src="main", s0=244.90, s1=250.00,
      zoom=("modal_item", 0.40, 4.95)),
 dict(sc="5",  a0=124.76, a1=127.40, src="main", s0=262.00, s1=264.60,
      zoom=("guardar_bor", 0.20, 2.45)),
 dict(sc="5",  a0=127.40, a1=131.25, src="main", s0=265.20, s1=269.00,
      texto=[(0.35, 3.60, "Así se verá tu PDF", None, "bl")]),
 # ---------------- escena 6 ----------------
 dict(sc="6",  a0=131.25, a1=135.60, src="main", s0=279.60, s1=283.95,
      texto=[(0.45, 4.10, "Hasta 25 %: tú decides", None, "bl")]),
 dict(sc="6",  a0=135.60, a1=142.12, src="main", s0=289.60, s1=296.10,
      zoom=("aviso", 2.60, 6.30),
      texto=[(2.00, 6.30, "Más de 25 %: descuento especial", "Requiere aprobación", "bl")]),
 dict(sc="6",  a0=142.12, a1=150.22, src="main", s0=296.10, s1=304.20,
      zoom=("aviso", 0.00, 7.90), aprob=(1.30, 7.90)),
 dict(sc="6",  a0=150.22, a1=157.84, src="main", s0=304.20, s1=311.50,
      zoom=("motivo", 1.90, 7.40), aprob=(0.00, 3.90)),
 dict(sc="6",  a0=157.84, a1=162.60, src="main", s0=479.40, s1=483.80,
      zoom=("pdf25", 0.50, 4.60),
      texto=[(0.60, 4.60, "Mientras se aprueba", "el PDF muestra el 25 %", "bl")]),
 dict(sc="6",  a0=162.60, a1=169.00, src="main", s0=462.80, s1=469.20,
      zoom=("fila20", 3.20, 6.20)),
 dict(sc="6",  a0=169.00, a1=175.31, src="main", s0=272.00, s1=278.30,
      zoom=("desc_gen", 0.60, 6.10), clicks=[(3.45, 384, 389)],
      texto=[(0.50, 6.10, "Descuento general", "El mismo % a todos los ítems", "bl")]),
 # ---------------- escena 7 ----------------
 dict(sc="7",  a0=175.31, a1=185.36, src="main", s0=346.80, s1=356.10,
      zoom=("totales", 2.40, 9.80),
      texto=[(1.20, 9.80, "Lista para publicar", "Totales con IVA, sin revisar línea por línea", "bl")]),
 # ---------------- escena 8 ----------------
 dict(sc="8",  a0=185.36, a1=188.50, src="main", s0=356.10, s1=360.70,
      clicks=[(0.35, 1114, 527)]),
 dict(sc="8",  a0=188.50, a1=192.64, src="main", s0=362.00, s1=367.80,
      zoom=("enlace", 0.60, 3.90), clicks=[(3.55, 769, 472)],
      texto=[(0.70, 4.10, "Publicar y copiar el enlace", None, "bl")]),
 dict(sc="8",  a0=192.64, a1=195.50, src="main", s0=368.40, s1=371.60,
      zoom=("enlace", 0.00, 2.70), flash=0.25),
 dict(sc="8",  a0=195.50, a1=200.52, src="main", s0=378.60, s1=384.20,
      zoom=("valor", 2.30, 4.90),
      texto=[(2.40, 4.95, "El valor del negocio se actualiza solo", None, "bl")]),
 # ---------------- escena 8b ----------------
 dict(sc="8b", a0=200.52, a1=210.84, src="extra", s0= 31.80, s1= 42.12,
      zoom=("web_total", 4.40, 7.60),
      texto=[(0.50, 4.00, "Así la ve tu cliente", None, "bl")]),
 # ---------------- escena 8c ----------------
 dict(sc="8c", a0=210.84, a1=215.16, src="main", s0=504.60, s1=509.60,
      zoom=("gen_pdf", 1.60, 4.25), clicks=[(0.25, 738, 525)]),
 dict(sc="8c", a0=215.16, a1=220.44, src="extra", s0=  7.90, s1= 13.20,
      texto=[(0.40, 4.90, "La misma cotización, en PDF", None, "bl")]),
 # ---------------- escena 9 ----------------
 dict(sc="9",  a0=220.44, a1=222.14, src="main", s0=429.90, s1=431.60,
      zoom=("editar_cot", 0.05, 1.65), clicks=[(1.25, 911, 221)]),
 dict(sc="9",  a0=222.14, a1=226.78, src="main", s0=431.60, s1=436.30,
      zoom=("modal_edit", 0.30, 4.55), clicks=[(3.05, 682, 201)]),
 dict(sc="9",  a0=226.78, a1=228.10, src="extra", s0= 19.52, s1= 20.84,
      zoom=("borr_listo", 0.00, 1.32)),
 dict(sc="9",  a0=228.10, a1=229.60, src="extra", s0= 20.84, s1= 22.34,
      texto=[(0.00, 1.45, "Cambios sin empezar de cero", None, "bl")]),
 dict(sc="9",  a0=229.60, a1=230.90, src="main", s0=497.60, s1=499.30,
      clicks=[(0.85, 1113, 403)]),
 dict(sc="9",  a0=230.90, a1=231.64, src="main", s0=522.60, s1=523.40),
 # ---------------- escena 10 ----------------
 dict(sc="10", a0=231.64, a1=258.22, gfx="cierre"),
]

# escalones de aprobacion que la grabacion no llega a mostrar (solo sale 35 % / Subgerencia)
APROB = [("25 – 30 %", "Jefatura comercial", 146.20),
         ("30 – 35 %", "Subgerencia",        148.90),
         ("Más de 35 %", "Gerencia",         152.40)]
