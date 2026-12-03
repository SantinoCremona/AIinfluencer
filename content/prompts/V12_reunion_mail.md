# V12 — Una reunión que podía ser un mail

> Generado por `python -m studio prompts V12` desde `content/videos/V12_reunion_mail.yaml`. No editar a mano: editar el spec y regenerar. Personaje: **Rulo** (nombre de trabajo). Variante visual en uso: **A** (draft).

| Campo | Valor |
|---|---|
| 1. Nombre | Una reunión que podía ser un mail |
| 2. Pilar | humor · formato `vida_adulta` |
| 3. Objetivo | Humor laboral universal; el público que trabaja comparte con compañeros. |
| 4. Idea | Reunión de una hora para decidir... que hay que hacer otra reunión. Él narra el descenso a la locura con calma. |
| 5. Hook | **Minuto uno de la reunión.** |
| 7. Duración | 17 s (4 escenas) |
| 8. Actuación | En la sala de reuniones; cada salto de tiempo la postura se hunde más en la silla. |
| 9. Voz | Narración tipo bitácora ("minuto uno... minuto veinte...") cada vez más vacía. |
| 16. CTA | Mandáselo al que agenda reuniones. |
| 20. Dificultad | baja |
| 21. Prioridad | 1 · score 82.4/100 |
| Running joke | — |

## 6. Guion completo

**S1 · 0–4s** — _sitting upright at the meeting table with a notebook and coffee, attentive_  
> Minuto uno de la reunión. Buena onda, cuaderno, café.  
> Texto en pantalla: **MIN 1**  

**S2 · 4–8s** — _same chair, he is now slumped slightly, chin resting on his paw_  
> Minuto veinte. Alguien dijo sinergia.  
> Texto en pantalla: **MIN 20**  

**S3 · 8–12s** — _almost fully slid down the chair, only head and curls above the table_  
> Minuto cuarenta y cinco. Estoy pensando en qué voy a cenar el jueves.  
> Texto en pantalla: **MIN 45**  

**S4 · 12–17s** — _sits up straight, looks into the camera_  
> [más bajo] Conclusión de la reunión: hay que hacer otra reunión. [pausa] Me la agendaron a mí.  
> Texto en pantalla: **MIN 60**  

## 10–11. Escenas y storyboard

| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |
|---|---|---|---|---|---|---|---|---|---|
| S1 | 4s | Fijo (trípode) | static | Sala de reuniones | office_casual | sitting upright at the meeting table with a notebook and coffee, attentive | engaged, professional | no | — |
| S2 | 4s | Fijo (trípode) | static, same framing | Sala de reuniones | office_casual | same chair, he is now slumped slightly, chin resting on his paw | glazed | no | — |
| S3 | 4s | Fijo (trípode) | static, same framing | Sala de reuniones | office_casual | almost fully slid down the chair, only head and curls above the table | empty | no | — |
| S4 | 5s | Selfie (cámara frontal) | static selfie, people blurred in background | Sala de reuniones | office_casual | sits up straight, looks into the camera | deadpan revelation | no | — |

## 12. Prompts Higgsfield por escena

Flujo por escena: **(a)** keyframe con `higgsfield-ai/soul/v2/standard` + imagen de referencia maestra (cuando esté aprobada) → **(b)** image-to-video con `MODELO DE VIDEO A DEFINIR` usando el prompt de movimiento. IDs de modelo sin verificar: ver `docs/integrations.md`.

### S1 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are one shade darker than his fur and blend seamlessly into the skin with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized heather grey crewneck sweater over a white t-shirt collar, loose beige chino trousers, clean white leather low-top sneakers with no logos. Action: sitting upright at the meeting table with a notebook and coffee, attentive. Expression: engaged, professional. Location: a small glass-walled meeting room with a long white table, a wall screen showing a blurry abstract slide, chairs, water glasses. Lighting: flat cool fluorescent light. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static. sitting upright at the meeting table with a notebook and coffee, attentive. Expression: engaged, professional. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S2 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are one shade darker than his fur and blend seamlessly into the skin with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized heather grey crewneck sweater over a white t-shirt collar, loose beige chino trousers, clean white leather low-top sneakers with no logos. Action: same chair, he is now slumped slightly, chin resting on his paw. Expression: glazed. Location: a small glass-walled meeting room with a long white table, a wall screen showing a blurry abstract slide, chairs, water glasses. Lighting: flat cool fluorescent light. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static, same framing. same chair, he is now slumped slightly, chin resting on his paw. Expression: glazed. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S3 (4s · Fijo (trípode))

