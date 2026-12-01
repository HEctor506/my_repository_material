# -*- coding: utf-8 -*-
import json
OPEN_D, CLOSE_D, AEND = 3.0, 3.0, 258.22

# (scene, a_start, a_end, src, s0, s1, note, zoom)
S = [
("1",   0.00,  7.90, "gfx","portada",          "Portada: logo HubSpot + QUOTEFLOW",""),
("1",   7.90, 23.87, "gfx","rueda",            "Rueda Quoteflow (6 secciones)",""),
("2",  23.87, 30.20, "gfx","cifra",            "Tarjeta Antes -> Ahora",""),
("3",  30.20, 34.28, "main",  6.60, 11.10, "Boton 'Crear tu cotizacion aqui' + clic (9.25) + 'Preparando'", "1.5x boton"),
("3",  34.28, 38.48, "main", 14.00, 20.00, "Tooltip Pipeline 'ec CANAL DIGITAL ECUADOR' en la barra lateral", "1.7x pipeline + circulo"),
("3",  38.48, 44.08, "main", 30.00, 37.60, "Desplegable de plantillas abierto (ECUADOR / SIN IVA)", "1.5x desplegable"),
("3",  44.08, 49.36, "main", 38.60, 46.60, "Calendario fecha de vencimiento 15/12/2026", "1.5x calendario"),
("3",  49.36, 54.42, "main", 46.60, 51.70, "Cierra calendario, baja el scroll a Buscar producto", ""),
("4",  54.42, 56.12, "main", 51.70, 54.30, "Campo de busqueda vacio", ""),
("4",  56.12, 58.12, "main", 56.60, 60.60, "Tecleo 'ebara' (acelerado)", ""),
("4",  58.12, 59.60, "main", 62.00, 63.60, "Resultados ebara: 100 coincidencias, paginado", ""),
("4",  59.60, 61.60, "main", 79.00, 83.00, "Tecleo 'MNTHSP331090' (acelerado)", ""),
("4",  61.60, 68.20, "main", 83.60, 90.20, "1 coincidencia: Disponible 0 u. / En transito 5 u.", "1.6x bloque de stock"),
("4",  68.20, 70.70, "main",102.60,106.60, "Tecleo 'A.T%80' (acelerado)", ""),
("4",  70.70, 72.60, "main",106.90,108.80, "16 coincidencias para el patron, 3 por pagina", ""),
("4",  72.60, 78.00, "main",108.80,114.20, "Tarjetas: Quito 9 / Guayaquil 5 / PT LOT 1, En transito 2, Reservado 1", "1.6x chips de bodega"),
("4",  78.00, 81.92, "main",134.50,138.40, "Resultados con Bolivia y Peru -> 'de que pais es'", "1.5x pais"),
("4",  81.92, 86.22, "main",166.00,170.30, "Lista completa; lo disponible primero", ""),
("4",  86.22, 89.12, "main",170.30,173.20, "Plano de la lista ('lo que hace especial')", ""),
("4",  89.12, 94.13, "frz", None,  None,  "Congelado + tarjeta TEXTO 'Mas trucos: video 2'", ""),
("4",  94.13, 98.00, "main",147.00,151.80, "Resultado MNTHSP331090 + clic 'Agregar' (151.5)", "circulo en Agregar"),
("4",  98.00,101.74, "main",151.80,155.50, "Boton -> 'Agregado'; el item aparece en la tabla (154)", "1.5x fila nueva"),
("4b",101.74,106.40, "main",184.80,189.30, "Clic '+ Elemento personalizado' -> modal VARIOS1 (189.25)", "circulo + 1.4x"),
("4b",106.40,114.90, "main",189.30,197.80, "Modal: descripcion, precio unitario, desc., cant., total", "1.45x modal"),
("5", 114.90,119.54, "main",240.50,244.90, "Clic en el SKU -> abre 'Item 2 - MNTHSP195802' (244.5)", "circulo en el SKU"),
("5", 119.54,124.76, "main",244.90,250.00, "Modal del item: descripcion, precio, desc., cant., total", "1.5x campos"),
("5", 124.76,127.40, "main",262.00,264.60, "Boton 'Guardar borrador'", "1.6x boton"),
("5", 127.40,131.25, "main",265.20,269.00, "'Vista previa de la tabla en el PDF'", ""),
("6", 131.25,135.60, "main",279.60,283.95, "Descuento general al 25 % aplicado a los 2 items", ""),
("6", 135.60,142.12, "main",289.60,296.10, "Sube a 35 % -> aparece el aviso amarillo", "etiqueta animada"),
("6", 142.12,150.22, "main",296.10,304.20, "Aviso: 'Rango 30-35 % - Lo aprueba Subgerencia'", "1.6x aviso"),
("6", 150.22,157.84, "main",304.20,311.50, "'Motivo del descuento especial' + '+ Agregar archivo'", "1.5x motivo"),
("6", 157.84,162.60, "main",479.40,483.80, "Vista previa PDF: item al 25 % + nota 'hasta que se aprueben'", "1.6x nota"),
("6", 162.60,169.00, "main",462.80,469.20, "Item 1 al 20 %: el aviso desaparece", "1.5x fila"),
("6", 169.00,175.31, "main",272.00,278.30, "Casilla 'Descuento general': mismo % a todos los items", "1.4x casilla"),
("7", 175.31,185.36, "main",346.80,356.10, "'Antes de publicar - Lista para publicar' + totales con IVA", "1.45x recuadro verde, luego Total"),
("8", 185.36,188.50, "main",356.10,360.70, "Clic 'Crear y publicar' -> 'Publicando la cotizacion'", "circulo en el boton"),
("8", 188.50,192.64, "main",362.00,367.80, "Modal 'Cotizacion publicada' + enlace", "1.5x enlace"),
("8", 192.64,195.50, "main",368.40,371.60, "Clic 'Copiar' -> 'Copiado'", "destello"),
("8", 195.50,200.52, "main",378.60,384.20, "Cierra modal -> negocio 'Publicada', Valor actualizado", "1.5x 'Valor'"),
("8b",200.52,210.84, "extra",32.00, 43.50, "Pagina web de la cotizacion, scroll abajo/arriba", "1.3x total"),
("8c",210.84,215.16, "main",504.60,509.60, "Cierra modal -> boton 'Generando PDF...'", "1.5x boton"),
("8c",215.16,220.44, "extra", 7.90, 13.20, "PDF abierto, scroll", ""),
("9", 220.44,222.14, "main",429.90,431.60, "Clic 'Editar cotizacion'", "circulo"),
("9", 222.14,226.78, "main",431.60,436.30, "Modal '¿Editar la cotizacion publicada?' -> 'Si, retirar y editar'", "circulo"),
("9", 226.78,229.60, "extra",19.40, 22.40, "'Borrador listo - ... con los mismos items'", "1.4x banner"),
("9", 229.60,230.90, "main",497.60,499.30, "Clic 'Crear y publicar' otra vez", "circulo"),
("9", 230.90,231.64, "main",522.60,523.40, "Plano final: 'Publicada - Ver cotizacion'", ""),
("10",231.64,258.22, "gfx","cierre", "4 tarjetas una a una + logo",""),
]
rows=[]
for e in S:
    sc,a0,a1,src = e[0],e[1],e[2],e[3]
    need = round(a1-a0,2)
    if src in ("gfx","frz"):
        rows.append(dict(scene=sc,a0=a0,a1=a1,need=need,src=src,s0=e[4],s1=None,avail=None,spd=None,freeze=None,note=e[5] if src=="gfx" else e[6],zoom=e[6] if src=="gfx" else e[7]))
        continue
    s0,s1,note,zoom = e[4],e[5],e[6],e[7]
    avail = round(s1-s0,2)
    if avail >= need:
        spd, frz = round(avail/need,3), 0.0
    else:
        spd, frz = 1.0, round(need-avail,2)
    rows.append(dict(scene=sc,a0=a0,a1=a1,need=need,src=src,s0=s0,s1=s1,avail=avail,spd=spd,freeze=frz,note=note,zoom=zoom))

json.dump(dict(open_d=OPEN_D,close_d=CLOSE_D,aend=AEND,rows=rows),
          open("work/edl.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)

# sanity
prev=None; bad=[]
for r in rows:
    if prev is not None and abs(r["a0"]-prev)>1e-6: bad.append((prev,r["a0"]))
    prev=r["a1"]
print("GAPS:", bad if bad else "none")
print("last a1:", prev, "audio end:", AEND)
print("total final duration: %.2f s"%(OPEN_D+AEND+CLOSE_D))
fast=[(r["scene"],r["s0"],r["spd"]) for r in rows if r["spd"] and r["spd"]>2.0]
print("over 2x:", fast if fast else "none")
slow=[(r["scene"],r["s0"],r["freeze"]) for r in rows if r["freeze"]]
print("freeze-holds:", slow)
