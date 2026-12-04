# V16 — ¿Qué onda esto del tráfico?

> Generado por `python -m studio prompts V16` desde `content/videos/V16_trafico.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | ¿Qué onda esto del tráfico? |
| 2. Pilar | humor / trabajo · formato `confesiones` |
| 3. Objetivo | Pieza de "vida adulta / ir a laburar" con el mismo formato que V00 (habla a cámara con lip-sync): queja cotidiana ultra relatable del tránsito en hora pico, con una lógica absurda pero que todos pensamos alguna vez. |
| 4. Idea | Mañana de día laboral. Rulo, de camisa, maneja hacia la oficina y está frenado en el tráfico de la Panamericana. El celular está fijo en el soporte del tablero (no lo tiene en la mano: auto parado, manos en el volante). Se queja de que a esta hora siempre es un quilombo y tira su teoría: ¿no es más fácil que el que está adelante de todo avance y listo? Remate: sigue quieto, de camisa, la oficina ni se ve — por cosas así quiere dejar de laburar. |
| 5. Hook | **Bueno, ¿qué onda esto del tráfico?** |
| 7. Duración | 24 s (3 escenas) |
| 8. Actuación | Sentado al volante con el auto detenido, celular en el soporte del tablero a la altura de la cara, mirando a cámara como quien graba una historia. Patas apoyadas en el volante. Gestos chicos: mira por el parabrisas a la fila de autos y vuelve a cámara; en la teoría abre una pata como explicando lo obvio; en el remate, tamborilea el volante y sonrisa resignada. Que parezca improvisado, no leído. |
| 9. Voz | Línea de voz aprobada (character/voice.md → "Línea aprobada de voz y lip-sync"): timbre ebb82822, de corrido, como audio de WhatsApp a un amigo. La pregunta de la teoría sube y cae al final (melodía porteña); "quilombo" con fastidio; cierre con entonación descendente y "chau" corto y canchero. |
| 16. CTA | ¿Vos cuánto tardás en llegar al laburo? Contame 👇 |
| 20. Dificultad | media |
| 21. Prioridad | 1 · score 80.0/100 |
| Running joke | quiero_dejar_de_laburar |

## 6. Guion completo

**S1 · 0–7s** — _sits behind the steering wheel of the stopped car with both front paws resting on the wheel, glances at the line of cars through the windshield, then turns to the camera and talks fluently and casually_  
> Bueno, ¿qué onda esto del tráfico? Todos los días lo mismo. A esta hora siempre es un quilombo, eh.  

**S2 · 7–15s** — _talks to the camera explaining his theory, lifts one front paw off the wheel in an open 'it's obvious' gesture, nods toward the cars ahead_  
> Digo yo, ¿no es más fácil que el que está adelante de todo avance? Avanza él, avanzamos todos, y listo.  

**S3 · 15–24s** — _taps the steering wheel with one paw, looks out at the motionless traffic, back to the camera with a dry resigned half-smile, then a short cool 'Chau' with a quick chin-up nod, then stays still with mouth closed_  
> Pero no. Diez minutos quieto, de camisa, y la oficina ni se ve. Después preguntan por qué quiero dejar de laburar. Chau.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 7s | Tablero del auto | static from the dashboard phone mount, tiny engine vibration | Auto en tránsito (Panamericana) | office_shirt | sits behind the steering wheel of the stopped car with both front paws resting on the wheel, glances at the line of cars through the windshield, then turns to the camera and talks fluently and casually | annoyed but cool, a small exasperated head shake on 'quilombo' | sí | traffic_ambience |
| S2 | 8s | Tablero del auto | static from the dashboard phone mount, tiny engine vibration | Auto en tránsito (Panamericana) | office_shirt | talks to the camera explaining his theory, lifts one front paw off the wheel in an open 'it's obvious' gesture, nods toward the cars ahead | convinced, as if it were the most obvious idea in the world | sí | traffic_ambience |
| S3 | 9s | Tablero del auto | static from the dashboard phone mount, tiny engine vibration | Auto en tránsito (Panamericana) | office_shirt | taps the steering wheel with one paw, looks out at the motionless traffic, back to the camera with a dry resigned half-smile, then a short cool 'Chau' with a quick chin-up nod, then stays still with mouth closed | dry resignation, then cool goodbye | sí | horn_far |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (7s · Tablero del auto)

**Imagen (keyframe):**
```
vertical 9:16 smartphone mounted on the car dashboard facing the driver seat, static. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized light-blue oxford button-up shirt, untucked, sleeves rolled up to the elbows, top button open, baggy dark navy skate jeans, white canvas skate shoes with no logos, a thin silver chain. Action: sits behind the steering wheel of the stopped car with both front paws resting on the wheel, glances at the line of cars through the windshield, then turns to the camera and talks fluently and casually. Expression: annoyed but cool, a small exasperated head shake on 'quilombo'. Location: inside a small car stuck in heavy highway traffic, dashboard, rows of cars ahead through the windshield, overcast sky. Lighting: flat overcast daylight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static from the dashboard phone mount, tiny engine vibration. sits behind the steering wheel of the stopped car with both front paws resting on the wheel, glances at the line of cars through the windshield, then turns to the camera and talks fluently and casually. Expression: annoyed but cool, a small exasperated head shake on 'quilombo'. he speaks naturally, mouth and jowls moving in sync with speech. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 7 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (8s · Tablero del auto)

