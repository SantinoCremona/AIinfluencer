# V02 — Un martes cualquiera

> Generado por `python -m studio prompts V02` desde `content/videos/V02_un_martes_cualquiera.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | Un martes cualquiera |
| 2. Pilar | lifestyle · formato `un_dia` |
| 3. Objetivo | Mostrar toda su vida (trabajo, tránsito, pádel, noche) en 30 s. Primer post sugerido de la cuenta. |
| 4. Idea | Un día normal en 8 momentos, voz en off seca. El chiste está en el contraste entre lo que dice y lo que se ve. |
| 5. Hook | **Un martes cualquiera. Nada especial.** |
| 7. Duración | 26 s (7 escenas) |
| 8. Actuación | Ritmo de vlog. En cada escena hace una sola cosa simple. Final en la cama con la cara iluminada por el celular. |
| 9. Voz | Voz en off tranquila, tipo audio. Cada frase corta, pausas entre escenas. Final más bajo. |
| 16. CTA | sin CTA (a propósito) |
| 20. Dificultad | alta |
| 21. Prioridad | 1 · score 77.8/100 |
| Running joke | cansancio_selectivo |

## 6. Guion completo

**S1 · 0–3s** — _lying face down on the bed under the grey sheets, an alarm light glows on the nightstand_  
> Un martes cualquiera. [pausa] Nada especial.  

**S2 · 3–6s** — _sitting behind the steering wheel in stopped highway traffic, slowly turns his head toward the camera_  
> Cuarenta minutos para doce kilómetros. Doce.  

**S3 · 6–10s** — _sitting at a white desk in front of a laptop (screen not readable), a coffee cup next to it, he nods slowly as if on a call_  
> Laburo. [pausa] Bah, una reunión para armar otra reunión.  

**S4 · 10–13s** — _his paw pushes a plastic container of milanesa with salad toward the camera on the desk_  
> Milanesa de ayer. Mejor que ayer, eh.  

**S5 · 13–17s** — _hits a padel ball with a racket held firmly against his paw, ball flying, net in foreground_  
> Pádel con los pibes. Gané. [pausa] No hay pruebas.  

**S6 · 17–21s** — _collapses face down onto the grey sofa_  
> Llego muerto. Hoy me acuesto temprano, te juro.  

**S7 · 21–26s** — _lying in bed in the dark, face lit only by the phone screen, wide awake, a digital clock on the nightstand shows a soft red glow_  
> [más bajo] Dos y media. Mirando cómo un señor restaura una pala.  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 3s | Fijo (trípode) | static | Su cuarto (departamento alquilado, Zona Norte) | home_lazy | lying face down on the bed under the grey sheets, an alarm light glows on the nightstand | face half buried in the pillow, sunglasses slightly crooked, refusing to wake up | no | alarm_soft |
| S2 | 3s | Tablero del auto | static from the dashboard | Auto en tránsito (Panamericana) | office_overshirt | sitting behind the steering wheel in stopped highway traffic, slowly turns his head toward the camera | deadpan, resigned | no | traffic_ambience |
| S3 | 4s | Sobre el hombro | slight handheld | Oficina (open space, CABA) | office_overshirt | sitting at a white desk in front of a laptop (screen not readable), a coffee cup next to it, he nods slowly as if on a call | professional-ish, fake attention | no | — |
| S4 | 3s | Plano detalle | static | Oficina (open space, CABA) | office_overshirt | his paw pushes a plastic container of milanesa with salad toward the camera on the desk | not visible | no | — |
| S5 | 4s | Cámara trasera en mano | handheld from behind the glass wall | Cancha de pádel techada | padel | hits a padel ball with a racket held firmly against his paw, ball flying, net in foreground | competitive focus | no | padel_hit |
| S6 | 4s | Fijo (trípode) | static | Living / cocina integrada | home_lazy | collapses face down onto the grey sofa | exhausted | no | — |
| S7 | 5s | Fijo (trípode) | very slow push-in | Su cuarto (departamento alquilado, Zona Norte) | home_lazy | lying in bed in the dark, face lit only by the phone screen, wide awake, a digital clock on the nightstand shows a soft red glow | wide awake, eyes fixed on the screen | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (3s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a faded oversized burgundy hoodie, grey cotton sweatpants, plain black slide sandals. Action: lying face down on the bed under the grey sheets, an alarm light glows on the nightstand. Expression: face half buried in the pillow, sunglasses slightly crooked, refusing to wake up. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. lying face down on the bed under the grey sheets, an alarm light glows on the nightstand. Expression: face half buried in the pillow, sunglasses slightly crooked, refusing to wake up. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 3 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (3s · Tablero del auto)

**Imagen (keyframe):**
```
vertical 9:16 smartphone mounted on the car dashboard facing the driver seat, static. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an open oversized olive green corduroy overshirt over a plain white boxy oversized t-shirt, baggy dark navy skate jeans, brown suede skate shoes with no logos. Action: sitting behind the steering wheel in stopped highway traffic, slowly turns his head toward the camera. Expression: deadpan, resigned. Location: inside a small car stuck in heavy highway traffic, dashboard, rows of cars ahead through the windshield, overcast sky. Lighting: flat overcast daylight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static from the dashboard. sitting behind the steering wheel in stopped highway traffic, slowly turns his head toward the camera. Expression: deadpan, resigned. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 3 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (4s · Sobre el hombro)

