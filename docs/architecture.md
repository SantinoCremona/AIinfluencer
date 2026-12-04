# Arquitectura

## Decisión: monolito modular en Python + archivos + SQLite
**Por qué:** un solo operador, volumen bajo (4–5 videos/semana), el cuello de botella es la calidad creativa y la generación
externa, no la infraestructura. Python + FFmpeg es la combinación más madura para edición reproducible; SQLite alcanza para
años de este volumen; YAML/Markdown hacen que Claude y vos lean y editen todo sin herramientas.

**Descartado por ahora:** colas (Celery/Redis), Postgres, cloud storage, frameworks de agentes, n8n/Zapier. (El dashboard es una SPA sin dependencias servida por la stdlib.)
Se agregan cuando un problema real lo pida (ver roadmap).

## Módulos (`studio/`)
| Módulo del brief | Archivo | Estado |
|---|---|---|
| Character Engine | `character/data/*.yaml` + `prompts.character_block()` | Implementado |
| Ideation Engine | `ideation.py` (score 0–100, plan semanal con reglas de mezcla) | Implementado, probado |
| Script Engine | specs YAML + `prompts.full_script()` | Implementado (guiones escritos por Claude, no por template) |
| Storyboard Engine | `prompts.storyboard_table()` + tarjetas animatic (`editing.storyboard_card`) | Implementado, probado |
| Prompt Engine | `prompts.py` (keyframe + movimiento + negativo, continuidad automática) | Implementado, probado |
| Higgsfield Integration | `higgsfield.py` (SDK oficial, dry-run por defecto, topes de gasto) | Implementado, **probado sólo en dry-run** |
| Voice Engine | `voice.py` (placeholder / manual / elevenlabs) | Placeholder y manual probados; elevenlabs no probado |
| Editing Engine | `editing.py` (FFmpeg, Ken Burns, ducking, loudnorm, versionado) | Implementado, probado con animatic |
| Subtítulos | `subtitles.py` (ASS de marca, destacados, SRT) | Implementado, probado |
| Quality Control | `qc.py` (técnico automático + checklist humana) | Implementado, probado |
| Approval | `review.py` + estados `human_only` | Implementado, probado |
| Publishing Engine | `review.prepare_publication()` (manual asistido) | Implementado; APIs pendientes |
| Analytics Engine | `analytics.py` (CSV manual, reportes por grupo con n mínimo) | Implementado |
| Feedback Engine | candidatos a aprendizaje → `analytics/LEARNINGS.md` (humano decide) | Implementado (básico) |
| Dashboard | stdlib `http.server` + SPA vanilla (`dashboard/`, `studio/dashboard.py`) | Funcionando (ver `docs/dashboard.md`) |
| Scheduler | — | Planificado (FASE 5): tareas programadas de Claude Code / cron |
| Budget | `budget.py` + `config/budget.yaml` | Implementado, probado |
| Workflow | `workflow.py` + `config/workflow.yaml` (17 estados, auditoría) | Implementado, probado |

## Datos
```
content/videos/V08_*.yaml  ──(prompts)──▶ content/prompts/V08_*.md
          │                                production/projects/V08_*/ {script.md, storyboard/, spec_versions/}
          │ (generate --approve) ──▶ generated/{images,video}/S1_takeN.*   (+ generations en DB con costo)
          │ (edit) ──▶ audio/voice/S*.wav · subtitles/V08.ass|srt · edit/{segments,edl_vN.json} · exports/V08_vN.mp4|_cover.jpg
          │ (qc) ──▶ qc/V08_vN_qc.md · review/REVIEW.md
          │ (approve / publish-prep) ──▶ publish/{instagram,tiktok,youtube}.json
          ▼
database/studio.db: videos · status_history · generations · costs · reviews · publications · metrics · experiments
```

## Por qué la voz se genera por escena
Cada línea de voz es un archivo → duración exacta → el corte se adapta a la voz y los subtítulos se sincronizan
sin reconocimiento de voz. Regenerar una línea no obliga a regenerar el resto.

## Selección de tomas
`generated/selected.yaml` (`S3: generated/video/S3_take2.mp4`) fija qué toma usa el montaje. Sin archivo: última toma.
