# V01 — Llegué tarde (otra vez)

> Generado por `python -m studio prompts V01` desde `content/videos/V01_llegue_tarde.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | Llegué tarde (otra vez) |
| 2. Pilar | humor · formato `pov` |
| 3. Objetivo | Presentar al personaje por su contradicción más simpática (organiza y llega último) sin presentarse. |
| 4. Idea | Él organizó el asado. Los mensajes del grupo se acumulan ("¿dónde estás?"). Él dice "ya llego" mientras todavía se está bañando / eligiendo remera. Llega, todos comiendo, y dice la excusa con total dignidad. |
| 5. Hook | **Yo organicé este asado.** |
| 7. Duración | 21 s (5 escenas) |
| 8. Actuación | Nunca se apura de verdad. Elige remera con calma mientras el teléfono vibra. Llega como si nada. |
| 9. Voz | Relajado, sobrador. La excusa final dicha con total convicción y cero culpa. |
| 16. CTA | Etiquetá al que siempre llega tarde. |
| 20. Dificultad | media |
| 21. Prioridad | 2 · score 79.6/100 |
| Running joke | llega_tarde |

## 6. Guion completo

**S1 · 0–3s** — _sitting relaxed on the sofa, holding a mate gourd against his chest_  
> Yo organicé este asado. Yo.  

**S2 · 3–7s** — _standing in front of the clothes-covered chair holding up two t-shirts, comparing them slowly, a phone vibrates on the bed_  
> Me escriben: «¿Dónde estás, flaco?» [pausa] «Ya llego», pongo.  

**S3 · 7–11s** — _his paw slowly sets a thin silver chain on the bed next to two folded t-shirts, the phone keeps vibrating_  
> Estaba eligiendo remera, obvio. Iba por la cuarta.  

**S4 · 11–16s** — _walking unhurried with a bag of ice under one arm_  
> Llego y estaban todos en el postre. [pausa] Una falta de respeto.  

**S5 · 16–21s** — _stops at the gate, faces camera_  
> [lento] Pero traje hielo, eh. [pausa] Sin mí no hay hielo.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 3s | Selfie (cámara frontal) | static selfie, slight sway | Living / cocina integrada | home_lazy | sitting relaxed on the sofa, holding a mate gourd against his chest | proud, relaxed, organizer energy | no | — |
| S2 | 4s | Fijo (trípode) | static | Su cuarto (departamento alquilado, Zona Norte) | home_lazy | standing in front of the clothes-covered chair holding up two t-shirts, comparing them slowly, a phone vibrates on the bed | calm concentration, zero rush | no | phone_vibrate |
| S3 | 4s | Plano detalle | static macro | Su cuarto (departamento alquilado, Zona Norte) | home_lazy | his paw slowly sets a thin silver chain on the bed next to two folded t-shirts, the phone keeps vibrating | not visible | no | phone_vibrate |
| S4 | 5s | Cámara trasera en mano | tracking shot following him from behind as he walks calmly toward a house gate at dusk, smoke rising from a backyard | Calle arbolada Zona Norte | asado | walking unhurried with a bag of ice under one arm | calm, unbothered | no | — |
| S5 | 5s | Selfie (cámara frontal) | static selfie at a backyard gate, warm string lights behind, friends blurred in the background | Calle arbolada Zona Norte | asado | stops at the gate, faces camera | completely dignified, deadpan | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (3s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a faded oversized burgundy hoodie, grey cotton sweatpants, plain black slide sandals. Action: sitting relaxed on the sofa, holding a mate gourd against his chest. Expression: proud, relaxed, organizer energy. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie, slight sway. sitting relaxed on the sofa, holding a mate gourd against his chest. Expression: proud, relaxed, organizer energy. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 3 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a faded oversized burgundy hoodie, grey cotton sweatpants, plain black slide sandals. Action: standing in front of the clothes-covered chair holding up two t-shirts, comparing them slowly, a phone vibrates on the bed. Expression: calm concentration, zero rush. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. standing in front of the clothes-covered chair holding up two t-shirts, comparing them slowly, a phone vibrates on the bed. Expression: calm concentration, zero rush. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (4s · Plano detalle)

**Imagen (keyframe):**
```
vertical 9:16 close-up detail shot, smartphone 2x telephoto around 52mm equivalent, shallow depth of field. Only part of the character is in frame: a photorealistic young adult English bulldog with a stocky with uniform warm caramel fawn fur with a slightly darker brown muzzle mask (consistent with the reference). Action: his paw slowly sets a thin silver chain on the bed next to two folded t-shirts, the phone keeps vibrating. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static macro. his paw slowly sets a thin silver chain on the bed next to two folded t-shirts, the phone keeps vibrating. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (5s · Cámara trasera en mano)

**Imagen (keyframe):**
```
vertical 9:16 smartphone rear-camera footage handheld by a friend, 26mm equivalent, natural micro-shake. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized vintage navy t-shirt, loose khaki cargo shorts, plain black slide sandals. Action: walking unhurried with a bag of ice under one arm. Expression: calm, unbothered. Location: a tree-lined residential sidewalk in Buenos Aires northern suburbs, low houses with gates, tipas and jacaranda trees, parked cars, uneven tiles. Lighting: dappled afternoon sunlight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
tracking shot following him from behind as he walks calmly toward a house gate at dusk, smoke rising from a backyard. walking unhurried with a bag of ice under one arm. Expression: calm, unbothered. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S5 (5s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized vintage navy t-shirt, loose khaki cargo shorts, plain black slide sandals. Action: stops at the gate, faces camera. Expression: completely dignified, deadpan. Location: a tree-lined residential sidewalk in Buenos Aires northern suburbs, low houses with gates, tipas and jacaranda trees, parked cars, uneven tiles. Lighting: dappled afternoon sunlight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie at a backyard gate, warm string lights behind, friends blurred in the background. stops at the gate, faces camera. Expression: completely dignified, deadpan. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Relajado, sobrador. La excusa final dicha con total convicción y cero culpa.

LÍNEAS:
[S1] Yo organicé este asado. Yo.
[S2] Me escriben: «¿Dónde estás, flaco?» [pausa] «Ya llego», pongo.
[S3] Estaba eligiendo remera, obvio. Iba por la cuarta.
[S4] Llego y estaban todos en el postre. [pausa] Una falta de respeto.
[S5] [lento] Pero traje hielo, eh. [pausa] Sin mí no hay hielo.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Yo **organicé** este asado. Yo.
- **S2:** Me escriben: / «¿Dónde estás, / flaco?» **«Ya** **llego»,** pongo.
- **S3:** Estaba eligiendo remera, / obvio. Iba por la **cuarta.**
- **S4:** Llego y estaban todos / en el postre. / Una **falta** **de** **respeto.**
- **S5:** Pero traje **hielo,** / eh. Sin mí no / hay **hielo.**

## 15. Caption

Sin mí no hay hielo. Pensalo.

Etiquetá al que siempre llega tarde.

## 17. Hashtags

- **instagram:** #asado #amigos #humorargentino #llegotarde #finde #zonanorte
- **tiktok:** #asado #amigos #humorargentino #llegotarde
- **youtube:** #humor #amigos #shorts

## 18. Portada

Frame de **S5** · texto: **“Yo organicé este asado”** · selfie en la puerta

## 19. Requisitos de continuidad

- Outfit cambia de home_lazy (casa) a asado (llegada) — corte narrativo explícito
- Amigos solo de espaldas / fuera de foco, sin caras (no hay secundarios aprobados)
