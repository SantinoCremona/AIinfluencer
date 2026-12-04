# Higgsfield desde Claude Code (CLI oficial)

Estado verificado el 2026-12-04 con `@higgsfield/cli` v1.2.2. Es el backend por defecto del pipeline
(`config/settings.yaml → generation.backend: cli`). El backend viejo por SDK sigue disponible con `--backend sdk`.

## Qué quedó funcionando (probado)
| Pieza | Estado | Cómo se verifica |
|---|---|---|
| CLI instalado (`higgsfield`, alias `hf`) | funcionando | `python -m studio hf-status` |
| Login OAuth | funcionando (sesión de este contenedor) | `higgsfield account status` |
| Workspace "Private" (plan ultra) | seleccionado | `higgsfield workspace status` |
| Cotizaciones (`generate cost`) | funcionando, gratis | `python -m studio generate V00` |
| Uploads (`upload create`) | funcionando | se usan solos al pasar rutas locales |
| Referencias de Rulo por job id | funcionando en cotización | ver abajo |
| Skills oficiales en `.claude/skills/` | instaladas | `skills-lock.json` |
| Generación real (`generate create`) | **implementada, no probada**: 0 créditos | requiere `--approve` + saldo |

## Lo que falta / limitaciones
- **Créditos: 0.** El modo "ilimitado" del trial **no** funciona desde Claude Code (Higgsfield lo rechaza y el CLI no
  acepta `use_unlim`). Para generar desde acá hace falta saldo de créditos. Sin eso, la alternativa es generar en el
  chat de Higgsfield y bajar los archivos a `production/projects/<ID>/generated/`.
- **La sesión no sobrevive al contenedor.** Cada sesión nueva de Claude Code en la nube arranca sin login → correr
  `bash scripts/hf_login.sh` (2 minutos). El CLI tampoco está preinstalado: el script lo instala si falta.
- **Token del Element en prompts del CLI**: `<<<6c99d118-…>>>` está comprobado en generaciones hechas desde el chat de
  Higgsfield; vía CLI todavía no se probó con una generación real. Por las dudas, además del token se mandan las
  imágenes aprobadas como `image_references` (eso sí está soportado por el modelo).
- Telemetría (Sentry) bloqueada a propósito por la red; el pipeline exporta `HIGGSFIELD_TELEMETRY=0`.

## Login en el contenedor (no hay navegador acá)
```bash
bash scripts/hf_login.sh
```
1. El script muestra una URL de `clerk.higgsfield.ai`. Abrila en tu navegador e iniciá sesión.
2. El navegador termina en `http://localhost:8765/callback?code=...` con error de conexión: **es normal**.
3. Copiá esa URL completa y pegásela a Claude en el chat (o corré `bash scripts/hf_login.sh --callback '<URL>'`).
   Hacelo enseguida: el CLI espera pocos minutos y después hay que empezar de nuevo.
4. El script deja seleccionado el workspace "Private" y muestra plan y créditos.

La sesión se guarda en `~/.config/higgsfield/` (fuera del repo, nunca se commitea).

## Red del entorno (ya configurada en el entorno "AIinfluencer")
`clerk.higgsfield.ai`, `fnf-api-gw.higgsfield.ai`, `upload.higgsfield.ai`, `fnf.higgsfield.ai`, `higgsfield.ai`,
`api.higgsfield.ai`, `docs.higgsfield.ai`, `d8j0ntlcm91z4.cloudfront.net` (descarga de resultados).
Si aparece `403` del proxy al conectar, falta un host: no es un problema de la cuenta.

