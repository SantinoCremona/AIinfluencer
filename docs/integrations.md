# Integraciones y auditoría del entorno

> Auditoría hecha el 2026-12-03 en el entorno de Claude Code en la nube (contenedor efímero) donde se construyó el proyecto.
> Re-verificar en tu máquina / próximo entorno: `python -m studio budget` y `python -m unittest discover -s tests`.

## ACTUALIZACIÓN 2026-12-04 — CLI oficial de Higgsfield (backend por defecto)
Detalle completo: **`docs/higgsfield_cli.md`**.
- ✅ `@higgsfield/cli` v1.2.2 instalado, login OAuth hecho, workspace "Private" (ultra) seleccionado.
- ✅ Cotizaciones reales gratis (`python -m studio generate <ID>`), uploads, referencias aprobadas por job id.
- ✅ Skills oficiales en `.claude/skills/` (CLAUDE.md manda sobre la skill en cuanto a cotizar antes de gastar).
- ✅ Hosts agregados al entorno: clerk / fnf-api-gw / fnf / upload / higgsfield.ai.
- 🟡 Generación real (`--approve`) implementada pero **no probada**: saldo 0 créditos; el ilimitado del trial no aplica a Claude Code.
- ⚠ La sesión del CLI se pierde con cada contenedor nuevo → `bash scripts/hf_login.sh`.

## ACTUALIZACIÓN 2026-12-03 (sesión 2)
- **Higgsfield conectado como conector MCP** (lo opera Claude directamente: modelos, cotizaciones, generación, Elements, lip-sync).
  Es la ruta principal. La API directa por SDK sigue implementada en `studio/higgsfield.py` para automatización futura.
- Entorno cloud personal **"AIinfluencer"** creado con acceso a `d8j0ntlcm91z4.cloudfront.net` (CDN de resultados),
  `api.higgsfield.ai` y `docs.higgsfield.ai`. Ya se pueden descargar resultados al proyecto.
- Plan Higgsfield: **free, 10 créditos** (0 restantes: 4 maestras + 6 turnaround). GPT Image 2.6 requiere plan Basic+.
- Modelos y costos verificados → `config/settings.yaml` (generation) y `config/budget.yaml`.
- GitHub conectado: push funcionando.
- **Trial Ultra 3 días activado por el usuario (2026-12-03, vence 2026-12-06 21:11 UTC; renovación automática ACTIVA → cobra 99 USD si no se cancela).**
  Verificado: Higgsfield **rechaza las generaciones ilimitadas desde Claude Code** ("disponibles en Claude chat, Claude Cowork, ChatGPT").
  Flujo: producir desde Claude chat con `production/projects/<ID>/CLAUDE_CHAT_PACKAGE.md` → pegar job IDs acá → descarga, edición, QC.

## Resumen de estado (auditoría inicial)
| Componente | Estado | Detalle |
|---|---|---|
| Python 3.13, PyYAML, Pillow, requests | ✅ Funcionando | Base del pipeline |
| FFmpeg 6.1 (libass, loudnorm, sidechaincompress, zoompan, xfade) | ✅ Funcionando | Edición, subtítulos, audio |
| Fuentes Inter (Black/ExtraBold/Bold/SemiBold) | ✅ Instaladas | Plantilla de subtítulos y portadas |
| SQLite | ✅ Funcionando | `database/studio.db` |
| Node 22 | ✅ Disponible | Sólo para pruebas e2e del dashboard (Playwright); el dashboard no lo necesita |
| **Higgsfield API** | ⛔ Pendiente de conexión | Host `api.higgsfield.ai` bloqueado por la política de red del contenedor (403 del proxy) y sin credenciales. Integración **implementada y testeada en dry-run**, nunca ejecutada contra la API |
| Docs de Higgsfield (`docs.higgsfield.ai`) | ⛔ Bloqueadas | No se pudieron leer IDs de modelos ni argumentos |
| Conectores MCP (Higgsfield, voz) | ❌ Ninguno instalado | ElevenLabs aparece en el directorio de conectores pero es para agentes de voz, no TTS de producción |
| TTS / voz | ❌ No disponible | Ni local (espeak, etc.) ni API. Cliente ElevenLabs implementado, **no probado** |
| ASR (whisper) | ❌ No instalado | No hace falta: el timing de subtítulos sale de la voz generada por escena |
| APIs de Instagram / TikTok / YouTube | ❌ No conectadas | Hosts bloqueados; además requieren apps y revisiones de cada plataforma |

