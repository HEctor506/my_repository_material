# Video 1 · «Cómo cotizar» (Quoteflow) — entrega

Todo lo nuevo está en esta carpeta. **No se modificó ningún archivo original** de
`Materiales/`, `Referencias/` ni `Guia tecnica/`.

## Qué entregar

| Archivo | Qué es |
|---|---|
| `out/Video1_Como_cotizar_Quoteflow_1080p.mp4` | **Máster final.** 1920×1080, 30 fps, H.264 + AAC 192 kb/s |
| `out/Video1_Como_cotizar_Quoteflow_PREVIEW_720p.mp4` | Vista previa 1280×720 para revisar |
| `out/Video1_Como_cotizar.srt` | Subtítulos aparte (mismos textos, ortografía normal) |
| `PLAN_EDICION.md` | Las 50 tomas: escena, audio, fuente, rango, velocidad, zoom y clics |

Los subtítulos van **quemados** en los dos vídeos y además sueltos en el `.srt`.

## Estructura

- Apertura 3 s → voz 258,22 s → cierre 3 s = **4:24,22**
- La voz **no se cortó ni se aceleró**: es el `speech.mp3` íntegro, desplazado 3 s
  para que entre justo al acabar la apertura. La imagen se adaptó al audio.
- Lienzo: contenido 1920×912 arriba + banda azul marino de 168 px abajo para los
  subtítulos, para que nunca tapen lo que se explica.

## Decisiones que tomé donde el guion y la grabación no coincidían

1. **Productos distintos.** El guion (pasos 8 y 11) pide agregar MNTHSP914080 con
   Cant. 2. La grabación agrega MNTHSP331090 y MNTHSP959802, siempre con cantidad 1.
   Se usó lo grabado: la voz no nombra ningún SKU, así que no hay choque.
   La tarjeta con «Quito 9 · Guayaquil 5 · PT LOT 1 · En tránsito 2 · Reservado 1»
   del guion **sí** aparece (búsqueda `A.T%80`) y es la que ilustra la frase del stock.
2. **Nunca se graba el 30 % / Jefatura comercial.** En pantalla solo existe el caso
   35 % → Subgerencia. Como la voz enumera los tres tramos, **añadí una tarjeta
   «Quién lo aprueba»** que ilumina cada escalón (25–30 % Jefatura · 30–35 %
   Subgerencia · más de 35 % Gerencia) justo cuando la voz lo nombra. Así la
   pantalla acompaña a la narración completa.
3. **Totales distintos a los del guion.** En pantalla salen 217,55 / 212,89 / 244,82
   y después 172,04 / 197,85, no 114,06 / 91,24 / 104,93. La voz no dice cifras, así
   que el vídeo es correcto; lo que conviene actualizar es el documento del guion.
4. **«Totalizar la cotización» y «Descuento general»** sí se activan en la grabación,
   aunque la sección 5 pedía no incluirlos. La VOZ de la escena 6 narra el descuento
   general, así que se usó esa toma. «Totalizar» solo pasa de refilón: sin zoom,
   sin texto y sin detenerse en ello.
5. **El PDF y la página web** venían de la segunda grabación, que es de escritorio
   completo. Se recortó a la misma ventana (1280×608) que la grabación principal, así
   que el encuadre encaja. Queda visible la barra de direcciones, que en la escena 8b
   incluso ayuda: se ve el dominio público de la cotización.

## Lo que no pude resolver

- **La grabación es 720p, no 1080p.** El máster se entrega en 1080p como pediste,
  pero es un reescalado desde 1280×720; con los zooms (1,35×–1,70×) la imagen se ve
  blanda. Para 1080p real haría falta volver a grabar a esa resolución.
- **«Un cuarto del tiempo» sigue sin respaldo.** El pendiente 1 del guion avisa de que
  la medición (6:00 → 2:40) da el 44 %, no el 25 %. La voz ya está grabada diciendo
  «un cuarto del tiempo», así que no se puede cambiar sin regrabar el audio.
- **Dos clics no se pueden fechar al fotograma exacto:** la apertura del desplegable de
  plantillas (≈ 30,5 s de la grabación) y la del calendario (≈ 38,6 s). Son blanco
  sobre blanco y el análisis de diferencias no los aísla. No llevan círculo de clic;
  sí llevan zoom sobre el campo. Los demás 12 clics sí están marcados.
- **El filtro de Marca** sigue mostrando «Select» en la grabación, así que no se
  menciona ni se enseña (pendiente 2 del guion).

## Cómo volver a generar todo

```bash
cd "Edicion_Video1"
python scripts/subs.py                 # subtítulos + .srt
python scripts/build.py                # master mudo 1080p  (~15 min)
python scripts/mux.py                  # pega la voz y saca 1080p + preview 720p
python scripts/plan_md.py              # regenera PLAN_EDICION.md
```

Herramientas: `tools/ffmpeg_x/` (ffmpeg 8.0 portátil, descargado aquí) y
`faster-whisper` (modelo *medium*) sobre Python 3.13 solo para los tiempos.
Los gráficos son Pillow puro; no hace falta Remotion ni licencia alguna.

### Qué hay en `scripts/`
`brand.py` paleta, tipografías e iconos · `gfx.py` apertura, portada, rueda, cifra y
cierre · `zooms.py` coordenadas de cada zoom · `timeline.py` las 50 tomas ·
`subs.py` alineación del texto de VOZ con los tiempos de Whisper ·
`build.py` compositor · `mux.py` audio y exportación · `qc_*.py` hojas de control.
