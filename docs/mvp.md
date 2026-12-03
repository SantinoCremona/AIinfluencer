# MVP — un video completo de calidad excepcional

## Pieza elegida: V08 "Compré estas zapatillas y no sé por qué"
No es la de mayor score (V12 82.4, V08 79.2), es la mejor **para probar el sistema**:
| Criterio | V08 | Por qué importa en el MVP |
|---|---|---|
| Locaciones | 1 (su cuarto) | Una sola luz/ambiente = máxima consistencia, menos variables |
| Outfits | 1 (+ zapatillas nuevas) | Continuidad fácil de controlar |
| Lip-sync | 0 escenas | Evita el riesgo técnico más grande (hocico de bulldog hablando) |
| Personas secundarias | 0 | Sin riesgo de caras humanas/escala |
| Planos | selfie, detalle, trasera, espejo, fijo | Prueba 5 tipos de plano del Prompt Engine |
| Personaje | contradicción canon (ahorro vs zapatillas) + gusto por la ropa | Si funciona, el personaje funciona |
| Costo | 6 escenas | Barato para iterar |

V12 (reunión) sería el segundo: también 1 locación y 0 lip-sync, pero necesita oficina con fondo de personas.

## Ciclo y estado actual
| Etapa | Estado | Cómo |
|---|---|---|
| Idea / análisis / score | ✅ Hecho | `content/videos/V08_compre_zapatillas.yaml` |
| Guion | ✅ Escrito · ⏳ requiere tu aprobación | `python -m studio approve-script V08` |
| Storyboard | ✅ Generado | `production/projects/V08_compre_zapatillas/storyboard/` |
| Prompts | ✅ Generados | `content/prompts/V08_compre_zapatillas.md` |
| Generación de escenas | ⛔ Pendiente de conexión | Higgsfield bloqueado + sin credenciales + IDs de modelo sin verificar |
| Control de calidad visual | ⏳ Depende de generación | checklist en `qc/` |
| Voz | ⛔ Pendiente | voz no elegida; placeholder con timing estimado |
| Edición | ✅ Probado (animatic) | `python -m studio edit V08 --qc` → `exports/V08_v1.mp4` 1080x1920, 28.8 s |
| Subtítulos | ✅ Probado | plantilla de marca, destacados, `subtitles/V08.ass|srt` |
| Música / SFX | ⏳ Sin biblioteca licenciada | `--music ruta.mp3` ya soportado con ducking |
| Exportación | ✅ Probado | versionada, portada automática, EDL json |
| Revisión humana | ✅ Paquete generado | `review/REVIEW.md` |

**Probado** = corre de punta a punta con material placeholder. **No** hay todavía un video con el personaje.

## Lo que falta para el primer video real (en orden)
1. **Vos:** elegir nombre y variante visual (A recomendada).
2. **Vos:** credenciales de Higgsfield + habilitar red (ver `docs/integrations.md`) + cargar costos en `config/budget.yaml`.
3. **Claude:** verificar IDs de modelos y argumentos → `config/settings.yaml`.
4. **Claude (con tu OK de costo):** FASE 2 — 12 retratos (3 variantes × 4) → vos aprobás la referencia maestra.
5. **Claude:** cargar referencia en `identity.yaml` → keyframes de V08 (6 imágenes) → QC → animar (6 clips).
6. **Vos + Claude:** casting de voz (3–5 candidatas) → aprobar → voz de V08.
7. **Claude:** `edit V08 --qc` con material real → **vos** revisás y aprobás.