## Higgsfield — lo verificado
Fuente: paquete oficial `higgsfield-client` v0.2.0 (PyPI, Apache-2.0), leído sin ejecutar.
- `higgsfield_client.subscribe(model_id, arguments={...})` → envía y espera el resultado (dict).
- `submit(...)` + `poll_request_status()` / `status` / `result` / `cancel` por `request_id`; soporta `webhook_url`.
- `upload_file(path) -> url` y `upload_image(PIL.Image) -> url` para referencias.
- Auth: `HF_KEY="api-key:api-secret"` o `HF_API_KEY` + `HF_API_SECRET`. Credenciales en https://cloud.higgsfield.ai
- Base URL: `https://api.higgsfield.ai`.
- Ejemplo oficial: modelo `bytedance/seedream/v4/text-to-image`, args `prompt`, `resolution`, `aspect_ratio`; resultado `result['images'][0]['url']`.
- Visto en un snippet de búsqueda de la doc oficial: `higgsfield-ai/soul/v2/standard` (Soul, su modelo foto-realista).
- El SDK también trae un módulo `agents` (sesiones de agente) — sin explorar.

## Higgsfield — lo que falta verificar (antes de la primera generación)
1. ID exacto del modelo de **imagen con referencia de personaje** (Soul / Soul ID / Seedream edit) y nombre del argumento de la referencia → `config/settings.yaml: generation.image_model`, `reference_image_arg`, `reference_is_list`.
2. ID del modelo **image-to-video** (y su argumento de imagen, `duration`, `resolution`) → `generation.video_model`, `video_image_arg`, `video_args`.
3. Si la API ofrece **lip-sync** / talking avatar → `generation.lipsync_model`.
4. Créditos por operación y valor del crédito en tu plan → `config/budget.yaml`.
5. Si existe entrenamiento de personaje consistente (tipo "Soul ID") por API — sería la mejor herramienta para la consistencia.

## Cómo habilitarlo
1. Crear API key/secret en Higgsfield Cloud. Copiar `.env.example` → `.env` y completar (nunca commitear `.env`).
2. Si trabajás desde este entorno en la nube: hay que permitir `api.higgsfield.ai` (y `docs.higgsfield.ai` para leer la doc)
   en la configuración de red del entorno. Desde tu computadora local no hace falta.
3. `pip install -r requirements.txt` (incluye `higgsfield-client`).
4. Completar los 5 puntos de arriba en `config/`.
5. Primera prueba: `python -m studio generate V08 --scenes S1 --images-only` (dry-run) → revisar → `--approve`.

## Voz
Opciones en `character/voice.md`. Implementado: proveedor `placeholder` (timing), `manual` (archivos por escena en
`production/projects/<ID>/audio/voice/S1.wav`…) y `elevenlabs` (no probado; requiere `ELEVENLABS_API_KEY` y `voice_id`).
El proveedor `manual` permite usar CUALQUIER herramienta (incluida la voz de Higgsfield si existe, o un actor real) sin código nuevo.

## Publicación (ver `config/platforms.yaml`)
Inicio recomendado: **publicación manual asistida** (el sistema arma video + portada + caption + hashtags por plataforma;
vos subís desde la app y registrás la URL con `python -m studio published`). Las APIs oficiales requieren:
- Instagram: cuenta profesional + app de Meta con `instagram_content_publish` (App Review).
- TikTok: Content Posting API; Direct Post requiere auditoría (sin ella, privado). Modo Upload = borradores.
- YouTube: Data API v3 `videos.insert` con OAuth; cuota diaria; proyectos no verificados pueden quedar en privado.
Todo esto se re-verifica en la doc oficial al conectar.

## Políticas (etiquetado IA y publicidad)
- Etiquetar contenido realista generado con IA en las 3 plataformas (TikTok y Meta lo exigen; YouTube pide declarar contenido sintético realista).
- Publicidad: usar las herramientas de contenido de marca de cada plataforma + #publi.

## Tendencias
No hay acceso a TikTok/Instagram desde el entorno. La investigación de tendencias queda **manual-asistida**: cargar observaciones en
`content/ideas/trends.md` (fuente, fecha, contexto, caducidad). Claude puede usar búsqueda web cuando esté disponible, sin afirmar
viralidad sin evidencia.

## Dashboard (2026-12-04)
| Integración | Estado | Nota |
|---|---|---|
| Dashboard local (`python -m studio dashboard`) | ✅ Funcionando | Probado e2e con Playwright sobre copia de la base |
| API de Claude para ideas (`anthropic` + credencial) | ⏳ No configurada en este entorno | Sin ella, los pedidos van a cola y los resuelve Claude Code |
| Generación con créditos desde el dashboard | 🟡 Implementada | Exige guion aprobado + confirmar créditos exactos; sin saldo no se ejecutó |
| Higgsfield MCP | ℹ️ Sólo en el chat | El dashboard usa la CLI |