**Imagen (keyframe):**
```
vertical 9:16 smartphone mounted on the car dashboard facing the driver seat, static. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized light-blue oxford button-up shirt, untucked, sleeves rolled up to the elbows, top button open, baggy dark navy skate jeans, white canvas skate shoes with no logos, a thin silver chain. Action: talks to the camera explaining his theory, lifts one front paw off the wheel in an open 'it's obvious' gesture, nods toward the cars ahead. Expression: convinced, as if it were the most obvious idea in the world. Location: inside a small car stuck in heavy highway traffic, dashboard, rows of cars ahead through the windshield, overcast sky. Lighting: flat overcast daylight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static from the dashboard phone mount, tiny engine vibration. talks to the camera explaining his theory, lifts one front paw off the wheel in an open 'it's obvious' gesture, nods toward the cars ahead. Expression: convinced, as if it were the most obvious idea in the world. he speaks naturally, mouth and jowls moving in sync with speech. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 8 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (9s · Tablero del auto)

**Imagen (keyframe):**
```
vertical 9:16 smartphone mounted on the car dashboard facing the driver seat, static. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized light-blue oxford button-up shirt, untucked, sleeves rolled up to the elbows, top button open, baggy dark navy skate jeans, white canvas skate shoes with no logos, a thin silver chain. Action: taps the steering wheel with one paw, looks out at the motionless traffic, back to the camera with a dry resigned half-smile, then a short cool 'Chau' with a quick chin-up nod, then stays still with mouth closed. Expression: dry resignation, then cool goodbye. Location: inside a small car stuck in heavy highway traffic, dashboard, rows of cars ahead through the windshield, overcast sky. Lighting: flat overcast daylight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static from the dashboard phone mount, tiny engine vibration. taps the steering wheel with one paw, looks out at the motionless traffic, back to the camera with a dry resigned half-smile, then a short cool 'Chau' with a quick chin-up nod, then stays still with mouth closed. Expression: dry resignation, then cool goodbye. he speaks naturally, mouth and jowls moving in sync with speech. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 9 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

## 13. Prompt de audio

```
VOICE BASE (constante):
Young adult Argentine male voice, about 24 years old, from the northern suburbs of Buenos Aires (Zona Norte). Medium-low pitch, warm, slightly raspy, textured. Native Rioplatense / porteño Spanish, not neutral Latin American Spanish: strong "sh" sound for "ll" and "y" (sheísmo: "yo" sounds like "sho", "calle" like "cashe"), soft aspiration of final s in relaxed speech, voseo stress on the last syllable ("tenés", "querés", "sabés", "mirá", "pará"), and the typical porteño melody: long rising-falling contour with the stress stretched on key words, questions that rise and drop at the end, punchlines delivered flat and dry.
Talks like he is sending a WhatsApp voice note or recording an Instagram story for his friends: casual, cocky but likeable, dry humor, understated irony. Natural pauses, fillers ("bueno", "nada", "igual", "viste", "eh"), sighs, a short laugh through the nose, real breaths. Can get fired up, excited, annoyed or calm depending on the line, and when he is annoyed he gets quieter and slower, never louder.
Never a narrator, announcer, dubbing actor or commercial. Never a caricature of an Argentine accent, never exaggerated slang, never Spanish from Spain, Mexico, Colombia or "neutral" dubbing Spanish.
Consistency is essential: the same recognizable voice, pitch, accent, timbre and personality in every video.

DIRECCIÓN DE ESTE VIDEO: Línea de voz aprobada (character/voice.md → "Línea aprobada de voz y lip-sync"): timbre ebb82822, de corrido, como audio de WhatsApp a un amigo. La pregunta de la teoría sube y cae al final (melodía porteña); "quilombo" con fastidio; cierre con entonación descendente y "chau" corto y canchero.

LÍNEAS:
[S1] Bueno, ¿qué onda esto del tráfico? Todos los días lo mismo. A esta hora siempre es un quilombo, eh.
[S2] Digo yo, ¿no es más fácil que el que está adelante de todo avance? Avanza él, avanzamos todos, y listo.
[S3] Pero no. Diez minutos quieto, de camisa, y la oficina ni se ve. Después preguntan por qué quiero dejar de laburar. Chau.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Bueno, ¿qué onda / esto del **tráfico?** / Todos los días / lo mismo. / A esta hora / siempre es un / **quilombo,** eh.
- **S2:** Digo yo, / ¿no es más / fácil que el / que está **adelante** / **de** **todo** avance? / Avanza él, / avanzamos todos, / y **listo.**
- **S3:** Pero no. / Diez minutos quieto, / de **camisa,** / y la oficina / ni se ve. / Después preguntan por / qué quiero dejar / de **laburar.** **Chau.**

## 15. Caption

Tengo una teoría para el tránsito: que avance el de adelante. Nadie me escucha.

¿Vos cuánto tardás en llegar al laburo? Contame 👇

## 17. Hashtags

- **instagram:** #humorargentino #transito #panamericana #laburo #vidaadulta #buenosaires #horapico #reels
- **tiktok:** #humorargentino #transito #laburo #vidaadulta
- **youtube:** #humor #argentina #shorts

## 18. Portada

Frame de **S2** · texto: **“¿Y si avanza el de adelante?”** · Rulo al volante, de camisa, pata abierta explicando su teoría, fila de autos detrás del parabrisas

## 19. Requisitos de continuidad

- Una sola toma de tablero en 3 clips (jump cuts); mismo keyframe de arranque en las 3 escenas
- Outfit office_shirt (camisa celeste, NUEVO, a aprobar); gafas puestas siempre
- Auto parado todo el tiempo (nunca manejando en movimiento mientras habla a cámara)
- Running joke quiero_dejar_de_laburar (planteado en V00) — una sola contradicción por video
