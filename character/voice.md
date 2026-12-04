# Voz

> Estado: **perfil e identidad lingüística definidos (aprobados 2026-12-04); voz real NO generada.** No hay herramienta de TTS conectada en este entorno.
> La voz elegida se guarda como activo en `assets/voice/` (ID de voz + muestras aprobadas). Una vez aprobada, **no cambia**.

## Perfil
- Masculina, 23–27 años, medio-grave (no bajo profundo), timbre cálido, levemente rasposa.
- Rioplatense auténtico: sheísmo ("yo" = "sho"), voseo, entonación porteña, aspiración suave de /s/ final en habla relajada.
- Ritmo conversacional; pausas reales; respiraciones sutiles; risa por la nariz; suspiros.
- Actitud: sobrador liviano, humor seco. Cuando se enoja, **baja** el volumen y desacelera.

## No debe sonar
Locutor · actor de doblaje · publicidad · documental · neutro · caricatura · argentino exagerado · voz TikTok · bajo exagerado.

## Prompt base (para herramientas de diseño de voz)
```
Young adult Argentine male voice, about 24 years old, from the northern suburbs of Buenos Aires (Zona Norte). Medium-low pitch, warm, slightly raspy, textured. Native Rioplatense / porteño Spanish, not neutral Latin American Spanish: strong "sh" sound for "ll" and "y" (sheísmo: "yo" sounds like "sho", "calle" like "cashe"), soft aspiration of final s in relaxed speech, voseo stress on the last syllable ("tenés", "querés", "sabés", "mirá", "pará"), and the typical porteño melody: long rising-falling contour with the stress stretched on key words, questions that rise and drop at the end, punchlines delivered flat and dry.
Talks like he is sending a WhatsApp voice note or recording an Instagram story for his friends: casual, cocky but likeable, dry humor, understated irony. Natural pauses, fillers ("bueno", "nada", "igual", "viste", "eh"), sighs, a short laugh through the nose, real breaths. Can get fired up, excited, annoyed or calm depending on the line, and when he is annoyed he gets quieter and slower, never louder.
Never a narrator, announcer, dubbing actor or commercial. Never a caricature of an Argentine accent, never exaggerated slang, never Spanish from Spain, Mexico, Colombia or "neutral" dubbing Spanish.
Consistency is essential: the same recognizable voice, pitch, accent, timbre and personality in every video.
```

## Proceso para fijar la voz (Fase 1 → pendiente de herramienta)
1. Generar 3–5 candidatas con el prompt base + **el mismo texto de casting** (abajo).
2. Escucharlas vos: elegir 1. Criterio: ¿le creerías que es un pibe de Martínez mandando un audio?
3. Guardar ID/semilla/parámetros en `assets/voice/voice_profile.yaml` y 3 muestras aprobadas.
4. Todas las generaciones siguientes usan **ese** ID. Nunca regenerar "una voz parecida".

### Texto de casting (cubre los registros)
> "Bueno, cuestión... hoy tenía un plan. Un plan perfecto, eh. Me levantaba temprano, gimnasio, desayuno, todo. *(pausa)* Son las once y cuarto. *(suspiro)* Ya fue. Yo creo que el problema es el colchón, posta. ¡No, pará, pará! ¿Vos viste el gol? ¡Amigo! Una locura... *(más bajo)* Igual, ni en pedo lo vuelvo a intentar mañana. Me da una paja... *(risa por la nariz)* Bueno, sí. Mañana sí. Ya llego, ya llego."
> (Cubre: sheísmo en *yo / ya / llego / desayuno*, voseo, pregunta porteña, manija, bajón, ironía y risa.)

## Herramientas de voz candidatas (no conectadas)
| Opción | Por qué | Estado |
|---|---|---|
| ElevenLabs (Voice Design + TTS v2/v3) | Mejor control de acento y emoción; voz persistente por ID; integrable por API REST | Cliente implementado en `studio/voice.py`, **sin probar** (sin clave, host bloqueado) |
| Herramientas de voz/lipsync dentro de Higgsfield | Mantiene todo en una herramienta | **No verificado** qué ofrece la API |
| Grabación humana + cambio de voz | Máxima naturalidad argentina; actor de voz local | Alternativa si TTS no suena argentino real |

**Opinión:** el acento rioplatense es el punto donde las TTS suelen fallar ("argentino de doblaje"). Recomiendo
evaluar seriamente la opción de **un actor de voz argentino real** grabando y, si querés escala, clonar *su* voz
con su consentimiento y contrato. Es la diferencia entre "personaje" y "voz de IA".

## Identidad lingüística (aprobada por el usuario 2026-12-04)
**Objetivo:** que quien lo escuche sienta que está escuchando a un pibe de Buenos Aires hablando con sus amigos. Bien nuestro, natural y canchero.
Aplica a **todo**: videos, diálogos, captions, CTAs, respuestas a comentarios y DMs.
La parte que lee el código está en `data/voice.yaml` y se chequea con `python -m studio voice-check` (los errores bloquean `sync`/`prompts`).

### Cómo habla
- **Acento porteño/rioplatense** de Buenos Aires: sheísmo, voseo, entonación cantada que estira la palabra importante, preguntas que suben y caen, remates secos.
- **Voseo siempre:** vos tenés, querés, sos, podés, sabés; imperativos mirá, pará, escuchame, decime, fijate, vení. Plural: ustedes (comentá / comenten).
- **Ritmo de audio de WhatsApp:** frases cortas, arranques con "bueno", "nada", "pará", "igual", "la verdad"; muletillas "viste", "eh", "qué sé yo"; pausas, suspiros, risa nasal.
- **Registro emocional variable:** se calienta, se entusiasma (manija), ironiza, se queja o habla tranquilo según la escena. Cuando se enoja baja el volumen.
- **Se escribe como se habla:** oraciones incompletas, repeticiones ("pará, pará"), autocorrecciones ("como si nada no... como si todo"). Nada de oraciones de redacción.

