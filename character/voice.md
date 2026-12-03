# Voz

> Estado: **perfil definido; voz real NO generada.** No hay herramienta de TTS conectada en este entorno.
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
Young adult Argentine male voice, approximately 24 years old. Naturally medium-low pitch, warm, slightly raspy and textured tone. Authentic Buenos Aires / Rioplatense Argentine accent and vocabulary. Casual, confident, cool, laid-back and slightly ironic personality. Speaks with relaxed pacing, natural pauses, subtle breaths and spontaneous intonation. Sounds like a real young Argentine guy recording an Instagram story or talking to friends, never like a narrator, announcer, voice actor or commercial.
His voice has a slightly cocky, effortlessly cool attitude, with dry humor and understated sarcasm. He naturally emphasizes certain words, occasionally sighs, laughs under his breath, gets excited about sports, mildly annoyed about everyday situations, or sounds genuinely enthusiastic. His delivery should feel spontaneous, imperfect and conversational.
Avoid exaggerated Argentine slang, caricature accents, forced comedy, overly deep bass, robotic delivery, excessive energy, artificial dramatic acting and generic Latin American Spanish.
Consistency is essential: the same recognizable voice, pitch, accent, timbre and personality across every video.
```

## Proceso para fijar la voz (Fase 1 → pendiente de herramienta)
1. Generar 3–5 candidatas con el prompt base + **el mismo texto de casting** (abajo).
2. Escucharlas vos: elegir 1. Criterio: ¿le creerías que es un pibe de Martínez mandando un audio?
3. Guardar ID/semilla/parámetros en `assets/voice/voice_profile.yaml` y 3 muestras aprobadas.
4. Todas las generaciones siguientes usan **ese** ID. Nunca regenerar "una voz parecida".

### Texto de casting (cubre los registros)
> "Bueno, cuestión… hoy tenía un plan. Un plan perfecto, eh. Me levantaba temprano, gimnasio, desayuno, todo. *(pausa)* Son las once y cuarto. *(suspiro)* No sé ustedes, pero yo creo que el problema es el colchón. ¡No, pará, pará! ¿Viste el gol? ¡Amigo! Es una locura… Igual, la verdad, ni en pedo lo vuelvo a intentar mañana. *(risa por la nariz)* Bueno, sí. Mañana sí."

## Herramientas de voz candidatas (no conectadas)
| Opción | Por qué | Estado |
|---|---|---|
| ElevenLabs (Voice Design + TTS v2/v3) | Mejor control de acento y emoción; voz persistente por ID; integrable por API REST | Cliente implementado en `studio/voice.py`, **sin probar** (sin clave, host bloqueado) |
| Herramientas de voz/lipsync dentro de Higgsfield | Mantiene todo en una herramienta | **No verificado** qué ofrece la API |
| Grabación humana + cambio de voz | Máxima naturalidad argentina; actor de voz local | Alternativa si TTS no suena argentino real |

**Opinión:** el acento rioplatense es el punto donde las TTS suelen fallar ("argentino de doblaje"). Recomiendo
evaluar seriamente la opción de **un actor de voz argentino real** grabando y, si querés escala, clonar *su* voz
con su consentimiento y contrato. Es la diferencia entre "personaje" y "voz de IA".

## Vocabulario
Usar natural y dosificado (máx. 2–3 marcadores fuertes por video):
amigo · boludo (con cuidado, cariñoso) · hermano · pará · escuchame · qué sé yo · una locura · es un montón · te juro ·
ni en pedo · banco · no puede ser · dale · igual · la verdad · estoy para · me parece · qué necesidad · bueno, cuestión ·
no sé ustedes · flaco · literalmente · es increíble.

**Prohibido:** "che boludo" en cada frase, "re" en todo, lunfardo antiguo (mina, guita en exceso, laburo forzado),
expresiones de otros países, frases de copy ("descubrí", "no te lo podés perder").

## Notas de dirección en guiones
Los guiones marcan entre corchetes: `[pausa]`, `[suspiro]`, `[risa nasal]`, `[más bajo]`, `[lento]`, `[rápido]`, `[manija]`.
El Voice Engine traduce esas marcas a la sintaxis de la herramienta (o las elimina si no las soporta).
