# Setup

## Requisitos
- Python ≥ 3.10, FFmpeg con libass (`ffmpeg -filters | grep subtitles`), fuente Inter (o cambiar `subtitles.font`/`fonts_dir`).

```bash
pip install -r requirements.txt
```

```bash
cp .env.example .env   # completar credenciales; .env está en .gitignore
```

```bash
python -m studio sync && python -m studio list
```

```bash
python -m unittest discover -s tests -v
```

## Probar el pipeline sin gastar nada
```bash
python -m studio prompts V08 && python -m studio edit V08 --qc
```
Genera un animatic 1080x1920 con subtítulos, portada, QC y paquete de revisión en `production/projects/V08_compre_zapatillas/`.

## Usar material propio sin API
Poné imágenes o clips como `production/projects/<ID>_<slug>/generated/images/S1_take1.png` (o `generated/video/S1_take1.mp4`)
y voces como `audio/voice/S1.wav`, luego `python -m studio edit <ID> --voice manual --qc`.
Sirve para generar en la web de Higgsfield a mano mientras la API no esté conectada.
