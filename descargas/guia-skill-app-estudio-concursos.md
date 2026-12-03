---
name: app-estudio-concursos-merito
description: Construir y publicar una app de estudio para un concurso de méritos (CNSC u otro operador) que se instala en Android y funciona sin internet, con preguntas de casos en estilo examen, lecturas y audios.
---

# App de estudio para concursos de mérito (PWA sin internet)

## Para quien recibe este archivo

Esta guía es también una *skill*: un archivo de instrucciones que Claude sigue paso a paso. Se puede usar de dos maneras.

1. **Como skill.** Súbalo a la sección de Skills de su cuenta de Claude. Después basta con pedir «Hazme la app de estudio para la OPEC ____» y adjuntar los documentos del concurso.
2. **Como guía de lectura.** Las secciones 2 a 4 explican el método y el formato de las preguntas, y sirven aunque no se construya ninguna app.

La app que resulta es una página web que se instala en el celular como cualquier aplicación. Después de abrirla una vez con señal, funciona sin internet, también los audios. Guarda el avance en el propio teléfono y se publica gratis en GitHub Pages.

---

## 1. Cuándo usar esta skill

Úsela cuando el aspirante pida cualquiera de estas cosas:

- una app, página o simulador para estudiar un concurso;
- agregar módulos, preguntas, audios o lecturas a esa app;
- convertir un banco de preguntas al estilo del examen;
- publicarla para instalarla en el celular.

Si existe una skill de tutoría de concursos (plan día a día, sesiones, refuerzo de errores), esa skill decide **qué** se estudia y esta decide **cómo** se empaqueta en la app. Antes de empezar, revise si ya hay una app del mismo concurso en el proyecto. Si la hay, amplíela en lugar de rehacerla.

## 2. Qué se necesita del aspirante

- La **OPEC o ficha del empleo**: propósito, funciones esenciales, conocimientos y competencias.
- Los **ejes temáticos** oficiales, si ya salieron.
- **Ejemplos del operador** o cuestionarios de práctica del tipo de examen (PDF o capturas). Fijan el formato de las preguntas. Se imita su forma; **nunca se copian sus casos**.
- Material propio que quiera incluir: pódcast o audios (m4a, mp3), bancos JSON, notas.
- Una cuenta de GitHub, si quiere la versión instalable con audios.

Si falta algo esencial, haga **una sola pregunta** y empiece con lo que tiene.

## 3. El formato de las preguntas (estilo examen)

Los exámenes de la CNSC y de operadores como Misión Mérito usan casi siempre esta forma.

- **Caso largo** de 4 a 7 líneas: quién es el servidor, en qué dependencia, qué hechos, qué fecha o plazo corre, y uno o dos datos de relleno que no deciden nada.
- **Enunciado incompleto**, en el mismo párrafo del caso, que termina en «…». Por ejemplo: «Ante esta situación, el servidor público debe…», «la actuación más adecuada es…», «usted debe…».
- **Cuatro opciones que completan la frase.** Empiezan en minúscula y concuerdan en gramática con el enunciado.
- **Una sola correcta**, y la norma va en la explicación, no en el enunciado.

Ejemplo (caso original, no tomado de ningún cuestionario):

> **Una ciudadana pide por correo electrónico, el 3 de marzo, copias de un expediente de concesión de aguas. El profesional encargado advierte que dos de los documentos contienen datos personales de terceros y que el resto es información pública. Su jefe le sugiere esperar a reunir todo antes de contestar. Ante esta situación, el servidor público debe…**
>
> A. entregar dentro del término las copias de los documentos públicos y negar de forma motivada solo la parte reservada, con su fundamento legal ✔
> B. negar toda la solicitud, porque basta con que una parte del expediente esté reservada para proteger el documento completo
> C. esperar a reunir todos los documentos y responder cuando estén completos, aunque se supere el término, porque la respuesta debe ser integral
> D. trasladar la petición a la oficina jurídica para que decida si entrega las copias e informar a la ciudadana del traslado
>
> *Explicación:* la Ley 1712 de 2014 (art. 21) ordena divulgar la parte no protegida y reservar solo lo indispensable. Las peticiones de documentos se resuelven en 10 días hábiles (Ley 1755 de 2015, art. 14, num. 1). B aplica una razón legal falsa. C se queda en la inacción y deja vencer el término. D traslada a otro una competencia que es propia.

### Reglas de calidad

- **8 de cada 10 preguntas son casos.** En los simulacros, 10 de 10. Nunca se pregunta «¿qué artículo dice…?».
- Cada pregunta usa al menos tres **tipos de distractor** distintos:
  - el atajo;
  - la competencia ajena;
  - la afirmación cierta que no responde;
  - la razón legal falsa;
  - la norma vieja;
  - la extralimitación o la inacción;
  - la «silla equivocada», que resuelve el problema del particular y no el de la entidad.
