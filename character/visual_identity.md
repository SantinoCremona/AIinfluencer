# Identidad visual

> Estado: **imagen maestra aprobada (2026-12-03)** → `assets/character_references/approved/master_front.png`.
> Element de Higgsfield `char_rulo` (id en `data/identity.yaml`). Turnaround 3/4, perfil y cuerpo entero **aprobado** (2026-12-03) y cargado en el Element.
> El bloque de prompt que usa el Prompt Engine vive en `data/identity.yaml` (fuente de verdad para máquinas).

## Las 8 constantes (nunca cambian entre piezas)
1. **Raza:** bulldog inglés adulto joven, realista.
2. **Estructura facial:** hocico chato, papada, arrugas profundas en frente y hocico, labios caídos ("jowls"), ojos oscuros expresivos separados.
3. **Pelaje:** beige/caramelo uniforme, máscara de hocico ligeramente más oscura. Sin manchas blancas grandes (salvo variante C).
4. **Rulos:** afro corto denso de rulos pequeños y apretados, **marrón chocolate oscuro** (contrasta con el pelaje caramelo — aprobado 2026-12-03), **solo en la parte superior de la cabeza**, entre las orejas, ~4–5 cm de alto. Crecen del pelaje: sin borde de peluca, sin línea de implante.
5. **Proporciones:** cuerpo ancho y bajo, pecho amplio, patas cortas y robustas. Erguido en dos patas cuando el plano lo exige, pero con anatomía de bulldog (patas de perro, no manos humanas).
6. **Gafas:** negras, rectangulares levemente envolventes, montura mate gruesa, lentes negros opacos. Escaladas a la cabeza del bulldog.
7. **Edad visual:** adulto joven (no cachorro, no viejo: sin canas en el hocico).
8. **Estilo:** fotorealismo de celular/lifestyle. Nunca 3D animado, cartoon, ilustración ni videojuego.

## Cómo resolvemos "patas vs manos"
El mayor riesgo de los modelos es darle manos humanas. Reglas de puesta en escena:
- Preferir planos donde **no hace falta manipular objetos finos** (pecho para arriba, plano medio, POV).
- Cuando sostiene algo (celular, café, pala): patas delanteras de bulldog, objeto apoyado o "abrazado"; sin dedos.
- Celular en selfie: el encuadre implica que lo sostiene; la pata no se ve o se ve parcial.
- Prompt negativo constante: `human hands, human fingers, human arms, human skin`.

## Bulldog en mundo humano
Escala: un bulldog "humanizado" de la altura de un adulto sentado. En escenas con humanos: **los humanos se ven poco**
(espaldas, fuera de foco, manos) hasta que definamos personajes secundarios. Evita el valle inquietante y los errores de escala.

## Biblioteca de referencias (a completar en FASE 2)
```
assets/character_references/
  candidates/   ← todo lo generado para evaluar (nunca se usa como referencia oficial)
  approved/     ← SOLO con tu aprobación explícita
    master_front.png        frontal, gafas puestas, fondo neutro
    master_three_quarter.png
    master_profile.png
    master_full_body.png
    master_no_glasses.png   para escenas puntuales
    curls_closeup.png       detalle de rulos (control de calidad)
assets/expressions/  neutral · serio_canchero · indignado_ironico · manija · cansado · risa_contenida · sorprendido
assets/outfits/      un render aprobado por outfit de data/wardrobe.yaml
assets/locations/    un still por locación de data/locations.yaml
```
Cada archivo aprobado se registra en `assets/character_references/approved/REGISTRY.md` con fecha, herramienta, modelo, prompt y seed.

## Checklist visual (se usa en QC)
- [ ] ¿Mismo bulldog que `master_front`? (pelaje, máscara, arrugas, ojos)
- [ ] ¿Rulos: misma altura, densidad, color, ubicación? ¿Sin borde de peluca?
- [ ] ¿Gafas: mismo modelo, mismo tamaño relativo, sin deformación?
- [ ] ¿Patas de perro, cero dedos humanos?
- [ ] ¿Ropa coherente con la escena anterior?
- [ ] ¿Fotorealista, sin look 3D/cartoon/plástico?
