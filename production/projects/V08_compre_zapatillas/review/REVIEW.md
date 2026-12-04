# Revisión — V08 Compré estas zapatillas y no sé por qué

- **Video:** `production/projects/V08_compre_zapatillas/exports/V08_v2.mp4`
- **Portada:** `production/projects/V08_compre_zapatillas/exports/V08_v2_cover.jpg`
- **Pilar / formato:** moda / compre_esto
- **Plataformas:** Instagram Reels · TikTok · YouTube Shorts (publicación manual asistida)

### Caption instagram
```
La planilla tenía colores y todo. Duró lo que dura un martes.

¿Cuánto les duró a ustedes la planilla de ahorro? 👇

#zapatillas #sneakers #ahorro #vidaadulta #humorargentino #outfit #streetwear #buenosaires
```

### Caption tiktok
```
La planilla tenía colores y todo. Duró lo que dura un martes.

¿Cuánto les duró a ustedes la planilla de ahorro? 👇

#zapatillas #ahorro #humorargentino #vidaadulta #sneakers
```

### Caption youtube
```
La planilla tenía colores y todo. Duró lo que dura un martes.

¿Cuánto les duró a ustedes la planilla de ahorro? 👇

#zapatillas #humor #shorts
```

### Decisión
```bash
python -m studio approve V08 --note "ok"
python -m studio reject V08 --note "motivo"
python -m studio changes V08 --note "qué cambiar"   # vuelve a edición
python -m studio changes V08 --regen S3 --note "rulos deformados"   # pide regenerar escena
```

---

# QC — V08 Compré estas zapatillas y no sé por qué

Archivo: `production/projects/V08_compre_zapatillas/exports/V08_v2.mp4`

## Automático

| Chequeo | Resultado | Detalle |
|---|---|---|
| Resolución 1080x1920 (9:16) | ✅ | 1080x1920 |
| Códec H.264 / yuv420p | ✅ | h264 yuv420p |
| FPS 30 | ✅ | 30.00 |
| Duración 10–60 s | ✅ | 27.6s |
| Pista de audio AAC | ✅ | aac |
| Voz real | ⚠️ | voz PLACEHOLDER (silencio) — falta generar la voz aprobada |
| Escenas con material generado | ⚠️ | 0 video · 0 imagen · 6 animatic |
| Hook en el primer segmento | ✅ | No tendría que haber comprado esto. |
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