## Cómo produce el pipeline (línea aprobada V00 → `character/data/voice_line.yaml`)
```
1. voz      : seed_audio, timbre de referencia ebb82822, guion COMPLETO en una toma → se corta por escena
              → audio/voice/candidates/  →  HUMANO escucha y aprueba (approve-voice) → audio/voice/Sx.wav
2. keyframe : nano_banana_pro 2k 9:16 + Element + refs aprobadas  (o se reusa uno aprobado: `keyframe:` en el spec)
3. lip-sync : seedance_2_5 omni_reference 720p, generate_audio, start_image = keyframe,
              image_references = master, audio_references = Sx.wav, prompt con la plantilla de V00
   sin lipsync: seedance_2_5 omni_reference sin audio
```
Los prompts salen de `studio/prompts.py` (identity.yaml + escena). Las referencias aprobadas se leen de
`character/data/identity.yaml → higgsfield` (sólo lectura; no se tocan).

```bash
python -m studio hf-status                 # login, workspace, créditos (gratis)
python -m studio generate V00              # PLAN con cotización real (gratis, no envía nada)
python -m studio generate V08 --voice-only             # plan de la voz (gratis)
python -m studio generate V08 --voice-only --approve   # genera la voz (≈5 créditos) → candidates/
python -m studio approve-voice V08 --take 1            # HUMANO: después de escucharla
python -m studio generate V00 --images-only --approve   # sólo keyframes (GASTA créditos)
python -m studio generate V00 --approve    # keyframes + videos (GASTA créditos)
```
`--approve` sólo con OK explícito del usuario sobre el plan mostrado (CLAUDE.md). Además bloquea si: el guion no está
aprobado, falta la voz de una escena con lip-sync, no alcanza el saldo, se pasa el presupuesto o la escena ya tuvo 3 intentos.
Resultados: `production/projects/<ID>/generated/{images,video}/Sx_takeN.*` + fila en la tabla `generations`.

## Costos cotizados (reales, 2026-12-04, `generate cost`)
| Operación | Créditos |
|---|---|
| nano_banana_pro 2k (keyframe con 2 refs) | 2 |
| wan2_7 1080p lip-sync | 2.5 / s (10 s = 25, igual con o sin audio) |
| seedance_2_5 omni_reference 720p | 7 / s (8 s = 56, 10 s = 70) |
| intone (talking premium) 28 s | 210 (720p) · 480 (1080p) |
| speech2text 28 s | 0.05 |
| elevenlabs_v4 guion completo | ≈1.6 |

Un Reel de ~25 s con la línea aprobada (3 clips Seedance 720p de 8–10 s + voz): **≈190–210 créditos** (≈11 USD a 0.0556 USD/crédito,
valor de `config/budget.yaml`). La alternativa barata `talking_budget` (wan2_7) ronda 70–80 créditos, calidad sin probar.
V00 ya está producido por el usuario: ver `production/projects/V00_presentacion/RECETA.md`.

## Voz
El lip-sync necesita la voz aprobada en `production/projects/<ID>/audio/voice/S1.wav`, `S2.wav`…
Opciones: grabación propia (lo más auténtico), o TTS de Higgsfield (`elevenlabs_v4`, `seed_audio`) con casting de
`character/voice.md`. La voz se aprueba antes de gastar en video.

## Skills oficiales
`.claude/skills/higgsfield-*` vienen de `higgsfield-ai/skills`. Ojo: la skill `higgsfield-generate` dice que no hace
falta cotizar antes; **en este proyecto manda CLAUDE.md**: siempre plan + costo + OK del usuario antes de gastar.

## Diagnóstico rápido
| Síntoma | Causa | Arreglo |
|---|---|---|
| `Session expired` / `Not authenticated` | contenedor nuevo | `bash scripts/hf_login.sh` |
| `No workspace selected` | login nuevo | `higgsfield workspace set f0c3b07c-bcdd-4994-9607-68c06441a0a9` |
| `Failed to upload media bytes` | host de upload bloqueado | permitir `upload.higgsfield.ai` en el entorno |
| `Authorization timed out` | se pegó el callback tarde | repetir el login y pegar enseguida |
| `unlimited … not available` | trial ilimitado no aplica a Claude Code | comprar créditos o generar en el chat |
