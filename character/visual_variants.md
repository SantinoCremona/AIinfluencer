# 3 variantes de identidad visual

> Estado: **PROPUESTAS — ninguna generada.** El siguiente paso es generar 4 imágenes por variante
> (mismo prompt, seeds distintas) = 12 imágenes, compararlas y elegir. Costo a confirmar antes de generar (`docs/costs.md`).
> Prompts listos: `python -m studio variants` imprime los 3 prompts completos.

Todas respetan las constantes de `visual_identity.md`. Cambian matiz de pelaje, volumen de rulos y modelo de gafas.

## A — "Caramelo clásico"  ⭐ recomendada
- Pelaje: caramelo/fawn cálido uniforme, máscara de hocico marrón oscuro.
- Rulos: afro corto y compacto (~4 cm), rulos muy apretados, tono caramelo un punto más oscuro que el pelaje.
- Gafas: rectangulares de acetato negro mate, levemente envolventes.
- Lectura: urbano, cálido, el "pibe de al lado". Los rulos se distinguen por textura, no por color.
- **Por qué la recomiendo:** máxima consistencia esperable (color uniforme = menos deriva entre generaciones),
  combina con toda la paleta de ropa (beige, oliva, bordó, negro) y el rasgo diferencial queda nítido sin ser disfraz.

## B — "Fawn rojizo"
- Pelaje: fawn rojizo/cobrizo, máscara negra marcada.
- Rulos: afro algo más voluminoso (~5–6 cm), rulos definidos, más "statement".
- Gafas: ovaladas negras brillantes, estilo retro 90s.
- Lectura: más llamativo y fotogénico en miniatura, más "moda".
- Riesgo: el volumen extra de rulos tiende a deformarse más entre escenas; el cobrizo varía con la luz.

## C — "Beige con babero"
- Pelaje: beige claro con pecho/babero blanco (piebald suave), máscara gris-marrón.
- Rulos: afro corto beige oscuro, contraste visible contra la frente clara.
- Gafas: envolventes deportivas negras (sport/skater).
- Lectura: más skater/surfer, más fresco.
- Riesgo: las manchas blancas son un punto de inconsistencia (el modelo las mueve de lugar); el brief pide beige/caramelo.

## Recomendación
**A** como identidad principal. **B** se puede probar en la misma tanda como control (si gana por mucho en carisma, rediscutimos).
**C** descartable salvo que te guste mucho: contradice "pelaje beige/caramelo uniforme" y suma riesgo de continuidad.

## Decisión
- [x] Variante elegida: **A — Caramelo clásico** (2026-12-03). El usuario delegó la elección; sus requisitos explícitos: afro, bulldog inglés, ropa surfer/skater oversize.
- [x] Imagen maestra aprobada: `assets/character_references/approved/master_front.png` (toma 2, job 191e3ae6…)
- [x] Fecha / quién aprobó: 2026-12-03, usuario. Rulos marrón chocolate aprobados como rasgo canon.
