# -*- coding: utf-8 -*-
"""Subtitulos: texto oficial de VOZ (seccion 4 del guion, ortografia normal)
alineado con los tiempos por palabra de Whisper."""
import json, re, unicodedata, difflib

# Texto VOZ por escena, tal cual la seccion 4 del guion.
VOZ = [
 ("1",  "¿Y si cotizar fuera así de fácil? Hoy tienes un proceso completo, de punta a punta, "
        "dentro de HubSpot. Se llama Quoteflow: una pestaña nueva dentro de cada negocio, hecha "
        "para Inducom. Ahí buscas productos, ves el stock, aplicas descuentos y publicas tu "
        "cotización. Todo en un solo lugar. Y esto es algo muy especial."),
 ("2",  "Cotizas en un cuarto del tiempo. Nunca fue tan fácil. Te mostramos cómo."),
 ("3",  "Empiezas con un clic, desde el mismo negocio. Fíjate en el pipeline del negocio: "
        "Canal Digital Ecuador. Las plantillas salen según ese pipeline, así que solo ves las "
        "de Ecuador. La fecha de vencimiento ya viene puesta y la cambias si lo necesitas. "
        "Del negocio a la cotización publicada, sin salir del registro."),
 ("4",  "Buscas por nombre, marca o código. Con Ebara ves todo lo de esa marca. Con un código "
        "exacto vas directo al producto, aunque hoy no tenga disponible: te dice cuánto viene "
        "en tránsito. Y si no recuerdas el nombre completo, usas un patrón como este. Ves el "
        "stock por bodega al buscar el producto, sin consultar otro sistema. Disponible, en qué "
        "bodega, en tránsito, reservado y de qué país es. Los productos sin stock salen al "
        "final, para que lo disponible esté primero. Esto es lo que hace especial a esta "
        "herramienta. Los trucos de búsqueda los ves en el video 2. "
        "Pulsas Agregar, y ese producto se convierte en un elemento de pedido de la cotización, "
        "en el acto."),
 ("4b", "¿Lo que vas a cotizar no está en el catálogo, por ejemplo una importación? Usas "
        "Elemento personalizado: describes el producto o servicio, pones precio y cantidad, y listo."),
 ("5",  "Haces clic en el código y editas todo el ítem en una sola ventana: descripción, precio, "
        "descuento y cantidad, con el total al instante. Con Guardar borrador no pierdes tu "
        "trabajo, y abajo ves cómo quedará la tabla en el PDF."),
 ("6",  "Hasta el 25 % de descuento lo decides tú. Si pasas del 25 %, ya es un descuento especial, "
        "y necesita aprobación. La pantalla te dice quién lo aprueba: hasta el 30 %, la Jefatura "
        "comercial; hasta el 35 %, la Subgerencia; y por encima de eso, la Gerencia. Además, te "
        "pide el motivo y el soporte, ahí mismo. Mientras se decide, el PDF muestra solo el 25 %. "
        "Si bajas el descuento al 20 %, el aviso desaparece y sigues normal. Y con Descuento "
        "general, aplicas el mismo porcentaje a todos los ítems de una vez."),
 ("7",  "Antes de publicar, la pantalla te confirma que todo está en orden y te muestra los "
        "totales con el IVA. Ya no revisas línea por línea."),
 ("8",  "Publicas con un clic. Se crea una página web con tu cotización, y copias el enlace para "
        "compartirlo. Y el valor del negocio se actualiza solo. Del negocio a la cotización "
        "publicada, sin salir del registro."),
 ("8b", "Abres el enlace, y así la ve tu cliente: una página web con los datos de la empresa, "
        "los productos, los descuentos y el total con IVA."),
 ("8c", "Al cerrar, se genera el PDF de la misma cotización. Lo descargas con un clic, y ves la "
        "misma tabla de la vista previa."),
 ("9",  "¿Cambió algo? Editar cotización la retira y la vuelve a borrador, con los mismos "
        "productos. Corriges y publicas otra vez. Sin empezar de cero."),
 ("10", "Razones para cotizar así, sobran. Uno: un proceso completo dentro de HubSpot, sin salir "
        "del negocio. Dos: un buscador que encuentra el producto por nombre, marca, código o "
        "patrón. Tres: el stock por bodega a la vista, sin consultar otro sistema. Y por último: "
        "una pantalla que te guía en los descuentos y en lo que falta. Todo en un solo lugar."),
]

# lo que la voz artificial pronuncio distinto de como se escribe
SYN = {"quoteflow": "codeflow", "ebara": "evara"}

def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    w = re.sub(r"[^a-z0-9]", "", w)
    return SYN.get(w, w)

MAXCHARS, MAXLINES = 42, 2

