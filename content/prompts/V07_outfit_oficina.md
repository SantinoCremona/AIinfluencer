# V07 — Outfit para la oficina sin parecer de oficina

> Generado por `python -m studio prompts V07` desde `content/videos/V07_outfit_oficina.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | Outfit para la oficina sin parecer de oficina |
| 2. Pilar | moda · formato `outfit` |
| 3. Objetivo | Establecer el pilar moda con criterio propio (y opinión), no catálogo. |
| 4. Idea | Explica sus reglas para ir a la oficina sin "disfrazarse de oficinista". Tres prendas, tres opiniones. |
| 5. Hook | **Regla uno: camisa adentro del pantalón, ni en pedo.** |
| 7. Duración | 21 s (5 escenas) |
| 8. Actuación | Mirada a cámara segura. Planos detalle de prendas. Postura de "yo sé". |
| 9. Voz | Seguro, un poco sobrador, didáctico sin ser tutorial. |
| 16. CTA | ¿Cómo van ustedes a trabajar? |
| 20. Dificultad | media |
| 21. Prioridad | 2 · score 71.4/100 |
| Running joke | — |

## 6. Guion completo

**S1 · 0–4s** — _standing in front of the floor mirror, full outfit visible_  
> Regla uno: camisa adentro del pantalón, ni en pedo.  

**S2 · 4–8s** — _close-up of the open olive overshirt over the white tee, his paw adjusts the collar_  
> Sobrecamisa abierta. Formal, pero no tanto.  

**S3 · 8–12s** — _close-up of relaxed dark jeans and brown suede retro sneakers_  
> Jean relajado, zapatilla de gamuza. Y nadie te dice nada.  

**S4 · 12–17s** — _walking past white desks, a coworker seen from behind looks up_  
> Llegás, saludás... y parecés el que sabe.  

**S5 · 17–21s** — _sitting at the desk, looks into camera_  
> No sé nada, eh. [pausa] Pero parezco.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 4s | Espejo | phone in mirror, static | Su cuarto (departamento alquilado, Zona Norte) | office_overshirt | standing in front of the floor mirror, full outfit visible | confident, chin up | no | — |
| S2 | 4s | Plano detalle | slow tilt | Su cuarto (departamento alquilado, Zona Norte) | office_overshirt | close-up of the open olive overshirt over the white tee, his paw adjusts the collar | not visible | no | — |
| S3 | 4s | Plano detalle | tilt down to feet | Su cuarto (departamento alquilado, Zona Norte) | office_overshirt | close-up of relaxed dark jeans and brown suede retro sneakers | not visible | no | — |
| S4 | 5s | Cámara trasera en mano | handheld tracking as he walks through the office | Oficina (open space, CABA) | office_overshirt | walking past white desks, a coworker seen from behind looks up | confident walk | no | — |
| S5 | 4s | Selfie (cámara frontal) | static selfie at his desk | Oficina (open space, CABA) | office_overshirt | sitting at the desk, looks into camera | deadpan | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (4s · Espejo)

**Imagen (keyframe):**
```
vertical 9:16 mirror selfie: a smartphone held against his chest is visible in the reflection, full body visible in a tall floor mirror. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an open oversized olive green corduroy overshirt over a plain white boxy oversized t-shirt, baggy dark navy skate jeans, brown suede skate shoes with no logos. Action: standing in front of the floor mirror, full outfit visible. Expression: confident, chin up. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
phone in mirror, static. standing in front of the floor mirror, full outfit visible. Expression: confident, chin up. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (4s · Plano detalle)

**Imagen (keyframe):**
```
vertical 9:16 close-up detail shot, smartphone 2x telephoto around 52mm equivalent, shallow depth of field. Only part of the character is in frame: a photorealistic young adult English bulldog with a stocky with uniform warm caramel fawn fur with a slightly darker brown muzzle mask (consistent with the reference). Action: close-up of the open olive overshirt over the white tee, his paw adjusts the collar. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slow tilt. close-up of the open olive overshirt over the white tee, his paw adjusts the collar. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (4s · Plano detalle)

**Imagen (keyframe):**
```
vertical 9:16 close-up detail shot, smartphone 2x telephoto around 52mm equivalent, shallow depth of field. Only part of the character is in frame: a photorealistic young adult English bulldog with a stocky with uniform warm caramel fawn fur with a slightly darker brown muzzle mask (consistent with the reference). Action: close-up of relaxed dark jeans and brown suede retro sneakers. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
tilt down to feet. close-up of relaxed dark jeans and brown suede retro sneakers. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (5s · Cámara trasera en mano)

**Imagen (keyframe):**
```
vertical 9:16 smartphone rear-camera footage handheld by a friend, 26mm equivalent, natural micro-shake. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an open oversized olive green corduroy overshirt over a plain white boxy oversized t-shirt, baggy dark navy skate jeans, brown suede skate shoes with no logos. Action: walking past white desks, a coworker seen from behind looks up. Expression: confident walk. Location: a bright modern open-plan office in Buenos Aires, white desks, laptops, glass meeting room in the background, coworkers out of focus seen from behind. Lighting: cool overhead office light with window daylight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
handheld tracking as he walks through the office. walking past white desks, a coworker seen from behind looks up. Expression: confident walk. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S5 (4s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an open oversized olive green corduroy overshirt over a plain white boxy oversized t-shirt, baggy dark navy skate jeans, brown suede skate shoes with no logos. Action: sitting at the desk, looks into camera. Expression: deadpan. Location: a bright modern open-plan office in Buenos Aires, white desks, laptops, glass meeting room in the background, coworkers out of focus seen from behind. Lighting: cool overhead office light with window daylight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie at his desk. sitting at the desk, looks into camera. Expression: deadpan. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Seguro, un poco sobrador, didáctico sin ser tutorial.

LÍNEAS:
[S1] Regla uno: camisa adentro del pantalón, ni en pedo.
[S2] Sobrecamisa abierta. Formal, pero no tanto.
[S3] Jean relajado, zapatilla de gamuza. Y nadie te dice nada.
[S4] Llegás, saludás... y parecés el que sabe.
[S5] No sé nada, eh. [pausa] Pero parezco.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Regla uno: / camisa adentro del pantalón, / **ni** **en** **pedo.**
- **S2:** Sobrecamisa **abierta.** / Formal, pero no tanto.
- **S3:** Jean relajado, / zapatilla de gamuza. / Y **nadie** te dice nada.
- **S4:** Llegás, saludás... / y parecés **el** **que** **sabe.**
- **S5:** No sé nada, / eh. Pero **parezco.**

## 15. Caption

El outfit hace el 80% del trabajo. El otro 20% también lo hace el outfit.

¿Cómo van ustedes a trabajar?

## 17. Hashtags

- **instagram:** #outfitdeldia #ootd #streetwear #oficina #modahombre #buenosaires
- **tiktok:** #outfit #ootd #modahombre #oficina
- **youtube:** #outfit #shorts

## 18. Portada

Frame de **S1** · texto: **“Outfit de oficina (sin parecer de oficina)”** · espejo plano entero

## 19. Requisitos de continuidad

- outfit office_overshirt completo y constante