**Imagen (keyframe):**
```
vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are one shade darker than his fur and blend seamlessly into the skin with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized heather grey crewneck sweater over a white t-shirt collar, loose beige chino trousers, clean white leather low-top sneakers with no logos. Action: almost fully slid down the chair, only head and curls above the table. Expression: empty. Location: a small glass-walled meeting room with a long white table, a wall screen showing a blurry abstract slide, chairs, water glasses. Lighting: flat cool fluorescent light. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static, same framing. almost fully slid down the chair, only head and curls above the table. Expression: empty. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 4 seconds.
```
**Negativo:**
```
human hands, human fingers, human arms, human skin, human face, cartoon, 3D render, CGI look, plastic fur, anime, illustration, video game, wig, hair extension, visible wig edge, puppy, old dog, grey muzzle, deformed glasses, extra limbs, extra eyes, distorted logos, brand logos, readable text, watermark, oversaturated, heavy filter, exaggerated expression
```

### S4 (5s · Selfie (cámara frontal))

**Imagen (keyframe):**
```
vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame. a photorealistic young adult English bulldog with a stocky, broad-chested body and short sturdy legs, classic bulldog head with a flat pushed-in muzzle, heavy jowls, deep natural facial wrinkles on the forehead and muzzle, dark expressive eyes, realistic short fur texture, a naturally serious resting face, uniform warm caramel fawn fur with a slightly darker brown muzzle mask. A dense short afro of small tight defined curls growing naturally from the fur on the top of his head between the ears, about 4 cm tall, the curls are one shade darker than his fur and blend seamlessly into the skin with no wig edge. He wears black matte rectangular sunglasses with thick frames and a slight wraparound shape, opaque black lenses, sized to fit a bulldog head. He is wearing an oversized heather grey crewneck sweater over a white t-shirt collar, loose beige chino trousers, clean white leather low-top sneakers with no logos. Action: sits up straight, looks into the camera. Expression: deadpan revelation. Location: a small glass-walled meeting room with a long white table, a wall screen showing a blurry abstract slide, chairs, water glasses. Lighting: flat cool fluorescent light. he behaves like a laid-back 24-year-old Argentine guy, but keeps real bulldog anatomy: canine paws, no human hands, no fingers. Continuity: identical character design to the reference image: same face, same curls, same sunglasses; exactly the same outfit as the previous shot; same location and same lighting as the previous shot. Style: photorealistic, shot on a modern smartphone, natural light, natural skin and fur texture, subtle handheld imperfection, lifestyle social media content, true-to-life colors, no filters.
```
**Movimiento (image-to-video):**
```
static selfie, people blurred in background. sits up straight, looks into the camera. Expression: deadpan revelation. his mouth stays relaxed and closed, he is not talking. Realistic weight and bulldog anatomy, natural subtle motion, keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, no text. Duration about 5 seconds.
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

DIRECCIÓN DE ESTE VIDEO: Narración tipo bitácora ("minuto uno... minuto veinte...") cada vez más vacía.

LÍNEAS:
[S1] Minuto uno de la reunión. Buena onda, cuaderno, café.
[S2] Minuto veinte. Alguien dijo sinergia.
[S3] Minuto cuarenta y cinco. Estoy pensando en qué voy a cenar el jueves.
[S4] [más bajo] Conclusión de la reunión: hay que hacer otra reunión. [pausa] Me la agendaron a mí.
```

## 14. Subtítulos (preview de chunks; timing final sale de la voz real)

- **S1:** **Minuto** **uno** de la / reunión. Buena onda, / cuaderno, café.
- **S2:** Minuto veinte. / Alguien dijo **sinergia.**
- **S3:** Minuto cuarenta y cinco. / Estoy pensando en qué / voy a cenar el **jueves.**
- **S4:** Conclusión de la reunión: / hay que hacer **otra** / **reunión.** Me la agendaron / a mí.

## 15. Caption

Podía ser un mail. Podía ser un audio. Podía no ser.

Mandáselo al que agenda reuniones.

## 17. Hashtags

- **instagram:** #trabajo #oficina #reuniones #vidaadulta #humorargentino #godines
- **tiktok:** #trabajo #oficina #reuniones #humorargentino
- **youtube:** #trabajo #oficina #shorts

## 18. Portada

Frame de **S3** · texto: **“Una reunión que podía ser un mail”** · hundido en la silla

## 19. Requisitos de continuidad

- outfit office_casual
- misma sala
- la taza de café baja de nivel entre escenas
