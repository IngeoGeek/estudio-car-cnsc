# App «Estudio CAR · CNSC» (PWA sin internet) — versión 1.8, 3 dic 2026

**Qué es:** aplicación web instalable en Android para preparar las OPEC **250015** (Profesional Especializado 2028-13, recurso hídrico; 11 vacantes: Sabana Centro 6, Sumapaz 3, Gualivá 1, Magdalena Centro 1) y **250013** (SAC técnica; 2 vacantes: Bogotá-La Calera 1, Gualivá 1) de la CAR Cundinamarca.

**Dónde está:**
- **App:** https://ingeogeek.github.io/estudio-car-cnsc/
  - Instalación:
    1. Abrir el enlace en Chrome con señal.
    2. Menú ⋮ → «Instalar app».
    3. Abrir la app una vez.
    4. Ir a Leer → «Escuchar audioclases y pódcast» → «Guardar todos sin conexión» (25 MB).
- **Descargas:** https://ingeogeek.github.io/estudio-car-cnsc/descargas/
- **Respaldo:** `estudio-car-un-solo-archivo.html` (1,6 MB). Funciona abierto directamente en Chrome y no trae los pódcast.

## Estilo de las preguntas
Todas las preguntas propias siguen el formato de los cuestionarios de práctica tipo Misión Mérito:
- un caso del cargo y un enunciado incompleto («usted debe…», «el servidor público debe…», «la actuación más adecuada es…») que se leen como **un solo párrafo**;
- **4 opciones** que completan la frase;
- distractores construidos con una taxonomía: atajo, competencia ajena, razón legal falsa, silla equivocada, entre otros.

Se imita el formato; no se copian preguntas de ningún cuestionario. Las opciones se barajan al mostrarlas, y la longitud de la correcta se balancea para que no delate la respuesta.

El banco externo de 360 preguntas sigue con 3 opciones, sin verificar y apagado por defecto.

## Contenido (v1.8)
- 21 módulos, 60 microlecciones, 242 fichas y 40 normas.
- Pestaña **Leer** con 18 ensayos de casos por tema, los guiones de las audioclases y **11 notas clave**:
  - línea de tiempo de petición, recursos e insistencia;
  - órdenes de prioridad;
  - Excel y Power BI;
  - Resolución 2115 e IRCA;
  - criterios por uso y vertimientos;
  - para qué sirve cada parámetro;
  - cloro;
  - toma de muestras;
  - isótopos;
  - información reservada.
- **M21 MIPG:** 3 lecciones, 13 casos y 12 fichas.
- Casos nuevos de recursos (queja, reposición, apelación), insistencia, reserva, petición repetida, Power BI, Excel, cloro, IRCA, Resolución 631 e isótopos.
- 6 pódcast (25 MB) que se pueden guardar sin conexión. El audio se detiene al salir de la vista.
- 869 preguntas:
  - 509 propias en estilo examen: 481 verificadas y 28 marcadas «verificar»;
  - 360 del banco externo.

## Material del curso MADS/ANLA de licenciamiento ambiental (2020)

| Módulo del curso | Dónde quedó en la app |
|---|---|
| 5. Inversión forzosa del 1 % | M20 completo: 4 lecciones, 24 casos, 16 fichas y el ensayo E15 |
| 2. Evaluación y 3. Seguimiento | M06: 8 casos y el ensayo E16 |
| 1. Generalidades | M01: lección «Quién licencia», 6 casos y 4 fichas · M06: lección «DAA, EIA y PMA», 4 casos y 3 fichas |
| 4. Gestión del riesgo | M09: lección «PGRDEPP y contingencias», 6 casos y 4 fichas |
| 6. Participación | M16: lección «Consulta previa, denuncias y control social», 4 casos y 3 fichas |

El ensayo E17 resume competencias, riesgo y participación.

## Fuentes verificadas
- Ley 152 de 1994, arts. 39-40.
- Decretos 1540 de 2020 y 1200 de 2004, compilados en el Decreto 1076.
- Decreto 612 de 2018.
- CPACA, arts. 47-49 y 93-97.
- Ley 507 de 1999, par. 6, y Sentencia C-431 de 2000.
- Decreto 1166 de 2016.
- Ley 1474, art. 76.
- Escazú, art. 5.
- Decreto 1076 de 2015, arts. 2.2.9.3.1.1 a 2.2.9.3.1.17 (Decreto 2099 de 2016, modificado por el Decreto 075 de 2017).
- Decreto 1076 de 2015, arts. 2.2.2.3.2.2 y 2.2.2.3.2.3 (Decreto 852 de 2024 en energía).
- Decreto 1076 de 2015, art. 2.2.3.3.4.14 (modificado por el Decreto 050 de 2018).
- Decreto 2157 de 2017, art. 2.3.1.5.1.2.2, par. 3.

Siguen marcadas «verificar»:
- la Resolución 256 de 2018
- la ISO 14001
- la Ley 1931 de 2018
- el PSMV
- los laboratorios IDEAM
- el IRCA
- la dilución como forma de cumplimiento
- la Ley 1955 de 2019, art. 321 (actualización del 1 % con el IPC): falta confirmar su vigencia después de la Ley 2294 de 2023 y si aplica a licencias de la CAR
- el porcentaje del 1 % que puede ir a formular el POMCA (el curso cita el 10 % de la Resolución 974 de 2007)

Ponderación de referencia: Acuerdo CNSC 188 de 2026, art. 16 (60 / 20 / 20, mínimo 65). Debe confirmarse con el Acuerdo de la CAR Cundinamarca.

## Importar más preguntas (JSON)
```json
{"formato":"car-estudio-v1","nombre":"Mi banco","preguntas":[{"m":"M03","opec":["250015"],"c":"Caso","p":"Para resolver, usted debe","o":[{"t":"correcta","ok":true,"fb":"Por qué"},{"t":"distractor","fb":"Por qué falla"},{"t":"distractor","fb":"Por qué falla"},{"t":"distractor","fb":"Por qué falla"}],"n":"Decreto 1076 de 2015","art":"art. 2.2.3.3.5.5","d":2,"b":3,"f":"cuando","r":"Para recordarlo"}]}
```

## Módulos
- M01 CAR/SINA
- M02 Concesiones
- M03 Vertimientos
- M04 Cauces y rondas
- M05 Calidad y muestreo
- M06 Licencias y cobro
- M07 Medidas preventivas
- M08 Sancionatorio
- M09 Planificación y riesgo
- M10 PQRSD y CPACA
- M11 Informes y SIG
- M12 Excel, BD y Power BI
- M13 Muestreo y aforos
- M14 Comportamentales
- M15 Términos comparados
- M16 Servicio al ciudadano
- M17 Planeación estratégica
- M18 Instrumentos económicos
- M19 Procedimiento administrativo
- M20 Inversión forzosa del 1 %
- M21 MIPG
