# V10 — Volví al rugby después de dos años

> Generado por `python -m studio prompts V10` desde `content/videos/V10_volvi_al_rugby.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | Volví al rugby después de dos años |
| 2. Pilar | deportes · formato `antes_despues` |
| 3. Objetivo | Abrir el arco narrativo "la vuelta al rugby" (contenido serializable). |
| 4. Idea | Vuelve al club, el entrenador lo pone a correr, el cuerpo no responde. Pero hay algo del club que lo engancha. |
| 5. Hook | **Volví al rugby después de dos años.** |
| 7. Duración | 21 s (5 escenas) |
| 8. Actuación | Llega con postura de crack; termina tirado en el pasto. Último plano: mira la cancha con cariño. |
| 9. Voz | Primera mitad sobrador, mitad sin aire (respiración), final sincero y bajo (rareza que suma). |
| 16. CTA | ¿Vuelvo el jueves? Sean honestos. |
| 20. Dificultad | alta |
| 21. Prioridad | 3 · score 69.8/100 |
| Running joke | gimnasio |

## 6. Guion completo

**S1 · 0–4s** — _walking onto the field toward the H posts, ball under his arm_  
> Volví al rugby después de dos años. Como si nada.  

**S2 · 4–8s** — _running sprints between cones with other players far behind out of focus_  
> Primer ejercicio. Pique. [respira] Segundo pique...  

**S3 · 8–12s** — _lying flat on his back on the grass, chest heaving_  
> [sin aire] No puede ser. Como si nada no... como si todo.  

**S4 · 12–17s** — _sitting on the small grandstand at sunset, muddy, looking at the empty field_  
> [sincero] Pero no sé... este club tiene algo, viste.  

**S5 · 17–21s** — _looks into camera, mud on his face fur_  
> El jueves vuelvo. [pausa] Si me puedo levantar, obvio.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 4s | Cámara trasera en mano | tracking from behind as he walks onto the field | Cancha del club | rugby | walking onto the field toward the H posts, ball under his arm | confident stride | no | — |
| S2 | 4s | Fijo (trípode) | static wide | Cancha del club | rugby | running sprints between cones with other players far behind out of focus | struggling | no | — |
| S3 | 4s | Fijo (trípode) | top-down static | Cancha del club | rugby | lying flat on his back on the grass, chest heaving | exhausted, eyes closed | no | — |
| S4 | 5s | Cámara trasera en mano | slow handheld | Cancha del club | rugby | sitting on the small grandstand at sunset, muddy, looking at the empty field | tender nostalgia | no | — |
| S5 | 4s | Selfie (cámara frontal) | static selfie at sunset | Cancha del club | rugby | looks into camera, mud on his face fur | tired but happy | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (4s · Cámara trasera en mano)

**Imagen (keyframe):**
```
vertical 9:16 smartphone rear-camera footage handheld by a friend, 26mm equivalent, natural micro-shake. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a navy and burgundy hooped cotton rugby jersey with no logos, black rugby shorts, black boots with no logos. Action: walking onto the field toward the H posts, ball under his arm. Expression: confident stride. Location: a suburban rugby club field with worn green grass, white H posts, a small grandstand and trees, a clubhouse in the background. Lighting: late afternoon sun. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
tracking from behind as he walks onto the field. walking onto the field toward the H posts, ball under his arm. Expression: confident stride. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a navy and burgundy hooped cotton rugby jersey with no logos, black rugby shorts, black boots with no logos. Action: running sprints between cones with other players far behind out of focus. Expression: struggling. Location: a suburban rugby club field with worn green grass, white H posts, a small grandstand and trees, a clubhouse in the background. Lighting: late afternoon sun. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static wide. running sprints between cones with other players far behind out of focus. Expression: struggling. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a navy and burgundy hooped cotton rugby jersey with no logos, black rugby shorts, black boots with no logos. Action: lying flat on his back on the grass, chest heaving. Expression: exhausted, eyes closed. Location: a suburban rugby club field with worn green grass, white H posts, a small grandstand and trees, a clubhouse in the background. Lighting: late afternoon sun. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
top-down static. lying flat on his back on the grass, chest heaving. Expression: exhausted, eyes closed. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (5s · Cámara trasera en mano)

**Imagen (keyframe):**
```
vertical 9:16 smartphone rear-camera footage handheld by a friend, 26mm equivalent, natural micro-shake. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a navy and burgundy hooped cotton rugby jersey with no logos, black rugby shorts, black boots with no logos. Action: sitting on the small grandstand at sunset, muddy, looking at the empty field. Expression: tender nostalgia. Location: a suburban rugby club field with worn green grass, white H posts, a small grandstand and trees, a clubhouse in the background. Lighting: late afternoon sun. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slow handheld. sitting on the small grandstand at sunset, muddy, looking at the empty field. Expression: tender nostalgia. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S5 (4s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a navy and burgundy hooped cotton rugby jersey with no logos, black rugby shorts, black boots with no logos. Action: looks into camera, mud on his face fur. Expression: tired but happy. Location: a suburban rugby club field with worn green grass, white H posts, a small grandstand and trees, a clubhouse in the background. Lighting: late afternoon sun. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie at sunset. looks into camera, mud on his face fur. Expression: tired but happy. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Primera mitad sobrador, mitad sin aire (respiración), final sincero y bajo (rareza que suma).

LÍNEAS:
[S1] Volví al rugby después de dos años. Como si nada.
[S2] Primer ejercicio. Pique. [respira] Segundo pique...
[S3] [sin aire] No puede ser. Como si nada no... como si todo.
[S4] [sincero] Pero no sé... este club tiene algo, viste.
[S5] El jueves vuelvo. [pausa] Si me puedo levantar, obvio.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Volví al rugby después / de **dos** **años.** / Como si nada.
- **S2:** Primer ejercicio. / **Pique.** Segundo **pique...**
- **S3:** No puede ser. / Como si nada no... / como si **todo.**
- **S4:** Pero no sé... / este club tiene **algo,** viste.
- **S5:** El **jueves** vuelvo. / Si me puedo levantar, obvio.

## 15. Caption

Dos años sin jugar. El cuerpo se acordó de los dos años.

¿Vuelvo el jueves? Sean honestos.

## 17. Hashtags

- **instagram:** #rugby #rugbyargentino #club #deporte #vuelta #humorargentino
- **tiktok:** #rugby #rugbyargentina #deporte
- **youtube:** #rugby #shorts

## 18. Portada

Frame de **S3** · texto: **“Volví al rugby”** · tirado en el pasto

## 19. Requisitos de continuidad

- outfit rugby
- misma tarde que pasa a atardecer
