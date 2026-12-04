# V04 — Mi café de los sábados

> Generado por `python -m studio prompts V04` desde `content/videos/V04_cafe_de_los_sabados.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | Mi café de los sábados |
| 2. Pilar | lifestyle · formato `un_dia` |
| 3. Objetivo | Mostrar su lado ritual/estético; video "lindo" que suma gusto y calma a la cuenta. |
| 4. Idea | El único ritual que sostiene en su vida: el café del sábado. Lo describe como algo sagrado; es lo único que no abandonó. |
| 5. Hook | **Esto es lo único que no abandoné nunca.** |
| 7. Duración | 18 s (4 escenas) |
| 8. Actuación | Movimientos lentos, disfrute real. Cinematografía un poco más cuidada (excepción estética). |
| 9. Voz | Casi susurrado, como documental de naturaleza parodiado muy sutilmente. Sin exagerar. |
| 16. CTA | sin CTA (a propósito) |
| 20. Dificultad | baja |
| 21. Prioridad | 3 · score 65.8/100 |
| Running joke | hobbies_de_3_semanas |

## 6. Guion completo

**S1 · 0–4s** — _walking toward a small café door_  
> Esto es lo único que no abandoné nunca.  

**S2 · 4–8s** — _a barista pours latte art into a ceramic cup on the counter, steam rising_  
> Ni el gimnasio, ni la guitarra, ni la cerámica.  

**S3 · 8–13s** — _sitting by the window, holding the cup close to his muzzle, looking out the window_  
> Sábado, diez de la mañana, mesa de la ventana. [pausa] Es mi terapia.  

**S4 · 13–18s** — _looks into camera holding the cup_  
> ¿Si es caro? [pausa] Es un montón. Pero la terapia también, eh.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 4s | Cámara trasera en mano | slow tracking from behind under the trees | Calle arbolada Zona Norte | cafe_weekend | walking toward a small café door | not visible | no | — |
| S2 | 4s | Plano detalle | static macro | Café de especialidad (genérico, sin marca) | cafe_weekend | a barista pours latte art into a ceramic cup on the counter, steam rising | not visible | no | — |
| S3 | 5s | Fijo (trípode) | slow push-in | Café de especialidad (genérico, sin marca) | cafe_weekend | sitting by the window, holding the cup close to his muzzle, looking out the window | serene, content | no | — |
| S4 | 5s | Selfie (cámara frontal) | static selfie | Café de especialidad (genérico, sin marca) | cafe_weekend | looks into camera holding the cup | deadpan | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (4s · Cámara trasera en mano)

**Imagen (keyframe):**
```
vertical 9:16 smartphone rear-camera footage handheld by a friend, 26mm equivalent, natural micro-shake. Only part of the character is in frame: a photorealistic young adult English bulldog with a stocky with uniform warm caramel fawn fur with a slightly darker brown muzzle mask (consistent with the reference). Action: walking toward a small café door. Location: a tree-lined residential sidewalk in Buenos Aires northern suburbs, low houses with gates, tipas and jacaranda trees, parked cars, uneven tiles. Lighting: dappled afternoon sunlight. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slow tracking from behind under the trees. walking toward a small café door. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (4s · Plano detalle)

**Imagen (keyframe):**
```
vertical 9:16 close-up detail shot, smartphone 2x telephoto around 52mm equivalent, shallow depth of field. Only part of the character is in frame: a photorealistic young adult English bulldog with a stocky with uniform warm caramel fawn fur with a slightly darker brown muzzle mask (consistent with the reference). Action: a barista pours latte art into a ceramic cup on the counter, steam rising. Location: a small specialty coffee shop with light wood tables, a big window, exposed brick, ceramic cups, a pastry counter out of focus, no visible brand names. Lighting: soft natural window light. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static macro. a barista pours latte art into a ceramic cup on the counter, steam rising. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (5s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized faded cream t-shirt with a small abstract sun-and-wave graphic and no text, baggy light-wash skate jeans, beige suede skate shoes with no logos, a thin silver chain. Action: sitting by the window, holding the cup close to his muzzle, looking out the window. Expression: serene, content. Location: a small specialty coffee shop with light wood tables, a big window, exposed brick, ceramic cups, a pastry counter out of focus, no visible brand names. Lighting: soft natural window light. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slow push-in. sitting by the window, holding the cup close to his muzzle, looking out the window. Expression: serene, content. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (5s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized faded cream t-shirt with a small abstract sun-and-wave graphic and no text, baggy light-wash skate jeans, beige suede skate shoes with no logos, a thin silver chain. Action: looks into camera holding the cup. Expression: deadpan. Location: a small specialty coffee shop with light wood tables, a big window, exposed brick, ceramic cups, a pastry counter out of focus, no visible brand names. Lighting: soft natural window light. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie. looks into camera holding the cup. Expression: deadpan. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Casi susurrado, como documental de naturaleza parodiado muy sutilmente. Sin exagerar.

LÍNEAS:
[S1] Esto es lo único que no abandoné nunca.
[S2] Ni el gimnasio, ni la guitarra, ni la cerámica.
[S3] Sábado, diez de la mañana, mesa de la ventana. [pausa] Es mi terapia.
[S4] ¿Si es caro? [pausa] Es un montón. Pero la terapia también, eh.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Esto es lo único / que no abandoné **nunca.**
- **S2:** Ni el gimnasio, / ni la guitarra, / ni la **cerámica.**
- **S3:** Sábado, diez de la / mañana, mesa de la / ventana. Es mi **terapia.**
- **S4:** ¿Si es caro? / Es un montón. / Pero la terapia **también,** eh.

## 15. Caption

Terapia de los sábados. Sin obra social.

## 17. Hashtags

- **instagram:** #cafe #cafedeespecialidad #sabado #ritual #buenosaires #lifestyle
- **tiktok:** #cafe #sabado #lifestyle
- **youtube:** #cafe #shorts

## 18. Portada

Frame de **S3** · texto: **“Mi terapia”** · en la ventana con la taza

## 19. Requisitos de continuidad

- outfit cafe_weekend
- misma mañana soleada

## Notas

El precio del café debe verificarse al momento de producir (no inventar precios desactualizados) o reemplazarse por "un montón".
