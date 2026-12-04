# Roadmap

Leyenda: ✅ hecho · 🟡 en curso · ⏳ bloqueado (motivo) · ⬜ pendiente

## FASE 1 — Brand & Character  🟡
- ✅ Biblia del personaje (identidad, personalidad, voz, visual, vestuario, lore, reglas, continuidad)
- ✅ Evaluación de nombres → **Rulo** aprobado
- ✅ 3 variantes visuales → **A** elegida
- ✅ Perfil de voz y texto de casting · ⏳ herramienta de voz
- ✅ Identidad lingüística rioplatense (2026-12-04): reglas en `voice.md`, léxico `data/voice.yaml`, chequeo `voice-check` (errores bloquean sync) · 15 guiones reescritos
- ✅ 13 outfits canon y 13 locaciones
- ✅ Estrategia (marca, audiencia, pilares, formatos, lanzamiento, crecimiento)

## FASE 2 — Visual test  🟡
- ✅ Nombre **Rulo** aprobado · ✅ variante A elegida · ✅ vestuario reorientado a surf/skate oversize
- ✅ Modelos y costos verificados vía conector MCP
- ✅ Maestra aprobada (toma 2, rulos chocolate) · ✅ Element `char_rulo` creado
- ✅ Turnaround 3/4, perfil, cuerpo entero aprobado y cargado en el Element (6 créditos)
- ⏳ Créditos: plan free agotado (10/10 usados). Sin upgrade por decisión del usuario
- ⬜ Expresiones (7) y outfits (13) de referencia
- ⬜ Prueba aislada de lip-sync (decide si los formatos talking-head son viables)

## FASE 3 — Video MVP (V08)  🟡
- ✅ Spec, guion, storyboard, prompts · 🟡 locuciones reescritas en rioplatense (spec_v2) → ⏳ re-aprobación del guion
- ✅ Pipeline de edición, subtítulos, QC, revisión — probado con animatic
- ✅ Backend CLI Higgsfield integrado (`generate` cotiza real; `--approve` genera keyframe → lip-sync wan2_7). Primer Reel V00: plan 78 créditos · ⏳ créditos (saldo 0) · ⏳ voz aprobada
- 🟡 Generación de escenas: paquete listo para Claude chat (`CLAUDE_CHAT_PACKAGE.md`); el ilimitado no funciona desde Claude Code · ⏳ voz · ⬜ música licenciada · ⬜ revisión final

## FASE 4 — Content engine  🟡
- ✅ 15 videos de lanzamiento especificados con paquetes completos
- ✅ Score de ideas y planificador semanal con reglas de mezcla
- ✅ Generador de ideas (dashboard → API de Claude o cola para Claude Code) e ideas → tareas de producción · ⬜ `content/ideas/trends.md` con fuentes

## FASE 5 — Automation  ⬜
- ✅ Estados y auditoría · ✅ **Dashboard central** (2026-12-04, `docs/dashboard.md`): ideas con aprobar/rechazar, producción en 10 pasos, biblioteca, feedback, aprendizaje, respaldo · probado e2e
- ⬜ Tareas programadas: plan semanal los domingos, recordatorio de carga de métricas a las 48 h / 7 días

## FASE 6 — Publishing  🟡
- ✅ Publicación manual asistida (paquetes por plataforma) · ⬜ APIs oficiales tras 4 semanas estables

## FASE 7 — Analytics  🟡
- ✅ Esquema de métricas, import CSV, reporte por grupos con muestra mínima · ⬜ APIs de insights

## FASE 8 — Feedback loop  ⬜
- ✅ `analytics/LEARNINGS.md` y plantilla de experimentos · ✅ aprendizaje de decisiones y feedback (`analytics/PREFERENCES.md`) · ⬜ conectar pesos del score con aprendizajes validados

## FASE 9 — Scale  ⬜
- Más frecuencia, secundarios, monetización, segundo personaje (la arquitectura ya separa personaje de pipeline:
  `character/` + `content/` serían por personaje).

## Próximos pasos inmediatos
- **V16 tráfico** (2026-12-04): guion + outfit office_shirt ✅ aprobados · ⏳ créditos (≈200) o producción en el chat de Higgsfield.
- **Dashboard**: correr `python -m studio dashboard` en tu máquina, decidir las 14 ideas pendientes (cada decisión entrena PREFERENCES.md)
  y usar «Generar ideas»; los pedidos se resuelven pidiéndoselo a Claude Code.
- **V00 (primer Reel) PRODUCIDO por el usuario** (2026-12-04): QC técnico ✓, receta en `production/projects/V00_presentacion/RECETA.md`;
  su voz + lip-sync quedan como línea aprobada (`character/data/voice_line.yaml`). ✅ aprobado (2026-12-04) · ✅ `rulo_living` = living de día · ⏳ publicación manual (no publicado).
0. Higgsfield desde Claude Code: cargar créditos (≈80–110 para V00 con reintentos) o generar en el chat; en cada contenedor nuevo `bash scripts/hf_login.sh`. Voz de V00: grabación propia o TTS a aprobar.
1. Re-aprobar el guion de V08 (locuciones nuevas).
2. Decidir créditos para producir V08 (≈42 créditos con Grok Lite; o prueba gratis de 3 días cancelando la renovación antes del cobro).
3. Con créditos: escenas V08 → voz → edición → tu aprobación final.
