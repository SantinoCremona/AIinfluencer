# V08 — Compré estas zapatillas y no sé por qué

> Generado por `python -m studio prompts V08` desde `content/videos/V08_compre_zapatillas.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (approved).

| Campo | Valor |
|---|---|
| 1. Nombre | Compré estas zapatillas y no sé por qué |
| 2. Pilar | moda / humor · formato `compre_esto` |
| 3. Objetivo | Presentar la contradicción central (quiere ahorrar / compra zapatillas) y su gusto por la ropa en 26 s. Video de identificación ("sos vos") → shares. Es el PILOTO del pipeline (1 locación, 0 lip-sync). |
| 4. Idea | Armó una planilla de ahorro con colores el lunes. El martes "solo miraba" zapatillas. Hoy llegaron. Justifica la compra con una lógica pésima y totalmente convincente. |
| 5. Hook | **No tendría que haber comprado esto.** |
| 7. Duración | 26 s (6 escenas) |
| 8. Actuación | Cara de póker durante todo el video (su cara seria natural es el chiste). No sobreactúa: la emoción está en la voz. Mira a cámara en S1 y S6 como quien te está contando un secreto. En S5 baja apenas la cabeza. |
| 9. Voz | Tono de audio de WhatsApp a un amigo. S1 seco y bajo, casi confesión. S2–S3 relato con ironía. S4 se le escapa el entusiasmo genuino. S5 más bajo y lento. S6 remate tranquilo, risa nasal corta al final. |
| 16. CTA | ¿Cuánto les duró a ustedes la planilla de ahorro? 👇 |
| 20. Dificultad | baja |
| 21. Prioridad | 1 · score 79.2/100 |
| Running joke | zapatillas_vs_ahorro |

## 6. Guion completo

**S1 · 0–3s** — _holds the closed plain brown shoebox up next to his face toward the camera, completely still_  
> No tendría que haber comprado esto.  

**S2 · 3–7s** — _the shoebox lies on the unmade grey bed, the lid is lifted off by his paw revealing the new sneakers wrapped in thin white tissue paper_  
> Lunes: me armé una planilla de ahorro. [pausa] Con colores.  

**S3 · 7–12s** — _sitting on the edge of the bed scrolling on his phone held in his paws, the phone screen faces away from camera_  
> El martes vi estas. [pausa] «Solo miro», dije. Te juro.  

**S4 · 12–17s** — _standing in front of a tall floor mirror wearing the new sneakers, turning one foot to show the side profile_  
> Y bueno... [suspiro] son una locura. Mirá lo que es esto, boludo.  

**S5 · 17–22s** — _sits on the edge of the bed with the new sneakers on, looks down at his phone, his head lowers slightly_  
> [más bajo] La planilla... no la abrí más.  

**S6 · 22–26s** — _lying on his back on the bed with the new sneakers on his feet visible at the bottom of frame, looking up into the phone camera_  
> Igual, la verdad... ahorrar en zapatillas es ahorrar en felicidad. [risa nasal]  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 3s | Selfie (cámara frontal) | slight natural handheld sway, static framing | Su cuarto (departamento alquilado, Zona Norte) | home_tee | holds the closed plain brown shoebox up next to his face toward the camera, completely still | deadpan serious stare into the lens, a hint of guilt | no | — |
| S2 | 4s | Plano detalle | slow push-in from above | Su cuarto (departamento alquilado, Zona Norte) | home_tee | the shoebox lies on the unmade grey bed, the lid is lifted off by his paw revealing the new sneakers wrapped in thin white tissue paper | not visible (detail shot), only his caramel paw enters frame | no | paper_rustle |
| S3 | 5s | Cámara trasera en mano | static, slightly low angle from across the room | Su cuarto (departamento alquilado, Zona Norte) | home_tee | sitting on the edge of the bed scrolling on his phone held in his paws, the phone screen faces away from camera | relaxed, fake-innocent, eyebrows slightly raised | no | — |
| S4 | 5s | Espejo | phone in the mirror reflection, gentle tilt down from face to feet | Su cuarto (departamento alquilado, Zona Norte) | home_tee + new_sneakers | standing in front of a tall floor mirror wearing the new sneakers, turning one foot to show the side profile | proud, chin slightly up, satisfied | no | — |
| S5 | 5s | Fijo (trípode) | very slow push-in | Su cuarto (departamento alquilado, Zona Norte) | home_tee + new_sneakers | sits on the edge of the bed with the new sneakers on, looks down at his phone, his head lowers slightly | slow realization, mild defeat, still composed | no | — |
| S6 | 4s | Selfie (cámara frontal) | phone held above, slight sway | Su cuarto (departamento alquilado, Zona Norte) | home_tee + new_sneakers | lying on his back on the bed with the new sneakers on his feet visible at the bottom of frame, looking up into the phone camera | calm, content, a tiny smug half-smile | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `nano_banana_pro` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `grok_video_v15_lite` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (3s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a washed-out vintage black oversized t-shirt with a cracked abstract wave graphic and no text, navy baggy surf board shorts. Action: holds the closed plain brown shoebox up next to his face toward the camera, completely still. Expression: deadpan serious stare into the lens, a hint of guilt. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slight natural handheld sway, static framing. holds the closed plain brown shoebox up next to his face toward the camera, completely still. Expression: deadpan serious stare into the lens, a hint of guilt. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 3 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (4s · Plano detalle)

**Imagen (keyframe):**
```
vertical 9:16 close-up detail shot, smartphone 2x telephoto around 52mm equivalent, shallow depth of field. Only part of the character is in frame: a photorealistic young adult English bulldog with a stocky with uniform warm caramel fawn fur with a slightly darker brown muzzle mask (consistent with the reference). Action: the shoebox lies on the unmade grey bed, the lid is lifted off by his paw revealing the new sneakers wrapped in thin white tissue paper. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
slow push-in from above. the shoebox lies on the unmade grey bed, the lid is lifted off by his paw revealing the new sneakers wrapped in thin white tissue paper. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (5s · Cámara trasera en mano)

