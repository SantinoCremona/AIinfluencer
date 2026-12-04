# V06 — La rutina de noche que vi en internet

> Generado por `python -m studio prompts V06` desde `content/videos/V06_rutina_de_noche.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | La rutina de noche que vi en internet |
| 2. Pilar | lifestyle · formato `vida_adulta` |
| 3. Objetivo | Parodia sutil de las "night routines" aspiracionales, desde un pibe normal. |
| 4. Idea | Intenta la rutina de noche de los videos (té, leer, sin pantallas, journaling). Cada paso se degrada. |
| 5. Hook | **Vi una rutina de noche en internet y la quise hacer.** |
| 7. Duración | 17 s (4 escenas) |
| 8. Actuación | Muy serio intentando cada paso. Fails visuales sutiles. |
| 9. Voz | Narración tipo tutorial que se desinfla. |
| 16. CTA | sin CTA (a propósito) |
| 20. Dificultad | baja |
| 21. Prioridad | 3 · score 69.4/100 |
| Running joke | cansancio_selectivo |

## 6. Guion completo

**S1 · 0–4s** — _placing a cup of tea on the coffee table, a candle lit, very tidy_  
> Vi una rutina de noche en internet. Paso uno: un tecito.  

**S2 · 4–8s** — _holding an open book, looking at it for a second, then glancing at a phone on the table_  
> Paso dos: leer, sin pantallas. [pausa] Leí una página. Una.  

**S3 · 8–12s** — _a notebook open on the table with a pen, completely blank page, his paw rests next to it_  
> Paso tres: escribir cómo me siento. [pausa] Con sueño.  

**S4 · 12–17s** — _in bed in the dark, phone light on face, the cup of tea forgotten on the nightstand_  
> [más bajo] Paso cuatro: este. [pausa] El té se enfrió. Qué paja.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 4s | Fijo (trípode) | static | Living / cocina integrada | home_tee | placing a cup of tea on the coffee table, a candle lit, very tidy | serene, committed | no | — |
| S2 | 4s | Fijo (trípode) | static | Living / cocina integrada | home_tee | holding an open book, looking at it for a second, then glancing at a phone on the table | trying hard to focus | no | — |
| S3 | 4s | Plano detalle | static | Living / cocina integrada | home_tee | a notebook open on the table with a pen, completely blank page, his paw rests next to it | not visible | no | — |
| S4 | 5s | Fijo (trípode) | slow push-in | Su cuarto (departamento alquilado, Zona Norte) | home_tee | in bed in the dark, phone light on face, the cup of tea forgotten on the nightstand | wide awake, absorbed | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a washed-out vintage black oversized t-shirt with a cracked abstract wave graphic and no text, navy baggy surf board shorts. Action: placing a cup of tea on the coffee table, a candle lit, very tidy. Expression: serene, committed. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. placing a cup of tea on the coffee table, a candle lit, very tidy. Expression: serene, committed. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a washed-out vintage black oversized t-shirt with a cracked abstract wave graphic and no text, navy baggy surf board shorts. Action: holding an open book, looking at it for a second, then glancing at a phone on the table. Expression: trying hard to focus. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. holding an open book, looking at it for a second, then glancing at a phone on the table. Expression: trying hard to focus. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (4s · Plano detalle)

**Imagen (keyframe):**
```
vertical 9:16 close-up detail shot, smartphone 2x telephoto around 52mm equivalent, shallow depth of field. Only part of the character is in frame: a photorealistic young adult English bulldog with a stocky with uniform warm caramel fawn fur with a slightly darker brown muzzle mask (consistent with the reference). Action: a notebook open on the table with a pen, completely blank page, his paw rests next to it. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. a notebook open on the table with a pen, completely blank page, his paw rests next to it. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (5s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a washed-out vintage black oversized t-shirt with a cracked abstract wave graphic and no text, navy baggy surf board shorts. Action: in bed in the dark, phone light on face, the cup of tea forgotten on the nightstand. Expression: wide awake, absorbed. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slow push-in. in bed in the dark, phone light on face, the cup of tea forgotten on the nightstand. Expression: wide awake, absorbed. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Narración tipo tutorial que se desinfla.

LÍNEAS:
[S1] Vi una rutina de noche en internet. Paso uno: un tecito.
[S2] Paso dos: leer, sin pantallas. [pausa] Leí una página. Una.
[S3] Paso tres: escribir cómo me siento. [pausa] Con sueño.
[S4] [más bajo] Paso cuatro: este. [pausa] El té se enfrió. Qué paja.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Vi una **rutina** de / noche en internet. / Paso uno: / un tecito.
- **S2:** Paso dos: / leer, sin pantallas. / Leí **una** **página.** Una.
- **S3:** Paso tres: / escribir cómo me siento. / Con **sueño.**
- **S4:** Paso cuatro: / este. El té **se** / **enfrió.** Qué paja.

## 15. Caption

El té ya está frío. Como mis ganas de cambiar.

## 17. Hashtags

- **instagram:** #rutinadenoche #nightroutine #vidaadulta #humorargentino
- **tiktok:** #nightroutine #rutina #humorargentino
- **youtube:** #nightroutine #humor #shorts

## 18. Portada

Frame de **S1** · texto: **“Mi rutina de noche”** · té y vela

## 19. Requisitos de continuidad

- outfit home_tee toda la noche
