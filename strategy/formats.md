# Biblioteca de formatos

Cada formato tiene id (se usa en specs y analytics), estructura y estado.
Estado: `propuesto` → `probado` (≥1 publicación) → `validado` (≥3 publicaciones con datos) → `retirado`.

| id | Nombre | Estructura | Producción | Lip-sync | Estado |
|---|---|---|---|---|---|
| `rulo_opina` | **Rulo opina** (sección de opiniones; ex-"Toto…") | Hook pregunta → 2–3 argumentos → remate personal | Talking head + 2 cutaways | Alto | propuesto |
| `un_dia` | Un día conmigo | Voz en off sobre 6–8 momentos del día, remate final | Vlog, muchas locaciones | Bajo | propuesto |
| `outfit` | Outfit del día | Hook → prendas (planos detalle) → giro/opinión | Espejo/plano entero | Bajo | propuesto |
| `me_indigna` | Cosas que me indignan | Hook indignado bajo → situación → indignación irónica | Talking head | Alto | propuesto |
| `confesiones` | Confesiones | "Tengo que confesar algo" → confesión trivial tratada como grave | Talking head íntimo | Alto | propuesto |
| `vida_adulta` | Vida adulta | Situación de adulto → cómo la resuelve mal | Mixto | Medio | propuesto |
| `mi_semana` | Mi semana | Lunes a domingo en 30 s | Montaje | Bajo | propuesto |
| `probando` | Probando lugares | Llegada → producto → opinión honesta | Vlog | Medio | propuesto (solo lugares reales con visita real) |
| `impopular` | Opiniones impopulares | Opinión → defensa → invita a pelearla en comentarios | Talking head | Alto | propuesto |
| `antes_despues` | Antes y después de entrenar | Manija pre → destruido post | 2 planos fijos | Medio | propuesto |
| `nadie_cuenta` | Lo que nadie te cuenta de… | 3 verdades de algo cotidiano | Mixto | Medio | propuesto |
| `respondo` | Respondiendo comentarios | Comentario en pantalla → respuesta | Talking head | Alto | propuesto (requiere comunidad) |
| `compre_esto` | Compré esto y no sé por qué | Unboxing culposo → justificación → saldo | Cuarto, pocos planos | Bajo | propuesto |
| `pov` | POV: mi vida | Situación en primera persona, sin explicar | POV | Ninguno | propuesto |
| `expectativa` | Expectativa vs realidad | Split o secuencia A/B | 2 bloques | Bajo | propuesto |
| `el_lunes` / `el_domingo` / `el_sueldo` | Momentos del calendario | Fecha recurrente → ritual | Mixto | Medio | propuesto |
| `armame` | Armame el plan / elegí vos | Pregunta a la audiencia → próxima pieza la cumple | Talking head + opciones | Medio | propuesto |

## Dependencia técnica clave: lip-sync
Los formatos "talking head" dependen de lip-sync de calidad sobre un hocico de bulldog, que es lo **más difícil y menos verificado**
del pipeline. Por eso el MVP usa un formato de **voz en off** (bajo lip-sync) y el lip-sync se prueba aparte en FASE 2.
Si el lip-sync resulta pobre: el personaje "habla" en voz en off / audio de historia y aparece reaccionando (formato que también es nativo de Reels).

## Firmas de marca (constantes en todos los formatos)
- Primer frame: la cara (gafas + rulos) visible en <1 s.
- Subtítulos con la plantilla de marca (`config/settings.yaml → subtitles`).
- Remate dicho bajito, sin pausa para la risa.
