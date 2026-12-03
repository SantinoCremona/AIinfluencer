# Música

Regla: **nada con derechos sin licencia.** Cada pista que entra acá se registra en `LICENSES.md` (pista, autor, fuente,
tipo de licencia, plataformas permitidas, fecha, comprobante).

Opciones (verificar términos vigentes antes de usar):
- Bibliotecas de música licenciada por suscripción (licencia para redes sociales).
- Música propia/encargada (máxima seguridad, identidad sonora propia — recomendado a mediano plazo: un "tema" del personaje).
- Audios de las bibliotecas internas de cada plataforma: se agregan **desde la app al publicar**, no en el export.

Uso en el pipeline: `python -m studio edit V08 --music assets/music/<pista>.mp3` (loop + ducking automático bajo la voz),
o `music.file` en el spec.