**Imagen (keyframe):**
```
vertical 9:16 smartphone rear-camera footage handheld by a friend, 26mm equivalent, natural micro-shake. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a washed-out vintage black oversized t-shirt with a cracked abstract wave graphic and no text, navy baggy surf board shorts. Action: sitting on the edge of the bed scrolling on his phone held in his paws, the phone screen faces away from camera. Expression: relaxed, fake-innocent, eyebrows slightly raised. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static, slightly low angle from across the room. sitting on the edge of the bed scrolling on his phone held in his paws, the phone screen faces away from camera. Expression: relaxed, fake-innocent, eyebrows slightly raised. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (5s · Espejo)

**Imagen (keyframe):**
```
vertical 9:16 mirror selfie: a smartphone held against his chest is visible in the reflection, full body visible in a tall floor mirror. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a washed-out vintage black oversized t-shirt with a cracked abstract wave graphic and no text, navy baggy surf board shorts, and brand new retro low-top sneakers in cream leather with brown suede panels, gum sole, no logos, no text. Action: standing in front of a tall floor mirror wearing the new sneakers, turning one foot to show the side profile. Expression: proud, chin slightly up, satisfied. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
phone in the mirror reflection, gentle tilt down from face to feet. standing in front of a tall floor mirror wearing the new sneakers, turning one foot to show the side profile. Expression: proud, chin slightly up, satisfied. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S5 (5s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a washed-out vintage black oversized t-shirt with a cracked abstract wave graphic and no text, navy baggy surf board shorts, and brand new retro low-top sneakers in cream leather with brown suede panels, gum sole, no logos, no text. Action: sits on the edge of the bed with the new sneakers on, looks down at his phone, his head lowers slightly. Expression: slow realization, mild defeat, still composed. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
very slow push-in. sits on the edge of the bed with the new sneakers on, looks down at his phone, his head lowers slightly. Expression: slow realization, mild defeat, still composed. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S6 (4s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are a rich dark chocolate brown, clearly darker than his caramel fur, and grow naturally from the scalp with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing a washed-out vintage black oversized t-shirt with a cracked abstract wave graphic and no text, navy baggy surf board shorts, and brand new retro low-top sneakers in cream leather with brown suede panels, gum sole, no logos, no text. Action: lying on his back on the bed with the new sneakers on his feet visible at the bottom of frame, looking up into the phone camera. Expression: calm, content, a tiny smug half-smile. Location: a small lived-in rental bedroom in Buenos Aires, unmade bed with grey linen sheets, a wooden chair covered in clothes, sneaker boxes stacked against the wall, a window with white blinds, warm practical lamp. Lighting: soft morning daylight through white blinds. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
phone held above, slight sway. lying on his back on the bed with the new sneakers on his feet visible at the bottom of frame, looking up into the phone camera. Expression: calm, content, a tiny smug half-smile. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Tono de audio de WhatsApp a un amigo. S1 seco y bajo, casi confesión. S2–S3 relato con ironía. S4 se le escapa el entusiasmo genuino. S5 más bajo y lento. S6 remate tranquilo, risa nasal corta al final.

LÍNEAS:
[S1] No tendría que haber comprado esto.
[S2] Lunes: me armé una planilla de ahorro. [pausa] Con colores.
[S3] El martes vi estas. [pausa] «Solo miro», dije. Te juro.
[S4] Y bueno... [suspiro] son una locura. Mirá lo que es esto, boludo.
[S5] [más bajo] La planilla... no la abrí más.
[S6] Igual, la verdad... ahorrar en zapatillas es ahorrar en felicidad. [risa nasal]
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** No **tendría** que haber / comprado esto.
- **S2:** Lunes: me armé una / **planilla** de ahorro. / Con **colores.**
- **S3:** El martes vi estas. / **«Solo** **miro»,** / dije. Te juro.
- **S4:** Y bueno... / son **una** **locura.** / **Mirá** lo que es / esto, boludo.
- **S5:** La planilla... / **no** **la** **abrí** más.
- **S6:** Igual, la verdad... / ahorrar en zapatillas es / ahorrar en **felicidad.**

## 15. Caption

La planilla tenía colores y todo. Duró lo que dura un martes.

¿Cuánto les duró a ustedes la planilla de ahorro? 👇

## 17. Hashtags

- **instagram:** #zapatillas #sneakers #ahorro #vidaadulta #humorargentino #outfit #streetwear #buenosaires
- **tiktok:** #zapatillas #ahorro #humorargentino #vidaadulta #sneakers
- **youtube:** #zapatillas #humor #shorts

## 18. Portada

Frame de **S4** · texto: **“No debería haber comprado esto”** · plano espejo, zapatillas nuevas en foco, cara seria con gafas

## 19. Requisitos de continuidad

- Mismo outfit home_tee en todas las escenas; las zapatillas nuevas recién aparecen puestas desde S4
- La caja de zapatillas (cartón marrón liso, sin marca) es la misma en S1 y S2
- Misma luz de mañana por la persiana blanca en todas las escenas (es la misma mañana)
- Gafas puestas siempre
