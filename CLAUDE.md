# CLAUDE.md — instrucciones permanentes del proyecto

Proyecto: **Creator Studio** — fábrica de contenido de un influencer virtual: bulldog inglés con rulos afro y gafas negras,
personalidad de pibe argentino de 24 años de Zona Norte. Nombre: **Rulo** (aprobado). Variante visual A; imagen maestra **aprobada** (rulos marrón chocolate), Element Higgsfield `char_rulo`. Estilo de ropa: surfer/skater oversize.

## Rol de Claude
Socio técnico + director creativo. Ejecutar, no sólo recomendar. Decisiones no críticas: tomarlas y documentarlas.
Responder en español rioplatense neutro-profesional. Distinguir siempre: planificado / implementado / probado / funcionando /
pendiente de conexión / requiere aprobación.

## Antes de trabajar, leer
1. `docs/roadmap.md` — en qué fase estamos y qué sigue.
2. `character/character_rules.md` — reglas no negociables.
3. `character/continuity.md` — hechos ya publicados (no contradecir).
4. `analytics/LEARNINGS.md` — qué aprendimos (usar en ideación).
5. `analytics/PREFERENCES.md` — preferencias aprendidas de las decisiones del usuario (leer SIEMPRE antes de proponer ideas;
   tendencias, no prohibiciones).

## Reglas duras
- **Nunca publicar** sin aprobación humana registrada (`python -m studio approve`). No hay auto-publish.
- **Nunca gastar créditos** sin mostrar el plan (`python -m studio generate <ID>` = dry-run) y sin `--approve` explícito del usuario.
- **Habla rioplatense** (porteño, voseo, ritmo de audio de WhatsApp, marcadores dosificados): reglas en `character/voice.md`, léxico en `character/data/voice.yaml`. Todo guion, caption, CTA y respuesta pasa `python -m studio voice-check` (los errores bloquean sync/prompts).
- No cambiar identidad visual/voz/nombre sin aprobación. `character/data/identity.yaml` es la fuente de verdad visual.
- No inventar: precios, métricas, IDs de modelos, tendencias, resultados deportivos, reseñas, colaboraciones.
- No tratar una imagen generada como referencia oficial hasta que el usuario la apruebe (→ `assets/character_references/approved/`).
- Credenciales sólo en `.env` (gitignored). Nunca en código, logs ni commits.
- Nunca sobrescribir exports/specs: el pipeline versiona (`_vN`, `spec_versions/`).
- Media pesada (mp4/wav/png generados) no va a git (ver `.gitignore`).

## Mapa
- `character/` biblia del personaje (md para humanos, `data/*.yaml` para el código)
- `strategy/` marca, audiencia, pilares, formatos, lanzamiento, crecimiento
- `content/videos/V*.yaml` specs de video (fuente de verdad de cada pieza) → `content/prompts/` (generado)
- `studio/` código del pipeline (CLI: `python -m studio -h`)
- `production/projects/<ID>_<slug>/` todo lo de una pieza (spec_versions, storyboard, generated, audio, subtitles, edit, exports, qc, review, publish)
- `config/` settings, budget, workflow (estados), platforms
- `analytics/` métricas, reportes, experimentos, LEARNINGS.md
- `docs/` arquitectura, setup, integraciones, costos, roadmap, MVP

## Flujo de una pieza
```
python -m studio sync                 # valida specs → DB
python -m studio prompts V08          # paquete de producción (estado: script_pending)
python -m studio approve-script V08   # HUMANO
python -m studio generate V08         # plan + costo (dry-run)
python -m studio generate V08 --approve   # sólo con OK del usuario
python -m studio edit V08 --qc        # montaje + QC + REVIEW.md
python -m studio approve V08          # HUMANO
python -m studio publish-prep V08     # paquetes de publicación manual
```

## Dashboard (`python -m studio dashboard` → http://127.0.0.1:8787) — ver `docs/dashboard.md`
- «resolvé los pedidos de ideas del dashboard»: `idea-requests --full` → escribir ideas (JSON) → `idea-add archivo --request N`.
- «resolvé las tareas de producción del dashboard»: `tasks` → escribir `content/videos/Vxx_*.yaml` → `sync` → `task-done N --video Vxx`.
- Feedback de videos del usuario: registrarlo con `feedback` y leerlo (Aprendizaje) antes de producir.
- Decisiones del usuario tomadas en el chat: registrarlas (`idea-decide`, `approve-script`, `approve`) para que el dashboard las refleje.

## Al terminar cada sesión
Actualizar `docs/roadmap.md` (estado), `character/continuity.md` (si se publicó algo), `analytics/LEARNINGS.md` (si hubo análisis).
Correr `python -m unittest discover -s tests`.
