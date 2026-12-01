# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "scripts")
from timeline import SHOTS, OPEN_D, CLOSE_D, AEND
from zooms import Z

NOTE = {
 (0.00,7.90):"Portada: logo HubSpot + QUOTEFLOW + frase clave",
 (7.90,23.87):"Rueda Quoteflow: 6 secciones que entran con la voz",
 (23.87,30.20):"Tarjeta Antes → Ahora + «Un cuarto del tiempo»",
 (30.20,34.28):"Botón «Crear tu cotización aquí» + clic + «Preparando»",
 (34.28,38.48):"Tooltip Pipeline «ᴇᴄ CANAL DIGITAL ECUADOR»",
 (38.48,44.08):"Desplegable de plantillas (ECUADOR / SIN IVA)",
 (44.08,49.36):"Calendario de vencimiento 15/12/2026",
 (49.36,54.42):"Cierra el calendario y baja a Buscar producto",
 (54.42,56.12):"Campo de búsqueda vacío",
 (56.12,58.12):"Tecleo «ebara» (acelerado ×2)",
 (58.12,59.60):"100 coincidencias, paginado",
 (59.60,61.60):"Tecleo «MNTHSP331090» (acelerado ×2)",
 (61.60,68.20):"1 coincidencia · Disponible 0 u. · En tránsito 5 u.",
 (68.20,70.70):"Tecleo «A.T%80» (acelerado)",
 (70.70,73.20):"16 coincidencias para el patrón, 3 por página",
 (73.20,78.60):"Congelado + acercamiento lento: Quito 9 · Guayaquil 5 · PT LOT 1 · tránsito 2 · reservado 1",
 (78.60,81.92):"Bolivia y Perú → «de qué país es»",
 (81.92,86.22):"Lista completa, lo disponible primero",
 (86.22,89.12):"Plano de la lista",
 (89.12,94.13):"Congelado + tarjeta «Más trucos de búsqueda · video 2»",
 (94.13,98.00):"Resultado + clic en «Agregar»",
 (98.00,101.74):"«Agregado» y el ítem entra en la tabla",
 (101.74,106.40):"Clic en «+ Elemento personalizado» → modal VARIOS1",
 (106.40,114.90):"Modal: descripción, precio unitario, desc., cant., total",
 (114.90,119.54):"Clic en el SKU → abre «Ítem 2 · MNTHSP195802»",
 (119.54,124.76):"Modal del ítem con el total al instante",
 (124.76,127.40):"Botón «Guardar borrador»",
 (127.40,131.25):"«Vista previa de la tabla en el PDF»",
 (131.25,135.60):"Descuento general al 25 % aplicado",
 (135.60,142.12):"Sube a 35 % → aparece el aviso amarillo",
 (142.12,150.22):"Aviso «Rango 30-35 % · Lo aprueba Subgerencia» + tarjeta de los 3 aprobadores",
 (150.22,157.84):"«Motivo del descuento especial» + «+ Agregar archivo»",
 (157.84,162.60):"Vista previa PDF: el ítem al 25 % mientras se aprueba",
 (162.60,169.00):"Ítem 1 al 20 %: el aviso desaparece",
 (169.00,175.31):"Casilla «Descuento general»: el mismo % a todos",
 (175.31,185.36):"«Lista para publicar» + totales con IVA",
 (185.36,188.50):"Clic «Crear y publicar» → «Publicando la cotización»",
 (188.50,192.64):"Modal «Cotización publicada» + enlace",
 (192.64,195.50):"Clic «Copiar» → «Copiado» (destello)",
 (195.50,200.52):"Negocio «Publicada» · el Valor se actualiza",
 (200.52,210.84):"Página web de la cotización (scroll)",
 (210.84,215.16):"Cierra el modal → «Generando PDF…»",
 (215.16,220.44):"PDF abierto, scroll",
 (220.44,222.14):"Clic «Editar cotización»",
 (222.14,226.78):"Modal «¿Editar la cotización publicada?» → «Sí, retirar y editar»",
 (226.78,228.10):"«Borrador listo · …con los mismos ítems»",
 (228.10,229.60):"Los mismos ítems en la tabla",
 (229.60,230.90):"Clic «Crear y publicar» otra vez",
 (230.90,231.64):"Plano final «Publicada · Ver cotización»",
 (231.64,258.22):"4 tarjetas una a una + logo + «Todo en un solo lugar»",
}

def mmss(x): return "%d:%05.2f" % (int(x//60), x % 60)

L = []
L.append("# Plan de edición aplicado · Video 1 «Cómo cotizar» (Quoteflow)\n")
L.append(f"Duración final **{mmss(OPEN_D+AEND+CLOSE_D)}** = apertura {OPEN_D:.0f} s + voz {AEND:.2f} s + cierre {CLOSE_D:.0f} s.")
L.append("Tiempos de la columna «Audio» = tiempo de la narración. En el vídeo final súmale 3 s de apertura.\n")
L.append("| # | Esc | Audio | Fuente | Rango grabación | Vel. | Qué se ve | Zoom / clic |")
L.append("|---|---|---|---|---|---|---|---|")
for i, s in enumerate(SHOTS, 1):
    a = f"{mmss(s['a0'])}–{mmss(s['a1'])}"
    dur = s["a1"]-s["a0"]
    if "gfx" in s:
        src, rng, spd = "gráfico", "—", "—"
    elif s.get("hold"):
        src, rng, spd = "congelado", "plano anterior", "—"
    elif s.get("still"):
        src, rng, spd = "congelado", f"{s['still'][0]} @ {s['still'][1]:.1f} s", "—"
    else:
        src = {"main": "video_completo", "extra": "partes_extra"}[s["src"]]
        rng = f"{s['s0']:.1f}–{s['s1']:.1f} s"
        spd = f"×{(s['s1']-s['s0'])/dur:.2f}"
    z = []
    if s.get("zoom"):   z.append(f"zoom {Z[s['zoom'][0]][4]:.2f}× ({s['zoom'][0]})")
    if s.get("pushin"): z.append(f"acercamiento {s['pushin'][1]:.2f}→{s['pushin'][2]:.2f}×")
    if s.get("clicks"): z.append(f"{len(s['clicks'])} clic")
    if s.get("aprob"):  z.append("tarjeta aprobadores")
    if s.get("flash"):  z.append("destello")
    note = NOTE.get((s["a0"], s["a1"]), "")
    L.append(f"| {i} | {s['sc']} | {a} | {src} | {rng} | {spd} | {note} | {' · '.join(z) or '—'} |")
open("PLAN_EDICION.md", "w", encoding="utf-8").write("\n".join(L)+"\n")
print("PLAN_EDICION.md:", len(SHOTS), "tomas")
spd = [((s['s1']-s['s0'])/(s['a1']-s['a0'])) for s in SHOTS if s.get("src")]
print("velocidad max %.2f  min %.2f" % (max(spd), min(spd)))