def _wrap(words):
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if len(t) <= MAXCHARS: cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def build(words_json="work/words.json"):
    data = json.load(open(words_json, encoding="utf-8"))
    wh = []
    for s in data["segments"]:
        for w in s["words"]:
            n = norm(w["w"])
            if n: wh.append((n, w["s"], w["e"]))

    disp = []                              # (palabra, escena, es_fin_de_frase)
    for sc, txt in VOZ:
        for w in txt.split():
            disp.append([w, sc, bool(re.search(r"[.!?:;,]$", w)), None, None])
    anorm = [norm(d[0]) for d in disp]
    keep  = [i for i, n in enumerate(anorm) if n]
    seq_a = [anorm[i] for i in keep]
    seq_b = [w[0] for w in wh]

    sm = difflib.SequenceMatcher(a=seq_a, b=seq_b, autojunk=False)
    matched = 0
    for i, j, n in sm.get_matching_blocks():
        for k in range(n):
            di = keep[i+k]
            disp[di][3], disp[di][4] = wh[j+k][1], wh[j+k][2]
            matched += 1

    # interpola las palabras sin ancla
    idx = [i for i, d in enumerate(disp) if d[3] is not None]
    if not idx: raise SystemExit("alineacion fallida")
    for i, d in enumerate(disp):
        if d[3] is not None: continue
        prev = max([k for k in idx if k < i], default=None)
        nxt  = min([k for k in idx if k > i], default=None)
        if prev is None:   d[3], d[4] = disp[nxt][3], disp[nxt][3]
        elif nxt is None:  d[3], d[4] = disp[prev][4], disp[prev][4]
        else:
            a, b = disp[prev][4], disp[nxt][3]
            f0 = (i-prev)/(nxt-prev); f1 = (i+1-prev)/(nxt-prev)
            d[3], d[4] = a+(b-a)*f0, a+(b-a)*f1
    for d in disp:
        if d[4] is None or d[4] <= d[3]: d[4] = d[3]+0.12

    # agrupa en cues
    cues, cur = [], []
    def emit(items):
        ws = [c[0] for c in items]
        cues.append({"scene": items[0][1], "words": ws, "lines": _wrap(ws),
                     "start": min(c[3] for c in items), "end": max(c[4] for c in items)})
    def flush(keep_tail=False):
        """Cierra el cue. keep_tail: corta en la ultima puntuacion y conserva el resto."""
        if not cur: return
        cut = len(cur)
        if keep_tail:
            for k in range(len(cur)-1, max(1, len(cur)//2)-1, -1):
                if re.search(r"[,;:.!?]$", cur[k-1][0]): cut = k; break
        emit(cur[:cut])
        rest = cur[cut:]
        cur.clear(); cur.extend(rest)
    for i, d in enumerate(disp):
        if cur and (d[1] != cur[0][1]): flush()
        trial = [c[0] for c in cur] + [d[0]]
        if len(_wrap(trial)) > MAXLINES:
            flush(keep_tail=True)
            if len(_wrap([c[0] for c in cur] + [d[0]])) > MAXLINES: flush()
        cur.append(d)
        strong = bool(re.search(r"[.!?]$", d[0]))
        gap_next = (disp[i+1][3] - d[4]) if i+1 < len(disp) else 9
        if (strong and len(cur) >= 3) or gap_next > 0.70: flush()
    flush()

    for a, b in zip(cues, cues[1:]):
        a["end"] = min(a["end"]+0.18, b["start"]-0.04)
        if a["end"] <= a["start"]: a["end"] = a["start"]+0.3
    cues[-1]["end"] += 0.25
    return cues, matched, len(seq_a)

def srt_time(t):
    ms = int(round(t*1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def write_srt(cues, path, offset=0.0):
    out = []
    for i, c in enumerate(cues, 1):
        out.append(f"{i}\n{srt_time(c['start']+offset)} --> {srt_time(c['end']+offset)}\n"
                   + "\n".join(c["lines"]) + "\n")
    open(path, "w", encoding="utf-8").write("\n".join(out))

if __name__ == "__main__":
    cues, m, tot = build()
    print(f"alineadas {m}/{tot} palabras ({100*m/tot:.1f} %)   cues: {len(cues)}")
    bad = [c for c in cues if any(len(l) > MAXCHARS for l in c["lines"]) or len(c["lines"]) > MAXLINES]
    print("cues fuera de norma:", len(bad))
    write_srt(cues, "out/Video1_Como_cotizar.srt", offset=3.0)
    print("escrito out/Video1_Como_cotizar.srt")
    for c in cues[:6] + cues[-4:]:
        print(f"  [{c['start']:7.2f}->{c['end']:7.2f}] e{c['scene']:<3} | " + " / ".join(c["lines"]))