- **Balance de longitud:** la correcta no puede ser siempre la más larga. Meta: que sea la más larga en menos del 40 % de las preguntas. Mídalo con un script.
- **Las opciones se barajan al mostrarlas**, para que la correcta no quede siempre en A.
- Las preguntas del tipo «un compañero afirma que…» se cierran así: «…usted le responde que su compañero…» → «tiene razón, porque…» / «no tiene razón, porque…».
- Cada pregunta lleva **explicación por opción**: por qué acierta la correcta y por qué falla cada distractor, más una línea «Para recordarlo».
- **Nada inventado.** Artículos, plazos y cifras se verifican en la fuente oficial (SUIN-Juriscol, Secretaría del Senado, Función Pública, la entidad). Lo que no se pudo verificar se marca `v:false` y la app lo muestra como «verificar».
- Si una pregunta se parece demasiado a un caso del cuestionario de ejemplo, **se reescribe** con otra situación del cargo.

## 4. Cómo se organiza el estudio dentro de la app

La app debe ser fácil de seguir. El aspirante abre y sabe qué hacer.

| Pestaña | Qué tiene |
|---|---|
| **Inicio** | «Tu sesión de hoy, en 3 pasos»: leer algo corto, repasar las fichas que tocan hoy y resolver casos dando prioridad a los errores. También racha, minutos del día y días para el examen. |
| **Estudiar** | Módulos agrupados por bloque temático. Cada módulo tiene una «Ruta de estudio» numerada: microlección → audio → fichas → casos, con ✓ al completar cada paso. |
| **Leer** | Ensayos de casos por tema (caso resuelto paso a paso: hechos → norma → decisión) y el texto de cada audio, para leer sin reproducir. |
| **Practicar** | Fichas con repaso espaciado (SM-2), simulacro cronometrado en formato examen, banco por módulo y «Repasar mis errores». |
| **Más** | Estadísticas por módulo y por tipo de distractor, normas, glosario, importar o exportar JSON, modo oscuro y fecha del examen. |

Pautas:

- Una idea por pantalla.
- Retroalimentación inmediata.
- Progreso visible: XP, niveles y racha, sin exagerar.
- Los audios **se detienen al salir de su pantalla**.
- Todo lo que se escucha también se puede **leer**.

## 5. Arquitectura técnica

```
proyecto/
  build.py          # arma dist/ a partir de content/ y src/
  content/
    _h.py           # constructores: Q (3-4 opciones), MQ (estilo examen), C (ficha), L (lección), MOD
    base.py         # normas (LIB), glosario, orden de módulos
    m_*.py          # un archivo por módulo o grupo de módulos
    mm_*.py         # preguntas estilo examen
    conv*.py        # conversión de preguntas antiguas al estilo examen
    ensayos.py      # lecturas por tema
  src/  index.html  app.js  styles.css  sw.js
  dist/             # lo que se publica
    index.html  sw.js  manifest.webmanifest  icons/  audio/  .nojekyll  README.md
```

- **Un solo `index.html`** con HTML, CSS, JS y los datos en un JSON incrustado (`DATA = {mods, qs, cards, lib, ensayos, podcasts, …}`). Sin frameworks y sin dependencias externas.
- **Contenido en Python**, no a mano en el HTML. Cada pregunta es un diccionario con su `id` estable. El progreso del aspirante se guarda por `id`, así que **nunca cambie un id ya publicado**.
- **Persistencia:** IndexedDB, con localStorage como respaldo. Botones para exportar e importar el progreso.
- **Service worker** con nombre de caché versionado (`app-<hash del build>`). Funciona así:
  - las páginas se piden primero a la red y, sin señal, salen de la caché;
  - los demás archivos salen de la caché primero.
  - Cambiar el hash en cada versión hace que el teléfono se actualice solo.
- **Audios:**
  - Se comprimen a Opus mono con `ffmpeg -i in.m4a -ac 1 -c:a libopus -b:a 24k out.ogg`. Así una hora de audio ocupa unos 11 MB.
  - Se guardan en una **caché aparte** solo cuando el aspirante toca «Guardar sin conexión», porque así la instalación inicial pesa poco.
  - El service worker responde las peticiones `Range` con **206 Partial Content** desde esa caché. Sin esto, el audio no avanza ni se reproduce sin conexión en Chrome Android.
- **Detener el audio al salir:**
  ```js
  function stopAllAudio(){ try{ speechSynthesis.cancel(); }catch(e){}
    document.querySelectorAll('audio').forEach(a => { try{ a.pause(); }catch(e){} }); }
  window.addEventListener('hashchange', () => { const prev = route; parseHash();
    if (prev !== route && ['audio','mod','ens','guion'].includes(prev)) stopAllAudio(); render(); });
  ```
