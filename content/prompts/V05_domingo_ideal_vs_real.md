# V05 — Domingo ideal vs domingo real

> Generado por `python -m studio prompts V05` desde `content/videos/V05_domingo_ideal_vs_real.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | Domingo ideal vs domingo real |
| 2. Pilar | lifestyle · formato `expectativa` |
| 3. Objetivo | Formato expectativa/realidad muy compartible; muestra contradicciones en un golpe. |
| 4. Idea | Plan del domingo (correr, cocinar sano, leer, ordenar) vs lo que pasa (sillón, delivery, partido, angustia de las 20 h). |
| 5. Hook | **Mi plan para el domingo.** |
| 7. Duración | 19 s (5 escenas) |
| 8. Actuación | "Ideal": energía, luz linda. "Real": mismo encuadre, todo desordenado, cara de nada. |
| 9. Voz | Lista entusiasta primero; después la misma lista leída en voz monótona. |
| 16. CTA | ¿A qué hora les pega la angustia del domingo? |
| 20. Dificultad | media |
| 21. Prioridad | 2 · score 77.0/100 |
| Running joke | gimnasio |

## 6. Guion completo

**S1 · 0–3s** — _jogging energetically on the tree-lined sidewalk_  
> Domingo ideal: salgo a correr temprano.  

**S2 · 3–6s** — _chopping vegetables in the small kitchen, a bright salad bowl on the counter_  
> Cocino sano. Ordeno todo.  

**S3 · 6–10s** — _the same kitchen now messy, he eats from a delivery paper bag standing up_  
> [monótono] Domingo real: me desperté a la una.  

**S4 · 10–14s** — _lying on the sofa watching football on TV, the TV screen is blurred_  
> Partido. Otro partido. Uno de una liga que ni conozco.  

**S5 · 14–19s** — _sitting on the balcony staring into the distance, mate in paw_  
> [lento] Ocho de la noche. Angustia de domingo. [pausa] Mañana arranco, posta.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 3s | Cámara trasera en mano | tracking, morning light | Calle arbolada Zona Norte | gym | jogging energetically on the tree-lined sidewalk | motivated | no | — |
| S2 | 3s | Fijo (trípode) | static | Living / cocina integrada | skate_day | chopping vegetables in the small kitchen, a bright salad bowl on the counter | focused, proud | no | — |
| S3 | 4s | Fijo (trípode) | static, same framing as S2 | Living / cocina integrada | home_lazy | the same kitchen now messy, he eats from a delivery paper bag standing up | blank | no | — |
| S4 | 4s | Fijo (trípode) | static | Living / cocina integrada | home_lazy | lying on the sofa watching football on TV, the TV screen is blurred | tense, fully absorbed | no | — |
| S5 | 5s | Fijo (trípode) | slow push-in, blue hour light | Balcón | home_lazy | sitting on the balcony staring into the distance, mate in paw | melancholic, dramatic stillness | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (3s · Cámara trasera en mano)

**Imagen (keyframe):**
```
vertical 9:16 smartphone rear-camera footage handheld by a friend, 26mm equivalent, natural micro-shake. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized faded grey sleeveless gym t-shirt, black training shorts, black training shoes with no logos. Action: jogging energetically on the tree-lined sidewalk. Expression: motivated. Location: a tree-lined residential sidewalk in Buenos Aires northern suburbs, low houses with gates, tipas and jacaranda trees, parked cars, uneven tiles. Lighting: dappled afternoon sunlight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
tracking, morning light. jogging energetically on the tree-lined sidewalk. Expression: motivated. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 3 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (3s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized faded olive t-shirt, baggy cargo pants in beige, worn black canvas skate shoes with no logos, a black beanie pushed back above the curls. Action: chopping vegetables in the small kitchen, a bright salad bowl on the counter. Expression: focused, proud. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. chopping vegetables in the small kitchen, a bright salad bowl on the counter. Expression: focused, proud. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 3 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a faded oversized burgundy hoodie, grey cotton sweatpants, plain black slide sandals. Action: the same kitchen now messy, he eats from a delivery paper bag standing up. Expression: blank. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static, same framing as S2. the same kitchen now messy, he eats from a delivery paper bag standing up. Expression: blank. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a faded oversized burgundy hoodie, grey cotton sweatpants, plain black slide sandals. Action: lying on the sofa watching football on TV, the TV screen is blurred. Expression: tense, fully absorbed. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. lying on the sofa watching football on TV, the TV screen is blurred. Expression: tense, fully absorbed. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S5 (5s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a faded oversized burgundy hoodie, grey cotton sweatpants, plain black slide sandals. Action: sitting on the balcony staring into the distance, mate in paw. Expression: melancholic, dramatic stillness. Location: a narrow apartment balcony with a metal railing, a small plant, view of low-rise Buenos Aires suburb buildings and trees. Lighting: golden hour. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slow push-in, blue hour light. sitting on the balcony staring into the distance, mate in paw. Expression: melancholic, dramatic stillness. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Lista entusiasta primero; después la misma lista leída en voz monótona.

LÍNEAS:
[S1] Domingo ideal: salgo a correr temprano.
[S2] Cocino sano. Ordeno todo.
[S3] [monótono] Domingo real: me desperté a la una.
[S4] Partido. Otro partido. Uno de una liga que ni conozco.
[S5] [lento] Ocho de la noche. Angustia de domingo. [pausa] Mañana arranco, posta.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Domingo **ideal:** / salgo a correr temprano.
- **S2:** Cocino **sano.** / Ordeno todo.
- **S3:** Domingo **real:** / me desperté a la una.
- **S4:** Partido. Otro partido. / Uno de una liga / que **ni** **conozco.**
- **S5:** Ocho de la noche. / **Angustia** de domingo. / Mañana arranco, posta.

## 15. Caption

Mañana arranco. Lo dije el domingo pasado también.

¿A qué hora les pega la angustia del domingo?

## 17. Hashtags

- **instagram:** #domingo #expectativavsrealidad #vidaadulta #humorargentino #lunes
- **tiktok:** #domingo #expectativavsrealidad #humorargentino
- **youtube:** #domingo #humor #shorts

## 18. Portada

Frame de **S5** · texto: **“Domingo ideal vs domingo real”** · balcón al atardecer

## 19. Requisitos de continuidad

- Ideal con gym (S1) y skate_day (S2); real con home_lazy (S3–S5)
- Pares de escenas con MISMO encuadre (ideal/real) para que el corte funcione
