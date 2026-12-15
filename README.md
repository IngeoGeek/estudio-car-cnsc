# Estudio CAR · CNSC

App de estudio sin internet (PWA) para las OPEC 250015 y 250013 de la CAR Cundinamarca. Versión 2.8 (15 dic 2026): 23 módulos, 1555 preguntas (1195 propias en estilo examen y 360 del banco externo, que se activa en Ajustes; 650 casos con explicación ampliada, 511 de ellos de dificultad 3), 72 preguntas y respuestas del sector ambiente por ejes, 278 fichas, 20 ensayos de casos, 20 notas clave, 25 presentaciones de la ANLA por tema, 6 pódcast y «Mis audios».

- **App:** https://ingeogeek.github.io/estudio-car-cnsc/. Ábrala en Chrome del celular y use «Instalar app». La primera vez necesita señal; después funciona sin internet. Los 6 pódcast (25 MB) se guardan solos en el teléfono la primera vez que la app abre con internet.
- **Descargas:** https://ingeogeek.github.io/estudio-car-cnsc/descargas/ (respaldo en un solo archivo, pódcast, LEEME y guía para hacer una app como esta).

## Novedades de la versión 2.8
- Simulacro con retroalimentación inmediata: en Practicar, «Retroalimentación» → «Inmediata, pregunta por pregunta». Al elegir una opción y marcar qué tan seguro está, la app muestra enseguida si acertó, la razón de cada opción, la explicación ampliada y el fundamento. Conserva el navegador (con la cuenta de correctas), las marcas y «Pausar y guardar». El puntaje se registra al entregar, como en el simulacro normal. «Al final, como en el examen» sigue igual.
- Repasar simulacros: cada simulacro queda guardado con sus respuestas. En Practicar → «Últimos simulacros» → «Repasar» (o «Ver todos y repasarlos») se ve cada pregunta con su respuesta, la correcta, la razón de cada opción y el fundamento, con filtros Todas, Falladas, Acertadas con duda y Marcadas. Desde ahí puede practicar las falladas o repetir el simulacro con retroalimentación. Los simulacros hechos antes de esta versión no guardaron el detalle y no se pueden repasar.
- Minutos: nueva opción «Sin límite», para estudiar sin cronómetro.

## Novedades de la versión 2.7
- Simulacros cortos: ahora se pueden hacer de 5, 10 o 15 preguntas, con 5, 10 o 15 minutos.
- Pausar y retomar: en un simulacro o en una práctica (también la de un solo módulo) está el botón «Pausar y guardar». La sesión queda guardada en el teléfono con sus respuestas, sus marcas, la pregunta en que iba y el tiempo que quedaba, con el cronómetro detenido. Se retoma desde Inicio o Practicar, aun después de cerrar la app. Si sale a otra pestaña en medio de la sesión, también queda en pausa. Si empieza otra sesión con una en pausa, la app avisa antes de descartarla.
- Para un simulacro por capítulo, deje marcado un solo eje en «Ejes».

## Novedades de la versión 2.6
- Simulacro con mezcla de dificultad: en Practicar → Simulacro cronometrado → «Dificultad de las preguntas» se elige solo dificultad 3, 2 y 3 mitad y mitad, que predomine la 3 o la 2, un tercio de cada una, o porcentajes propios. La app muestra cuántas preguntas saldrán de cada nivel y cuántas hay en los ejes elegidos; si no alcanzan, lo dice y ofrece completar con el nivel más cercano.
- El resultado del simulacro muestra los aciertos por dificultad, y «Últimos simulacros» recuerda la mezcla usada.

## Novedades de la versión 2.5
- 303 casos nuevos de dificultad 3 (la más alta) en los 23 módulos; con los de la ANLA, el banco llega a 511 casos de ese nivel. Temas: plazos con festivos, actos que se confunden, competencias de la CAR frente al municipio y la ANLA, Ley 99 de 1993 (intervención de terceros, nulidad, normas de orden público), acción de cumplimiento y acción popular, residuos peligrosos y flora, control interno y transparencia. Cada artículo citado se verificó en el normograma oficial.
- Se integran los 18 casos y la nota N20 del Aula Virtual de la ANLA y las 25 presentaciones públicas de la ANLA en Genially (Leer → «Presentaciones interactivas de la ANLA» y en cada módulo relacionado).
- En total, 1555 preguntas; la correcta es la más larga en el 22 % de los casos propios. Ningún identificador anterior cambió, así que el progreso guardado se conserva.

## Novedades de la versión 2.4
- Más → Banco de preguntas: total, activas y conteo por bloque, tipo de competencia, origen y dificultad, calculados desde los datos.
- Arreglado «Ver banco completo», que no abría por 17 casos con dificultad fuera de escala.
- Cinco casos corregidos tras revisar la Ley 99 de 1993 (arts. 72 y 111, mod. Ley 2320 de 2023) y el Decreto 1076 de 2015.

## Novedades de la versión 2.3

Se agregaron 200 casos propios más, en el mismo estilo de la versión 2.2, para llegar a 300 casos de ese estilo. Más peso en tutela (trámite, impugnación, indemnización, coadyuvantes, tutela transitoria con la acción contenciosa), derecho de petición y reserva de información (Ley 1755, arts. 14 a 32), planeación territorial (Ley 152, arts. 31 a 42), procedimiento administrativo, uso del agua y servidumbres (Decreto 2811, arts. 86 a 117), SIG y cartografía, muestreo y monitoreo, competencias comportamentales y términos que se confunden. En el banco ampliado la correcta es la más larga solo en el 14 % de los casos. Cada artículo citado se verificó en el normograma oficial; los identificadores anteriores no cambiaron, así que el progreso guardado se conserva.

## Novedades de la versión 2.2

Se agregaron 100 casos propios en los 23 módulos, con un estilo más cercano al de los operadores del examen: caso de cinco a siete líneas con fecha, dependencia y un dato de relleno; enunciado que trae el marco normativo, y cuatro opciones de longitud pareja (en el banco ampliado la correcta es la más larga solo en el 12 % de los casos). Cada caso trae la explicación ampliada (la regla, interpretación, aplicación al caso y trampas). Los artículos se verificaron en fuentes oficiales; los que no se pudieron confirmar quedan marcados «verificar». Los identificadores anteriores no cambiaron, así que el progreso guardado se conserva.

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
