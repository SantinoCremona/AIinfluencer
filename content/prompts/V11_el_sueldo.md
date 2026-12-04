# V11 — El sueldo: día 1 vs día 12

> Generado por `python -m studio prompts V11` desde `content/videos/V11_el_sueldo.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | El sueldo: día 1 vs día 12 |
| 2. Pilar | humor · formato `el_sueldo` |
| 3. Objetivo | Humor de plata, máximo relatable en Argentina. Alto potencial de share. |
| 4. Idea | Día 1 de cobrar: se siente millonario (café caro, planes). Día 12: hace cuentas, come arroz, mira la app del banco con miedo. |
| 5. Hook | **Día uno de cobrar.** |
| 7. Duración | 17 s (4 escenas) |
| 8. Actuación | Día 1: gafas puestas, postura de magnate. Día 12: misma cocina, olla de arroz, mirada perdida. |
| 9. Voz | Día 1 sobrado y lento como millonario. Día 12 resignado, rápido, susurrado. |
| 16. CTA | ¿En qué día del mes están ustedes? |
| 20. Dificultad | baja |
| 21. Prioridad | 2 · score 82.2/100 |
| Running joke | el_saldo |

## 6. Guion completo

**S1 · 0–4s** — _sitting back in a chair holding a fancy coffee cup like a wine glass, leaning back_  
> [lento, sobrado] Día uno de cobrar. Hoy invito yo.  
> Texto en pantalla: **DÍA 1**  

**S2 · 4–8s** — _casually picking up a sneaker from the floating shelf and looking at it_  
> ¿Esto? Sí, dale, por qué no.  

**S3 · 8–12s** — _standing at the small kitchen stove stirring a pot of plain white rice_  
> [rápido, bajo] Día doce. No tengo un peso. Arroz con arroz.  
> Texto en pantalla: **DÍA 12**  

**S4 · 12–17s** — _holds his phone, slowly lowers it_  
> Abro la app del banco con un ojo cerrado. [pausa] Tipo peli de terror.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 4s | Fijo (trípode) | slow push-in | Café de especialidad (genérico, sin marca) | night_out | sitting back in a chair holding a fancy coffee cup like a wine glass, leaning back | smug millionaire | no | — |
| S2 | 4s | Cámara trasera en mano | handheld following | Local de zapatillas (genérico) | night_out | casually picking up a sneaker from the floating shelf and looking at it | relaxed, untouchable | no | — |
| S3 | 4s | Fijo (trípode) | static | Living / cocina integrada | home_lazy | standing at the small kitchen stove stirring a pot of plain white rice | empty stare | no | — |
| S4 | 5s | Sobre el hombro | slow push-in over his shoulder to the phone (screen blurred) | Living / cocina integrada | home_lazy | holds his phone, slowly lowers it | quiet dread | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an open oversized black short-sleeve camp-collar shirt with a subtle tonal palm-leaf pattern over a black boxy t-shirt, baggy black skate jeans, black suede skate shoes with no logos, a thin silver chain. Action: sitting back in a chair holding a fancy coffee cup like a wine glass, leaning back. Expression: smug millionaire. Location: a small specialty coffee shop with light wood tables, a big window, exposed brick, ceramic cups, a pastry counter out of focus, no visible brand names. Lighting: soft natural window light. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slow push-in. sitting back in a chair holding a fancy coffee cup like a wine glass, leaning back. Expression: smug millionaire. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (4s · Cámara trasera en mano)

**Imagen (keyframe):**
```
vertical 9:16 smartphone rear-camera footage handheld by a friend, 26mm equivalent, natural micro-shake. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an open oversized black short-sleeve camp-collar shirt with a subtle tonal palm-leaf pattern over a black boxy t-shirt, baggy black skate jeans, black suede skate shoes with no logos, a thin silver chain. Action: casually picking up a sneaker from the floating shelf and looking at it. Expression: relaxed, untouchable. Location: a minimalist sneaker store with a wall of unbranded sneakers on floating shelves, wooden bench, mirror on the floor. Lighting: clean bright retail lighting. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
handheld following. casually picking up a sneaker from the floating shelf and looking at it. Expression: relaxed, untouchable. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a faded oversized burgundy hoodie, grey cotton sweatpants, plain black slide sandals. Action: standing at the small kitchen stove stirring a pot of plain white rice. Expression: empty stare. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. standing at the small kitchen stove stirring a pot of plain white rice. Expression: empty stare. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (5s · Sobre el hombro)

**Imagen (keyframe):**
```
vertical 9:16 over-the-shoulder shot from just behind his shoulder, smartphone, shallow depth of field. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a faded oversized burgundy hoodie, grey cotton sweatpants, plain black slide sandals. Action: holds his phone, slowly lowers it. Expression: quiet dread. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slow push-in over his shoulder to the phone (screen blurred). holds his phone, slowly lowers it. Expression: quiet dread. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

## 13. Prompt de audio

```
VOICE BASE (constante):
Young adult Argentine male voice, approximately 24 years old. Naturally medium-low pitch, warm, slightly raspy and textured tone. Authentic Buenos Aires / Rioplatense Argentine accent and vocabulary. Casual, confident, cool, laid-back and slightly ironic personality. Speaks with relaxed pacing, natural pauses, subtle breaths and spontaneous intonation. Sounds like a real young Argentine guy recording an Instagram story or talking to friends, never like a narrator, announcer, voice actor or commercial.
His voice has a slightly cocky, effortlessly cool attitude, with dry humor and understated sarcasm. He naturally emphasizes certain words, occasionally sighs, laughs under his breath, gets excited about sports, mildly annoyed about everyday situations, or sounds genuinely enthusiastic. His delivery should feel spontaneous, imperfect and conversational.
Avoid exaggerated Argentine slang, caricature accents, forced comedy, overly deep bass, robotic delivery, excessive energy, artificial dramatic acting and generic Latin American Spanish.
Consistency is essential: the same recognizable voice, pitch, accent, timbre and personality across every video.

DIRECCIÓN DE ESTE VIDEO: Día 1 sobrado y lento como millonario. Día 12 resignado, rápido, susurrado.

LÍNEAS:
[S1] [lento, sobrado] Día uno de cobrar. Hoy invito yo.
[S2] ¿Esto? Sí, dale, por qué no.
[S3] [rápido, bajo] Día doce. No tengo un peso. Arroz con arroz.
[S4] Abro la app del banco con un ojo cerrado. [pausa] Tipo peli de terror.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Día uno de cobrar. / Hoy **invito** **yo.**
- **S2:** ¿Esto? Sí, / dale, **por** **qué** **no.**
- **S3:** Día doce. / No tengo **un** **peso.** / Arroz con arroz.
- **S4:** Abro la app del / banco con un ojo / cerrado. Tipo peli de **terror.**

## 15. Caption

Del día 1 al día 12 pasa una vida entera.

¿En qué día del mes están ustedes?

## 17. Hashtags

- **instagram:** #sueldo #plata #findemes #vidaadulta #humorargentino #argentina
- **tiktok:** #sueldo #findemes #humorargentino
- **youtube:** #sueldo #humor #shorts

## 18. Portada

Frame de **S1** · texto: **“Día 1 vs día 12”** · pose de millonario con el café

## 19. Requisitos de continuidad

- día 1 night_out
- día 12 home_lazy — corte de tiempo explícito con texto en pantalla
