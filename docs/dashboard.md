# Dashboard central de contenido de Rulo

App web local para manejar todo el contenido de Rulo: ideas, aprobaciones, producción, biblioteca, feedback, aprendizaje e historial.
Funciona sobre los **mismos datos y comandos** que el pipeline: la base SQLite, los specs YAML, los archivos de `production/` y `assets/`,
y `python -m studio …`. No usa datos de ejemplo ni dependencias externas.

```bash
python -m studio dashboard            # → http://127.0.0.1:8787
```
Escucha sólo en `127.0.0.1` (no queda expuesto a la red). Al arrancar sincroniza ideas desde los specs y recalcula preferencias.

## Secciones
| Sección | Qué hace | De dónde salen los datos |
|---|---|---|
| **Inicio** | KPIs (ideas, clips, videos terminados, imágenes, pendientes, aprobados, publicados, gasto y créditos registrados, errores), producción por semana/mes, ideas por categoría, evolución acumulada, rendimiento | DB + archivos en disco. Sin métricas cargadas, muestra el estado vacío y no estima nada |
| **Ideas** | Generar (tema libre o específico + categoría + cantidad), tabs Pendientes / Aprobadas / Rechazadas, **APROBAR / RECHAZAR** (motivo opcional), cambiar estado después, carga manual, avisos de parecido con ideas rechazadas y de voz rioplatense, **Iniciar producción** | tablas `ideas`, `idea_decisions`, `idea_requests`, `production_tasks` |
| **Producción** | Tareas para Claude Code, tablero por etapa, detalle de cada video con el flujo de 10 pasos, acciones del pipeline, plan con costo y generación con confirmación de créditos, log de trabajos | `videos`, `status_history`, `generations`, `jobs`, specs |
| **Biblioteca** | Videos (generado, en proceso, terminado, pendiente de revisión, aprobado, publicado) e imágenes (perfil, referencias, candidatas, generadas, portadas, publicaciones, storyboard), con reproductor y visor, fecha, idea relacionada, herramienta, estado, ubicación, formato y duración | archivos reales en `production/` y `assets/` (ffprobe/Pillow) |
| **Feedback** | Comentarios por aspecto (voz, acento, lip-sync, expresión, ritmo, duración, formato, guion, imagen, subtítulos, música, general) con 👍 / = / 👎 | `video_feedback` |
| **Aprendizaje** | Tendencias por categoría, formato, tema, tipo de humor/hook, tono, duración; motivos y palabras de rechazo; pendientes parecidas a rechazadas; resumen de feedback | `analytics/preferences.json` / `PREFERENCES.md` |
| **Sistema** | Estado real de cada integración, Higgsfield (sesión/saldo), API de Claude, presupuesto, respaldo, export `.zip`, historial unificado | — |

## Flujo de producción (10 pasos)
1. Idea aprobada (vos) → 2. Spec y guion por escenas (Claude Code) → 3. Paquete de producción (`prompts`) → 4. Aprobación del guion (vos)
→ 5. Plan y costo (`generate` en dry-run) → 6. Generación (Higgsfield, **sólo con tu confirmación de créditos**) → 7. Montaje, subtítulos y audio
→ 8. QC → 9. Revisión y aprobación final (vos) → 10. Paquete de publicación y publicación **manual** (vos registrás la URL).

## Cómo se conecta con Claude Code
Dos cosas del dashboard dejan trabajo para Claude Code (no se simulan):
- **«Generar ideas» sin API de Claude** → queda un pedido en cola. Decile a Claude: *«resolvé los pedidos de ideas del dashboard»*.
  Claude lee `python -m studio idea-requests --full` (trae el contexto: personaje, continuidad, LEARNINGS, PREFERENCES), escribe las ideas
  y las carga con `python -m studio idea-add ideas.json --request N`. Aparecen como Pendientes.
  Con `pip install anthropic` + credencial (`ant auth login` o `ANTHROPIC_API_KEY` en `.env`), el botón genera directo con la API.
- **«Iniciar producción»** en una idea aprobada → tarea `write_spec`. Decile: *«resolvé las tareas de producción del dashboard»*.
  Claude lee `python -m studio tasks`, escribe `content/videos/Vxx_*.yaml`, corre `sync` + `voice-check` y cierra con
  `python -m studio task-done N --video Vxx`. El video aparece en el tablero con el guion pendiente de tu aprobación.

## Comandos de CLI equivalentes
`ideas [--status]` · `idea-requests [--full]` · `idea-add archivo.json [--request N]` · `idea-decide I0001 approved|rejected|pending [--reason]`
· `tasks` · `task-done N --video Vxx` · `learn` · `feedback V00 --aspect voz --sentiment + "comentario"` · `backup [--zip]`.

## Seguridad y reglas
- Las acciones de escritura exigen el header `X-Studio-Client: dashboard` (una página de otro sitio no puede disparar acciones).
- `/media` sólo sirve archivos de medios dentro de `assets/` y `production/` (nunca `.env`, la base ni código).
- **Generar** exige que el guion esté aprobado y que escribas el número exacto de créditos del plan vigente; si el plan cambió, se rechaza (409).
  Nunca compra créditos.
- **Nada se publica**: «Marcar como publicado» sólo registra una publicación que hiciste vos.
- Rechazar una idea que ya era video lo archiva (reversible: volverla a pendiente/aprobada lo devuelve a «guion pendiente»).

## Persistencia y respaldo
- Base: `database/studio.db` (no va a git). Cada cambio exporta `database/backup/*.jsonl` (sí va a git, escritura atómica).
  Si la base falta o está vacía, `db.init()` la reconstruye desde el JSONL.
- Ideas duplicadas: se bloquean por título normalizado y por similitud ≥ 0,8.
- Export completo: botón «Exportar respaldo (.zip)» o `python -m studio backup --zip` (JSONL + copia de la base + preferencias).
- Errores de generación: quedan en `generations.error` y en el log del trabajo (`jobs`).

## Pruebas
- `tests/test_dashboard.py`: ideas, aprendizaje, respaldo/restauración, biblioteca, estadísticas y API HTTP, sobre base temporal.
- Variables `STUDIO_DB` y `STUDIO_ANALYTICS_DIR` permiten correr todo sobre una copia sin tocar los datos reales.

## Limitaciones conocidas
- Sin API de Claude configurada, generar ideas pasa por la cola de Claude Code (no es instantáneo).
- Generar con créditos está implementado y probado hasta la confirmación; con saldo 0 no se pudo ejecutar una generación real.
- En contenedores nuevos hay que reloguear Higgsfield (`bash scripts/hf_login.sh`).
- El conector MCP de Higgsfield lo usa Claude en la conversación; el dashboard usa la CLI.
- Publicación manual y métricas por CSV (`metrics-import`): no hay APIs de plataformas conectadas.

## Capturas
![Inicio](img/dashboard/inicio.jpg)
![Ideas](img/dashboard/ideas.jpg)
![Detalle de producción](img/dashboard/produccion_detalle.jpg)
![Biblioteca](img/dashboard/biblioteca.jpg)
![Aprendizaje](img/dashboard/aprendizaje.jpg)
