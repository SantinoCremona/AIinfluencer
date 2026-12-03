# Tanda de lanzamiento — 15 videos

Specs: `content/videos/` · Paquetes completos (los 21 puntos, prompts por escena incluidos): `content/prompts/`.
Score = `studio/ideation.py` (prioriza, no decide). Regenerar tabla: `python -m studio list`.

| ID | Título | Rol en el lanzamiento | Pilar | Formato | Dur. | Lip-sync | Dificultad | Prioridad | Score |
|---|---|---|---|---|---|---|---|---|---|
| V01 | Llegué tarde (otra vez) | Presentación indirecta | humor | pov | 21 s | no | media | 2 | 79.6 |
| V02 | Un martes cualquiera | Presentación indirecta | lifestyle | un_dia | 26 s | no | alta | 1 | 77.8 |
| V03 | Mis amigos me dijeron que haga contenido | Presentación indirecta | lifestyle | confesiones | 19 s | no | media | 2 | 72.0 |
| V04 | Mi café de los sábados | Lifestyle | lifestyle | un_dia | 18 s | no | baja | 3 | 65.8 |
| V05 | Domingo ideal vs domingo real | Lifestyle | lifestyle | expectativa | 19 s | no | media | 2 | 77.0 |
| V06 | La rutina de noche que vi en internet | Lifestyle | lifestyle | vida_adulta | 17 s | no | baja | 3 | 69.4 |
| V07 | Outfit para la oficina sin parecer de oficina | Moda | moda | outfit | 21 s | no | media | 2 | 71.4 |
| **V08** | **Compré estas zapatillas y no sé por qué** | **Moda · PILOTO MVP** | moda | compre_esto | 26 s | no | baja | 1 | 79.2 |
| V09 | El que pierde paga | Deportes | deportes | antes_despues | 20 s | no | media | 2 | 79.6 |
| V10 | Volví al rugby después de dos años | Deportes | deportes | antes_despues | 21 s | no | alta | 3 | 69.8 |
| V11 | El sueldo: día 1 vs día 12 | Humor | humor | el_sueldo | 17 s | no | baja | 2 | 82.2 |
| V12 | Una reunión que podía ser un mail | Humor | humor | vida_adulta | 17 s | no | baja | 1 | 82.4 |
| V13 | ¿Qué pasó con las juntadas espontáneas? | Opinión | opiniones | rulo_opina | 23 s | **sí (2)** | media | 2 | 80.6 |
| V14 | Me recomendaron un bodegón | Experiencia | experiencias | probando | 21 s | no | media | 3 | 74.2 |
| V15 | Armame el sábado | Comentarios | experiencias | armame | 16 s | no | baja | 2 | 75.6 |

Duraciones = suma de escenas; la duración final la define la voz real (el montaje estira escenas si la línea es más larga).

## Decisiones de diseño de la tanda
- **14 de 15 sin lip-sync.** El lip-sync de hocico de bulldog es el mayor riesgo técnico no verificado. V13 es el único
  que lo necesita y tiene versión de respaldo en voz en off.
- **Cero personajes secundarios con cara.** Amigos y compañeros de espaldas/desenfocados hasta aprobar secundarios.
- **Cero lugares/marcas reales.** Bodegón, café y local de zapatillas son genéricos.
- **Running jokes distribuidos:** cada uno aparece 1–2 veces en la tanda, sembrando el universo.
- V04 menciona un precio de café: verificar antes de producir o reemplazar por "un montón".
- V15 crea un compromiso: si se publica, el plan ganador se produce.

## Selección para probar el pipeline: V08
Ver justificación en `docs/mvp.md`.