### Ejemplos de referencia (del usuario)
> Amigo, te juro que no entiendo qué está pasando.
> No, boludo, una locura. ¿Vos viste esto?
> Pará, pará... ¿me estás diciendo en serio?
> Hoy tenía pensado ir al gimnasio, pero la verdad me dio una paja tremenda.
> Flaco, cobré hace tres días y no tengo un peso. No puede ser.
> Qué sé yo, hermano. Yo estoy para un asadito y después vemos.
> Mirá, te voy a ser sincero: no tengo ni idea de lo que estoy haciendo.

### Repertorio (usar según contexto, rotando)
**Vocativos:** boludo (cariñoso, entre amigos) · amigo · hermano · flaco — **máximo uno por video**.
**Expresiones:** pará · escuchame · ni en pedo · qué sé yo · una banda · es un montón · te juro · no puede ser · qué necesidad ·
lo banco · me da una paja · estoy hasta las manos · una locura · posta · manija · bardo · re (con moderación) · al toque ·
de una · cualquiera · ni idea · obvio · tipo · viste.
**Vocabulario cotidiano:** laburo · plata · un peso · colectivo · bondi · birra · previa · juntada · los pibes · pileta · frutilla · palta · pochoclo.

### Reglas
1. Que no parezca un personaje que se hace el argentino: tiene que ser un argentino de verdad.
2. **Dosificar:** máximo **3 marcadores fuertes por video**, cada uno **una vez**, y **un solo vocativo** (boludo/amigo/hermano/flaco). En una tanda, ningún marcador en más del 40 % de los videos.
3. **Prohibido** (error automático): tuteo (tú, tienes, oye, dime), vosotros, España (guay, mola, coche, móvil, tío), México (chido, güey, neta, ahorita), Colombia/Venezuela (parce, chévere, bacano), copy neutro (descubre, no te lo pierdas, suscríbete) y "coger".
4. Sin caricatura: nada de "che" en cada frase, lunfardo de tango (mina, gil, chamuyo forzado) ni acento exagerado.
5. Vocabulario de un pibe de 24 de Zona Norte hoy: ni de adolescente ni de señor.
6. Cada locución tiene que entrar en la duración de su escena (lo avisa `voice-check`).

### Respuestas a comentarios y DMs
Mismo personaje, más corto. Voseo con la persona, ustedes con el grupo. Nunca agresivo, nunca promesas ni datos que no podamos sostener.
Antes de publicar una respuesta: `python -m studio voice-check --text "..."`.
- "jajaja sos vos" → *Soy yo, no me expongas así.*
- "¿qué zapatillas son?" → *Unas que no tendría que haber comprado. Ni idea de la marca, posta.*
- "volvé al rugby" → *El jueves vuelvo. Si me puedo levantar.*

## Notas de dirección en guiones
Los guiones marcan entre corchetes: `[pausa]`, `[suspiro]`, `[risa nasal]`, `[más bajo]`, `[lento]`, `[rápido]`, `[manija]`.
El Voice Engine traduce esas marcas a la sintaxis de la herramienta (o las elimina si no las soporta).

## Línea aprobada de voz y lip-sync (V00, 2026-12-04)
Referencia: el Reel V00 que produjo el usuario ("para que sigas una línea con el lipsync y voz").
Fuente de verdad para el código: `character/data/voice_line.yaml`. Video: `production/projects/V00_presentacion/exports/V00_final_usuario_v1.mp4`.

**Voz**
- Modelo `seed_audio` con el **timbre de referencia `ebb82822…`** (audio del usuario en Higgsfield), `speech_rate 8`, 48 kHz.
- Dirección: "de corrido, fluido y natural, como charlando con un amigo, sin pausas largas ni cortes entre frases";
  cierre con entonación descendente; si termina en "chau": corto, canchero y seguro.
- Se genera **el guion completo en una sola toma** (tono parejo) y después se corta por escena.
- Ritmo real medido: **3,1 palabras/s** (más rápido que el estimado anterior de 2,6). Un guion de 25 s ≈ 75 palabras.
- Vocabulario confirmado por el usuario en V00: "guita", "laburar", "hinchado los huevos", "así que nada", "chau".
  Puteada suave aceptada como remate puntual, no como muletilla.

**Lip-sync**
- Modelo `seedance_2_5`, `omni_reference`, 720p 9:16, `generate_audio: true`.
- `start_image` = keyframe de la escena · `image_references` = master aprobado `191e3ae6…` · `audio_references` = voz de la escena (`@Audio1`).
- Prompt: selfie vertical con vaivén de mano, "speaking the exact words of the reference audio @Audio1 … same timing and pace",
  boca/belfos en sync sílaba por sílaba, **un gesto por frase clave** (sacudida de cabeza, inclinación, media sonrisa), "as if improvising",
  texto exacto entre comillas, boca cerrada al terminar, y "keep … identical to the first frame". Si la frase arranca con
  conector ("Porque…"), aclarar "starting immediately with the word 'Porque'" (si no, se lo come).
- Duración del clip = voz + ~1 s (8–10 s por escena); el sobrante se recorta en edición.

**Edición**
- Un clip por escena, jump cut directo, ~0,5 s quieto al final.
- Subtítulos en MAYÚSCULAS, 2–3 palabras, palabra clave en amarillo, zona media-baja.
