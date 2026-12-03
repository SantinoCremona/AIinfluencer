# V15 — Armame el sábado

> Generado por `python -m studio prompts V15` desde `content/videos/V15_armame_el_sabado.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (draft).

| Campo | Valor |
|---|---|
| 1. Nombre | Armame el sábado |
| 2. Pilar | experiencias · formato `armame` |
| 3. Objetivo | Disparar comentarios con una promesa concreta (cumplimos el plan más votado → serie "El sábado que eligen ustedes"). |
| 4. Idea | No tiene plan para el sábado. Da 3 opciones absurdas pero posibles y pide que voten en comentarios; promete hacer la más votada y mostrarla. |
| 5. Hook | **No tengo plan para el sábado y no confío en mí.** |
| 7. Duración | 16 s (3 escenas) |
| 8. Actuación | Tirado en el sillón, después se incorpora para "presentar las opciones". Texto en pantalla con opciones. |
| 9. Voz | Desganado → entusiasmado → desafiante con media sonrisa. |
| 16. CTA | Comentá 1, 2 o 3. |
| 20. Dificultad | baja |
| 21. Prioridad | 2 · score 75.6/100 |
| Running joke | llega_tarde |

## 6. Guion completo

**S1 · 0–4s** — _lying upside down on the sofa, legs over the backrest_  
> No tengo plan para el sábado. [pausa] Y no confío en mí.  

**S2 · 4–11s** — _sits up and looks into the camera_  
> Así que eligen ustedes. Uno: clase de tango. Dos: correr diez kilómetros. Tres: cocinar un asado para todos los pibes. Yo solo.  
> Texto en pantalla: **1 TANGO · 2 CORRER 10K · 3 ASADO SOLO**  

**S3 · 11–16s** — _leans closer to the camera_  
> Lo más votado lo hago. [pausa] Y lo muestro. Aunque salga mal. [pausa] Sobre todo si sale mal.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 4s | Fijo (trípode) | static | Living / cocina integrada | home_tee | lying upside down on the sofa, legs over the backrest | bored | no | — |
| S2 | 7s | Selfie (cámara frontal) | static selfie, sitting up | Living / cocina integrada | home_tee | sits up and looks into the camera | suddenly inspired | no | — |
| S3 | 5s | Selfie (cámara frontal) | static selfie, slight push-in | Living / cocina integrada | home_tee | leans closer to the camera | challenging half smile | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `higgsfield-ai/soul/v2/standard` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `MODELO DE VIDEO A DEFINIR` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are one shade darker than his fur and blend seamlessly into the skin with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a washed-out vintage black oversized t-shirt with a cracked abstract wave graphic, navy mesh basketball shorts. Action: lying upside down on the sofa, legs over the backrest. Expression: bored. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. lying upside down on the sofa, legs over the backrest. Expression: bored. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (7s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are one shade darker than his fur and blend seamlessly into the skin with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a washed-out vintage black oversized t-shirt with a cracked abstract wave graphic, navy mesh basketball shorts. Action: sits up and looks into the camera. Expression: suddenly inspired. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie, sitting up. sits up and looks into the camera. Expression: suddenly inspired. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 7 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (5s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are one shade darker than his fur and blend seamlessly into the skin with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a washed-out vintage black oversized t-shirt with a cracked abstract wave graphic, navy mesh basketball shorts. Action: leans closer to the camera. Expression: challenging half smile. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie, slight push-in. leans closer to the camera. Expression: challenging half smile. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Desganado → entusiasmado → desafiante con media sonrisa.

LÍNEAS:
[S1] No tengo plan para el sábado. [pausa] Y no confío en mí.
[S2] Así que eligen ustedes. Uno: clase de tango. Dos: correr diez kilómetros. Tres: cocinar un asado para todos los pibes. Yo solo.
[S3] Lo más votado lo hago. [pausa] Y lo muestro. Aunque salga mal. [pausa] Sobre todo si sale mal.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** No tengo plan para / el sábado. / Y **no** **confío** en mí.
- **S2:** Así que eligen ustedes. / **Uno:** clase de tango. / **Dos:** correr diez kilómetros. / **Tres:** cocinar un asado / para todos los pibes. / Yo solo.
- **S3:** Lo más votado **lo** / **hago.** Y lo muestro. / Aunque salga mal. / Sobre todo si sale mal.

## 15. Caption

Mi sábado está en sus manos. Elijan con responsabilidad (no lo van a hacer).

Comentá 1, 2 o 3.

## 17. Hashtags

- **instagram:** #sabado #plan #finde #eligenustedes #humorargentino
- **tiktok:** #sabado #plan #finde #humorargentino
- **youtube:** #plan #shorts

## 18. Portada

Frame de **S2** · texto: **“Ustedes eligen mi sábado”** · selfie con las 3 opciones en pantalla

## 19. Requisitos de continuidad

- outfit home_tee
- living de día

## Notas

COMPROMISO DE CONTENIDO — si se publica, el plan ganador debe producirse (agregar a backlog con prioridad 1).