- **Lectura en voz alta** de lecciones y ensayos con `speechSynthesis` y una voz en español. Es gratis y no necesita internet si el teléfono tiene la voz instalada.
- **Transcripciones de audios:** solo si se pueden generar de verdad, por ejemplo con Whisper. Si el modelo no se puede descargar, se avisa y **no se inventa el texto**.

### Convertir preguntas antiguas al estilo examen

Si hay un banco de preguntas de 3 opciones o con «¿qué debe hacer?», no se reescribe a mano dentro del HTML. Se usa un diccionario por `id`:

```python
CONV = { 'M03q07': ('Ante esta situación, el servidor público debe', '',   # enunciado y modo
                    ('cuarta opción nueva', 'por qué falla'),               # se agrega la 4.ª
                    {1: 'texto corregido de la opción 1'}) }                # ajustes puntuales
```

- El modo `''` pone en minúscula la primera letra de cada opción. Las siglas y los nombres propios se protegen con una lista (`KEEP`).
- El modo `'que'` antepone «que».
- El modo `'si'` convierte «Sí/No/Lo está» en «tiene razón / no tiene razón, porque…».
- El build imprime las preguntas **sin convertir**. La meta es una lista vacía.

## 6. Pruebas antes de publicar

Pruebe con Playwright sobre un servidor local (`python -m http.server`):

1. Cada pestaña y cada módulo se abre **sin errores de consola**.
2. Se responde una pregunta de cada formato y se ven la explicación y el puntaje.
3. Se completa un simulacro corto.
4. Un audio suena, y **se pausa** al cambiar de pestaña.
5. Con el service worker activo y la red cortada, la app recarga y el audio guardado suena.
6. Script de calidad del banco:
   - todas las preguntas propias tienen 4 opciones y una sola correcta;
   - no hay ids repetidos;
   - toda opción tiene explicación;
   - el porcentaje de correctas más largas es menor del 40 %.

## 7. Publicar en GitHub Pages

1. Se sube el contenido de `dist/` a la raíz de la rama `main` de un repositorio, por ejemplo `estudio-<entidad>-cnsc`.
2. **El repositorio debe ser público** si la cuenta es gratuita: Pages no se activa en repositorios privados. Si el aspirante no encuentra la opción de Pages, casi siempre es por esto.
   - Settings → General → Danger Zone → *Change visibility* → *Public*.
3. Settings → **Pages** → *Deploy from a branch* → `main` → `/ (root)` → **Save**.
4. En uno o dos minutos queda en `https://<usuario>.github.io/<repositorio>/`.
5. Verificación:
   - la página carga;
   - `sw.js` responde;
   - un audio responde 206 a una petición con `Range`;
   - el service worker queda activo.
   - Con `gh`: `gh api repos/<usuario>/<repo> --jq '{private, has_pages}'`.
6. Para actualizar, basta con volver a subir a `main`.

Haga siempre también una **versión de un solo archivo** (`…-un-solo-archivo.html`), sin audios, que se abre directamente en el navegador. Sirve de respaldo si GitHub no está disponible.

## 8. Instrucciones para el aspirante (cópielas al entregar)

1. Abra el enlace en **Chrome** con señal o wifi.
2. Toque el menú ⋮ y luego **«Instalar app»** (o «Agregar a pantalla principal»).
3. Abra la app una vez desde el ícono.
4. Para los audios sin internet: **Leer → Audios → «Guardar todos sin conexión»**, con wifi.
5. El avance queda en el teléfono. Use **Más → Exportar progreso** antes de cambiar de celular.

## 9. Errores frecuentes

| Problema | Causa | Solución |
|---|---|---|
| La correcta casi siempre es la más larga | Al redactar, la correcta lleva todos los matices | Recortar la correcta o alargar distractores; medir con script |
| Preguntas parecidas a las del cuestionario de ejemplo | Se tomó el caso y no solo el formato | Reescribir con otra situación del cargo |
| El audio sigue sonando al cambiar de pestaña | Navegación por hash sin pausar | `stopAllAudio()` en `hashchange` |
| El audio no suena sin conexión o no se puede adelantar | El service worker no atiende `Range` | Responder 206 desde la caché de audio |
| Pages no aparece o pide «Upgrade» | Repositorio privado en cuenta gratuita | Hacerlo público |
| El teléfono sigue mostrando la versión vieja | Mismo nombre de caché | Versionar la caché con el hash del build |
| Se pierde el progreso tras una actualización | Se cambió el id de las preguntas | Ids estables; corregir solo texto o explicación |
| `##` o listas numeradas salen como texto plano | El conversor de Markdown es mínimo | Ampliar `md()` con encabezados y `1.` |

## 10. Al terminar

- Deje en el proyecto un `LEEME.md` con:
  - el enlace;
  - las cifras de la versión (módulos, preguntas, fichas, audios);
  - las normas verificadas y las pendientes de verificar;
  - el formato JSON para importar preguntas.
- Entregue el enlace con los pasos de la sección 8, y el archivo de respaldo.
