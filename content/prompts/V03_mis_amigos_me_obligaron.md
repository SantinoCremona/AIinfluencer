# V03 — Mis amigos me dijeron que haga contenido

> Generado por `python -m studio prompts V03` desde `content/videos/V03_mis_amigos_me_obligaron.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | Mis amigos me dijeron que haga contenido |
| 2. Pilar | lifestyle · formato `confesiones` |
| 3. Objetivo | Explicar por qué existe la cuenta sin "presentarse"; humanizar el inicio con torpeza simpática. |
| 4. Idea | Los amigos le dicen que "tiene que hacer contenido". Lo intenta: foto del café (se enfría), toma de paisaje (pasa un colectivo), selfie (se ríe). Concluye que va a mostrar lo que hace y listo. |
| 5. Hook | **Los pibes dicen que tengo que hacer contenido.** |
| 7. Duración | 19 s (4 escenas) |
| 8. Actuación | Intentos de "creador" muy serios que fallan; él no se ríe, el fail es visual. |
| 9. Voz | Escéptico, irónico. Última línea con una sonrisa en la voz. |
| 16. CTA | ¿Qué quieren ver? Escucho propuestas (razonables). |
| 20. Dificultad | media |
| 21. Prioridad | 2 · score 72.0/100 |
| Running joke | hobbies_de_3_semanas |

## 6. Guion completo

**S1 · 0–4s** — _sitting at a wooden table by the window, a cortado in front of him_  
> Los pibes dicen que haga contenido. Que tengo cara de contenido.  

**S2 · 4–9s** — _carefully arranging a cup, a croissant and a small plant on the table for a flat lay photo, adjusting the cup again and again_  
> Primer intento: foto del café. Quedó buenísima. [pausa] El café, helado.  

**S3 · 9–14s** — _trying to film the tree, a bus passes right in front_  
> Segundo intento: paisaje. [pausa] Pasó el 60 y chau paisaje.  

**S4 · 14–19s** — _walking, looking at the camera_  
> Les muestro lo que hago. [pausa] Si les gusta, bien. Si no, también.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 4s | Selfie (cámara frontal) | static selfie | Café de especialidad (genérico, sin marca) | cafe_weekend | sitting at a wooden table by the window, a cortado in front of him | skeptical deadpan | no | — |
| S2 | 5s | Sobre el hombro | handheld from behind his shoulder | Café de especialidad (genérico, sin marca) | cafe_weekend | carefully arranging a cup, a croissant and a small plant on the table for a flat lay photo, adjusting the cup again and again | intense concentration | no | — |
| S3 | 5s | POV | POV phone framing a beautiful jacaranda tree, then a big city bus passes and blocks the whole frame | Calle arbolada Zona Norte | cafe_weekend | trying to film the tree, a bus passes right in front | not visible | no | bus_pass |
| S4 | 5s | Selfie (cámara frontal) | selfie while walking slowly under the trees | Calle arbolada Zona Norte | cafe_weekend | walking, looking at the camera | relaxed, accepting, slight smirk | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (4s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized faded cream t-shirt with a small abstract sun-and-wave graphic and no text, baggy light-wash skate jeans, beige suede skate shoes with no logos, a thin silver chain. Action: sitting at a wooden table by the window, a cortado in front of him. Expression: skeptical deadpan. Location: a small specialty coffee shop with light wood tables, a big window, exposed brick, ceramic cups, a pastry counter out of focus, no visible brand names. Lighting: soft natural window light. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie. sitting at a wooden table by the window, a cortado in front of him. Expression: skeptical deadpan. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (5s · Sobre el hombro)

**Imagen (keyframe):**
```
vertical 9:16 over-the-shoulder shot from just behind his shoulder, smartphone, shallow depth of field. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized faded cream t-shirt with a small abstract sun-and-wave graphic and no text, baggy light-wash skate jeans, beige suede skate shoes with no logos, a thin silver chain. Action: carefully arranging a cup, a croissant and a small plant on the table for a flat lay photo, adjusting the cup again and again. Expression: intense concentration. Location: a small specialty coffee shop with light wood tables, a big window, exposed brick, ceramic cups, a pastry counter out of focus, no visible brand names. Lighting: soft natural window light. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
handheld from behind his shoulder. carefully arranging a cup, a croissant and a small plant on the table for a flat lay photo, adjusting the cup again and again. Expression: intense concentration. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (5s · POV)

**Imagen (keyframe):**
```
vertical 9:16 first-person point of view from his eye level, smartphone rear camera, 26mm equivalent. Only part of the character is in frame: a photorealistic young adult English bulldog with a stocky with uniform warm caramel fawn fur with a slightly darker brown muzzle mask (consistent with the reference). Action: trying to film the tree, a bus passes right in front. Location: a tree-lined residential sidewalk in Buenos Aires northern suburbs, low houses with gates, tipas and jacaranda trees, parked cars, uneven tiles. Lighting: dappled afternoon sunlight. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
POV phone framing a beautiful jacaranda tree, then a big city bus passes and blocks the whole frame. trying to film the tree, a bus passes right in front. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (5s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized faded cream t-shirt with a small abstract sun-and-wave graphic and no text, baggy light-wash skate jeans, beige suede skate shoes with no logos, a thin silver chain. Action: walking, looking at the camera. Expression: relaxed, accepting, slight smirk. Location: a tree-lined residential sidewalk in Buenos Aires northern suburbs, low houses with gates, tipas and jacaranda trees, parked cars, uneven tiles. Lighting: dappled afternoon sunlight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
selfie while walking slowly under the trees. walking, looking at the camera. Expression: relaxed, accepting, slight smirk. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Escéptico, irónico. Última línea con una sonrisa en la voz.

LÍNEAS:
[S1] Los pibes dicen que haga contenido. Que tengo cara de contenido.
[S2] Primer intento: foto del café. Quedó buenísima. [pausa] El café, helado.
[S3] Segundo intento: paisaje. [pausa] Pasó el 60 y chau paisaje.
[S4] Les muestro lo que hago. [pausa] Si les gusta, bien. Si no, también.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Los pibes dicen que / haga **contenido.** / Que tengo cara de **contenido.**
- **S2:** Primer intento: / foto del café. / Quedó buenísima. / El café, **helado.**
- **S3:** Segundo intento: / paisaje. Pasó el **60** / y chau paisaje.
- **S4:** Les muestro **lo** **que** / **hago.** Si les gusta, / bien. Si no, también.

## 15. Caption

Primer intento de contenido. Segundo intento de paisaje. Tercer café.

¿Qué quieren ver? Escucho propuestas (razonables).

## 17. Hashtags

- **instagram:** #contenido #sabado #cafe #buenosaires #humorargentino #zonanorte
- **tiktok:** #contenido #cafe #humorargentino
- **youtube:** #humor #shorts

## 18. Portada

Frame de **S1** · texto: **“Tengo cara de contenido”** · selfie seria en el café

## 19. Requisitos de continuidad

- outfit cafe_weekend en todas las escenas (mismo sábado)
