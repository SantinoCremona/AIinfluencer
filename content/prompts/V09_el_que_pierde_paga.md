# V09 — El que pierde paga

> Generado por `python -m studio prompts V09` desde `content/videos/V09_el_que_pierde_paga.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | El que pierde paga |
| 2. Pilar | deportes · formato `antes_despues` |
| 3. Objetivo | Mostrar su competitividad y su lado calentón con autoironía. Pilar deporte. |
| 4. Idea | Antes del partido de pádel, se tiene una fe ciega ("hoy pagan ellos"). Después: pagó él. La culpa es de la pala. |
| 5. Hook | **Hoy pagan ellos.** |
| 7. Duración | 20 s (5 escenas) |
| 8. Actuación | Antes: rebota en el lugar, confiado. Después: sentado, toalla al cuello, mirando la pala con desconfianza. |
| 9. Voz | Manija contenida al principio; después indignación baja y lenta (su forma de enojarse). |
| 16. CTA | ¿A quién le echan la culpa cuando pierden? |
| 20. Dificultad | media |
| 21. Prioridad | 2 · score 79.6/100 |
| Running joke | padel_culpar_a_la_pala |

## 6. Guion completo

**S1 · 0–4s** — _standing on the court before the match holding the padel racket against his chest_  
> [manija] Hoy pagan ellos. Hoy pagan ellos, hermano.  

**S2 · 4–7s** — _diving to reach a ball near the glass wall and missing it_  
> (sin voz)  

**S3 · 7–10s** — _standing still at the net looking at the ball rolling away_  
> [pausa]  

**S4 · 10–16s** — _sitting on the bench next to the court with a towel around his neck, holding the racket up and inspecting it with suspicion_  
> [lento, más bajo] Pagué yo. [pausa] Igual, mirá esta pala. ¿Ves algo raro? Yo sí.  

**S5 · 16–20s** — _looking into camera, the racket next to his face_  
> El miércoles que viene, pala nueva. [pausa] Y pagan ellos.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 4s | Selfie (cámara frontal) | selfie, slight bounce | Cancha de pádel techada | padel | standing on the court before the match holding the padel racket against his chest | very confident, pumped | no | — |
| S2 | 3s | Cámara trasera en mano | handheld from outside the glass | Cancha de pádel techada | padel | diving to reach a ball near the glass wall and missing it | strained effort | no | padel_hit |
| S3 | 3s | Fijo (trípode) | static wide | Cancha de pádel techada | padel | standing still at the net looking at the ball rolling away | frozen disbelief | no | — |
| S4 | 6s | Fijo (trípode) | slow push-in | Cancha de pádel techada | padel | sitting on the bench next to the court with a towel around his neck, holding the racket up and inspecting it with suspicion | low simmering indignation | no | — |
| S5 | 4s | Selfie (cámara frontal) | static selfie | Cancha de pádel techada | padel | looking into camera, the racket next to his face | deadpan | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (4s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a fitted plain white sports t-shirt, black athletic shorts, white and grey padel shoes with no logos, a black sweatband on one front leg. Action: standing on the court before the match holding the padel racket against his chest. Expression: very confident, pumped. Location: an indoor padel court with blue artificial turf, glass walls and black metal fencing, bright LED lights, players out of focus on the next court. Lighting: bright even LED sports lighting. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
selfie, slight bounce. standing on the court before the match holding the padel racket against his chest. Expression: very confident, pumped. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (3s · Cámara trasera en mano)

**Imagen (keyframe):**
```
vertical 9:16 smartphone rear-camera footage handheld by a friend, 26mm equivalent, natural micro-shake. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a fitted plain white sports t-shirt, black athletic shorts, white and grey padel shoes with no logos, a black sweatband on one front leg. Action: diving to reach a ball near the glass wall and missing it. Expression: strained effort. Location: an indoor padel court with blue artificial turf, glass walls and black metal fencing, bright LED lights, players out of focus on the next court. Lighting: bright even LED sports lighting. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
handheld from outside the glass. diving to reach a ball near the glass wall and missing it. Expression: strained effort. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 3 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (3s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a fitted plain white sports t-shirt, black athletic shorts, white and grey padel shoes with no logos, a black sweatband on one front leg. Action: standing still at the net looking at the ball rolling away. Expression: frozen disbelief. Location: an indoor padel court with blue artificial turf, glass walls and black metal fencing, bright LED lights, players out of focus on the next court. Lighting: bright even LED sports lighting. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static wide. standing still at the net looking at the ball rolling away. Expression: frozen disbelief. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 3 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (6s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a fitted plain white sports t-shirt, black athletic shorts, white and grey padel shoes with no logos, a black sweatband on one front leg. Action: sitting on the bench next to the court with a towel around his neck, holding the racket up and inspecting it with suspicion. Expression: low simmering indignation. Location: an indoor padel court with blue artificial turf, glass walls and black metal fencing, bright LED lights, players out of focus on the next court. Lighting: bright even LED sports lighting. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slow push-in. sitting on the bench next to the court with a towel around his neck, holding the racket up and inspecting it with suspicion. Expression: low simmering indignation. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 6 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S5 (4s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a fitted plain white sports t-shirt, black athletic shorts, white and grey padel shoes with no logos, a black sweatband on one front leg. Action: looking into camera, the racket next to his face. Expression: deadpan. Location: an indoor padel court with blue artificial turf, glass walls and black metal fencing, bright LED lights, players out of focus on the next court. Lighting: bright even LED sports lighting. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie. looking into camera, the racket next to his face. Expression: deadpan. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Manija contenida al principio; después indignación baja y lenta (su forma de enojarse).

LÍNEAS:
[S1] [manija] Hoy pagan ellos. Hoy pagan ellos, hermano.
[S2] (sin voz)
[S3] (sin voz)
[S4] [lento, más bajo] Pagué yo. [pausa] Igual, mirá esta pala. ¿Ves algo raro? Yo sí.
[S5] El miércoles que viene, pala nueva. [pausa] Y pagan ellos.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Hoy **pagan** **ellos.** / Hoy **pagan** **ellos,** hermano.
- **S4:** **Pagué** **yo.** / Igual, mirá esta **pala.** / ¿Ves algo raro? / Yo sí.
- **S5:** El miércoles que viene, / **pala** **nueva.** / Y pagan ellos.

## 15. Caption

El problema nunca fui yo. Fue la pala. Siempre la pala.

¿A quién le echan la culpa cuando pierden?

## 17. Hashtags

- **instagram:** #padel #padelargentina #amigos #deporte #humorargentino
- **tiktok:** #padel #padellovers #humorargentino
- **youtube:** #padel #shorts

## 18. Portada

Frame de **S4** · texto: **“Pagué yo”** · banco

## 19. Requisitos de continuidad

- outfit padel todo el video; después del partido, la remera con manchas de sudor visibles
- misma cancha, misma noche