**Imagen (keyframe):**
```
vertical 9:16 over-the-shoulder shot from just behind his shoulder, smartphone, shallow depth of field. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an open oversized olive green corduroy overshirt over a plain white boxy oversized t-shirt, baggy dark navy skate jeans, brown suede skate shoes with no logos. Action: sitting at a white desk in front of a laptop (screen not readable), a coffee cup next to it, he nods slowly as if on a call. Expression: professional-ish, fake attention. Location: a bright modern open-plan office in Buenos Aires, white desks, laptops, glass meeting room in the background, coworkers out of focus seen from behind. Lighting: cool overhead office light with window daylight. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slight handheld. sitting at a white desk in front of a laptop (screen not readable), a coffee cup next to it, he nods slowly as if on a call. Expression: professional-ish, fake attention. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (3s · Plano detalle)

**Imagen (keyframe):**
```
vertical 9:16 close-up detail shot, smartphone 2x telephoto around 52mm equivalent, shallow depth of field. Only part of the character is in frame: a photorealistic young adult English bulldog with a stocky with uniform warm caramel fawn fur with a slightly darker brown muzzle mask (consistent with the reference). Action: his paw pushes a plastic container of milanesa with salad toward the camera on the desk. Location: a bright modern open-plan office in Buenos Aires, white desks, laptops, glass meeting room in the background, coworkers out of focus seen from behind. Lighting: cool overhead office light with window daylight. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. his paw pushes a plastic container of milanesa with salad toward the camera on the desk. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 3 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S5 (4s · Cámara trasera en mano)

**Imagen (keyframe):**
```
vertical 9:16 smartphone rear-camera footage handheld by a friend, 26mm equivalent, natural micro-shake. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a fitted plain white sports t-shirt, black athletic shorts, white and grey padel shoes with no logos, a black sweatband on one front leg. Action: hits a padel ball with a racket held firmly against his paw, ball flying, net in foreground. Expression: competitive focus. Location: an indoor padel court with blue artificial turf, glass walls and black metal fencing, bright LED lights, players out of focus on the next court. Lighting: bright even LED sports lighting. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
handheld from behind the glass wall. hits a padel ball with a racket held firmly against his paw, ball flying, net in foreground. Expression: competitive focus. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S6 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a faded oversized burgundy hoodie, grey cotton sweatpants, plain black slide sandals. Action: collapses face down onto the grey sofa. Expression: exhausted. Location: a compact modern apartment living room with an open small kitchen, a worn grey fabric sofa, a TV on a low wooden stand, a mate gourd on the counter, a plant by the balcony door. Lighting: warm evening lamp light mixed with TV glow. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. collapses face down onto the grey sofa. Expression: exhausted. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S7 (5s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a faded oversized burgundy hoodie, grey cotton sweatpants, plain black slide sandals. Action: lying in bed in the dark, face lit only by the phone screen, wide awake, a digital clock on the nightstand shows a soft red glow. Expression: wide awake, eyes fixed on the screen. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
very slow push-in. lying in bed in the dark, face lit only by the phone screen, wide awake, a digital clock on the nightstand shows a soft red glow. Expression: wide awake, eyes fixed on the screen. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Voz en off tranquila, tipo audio. Cada frase corta, pausas entre escenas. Final más bajo.

LÍNEAS:
[S1] Un martes cualquiera. [pausa] Nada especial.
[S2] Cuarenta minutos para doce kilómetros. Doce.
[S3] Laburo. [pausa] Bah, una reunión para armar otra reunión.
[S4] Milanesa de ayer. Mejor que ayer, eh.
[S5] Pádel con los pibes. Gané. [pausa] No hay pruebas.
[S6] Llego muerto. Hoy me acuesto temprano, te juro.
[S7] [más bajo] Dos y media. Mirando cómo un señor restaura una pala.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** Un **martes** cualquiera. / Nada especial.
- **S2:** Cuarenta minutos para **doce** / kilómetros. **Doce.**
- **S3:** Laburo. Bah, / una reunión para armar / **otra** **reunión.**
- **S4:** Milanesa de ayer. / **Mejor** que ayer, eh.
- **S5:** Pádel con los pibes. / **Gané.** No hay pruebas.
- **S6:** Llego muerto. / Hoy me acuesto **temprano,** / te juro.
- **S7:** **Dos** **y** **media.** / Mirando cómo un señor / restaura una pala.

## 15. Caption

Mañana me acuesto temprano. Mañana sí.

## 17. Hashtags

- **instagram:** #undiaconmigo #rutina #vidaadulta #oficina #padel #humorargentino #buenosaires
- **tiktok:** #undiaconmigo #rutina #humorargentino #padel
- **youtube:** #undiaconmigo #shorts #humor

## 18. Portada

Frame de **S2** · texto: **“Un martes cualquiera”** · en el auto

## 19. Requisitos de continuidad

- home_lazy en S1; office_overshirt en S2–S4; padel en S5; home_lazy en S6–S7
- {'Mismo día': 'luz progresa de mañana a noche'}
