# Revisión — V00 Vamos a ver qué onda esto de las redes

- **Video:** `production/projects/V00_presentacion/exports/V00_final_usuario_v1.mp4`

- **Pilar / formato:** humor / confesiones
- **Plataformas:** Instagram Reels · TikTok · YouTube Shorts (publicación manual asistida)

### Caption instagram
```
Arranco con esto de las redes. Si pega, renuncio. Si no pega... mañana a las 7 estoy en la oficina igual.

Seguime y vemos hasta dónde llega esto 👇

#presentacion #humorargentino #buenosaires #vidaadulta #laburo #mate #contenidoargentino #reels
```

### Caption tiktok
```
Arranco con esto de las redes. Si pega, renuncio. Si no pega... mañana a las 7 estoy en la oficina igual.

Seguime y vemos hasta dónde llega esto 👇

#humorargentino #vidaadulta #laburo #buenosaires
```

### Caption youtube
```
Arranco con esto de las redes. Si pega, renuncio. Si no pega... mañana a las 7 estoy en la oficina igual.

Seguime y vemos hasta dónde llega esto 👇

#humor #argentina #shorts
```

### Decisión
```bash
python -m studio approve V00 --note "ok"
python -m studio reject V00 --note "motivo"
python -m studio changes V00 --note "qué cambiar"   # vuelve a edición
python -m studio changes V00 --regen S3 --note "rulos deformados"   # pide regenerar escena
```

---

# QC — V00 Vamos a ver qué onda esto de las redes

Archivo: `production/projects/V00_presentacion/exports/V00_final_usuario_v1.mp4`

## Automático

| Chequeo | Resultado | Detalle |
|---|---|---|
| Resolución 1080x1920 (9:16) | ✅ | 1080x1920 |
| Códec H.264 / yuv420p | ✅ | h264 yuv420p |
| FPS 30 | ✅ | 30.00 |
| Duración 10–60 s | ✅ | 24.7s |
| Pista de audio AAC | ✅ | aac |
| Loudness ≈ -14 LUFS | ✅ | -14.5 LUFS |
| Hook en el primer segmento | ✅ | Bueno, vamos a ver qué onda esto de las redes. |
| Spec válido (reglas de personaje/continuidad) | ✅ | ok |

## Humano (marcar antes de pedir aprobación)

**Identidad**
- [ ] ¿Es el mismo bulldog que la referencia maestra?
- [ ] ¿Conserva los rulos (altura, densidad, color)?
- [ ] ¿Conserva las gafas (modelo y tamaño)?
- [ ] ¿Patas de perro, cero manos/dedos humanos?
- [ ] ¿Se ve realista (no 3D/cartoon)?
- [ ] ¿La ropa tiene sentido y es continua entre escenas?

**Video**
- [ ] ¿Sin artefactos ni morphing?
- [ ] ¿Movimiento natural?
- [ ] ¿Cámara coherente con el tipo de plano?
- [ ] ¿Continuidad entre escenas (luz, objetos, ropa)?
- [ ] ¿Sin objetos deformados ni texto ilegible en escena?

**Audio**
- [ ] ¿Voz consistente con la voz aprobada?
- [ ] ¿Suena argentina y natural?
- [ ] ¿Tono medio-grave, canchero?
- [ ] ¿Pausas naturales?
- [ ] ¿Se entiende todo?
- [ ] ¿La música no tapa la voz?

**Contenido**
- [ ] ¿El hook funciona en 1–2 s?
- [ ] ¿Es entretenido?
- [ ] ¿Coherente con el personaje?
- [ ] ¿Suena a persona real (no a IA/copy)?
- [ ] ¿Sin relleno? ¿Duración justa?

**Redes**
- [ ] ¿Caption y hashtags revisados?
- [ ] ¿Portada legible?
- [ ] ¿Derechos de música/assets en regla?
- [ ] ¿Etiqueta de contenido IA prevista en cada plataforma?

**Resultado automático:** OK técnico
