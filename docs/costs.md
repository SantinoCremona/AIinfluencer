# Costos

> **No hay precios cargados.** No pude verificar precios de Higgsfield ni de herramientas de voz desde el entorno.
> Completar `config/budget.yaml` con los valores de tu plan. Hasta entonces el sistema muestra el costo como "desconocido"
> y exige `--approve` explícito en cada generación.

## Topes configurados (editables en `config/budget.yaml`)
| Tope | Valor inicial | Criterio |
|---|---|---|
| Por video | 15 USD | Un video MVP no debería necesitar más; si lo necesita, el problema es el prompt |
| Por semana | 60 USD | 4–5 videos |
| Por mes | 200 USD | Fase de prueba |
| Intentos por escena | 3 | Tras 3 fallos: se revisa el prompt, no se sigue tirando créditos |

## Cómo se calcula
`costo escena = (créditos imagen + créditos video 5 s [+ lip-sync]) × valor del crédito × tomas`.
Cada generación queda en la tabla `generations` con costo estimado y (si lo cargás) real. Gastos manuales
(suscripciones, música, voz) → tabla `costs`. `python -m studio budget` muestra gasto vs topes.

## Estructura de costos esperada (sin números)
| Rubro | Tipo | Nota |
|---|---|---|
| Higgsfield | Suscripción con créditos | Mayor costo variable: video > imagen. Tomas fallidas también cuestan |
| Voz | Por caracteres o suscripción (o actor por sesión) | Bajo por video (~40–60 palabras) |
| Música | Biblioteca licenciada (suscripción) o libre | Ver `assets/music/README.md` |
| Edición, QC, base de datos | $0 | FFmpeg + Python local |
| Publicación | $0 | Manual asistida; APIs oficiales gratuitas con cuotas |
| Almacenamiento | $0 al inicio | Disco local; cloud cuando haya volumen |

## Eficiencia (reglas)
1. Probar keyframes (imagen) antes de animar: la imagen es más barata y define el 80% de la consistencia.
2. 1 toma por escena por defecto; regenerar sólo escenas que fallan QC.
3. Preferir escenas reutilizables (misma locación/outfit en el mismo video).
4. Animatic primero: el timing y el guion se validan gratis.
