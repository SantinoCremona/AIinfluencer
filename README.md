# Creator Studio — influencer virtual

Fábrica de contenido para **Rulo** (nombre de trabajo): un bulldog inglés con rulos afro y gafas negras que vive la vida de un
pibe argentino de 24 años en Zona Norte. Reels · TikTok · Shorts.

> **La IA es la herramienta de producción. El personaje es el producto. La personalidad es la marca. La comunidad es el activo.**

## Estado (2026-12-03)
| | |
|---|---|
| ✅ Funcionando | Biblia del personaje, estrategia, 15 videos especificados con prompts, pipeline completo probado con animatic: prompts → storyboard → montaje FFmpeg → subtítulos → export 1080x1920 → QC → revisión |
| ⏳ Requiere tu decisión | Nombre (recomendado: Rulo) · variante visual (recomendada: A) · aprobación del guion V08 |
| ⛔ Pendiente de conexión | Higgsfield (credenciales + red + IDs de modelo) · herramienta de voz · APIs de plataformas |
| ❌ No hecho todavía | Ninguna imagen ni video del personaje generado. Nada publicado. |

## Empezar
```bash
pip install -r requirements.txt
```

```bash
python -m studio sync && python -m studio list
```

```bash
python -m studio edit V08 --qc
```

Más: `docs/setup.md` · Arquitectura: `docs/architecture.md` · Integraciones y auditoría: `docs/integrations.md` ·
Roadmap: `docs/roadmap.md` · MVP: `docs/mvp.md` · Instrucciones para Claude: `CLAUDE.md`.

## Estructura
```
character/   biblia del personaje (+ data/*.yaml para el código)
strategy/    marca, audiencia, pilares, formatos, lanzamiento, crecimiento
content/     videos/ (specs) · prompts/ (paquetes generados) · ideas/ · calendar/
studio/      pipeline (Python): ideation, prompts, higgsfield, voice, subtitles, editing, qc, review, analytics, budget, workflow
config/      settings · budget · workflow (estados) · platforms
production/  projects/<ID>_<slug>/ — una carpeta por video, versionado
assets/      referencias aprobadas, voz, música licenciada, sfx
analytics/   métricas, reportes, experimentos, LEARNINGS.md
docs/        documentación técnica
tests/       python -m unittest discover -s tests
```
