# V00 — Receta de producción (hecha por el usuario en el chat de Higgsfield, 2026-12-04)

Estado: **APROBADO por el usuario (2026-12-04, "sí, v0 queda así")** · QC técnico ✓ · **no publicado**.
Archivo: `exports/V00_final_usuario_v1.mp4` (24,7 s, 1080×1920, 30 fps, −14,5 LUFS). Media fuera de git.

## Guion final (tal cual se dice)
> Bueno, vamos a ver qué onda esto de las redes. La idea es ver si me pego, empezar a ganar guita y poder dejar de laburar.
> Porque, sinceramente, levantarme temprano todos los días ya me tiene bastante hinchado los huevos. Así que nada,
> voy a ir mostrando un poco de mi vida, a ver qué pasa. Síganme y acompáñenme en esta aventura.
> Ojalá salga bien, porque renunciar todavía no puedo. Chau.

## Insumos (job IDs de Higgsfield)
| Pieza | ID | Notas |
|---|---|---|
| Keyframe (selfie en el sillón, micrófono corbatero) | `885bb1a3-09d5-492f-8c4f-1eb41ccfade0` | arranque de los 3 clips · `generated/images/keyframe_sofa_885bb1a3.png` |
| Master de identidad | `191e3ae6-8765-47c7-87ec-fc234c0eb699` | `image_references` en los 3 clips |
| Timbre de voz | `ebb82822-5c88-4d93-b97b-be4aceeb2702` | audio subido por el usuario |
| Toma de voz completa (probable) | `540d45d7-84be-408f-8f15-4ee020f80ddd` | seed_audio, speech_rate 8, 25,0 s · `audio/voice/master_540d45d7.wav` |
| Toma descartada | `65bc6f3f-4ac7-4cdb-867f-a1480e79ccc3` | speech_rate 12, 15,7 s (apurada) |

## Corte (verificado por correlación de audio contra el video final)
| Escena | Clip Seedance 2.5 | Voz (@Audio1) | Duración | Usado | En el final |
|---|---|---|---|---|---|
| S1 | `04b8f870-2c2c-4661-a375-6398c057c46b` | `07cf7005…` | 8 s | 0,35–7,75 s | 0,0–7,4 s |
| S2 | `4f47d3c1-9c9c-43be-87fd-7430be75bbee` | `1df4d59c…` | 8 s | completo | 7,4–15,4 s |
| S3 | `db822699-f0d1-459c-91d8-295f85d6fe49` | `d1835864…` | 10 s | 0–9,2 s | 15,4–24,7 s |

Costo equivalente con créditos (cotización CLI 2026-12-04): 3 clips 720p (8+8+10 s) = 182 créditos + voz ≈ 5 créditos.
Con el trial se hizo en ilimitado desde el chat.

## Pendientes antes de publicar
- [x] Aprobación final registrada en el workflow (2026-12-04).
- [x] Locación `rulo_living` actualizada al living de día de V00 (OK del usuario 2026-12-04); escenas de noche usan `lighting: night`.
- [ ] Publicación manual: `python -m studio publish-prep V00` arma los paquetes; publicar lo hace el usuario a mano.
- [ ] Después de publicar: `python -m studio published V00 --platform instagram --url ...` y cargar hechos en `character/continuity.md`.
- [ ] Música: el corte no tiene música (ok para el tono de historia).
