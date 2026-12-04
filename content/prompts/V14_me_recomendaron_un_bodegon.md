# V14 — Me recomendaron un bodegón

> Generado por `python -m studio prompts V14` desde `content/videos/V14_me_recomendaron_un_bodegon.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | Me recomendaron un bodegón |
| 2. Pilar | experiencias / gastronomia · formato `probando` |
| 3. Objetivo | Pilar gastronomía/experiencia sin reseñar un lugar real (bodegón genérico, ficción declarada por diseño). |
| 4. Idea | Un amigo le recomendó "el mejor bodegón". Llega escéptico. Llega una milanesa del tamaño de la mesa. Él no habla, solo la mira. Remate: "pedí para llevar el resto. Comí tres días." |
| 5. Hook | **Me dijeron que es el mejor bodegón de Buenos Aires.** |
| 7. Duración | 21 s (5 escenas) |
| 8. Actuación | El momento clave es en silencio: mira la milanesa, mira a cámara, mira la milanesa. |
| 9. Voz | Escéptico al principio; silencio total en el plato; final con respeto casi religioso. |
| 16. CTA | Recomiéndenme el próximo (y lo voy a probar de verdad). |
| 20. Dificultad | media |
| 21. Prioridad | 3 · score 74.2/100 |
| Running joke | — |

## 6. Guion completo

**S1 · 0–4s** — _standing outside an old restaurant door with no readable sign_  
> Me dijeron que es el mejor bodegón de Buenos Aires.  

**S2 · 4–8s** — _sitting at a checkered table, a waiter seen only from the waist down puts down a gigantic milanesa that covers the plate edges_  
> Todos dicen eso, eh.  

**S3 · 8–12s** — _looks at the milanesa, then at the camera, then back at the milanesa_  
> [silencio]  

**S4 · 12–17s** — _the enormous milanesa with fries next to a soda siphon on the checkered tablecloth_  
> Milanesa a caballo del tamaño de mi monoambiente. [pausa] ¿Qué necesidad?  

**S5 · 17–21s** — _holding a foil takeaway container_  
> Pedí para llevar. [pausa] Comí tres días.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 4s | Selfie (cámara frontal) | selfie at night, warm restaurant light behind | Calle arbolada Zona Norte | asado | standing outside an old restaurant door with no readable sign | skeptical | no | — |
| S2 | 4s | Fijo (trípode) | static | Bodegón porteño (genérico) | asado | sitting at a checkered table, a waiter seen only from the waist down puts down a gigantic milanesa that covers the plate edges | eyebrows rise slowly | no | plate_down |
| S3 | 4s | Fijo (trípode) | slow push-in on his face | Bodegón porteño (genérico) | asado | looks at the milanesa, then at the camera, then back at the milanesa | silent awe | no | — |
| S4 | 5s | Plano detalle | slow top-down | Bodegón porteño (genérico) | asado | the enormous milanesa with fries next to a soda siphon on the checkered tablecloth | not visible | no | — |
| S5 | 4s | Selfie (cámara frontal) | static selfie, foil takeaway container next to him | Bodegón porteño (genérico) | asado | holding a foil takeaway container | respectful, satisfied | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (4s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized vintage navy t-shirt, loose khaki cargo shorts, plain black slide sandals. Action: standing outside an old restaurant door with no readable sign. Expression: skeptical. Location: a tree-lined residential sidewalk in Buenos Aires northern suburbs, low houses with gates, tipas and jacaranda trees, parked cars, uneven tiles. Lighting: dappled afternoon sunlight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
selfie at night, warm restaurant light behind. standing outside an old restaurant door with no readable sign. Expression: skeptical. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized vintage navy t-shirt, loose khaki cargo shorts, plain black slide sandals. Action: sitting at a checkered table, a waiter seen only from the waist down puts down a gigantic milanesa that covers the plate edges. Expression: eyebrows rise slowly. Location: a traditional Buenos Aires bodegon with checkered tablecloths, wood paneling, old photos on the walls, a big plate of milanesa with fries, a soda siphon. Lighting: warm tungsten light. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. sitting at a checkered table, a waiter seen only from the waist down puts down a gigantic milanesa that covers the plate edges. Expression: eyebrows rise slowly. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized vintage navy t-shirt, loose khaki cargo shorts, plain black slide sandals. Action: looks at the milanesa, then at the camera, then back at the milanesa. Expression: silent awe. Location: a traditional Buenos Aires bodegon with checkered tablecloths, wood paneling, old photos on the walls, a big plate of milanesa with fries, a soda siphon. Lighting: warm tungsten light. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slow push-in on his face. looks at the milanesa, then at the camera, then back at the milanesa. Expression: silent awe. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (5s · Plano detalle)

**Imagen (keyframe):**
```
vertical 9:16 close-up detail shot, smartphone 2x telephoto around 52mm equivalent, shallow depth of field. Only part of the character is in frame: a photorealistic young adult English bulldog with a stocky with uniform warm caramel fawn fur with a slightly darker brown muzzle mask (consistent with the reference). Action: the enormous milanesa with fries next to a soda siphon on the checkered tablecloth. Location: a traditional Buenos Aires bodegon with checkered tablecloths, wood paneling, old photos on the walls, a big plate of milanesa with fries, a soda siphon. Lighting: warm tungsten light. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slow top-down. the enormous milanesa with fries next to a soda siphon on the checkered tablecloth. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S5 (4s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized vintage navy t-shirt, loose khaki cargo shorts, plain black slide sandals. Action: holding a foil takeaway container. Expression: respectful, satisfied. Location: a traditional Buenos Aires bodegon with checkered tablecloths, wood paneling, old photos on the walls, a big plate of milanesa with fries, a soda siphon. Lighting: warm tungsten light. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie, foil takeaway container next to him. holding a foil takeaway container. Expression: respectful, satisfied. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Escéptico al principio; silencio total en el plato; final con respeto casi religioso.

LÍNEAS:
[S1] Me dijeron que es el mejor bodegón de Buenos Aires.
[S2] Todos dicen eso, eh.
[S3] (sin voz)
[S4] Milanesa a caballo del tamaño de mi monoambiente. [pausa] ¿Qué necesidad?
[S5] Pedí para llevar. [pausa] Comí tres días.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Me dijeron que es / el **mejor** bodegón de / Buenos Aires.
- **S2:** Todos dicen eso, eh.
- **S4:** Milanesa a caballo del / tamaño de mi **monoambiente.** / ¿Qué necesidad?
- **S5:** Pedí para llevar. / Comí **tres** **días.**

## 15. Caption

No voy a decir cuál es. No porque sea secreto. Porque no hay lugar para todos.

Recomiéndenme el próximo (y lo voy a probar de verdad).

## 17. Hashtags

- **instagram:** #bodegon #milanesa #buenosaires #comida #gastronomia
- **tiktok:** #bodegon #milanesa #buenosaires #comida
- **youtube:** #milanesa #comida #shorts

## 18. Portada

Frame de **S3** · texto: **“El mejor bodegón de Buenos Aires”** · mirando la milanesa gigante

## 19. Requisitos de continuidad

- outfit asado (casual de juntada)
- {'el bodegón es GENÉRICO, sin nombre, sin cartel legible, sin dirección (regla': 'no reseñas de lugares reales sin visita real)'}

## Notas

Si en el futuro hay visita/colaboración real con un bodegón, ese video se rehace con el lugar real y su permiso.
