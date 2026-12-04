# V13 — ¿Qué pasó con las juntadas espontáneas?

> Generado por `python -m studio prompts V13` desde `content/videos/V13_juntadas_espontaneas.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | ¿Qué pasó con las juntadas espontáneas? |
| 2. Pilar | opiniones · formato `rulo_opina` |
| 3. Objetivo | Estrenar "Rulo opina": opinión cotidiana con nostalgia y humor. Genera comentarios. |
| 4. Idea | Antes, un "¿estás?" y en 20 minutos estaban todos. Ahora: encuesta, calendario compartido, fecha en tres semanas, se cancela. |
| 5. Hook | **Pará, pará. ¿Alguien me explica qué pasó con las juntadas espontáneas?** |
| 7. Duración | 23 s (4 escenas) |
| 8. Actuación | Talking-to-camera idealmente con lip-sync; versión segura con voz en off + reacciones (ver formats.md). |
| 9. Voz | Indignación baja y lenta; nostalgia sincera en el medio; remate seco. |
| 16. CTA | ¿Cuándo fue la última juntada que salió en el día? |
| 20. Dificultad | media |
| 21. Prioridad | 2 · score 80.6/100 |
| Running joke | — |

## 6. Guion completo

**S1 · 0–5s** — _leaning on the balcony railing, looking at camera_  
> Pará, pará. ¿Alguien me explica qué pasó con las juntadas espontáneas?  

**S2 · 5–11s** — _walking toward a group of friends seen from behind sitting on a sidewalk curb with a football_  
> Antes mandabas ¿estás? y en veinte minutos estábamos todos en la plaza.  

**S3 · 11–17s** — _scrolling slowly on a phone_  
> Ahora: encuesta. Doce fechas. [pausa] Gana un jueves dentro de tres semanas, amigo.  

**S4 · 17–23s** — _back at the railing, looks at camera_  
> [pausa] Y el jueves se cancela. [pausa] Igual yo tampoco iba a ir, eh.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 5s | Selfie (cámara frontal) | static selfie | Balcón | skate_day | leaning on the balcony railing, looking at camera | mildly outraged, calm | sí | — |
| S2 | 6s | Cámara trasera en mano | warm nostalgic handheld, slight golden haze | Calle arbolada Zona Norte | skate_day | walking toward a group of friends seen from behind sitting on a sidewalk curb with a football | happy | no | — |
| S3 | 6s | Sobre el hombro | over shoulder to phone (screen blurred) on the sofa | Living / cocina integrada | skate_day | scrolling slowly on a phone | tired | no | — |
| S4 | 6s | Selfie (cámara frontal) | static selfie | Balcón | skate_day | back at the railing, looks at camera | deadpan | sí | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (5s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized faded olive t-shirt, baggy cargo pants in beige, worn black canvas skate shoes with no logos, a black beanie pushed back above the curls. Action: leaning on the balcony railing, looking at camera. Expression: mildly outraged, calm. Location: a narrow apartment balcony with a metal railing, a small plant, view of low-rise Buenos Aires suburb buildings and trees. Lighting: golden hour. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie. leaning on the balcony railing, looking at camera. Expression: mildly outraged, calm. he speaks naturally, mouth and jowls moving in sync with speech. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (6s · Cámara trasera en mano)

**Imagen (keyframe):**
```
vertical 9:16 smartphone rear-camera footage handheld by a friend, 26mm equivalent, natural micro-shake. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized faded olive t-shirt, baggy cargo pants in beige, worn black canvas skate shoes with no logos, a black beanie pushed back above the curls. Action: walking toward a group of friends seen from behind sitting on a sidewalk curb with a football. Expression: happy. Location: a tree-lined residential sidewalk in Buenos Aires northern suburbs, low houses with gates, tipas and jacaranda trees, parked cars, uneven tiles. Lighting: dappled afternoon sunlight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
warm nostalgic handheld, slight golden haze. walking toward a group of friends seen from behind sitting on a sidewalk curb with a football. Expression: happy. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 6 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (6s · Sobre el hombro)

**Imagen (keyframe):**
```
vertical 9:16 over-the-shoulder shot from just behind his shoulder, smartphone, shallow depth of field. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized faded olive t-shirt, baggy cargo pants in beige, worn black canvas skate shoes with no logos, a black beanie pushed back above the curls. Action: scrolling slowly on a phone. Expression: tired. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
over shoulder to phone (screen blurred) on the sofa. scrolling slowly on a phone. Expression: tired. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 6 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (6s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized faded olive t-shirt, baggy cargo pants in beige, worn black canvas skate shoes with no logos, a black beanie pushed back above the curls. Action: back at the railing, looks at camera. Expression: deadpan. Location: a narrow apartment balcony with a metal railing, a small plant, view of low-rise Buenos Aires suburb buildings and trees. Lighting: golden hour. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie. back at the railing, looks at camera. Expression: deadpan. he speaks naturally, mouth and jowls moving in sync with speech. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 6 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Indignación baja y lenta; nostalgia sincera en el medio; remate seco.

LÍNEAS:
[S1] Pará, pará. ¿Alguien me explica qué pasó con las juntadas espontáneas?
[S2] Antes mandabas ¿estás? y en veinte minutos estábamos todos en la plaza.
[S3] Ahora: encuesta. Doce fechas. [pausa] Gana un jueves dentro de tres semanas, amigo.
[S4] [pausa] Y el jueves se cancela. [pausa] Igual yo tampoco iba a ir, eh.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Pará, pará. / ¿Alguien me explica qué / pasó con las juntadas **espontáneas?**
- **S2:** Antes mandabas ¿estás? / y en **veinte** **minutos** / estábamos todos en la plaza.
- **S3:** Ahora: encuesta. / Doce fechas. / Gana un jueves dentro / de **tres** **semanas,** amigo.
- **S4:** Y el jueves se / **cancela.** Igual yo tampoco / iba a ir, eh.

## 15. Caption

Rulo opina. Hoy: el fin de la juntada espontánea.

¿Cuándo fue la última juntada que salió en el día?

## 17. Hashtags

- **instagram:** #amigos #juntada #opinion #rulopina #humorargentino
- **tiktok:** #amigos #juntada #opinion #humorargentino
- **youtube:** #opinion #amigos #shorts

## 18. Portada

Frame de **S1** · texto: **“¿Qué pasó con las juntadas espontáneas?”** · selfie en el balcón

## 19. Requisitos de continuidad

- outfit skate_day
- balcón de tarde

## Notas

El hashtag y el título del formato usan el nombre de trabajo; se actualizan con el nombre aprobado.
