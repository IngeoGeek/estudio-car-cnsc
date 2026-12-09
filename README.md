# Estudio CAR · CNSC

App de estudio sin internet (PWA) para las OPEC 250015 y 250013 de la CAR Cundinamarca. Versión 2.1 (8 dic 2026): 23 módulos, 935 preguntas en estilo examen (30 casos nuevos con explicación ampliada), 72 preguntas y respuestas del sector ambiente por ejes, 278 fichas, 20 ensayos de casos, 19 notas clave, 6 pódcast y «Mis audios».

- **App:** https://ingeogeek.github.io/estudio-car-cnsc/. Ábrala en Chrome del celular y use «Instalar app». La primera vez necesita señal; después funciona sin internet. Los 6 pódcast (25 MB) se guardan solos en el teléfono la primera vez que la app abre con internet.
- **Descargas:** https://ingeogeek.github.io/estudio-car-cnsc/descargas/ (respaldo en un solo archivo, pódcast, LEEME y guía para hacer una app como esta).

## Qué hay en el repositorio

| Carpeta o archivo | Qué es |
|---|---|
| `index.html`, `sw.js`, `manifest.webmanifest`, `icons/` | La app publicada |
| `audio/` | Los 6 pódcast en Opus |
| `descargas/` | Respaldo en un solo archivo, LEEME y guía de la skill |
| `fuente/` | Código fuente: `build.py`, `content/` (módulos, casos, fichas, ensayos en Python), `src/` (plantilla, JS, CSS, service worker) y `datos/` (simulador días 1-5 y banco externo de 360 preguntas, sin verificar) |

## Reconstruir la app

```
cd fuente
mkdir -p dist_pod && cp ../audio/*.ogg dist_pod/
python3 build.py      # requiere Python 3 y ffprobe (ffmpeg)
```

El resultado queda en `fuente/dist/`; se publica copiándolo a la raíz del repositorio.
