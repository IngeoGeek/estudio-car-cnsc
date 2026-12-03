# -*- coding: utf-8 -*-
from _h import Q, C, L, T, MOD, BOTH, H, SAC

# ======================= M07 MEDIDAS PREVENTIVAS Y FLAGRANCIA =======================
m07_micro = [
L('M07L1', 'Naturaleza y tipos de medidas preventivas', '''
Las medidas preventivas buscan **prevenir o impedir** la ocurrencia de un hecho o la continuación de una situación que atente contra el ambiente (Ley 1333, art. 4). Su régimen (art. 32):

- **Ejecución inmediata**, carácter **preventivo y transitorio**, **surten efectos inmediatos**.
- **Contra ellas no procede recurso alguno**.
- Se aplican **sin perjuicio** de las sanciones a que haya lugar: no son sanción.

**Tipos** (art. 36, modificado por el art. 19 de la Ley 2387 de 2024): **decomiso preventivo** de productos, elementos o implementos usados en la infracción; **aprehensión preventiva** de especímenes de fauna y flora; **suspensión** de obra, proyecto o actividad; **realización de estudios y evaluaciones** para establecer el daño y las medidas para corregirlo o compensarlo.

Según la Guía de la Procuraduría (2024), con la reforma la **amonestación escrita pasó a ser sanción**, aunque la lista de medidas preventivas no es taxativa.

**¿Quién las impone?** El Ministerio, las **CAR**, las de desarrollo sostenible, los grandes centros urbanos, la ANLA, Parques Nacionales y demás autoridades ambientales. Además, otras autoridades (alcaldías, Policía, Armada, etc.) pueden imponerlas **a prevención**, y en ese caso **trasladan las actuaciones a la autoridad ambiental competente dentro de los 5 días hábiles** siguientes (art. 2, parágrafo).
''', rec='Preventiva, transitoria, inmediata y sin recurso. No es sanción.', trampa='Contra la medida preventiva no hay reposición; contra el acto que niega la suspensión del art. 18A sí.', fuentes=['L1333', 'GPGN']),
L('M07L2', 'Flagrancia: el acta en sitio (art. 15)', '''
Es tu **función 7** (OPEC 250015) y la **función 3** de la 250013: levantar y suscribir el acta de la medida preventiva en flagrancia.

1. **Acta en el sitio**, con los motivos, el presunto infractor y la medida impuesta.
2. **Firmas:** la firma el **presunto infractor**; si se niega o no sabe firmar, firma **un testigo**; si no hay ninguno, basta la firma del **funcionario** que deja **constancia**.
3. **Legalización** mediante acto administrativo que fija las condiciones de la medida, en un término **no mayor a 3 días**.
4. Legalizada la medida, en **máximo 10 días** se evalúa si hay **mérito para iniciar** el procedimiento sancionatorio (art. 16). Si no lo hay, la medida se **levanta**.

En flagrancia **no cabe indagación preliminar**: la flagrancia ya cumple los supuestos que esa etapa busca verificar (Guía PGN).

**Contenido mínimo del acto que legaliza** (Guía PGN): circunstancias, identificación del presunto infractor, justificación técnica y jurídica, la medida, sus condiciones y los costos a cargo del infractor.
''', rec='Acta en sitio → legalizo en 3 días → en 10 decido si hay mérito → si no, levanto.', trampa='La negativa del infractor a firmar no invalida el acta: firma un testigo o el funcionario deja constancia.', fuentes=['L1333', 'GPGN']),
L('M07L3', 'Medidas a prevención y su traslado', '''
Cuando una **alcaldía**, la **Policía** u otra autoridad con facultad a prevención impone una medida (por ejemplo, decomisa madera en un retén):

- La autoridad que la impuso **traslada las actuaciones** a la autoridad ambiental competente **dentro de los 5 días hábiles** siguientes (art. 2, par.).
- La CAR, como titular de la potestad sancionatoria, **legaliza o levanta** la medida y decide si inicia el procedimiento.
- La medida a prevención **no es** el procedimiento sancionatorio: el procedimiento es de la autoridad ambiental competente.

**Costos:** los gastos de la medida (transporte, almacenamiento, custodia) corren por cuenta del infractor; los bienes no se devuelven sin que se paguen (Ley 1333, art. 34).
''', rec='A prevención: actúa cualquiera con facultad; decide la CAR en 5 días hábiles de traslado.', trampa='La Policía no impone la sanción definitiva: solo la medida a prevención.', fuentes=['L1333', 'GPGN'], v=True),
]
m07_mapa = T('Medidas preventivas', T('Régimen (art. 32)', '!Inmediatas, transitorias, sin recurso', 'Sin perjuicio de la sanción', 'No son sanción'),
  T('Tipos (art. 36, L. 2387)', 'Decomiso preventivo', 'Aprehensión preventiva', '!Suspensión de obra o actividad', 'Estudios y evaluaciones del daño'),
  T('Flagrancia (art. 15)', 'Acta en sitio', '!Firma: infractor → testigo → funcionario con constancia', '!Legalización ≤ 3 días', '!Mérito en ≤ 10 días (art. 16)', 'Sin indagación preliminar'),
  T('A prevención', 'Alcaldía, Policía y otras', '!Traslado a la CAR en 5 días hábiles', 'La CAR legaliza o levanta'),
  T('Levantamiento', 'Cuando desaparecen las causas', 'Sin mérito para iniciar'))
m07_audio = {'t': 'Flagrancia y medidas preventivas', 'txt': '''Estás en una visita en Guaduas y sorprendes a una retroexcavadora sacando material del cauce de una quebrada. Eso es flagrancia, y tu función es levantar el acta.
El acta se hace en el sitio. La firma el presunto infractor. Si se niega, firma un testigo. Y si no hay nadie, firmas tú y dejas constancia. La negativa a firmar no tumba el acta.
Después viene la legalización: un acto administrativo motivado, en un término no mayor a tres días, que fija las condiciones de la medida. Y dentro de los diez días siguientes, la Corporación evalúa si hay mérito para iniciar el procedimiento sancionatorio. Si no hay mérito, la medida se levanta.
Recuerda el régimen de las medidas preventivas: son de ejecución inmediata, preventivas y transitorias, y contra ellas no procede recurso alguno. No son sanción. Los tipos vigentes, tras la Ley 2387 de 2024, son el decomiso preventivo, la aprehensión preventiva, la suspensión de la obra o actividad, y la realización de estudios y evaluaciones del daño.
Si quien impone la medida es la Policía o la alcaldía, a prevención, debe trasladar todo a la Corporación dentro de los cinco días hábiles siguientes. La Corporación es la que decide.
Y en flagrancia no hay indagación preliminar: los hechos ya están a la vista.'''}
m07_qs = [
Q('M07q01', 'Eres Profesional Especializado de recurso hídrico de la Dirección Regional Gualivá. En una visita en Guaduas sorprendes una retroexcavadora extrayendo material del cauce de una quebrada sin ningún permiso. El operario se niega a firmar el acta y no hay vecinos cerca.',
  '¿Cómo queda válidamente suscrita el acta?',
  [('Con tu sola firma como funcionario, dejando constancia de la negativa y de la ausencia de testigos.', 'Ley 1333, art. 15: si el presunto infractor se niega y no hay testigo, basta la firma del funcionario encargado, con constancia.'),
   ('No puede levantarse: sin la firma del infractor el acta no tiene validez.', 'Razón legal falsa: la ley prevé expresamente la negativa.'),
   ('Debes esperar a que llegue la Policía para que firme como autoridad.', 'Atajo con demora: la ley no exige a la Policía y la medida es de ejecución inmediata.')],
  'Ley 1333 de 2009', 'art. 15', 'L1333', d=2, b=3, f='quesigue', r='Infractor → testigo → funcionario con constancia.'),
Q('M07q02', 'El lunes levantaste en Útica un acta de medida preventiva en flagrancia que suspendió un vertimiento de un trapiche a una quebrada. El jueves el área jurídica pregunta hasta cuándo tenía para expedir el acto que la legaliza.',
  '¿Cuál es el término?',
  [('No mayor a 3 días desde el levantamiento del acta.', 'Ley 1333, art. 15: el acta se legaliza mediante acto administrativo en un término no mayor a 3 días.'),
   ('5 días hábiles, como en el traslado de las medidas a prevención.', 'Atajo: confunde el traslado de otra autoridad con la legalización.'),
   ('10 días, que es el plazo para decidir si se inicia el sancionatorio.', 'Confunde la legalización con la evaluación de mérito del art. 16.')],
  'Ley 1333 de 2009', 'art. 15', 'L1333', d=1, b=1, f='cuando', r='Legalizar: 3 días.'),
Q('M07q03', 'La medida del trapiche de Útica quedó legalizada. El coordinador pregunta qué sigue y en qué plazo.',
  '¿Qué respondes?',
  [('Evaluar en un término no mayor a 10 días si hay mérito para iniciar el sancionatorio; si no lo hay, levantar la medida.', 'Ley 1333, art. 16 y Guía PGN 4.8.3: dentro de los 10 días siguientes se evalúa el mérito; sin mérito, se levanta la medida.'),
   ('Abrir indagación preliminar hasta por 6 meses para verificar los hechos.', 'Razón legal falsa: en flagrancia no cabe indagación preliminar, pues los hechos ya están verificados.'),
   ('Formular cargos de inmediato, sin auto de inicio.', 'Atajo: salta la evaluación de mérito y el inicio del procedimiento.')],
  'Ley 1333 de 2009', 'art. 16; Guía PGN 4.8.3', 'GPGN', d=2, b=3, f='quesigue', r='Legalizada: en 10 días, ¿hay mérito?'),
Q('M07q04', 'El representante del trapiche radica reposición contra el acto que legalizó la medida preventiva de suspensión del vertimiento. Alega que perderá la molienda de la semana.',
  '¿Qué procede frente al recurso?',
  [('Indicarle que contra las medidas preventivas no procede recurso alguno.', 'Ley 1333, art. 32: las medidas preventivas son de ejecución inmediata, transitorias y contra ellas no procede recurso alguno.'),
   ('Tramitarlo en efecto suspensivo y reanudar la molienda mientras se decide.', 'Razón legal falsa: aplica la regla general del CPACA a un acto que la ley excluye de recursos.'),
   ('Remitirlo al Ministerio de Ambiente como superior de la CAR.', 'Competencia ajena: la CAR es autónoma y, además, no hay recurso.')],
  'Ley 1333 de 2009', 'art. 32', 'L1333', d=1, b=3, f='quepasa', r='Medida preventiva: sin recurso.'),
Q('M07q05', 'Cambia un hecho del caso del trapiche: el titular no recurre, pero demuestra con fotos y una visita que ya instaló un sistema de tratamiento y que el vertimiento crudo cesó.',
  '¿Cuándo se levanta la medida preventiva?',
  [('Cuando se compruebe que desaparecieron las causas que la motivaron.', 'Ley 1333 (Guía PGN 4.8.3): la medida se levanta cuando se compruebe que desaparecieron las causas que la originaron.'),
   ('Nunca antes de la decisión final del sancionatorio.', 'Razón legal falsa: la medida es transitoria y puede levantarse antes.'),
   ('Automáticamente a los 30 días de impuesta.', 'Atajo: la ley no fija vencimiento automático.')],
  'Ley 1333 de 2009', 'arts. 32 y 35', 'GPGN', d=2, b=3, f='contrastado', r='Se levanta cuando cesa la causa.'),
Q('M07q06', 'La Policía decomisó en un retén de Fusagasugá 40 bloques de madera sin salvoconducto y entregó todo a la estación. Seis días hábiles después, nadie ha enviado el caso a la CAR.',
  '¿Cuál era el deber de la Policía?',
  [('Trasladar las actuaciones a la CAR dentro de los 5 días hábiles siguientes a la imposición de la medida.', 'Ley 1333, art. 2, parágrafo: la autoridad que impone la medida a prevención traslada a la autoridad ambiental competente dentro de los 5 días hábiles siguientes.'),
   ('Imponer la multa y rematar la madera, por tratarse de una medida a prevención.', 'Extralimitación: la sanción corresponde a la autoridad ambiental, previo procedimiento.'),
   ('Guardar la madera hasta que el infractor pague la multa en la estación.', 'Atajo: inventa una sanción y un trámite que la ley no prevé.')],
  'Ley 1333 de 2009', 'art. 2, parágrafo', 'L1333', d=2, b=3, f='quien', r='A prevención: traslado en 5 días hábiles.'),
Q('M07q07', 'En la Dirección Regional Bogotá-La Calera, un compañero del SAC dice: «Ya no existe la amonestación escrita; la Ley 2387 la eliminó del todo».',
  '¿Qué tan acertado está?',
  [('No lo está: con la Ley 2387 la amonestación escrita pasó a ser un tipo de sanción.', 'Ley 1333, art. 40 (mod. art. 17 Ley 2387): la amonestación escrita figura entre las sanciones; Guía PGN 4.7.'),
   ('Lo está: hoy solo existen multas y cierres.', 'Razón legal falsa: desconoce la lista de sanciones del art. 40.'),
   ('Lo está a medias: sigue siendo solo medida preventiva.', 'Norma vieja: así era antes de la reforma.')],
  'Ley 1333 de 2009 (Ley 2387 de 2024)', 'art. 40; Guía PGN 4.7', 'L1333', d=2, b=2, f='comprension', r='Amonestación: hoy es sanción.'),
Q('M07q08', 'Llegas a una finca de Pandi y encuentras una tala reciente de un bosque de galería junto a una quebrada. No hay nadie en el predio y nadie sabe quién taló. Pasaron varias semanas.',
  '¿Qué ruta corresponde?',
  [('No es flagrancia: se documenta en informe técnico y se adelanta indagación preliminar para identificar al presunto infractor.', 'Ley 1333, art. 17: la indagación preliminar verifica la conducta e identifica al presunto infractor; la flagrancia exige sorprender al agente cometiendo el hecho.'),
   ('Levantar acta de flagrancia a nombre del propietario del predio.', 'Atajo: no hubo sorpresa en el hecho y aún no hay identificación del responsable.'),
   ('Archivar, porque sin infractor identificado no hay nada que hacer.', 'Inacción: la indagación existe precisamente para identificarlo.')],
  'Ley 1333 de 2009', 'arts. 15 y 17', 'L1333', d=2, b=4, f='contrastado', r='Sin sorpresa ni infractor: indagación preliminar.'),
Q('M07q09', 'En la visita a una porcícola de Tibacuy que vierte sin tratamiento a una quebrada que abastece un acueducto veredal, el propietario ofrece «pagar ya una multa» para que no le suspendas la actividad.',
  '¿Cuál es la actuación más adecuada?',
  [('Imponer la medida preventiva de suspensión con acta en sitio y explicarle que la sanción solo se decide en el procedimiento.', 'Ley 1333, arts. 15, 32 y 36: la medida es inmediata y no se negocia; la multa es sanción que exige procedimiento (art. 40).'),
   ('Aceptar el ofrecimiento y dejar constancia del pago en el acta.', 'Atajo: no existe multa pactada en campo; además puede configurar una conducta irregular.'),
   ('No imponer medida, porque el propietario mostró voluntad de pagar.', 'Inacción: la voluntad de pagar no detiene el riesgo para el acueducto.')],
  'Ley 1333 de 2009', 'arts. 15, 32, 36 y 40', 'L1333', d=2, b=5, f='mejor', r='En campo: medida, no multa.'),
]
m07_cards = [
C('Contra la medida preventiva cabe…', 'Ningún recurso (art. 32).', 'Ley 1333, art. 32'),
C('Infractor se niega a firmar el acta de flagrancia.', 'Firma un testigo; si no hay, el funcionario deja constancia.', 'Ley 1333, art. 15'),
C('Plazo para legalizar el acta de flagrancia.', 'No mayor a 3 días.', 'Ley 1333, art. 15'),
C('Plazo para decidir si hay mérito tras legalizar.', 'Máximo 10 días; sin mérito, se levanta.', 'Ley 1333, art. 16'),
C('Medida a prevención de la Policía: traslado.', 'A la CAR dentro de 5 días hábiles.', 'Ley 1333, art. 2 par.'),
C('Tipos de medida preventiva tras la Ley 2387.', 'Decomiso, aprehensión, suspensión y estudios del daño.', 'Ley 1333, art. 36'),
C('¿Indagación preliminar en flagrancia?', 'No procede.', 'Guía PGN'),
C('¿Cuándo se levanta la medida preventiva?', 'Cuando desaparecen las causas o no hay mérito para iniciar.', 'Ley 1333, arts. 16 y 35'),
C('Gastos de la medida preventiva.', 'A cargo del infractor; no se devuelven bienes sin pagarlos.', 'Ley 1333, art. 34'),
]
M07 = MOD('M07', '7', 'Medidas preventivas y flagrancia', 'Régimen, tipos, acta en sitio, legalización, mérito y medidas a prevención.', '#FFB3B6', 'oficial', ['250015','250013'],
  {'250015': [7, 11], '250013': [3]}, 'Función literal en ambas OPEC: «levantar y suscribir el acta… en flagrancia (art. 15 Ley 1333)».', 2,
  m07_micro, m07_mapa, m07_audio, m07_qs, m07_cards, comp=['Instrumentación de decisiones', 'Gestión de procedimientos'])

# ======================= M08 PROCEDIMIENTO SANCIONATORIO =======================
m08_micro = [
L('M08L1', 'Indagación, inicio, cesación', '''
### Indagación preliminar (art. 17)
- Busca **verificar la conducta**, determinar si es **infracción** y si hay **eximente**; también puede servir para **identificar** al presunto infractor (Corte Constitucional, citada por la Guía PGN).
- **No es obligatoria** y **no procede en flagrancia ni con confesión** (art. 18).
- Dura **máximo 6 meses** (término perentorio) y no se extiende a hechos distintos; termina en **archivo** o **auto de apertura**.

### Inicio (art. 18)
Auto de inicio que se **notifica** y se **comunica** a la Procuraduría (procuradores judiciales ambientales y agrarios).

### Cesación (arts. 9 y 23)
Causales: 1) **muerte** del investigado o **liquidación** definitiva de la persona jurídica (en este caso aplica el art. 9A); 2) el hecho **no es infracción**; 3) la conducta **no es imputable** al presunto infractor; 4) la actividad está **legalmente amparada o autorizada**. Se declara **antes del auto de cargos**, salvo la muerte.
''', rec='Indagación: hasta 6 meses, solo si hay duda. Cesación: antes de cargos.', trampa='Hay confesión: no se indaga, se formulan cargos.', fuentes=['L1333', 'GPGN']),
L('M08L2', 'Cargos, descargos, pruebas, alegatos y decisión', '''
| Etapa | Regla | Término |
|---|---|---|
| **Formulación de cargos** (art. 24) | Motivada: describe cada conducta, el riesgo o afectación y los agravantes; se notifica | **Sin recurso** |
| **Descargos** (art. 25) | Por escrito, con pruebas o solicitud de pruebas | **10 días hábiles** desde la notificación |
| **Pruebas** (art. 26) | Conducentes, pertinentes y necesarias; también de oficio | **30 días**, prorrogables **una vez hasta 60** con concepto técnico |
| **Alegatos** | Si hubo período probatorio | **10 días** (art. 48 CPACA, según la Guía PGN) |
| **Decisión** (art. 27, mod. L. 2387) | Declara responsabilidad e impone sanción y medidas de corrección y compensación, o **exonera** | **80 días** desde el vencimiento de descargos o alegatos; si se excede, **informar a la Procuraduría** |

**Duración máxima:** iniciado el procedimiento, **no puede extenderse más de 5 años**, prorrogables por resolución motivada en casos complejos (art. 10, parágrafo, Ley 2387 art. 18). Si no se decide, hay **pérdida de competencia**.

**Caducidad de la acción:** **20 años** desde el hecho u omisión; si es continuado, desde el día siguiente a aquel en que cesó.
''', rec='Cargos sin recurso → 10 hábiles de descargos → 30 (+60) de pruebas → 10 de alegatos → 80 para decidir.', trampa='Caducidad (20 años para iniciar) no es lo mismo que la duración máxima (5 años para terminar lo iniciado).', fuentes=['L1333', 'GPGN']),
L('M08L3', 'Sanciones, multa, confesión, terminación anticipada y RUIA', '''
### Sanciones (art. 40, mod. art. 17 Ley 2387)
Amonestación escrita; **multas hasta 100.000 SMMLV**; cierre temporal o definitivo; revocatoria o caducidad de licencia, concesión o permiso; demolición a costa del infractor; decomiso definitivo; restitución de especímenes. **Servicio comunitario y cursos obligatorios** (art. 49): reemplazan la multa **solo** si la capacidad socioeconómica es insuficiente.

### Tasación de la multa
Multa = **B + [(α × i) × (1 + A) + Ca] × Cs**: beneficio ilícito (B), temporalidad (α), grado de afectación o riesgo (i), agravantes y atenuantes (A), costos asociados (Ca) y capacidad socioeconómica (Cs).

### Confesión (Ley 2387, art. 11)
**−30 %** de la multa si confiesa **antes del inicio**; **−15 %** si es **antes de los cargos**. **No aplica en flagrancia.**

### Suspensión y terminación anticipada (art. 18A)
A **petición del investigado**, desde el inicio y **antes del fallo**, para corregir o compensar: la autoridad evalúa en **1 mes**; la propuesta con **garantía** se presenta en **5 días hábiles** tras la suspensión; la suspensión dura **hasta 2 años, prorrogable 1 año**; durante ella **no corre la caducidad**. Si incumple, se levanta la suspensión. Contra la negativa procede **reposición**, que se decide en máximo 10 días hábiles.

### Recursos y firmeza
Contra el acto que pone fin a la investigación: **reposición** y, si hay superior, **apelación**, dentro de los **10 días** siguientes. Si los recursos no se deciden **en un año**, hay **silencio positivo** y pérdida de competencia (CPACA, art. 52).

### RUIA (art. 57)
Registro a cargo del Ministerio de Ambiente; las autoridades reportan las sanciones **en firme** dentro de los **5 últimos días de cada mes**.
''', rec='Confiesa temprano: 30 % antes del inicio, 15 % antes de cargos, nada en flagrancia.', trampa='El servicio comunitario no es una opción libre del infractor: reemplaza la multa solo si no tiene capacidad económica.', fuentes=['L1333', 'L2387', 'GPGN', 'L1437']),
]
m08_mapa = T('Procedimiento sancionatorio', T('Antes', 'Queja, oficio o flagrancia', '!Indagación ≤ 6 meses (no en flagrancia ni con confesión)'),
  T('Procedimiento', 'Auto de inicio (notificar y comunicar a Procuraduría)', 'Cesación: 4 causales, antes de cargos', '!Cargos sin recurso', '!Descargos 10 días hábiles', 'Pruebas 30 (+60)', 'Alegatos 10 días', '!Decisión en 80 días'),
  T('Tiempos de vida', '!Caducidad: 20 años', '!Duración máx.: 5 años (+ prórroga)', 'Recursos: 1 año o silencio positivo'),
  T('Consecuencias', 'Sanciones del art. 40', 'Multa hasta 100.000 SMMLV', 'Servicio comunitario si no hay capacidad', 'RUIA'),
  T('Beneficios', '!Confesión 30 % / 15 % (no en flagrancia)', 'Art. 18A: suspensión hasta 2 años + 1'))
m08_audio = {'t': 'Del auto de inicio a la sanción', 'txt': '''Repasemos la línea de tiempo del procedimiento sancionatorio ambiental tal como quedó con la Ley 2387 de 2024.
Si hay duda sobre los hechos o el responsable, se abre una indagación preliminar de máximo seis meses. No se hace si hubo flagrancia o confesión.
Luego, auto de inicio, que se notifica y se comunica a la Procuraduría. Si aparece una causal de cesación, como que el hecho no es infracción o que la actividad estaba autorizada, se declara antes de formular cargos.
El pliego de cargos debe estar motivado, explicar el riesgo o la afectación y los agravantes, y no admite recurso. El investigado tiene diez días hábiles para presentar descargos. Las pruebas se practican en treinta días, prorrogables por una sola vez hasta sesenta con un concepto técnico. Si hubo pruebas, alegatos por diez días. Y la decisión debe salir en ochenta días; si se excede, se informa a la Procuraduría.
Dos plazos que se confunden: la caducidad, veinte años para iniciar, contados desde el hecho o desde que cesó si es continuado; y la duración máxima, cinco años para terminar lo ya iniciado, prorrogables por resolución motivada.
Las multas llegan hasta cien mil salarios mínimos. La confesión da treinta por ciento de descuento antes del inicio y quince antes de cargos, pero no aplica en flagrancia. Y el nuevo artículo dieciocho A permite suspender el proceso hasta dos años, más uno, si el investigado propone corregir o compensar con garantía.'''}
m08_qs = [
Q('M08q01', 'Eres Profesional Especializado de recurso hídrico en la Dirección Regional Sabana Centro. Llega una queja anónima por un vertimiento en Nemocón, sin dirección exacta ni nombre del responsable. Tu jefe pide abrir de una vez el procedimiento sancionatorio.',
  '¿Qué recomiendas?',
  [('Adelantar indagación preliminar, máximo 6 meses, para verificar la conducta e identificar al presunto infractor.', 'Ley 1333, art. 17: la indagación verifica la ocurrencia de la conducta y si es infracción; también sirve para identificar al presunto infractor (Guía PGN 5.1).'),
   ('Abrir el sancionatorio contra el propietario del predio más cercano.', 'Atajo: imputa sin verificar hechos ni responsable.'),
   ('Archivar la queja por ser anónima.', 'Inacción: la autoridad actúa de oficio frente a hechos con indicios.')],
  'Ley 1333 de 2009', 'art. 17', 'L1333', d=2, b=3, f='quesigue', r='Duda sobre hechos o autor: indagación ≤ 6 meses.'),
Q('M08q02', 'Una indagación preliminar abierta por la Dirección Regional Sumapaz cumplió 6 meses y el profesional a cargo propone «prorrogarla otros 3 meses» porque falta un concepto del IDEAM.',
  '¿Qué procede?',
  [('Decidir: archivar o expedir auto de apertura, porque el término de 6 meses es perentorio.', 'Ley 1333, art. 17 y Guía PGN 5.1: la indagación dura máximo 6 meses y termina con archivo o auto de apertura.'),
   ('Prorrogar por auto motivado hasta que llegue el concepto.', 'Razón legal falsa: la ley no prevé prórroga de la indagación.'),
   ('Suspender la indagación hasta que el IDEAM responda.', 'Atajo: crea una suspensión que la norma no contempla.')],
  'Ley 1333 de 2009', 'art. 17', 'L1333', d=2, b=3, f='cuando', r='Indagación: 6 meses, sin prórroga.'),
Q('M08q03', 'Se notificó el pliego de cargos a una ladrillera de Soacha. Su abogada radica reposición contra el auto de cargos, alegando que la conducta está mal descrita.',
  '¿Qué procede?',
  [('Indicar que contra el acto de formulación de cargos no procede recurso; sus argumentos van en los descargos.', 'Ley 1333, art. 24 (mod. Ley 2387) y Guía PGN 5.4: contra el acto que formula cargos no procede recurso alguno; la defensa se ejerce en descargos (art. 25).'),
   ('Tramitar la reposición y suspender el término de descargos mientras se resuelve.', 'Norma vieja: aplica la lógica anterior a la reforma.'),
   ('Revocar de oficio los cargos para corregirlos y empezar de nuevo.', 'Extralimitación: no hay razón para revocar; el debate es de descargos.')],
  'Ley 1333 de 2009', 'arts. 24 y 25', 'L1333', d=2, b=3, f='quepasa', r='Cargos: sin recurso. Defensa: descargos.'),
Q('M08q04', 'El pliego de cargos de un sancionatorio por vertimientos contra un hotel de Girardot se notificó personalmente el 2 de junio. El hotel pregunta hasta cuándo puede presentar descargos y pedir pruebas.',
  '¿Qué plazo tiene?',
  [('10 días hábiles siguientes a la notificación del pliego.', 'Ley 1333, art. 25.'),
   ('15 días, como una petición de interés particular.', 'Atajo: aplica el término del derecho de petición.'),
   ('30 días, el mismo término del período probatorio.', 'Confunde descargos con pruebas.')],
  'Ley 1333 de 2009', 'art. 25', 'L1333', d=1, b=1, f='cuando', r='Descargos: 10 días hábiles.'),
Q('M08q05', 'En un sancionatorio contra una curtiembre de Villapinzón se decretaron pruebas, entre ellas un muestreo de sedimentos. El laboratorio informa que necesita 50 días adicionales a los 30 iniciales.',
  '¿Qué es posible?',
  [('Prorrogar una sola vez, hasta 60 días, con un concepto técnico que justifique el plazo mayor.', 'Ley 1333, art. 26 y Guía PGN 5.4.3: 30 días prorrogables una sola vez hasta 60, con concepto técnico; la prórroga es para practicar, no para decretar nuevas pruebas.'),
   ('Prorrogar por el tiempo que necesite el laboratorio, sin límite.', 'Razón legal falsa: la prórroga tiene tope.'),
   ('Ninguna prórroga: el período probatorio es improrrogable.', 'Razón legal falsa: la ley sí permite una prórroga.')],
  'Ley 1333 de 2009', 'art. 26', 'L1333', d=2, b=3, f='cuando', r='Pruebas: 30, una prórroga hasta 60.'),
Q('M08q06', 'Vencido el término de alegatos en un sancionatorio de la Dirección Regional Tequendama, el expediente lleva 95 días sin decisión. El director pregunta qué consecuencia tiene.',
  '¿Qué le respondes?',
  [('Que la decisión debía tomarse en 80 días y, al excederse, debe informarse a la Procuraduría General de la Nación.', 'Ley 1333, art. 27 (mod. art. 9 Ley 2387) y su parágrafo.'),
   ('Que el investigado queda exonerado automáticamente por silencio positivo.', 'Razón legal falsa: el silencio positivo del art. 52 del CPACA es para los recursos, no para la decisión de primera instancia.'),
   ('Ninguna: los 80 días son orientativos.', 'Inacción: el parágrafo impone un deber concreto.')],
  'Ley 1333 de 2009', 'art. 27 y parágrafo', 'L1333', d=2, b=3, f='quepasa', r='80 días; si me paso, aviso a la Procuraduría.'),
Q('M08q07', 'Un investigado alega que la acción está caducada porque el vertimiento empezó hace 22 años. La visita muestra que el vertimiento sin permiso continuó hasta hace 3 meses.',
  '¿Qué decides sobre la caducidad?',
  [('No hay caducidad: en conductas continuadas los 20 años se cuentan desde el día siguiente a aquel en que cesó.', 'Ley 1333, art. 10.'),
   ('Hay caducidad: los 20 años corren desde que empezó el vertimiento.', 'Atajo: ignora la regla de la conducta continuada.'),
   ('Hay caducidad: el plazo para sancionar es de 3 años según el CPACA.', 'Norma general desplazada: la Ley 1333 es especial y fija 20 años.')],
  'Ley 1333 de 2009', 'art. 10', 'L1333', d=2, b=4, f='cuando', r='Continuada: 20 años desde que cesó.'),
Q('M08q08', 'Un procedimiento sancionatorio se inició en marzo de 2021 en la Dirección Regional Ubaté y sigue sin decisión en diciembre de 2026. No hubo prórroga motivada.',
  '¿Cuál es el principal riesgo jurídico?',
  [('La pérdida de competencia, porque se superó la duración máxima de 5 años sin prórroga.', 'Ley 1333, art. 10, parágrafo (Ley 2387, art. 18): iniciado el procedimiento, no puede extenderse más de 5 años, prorrogables por resolución motivada; si no se decide, se pierde competencia (Guía PGN 2.1.5).'),
   ('Ninguno, porque la caducidad es de 20 años.', 'Confunde caducidad de la acción con duración máxima del procedimiento.'),
   ('Que la multa se reduzca automáticamente un 50 %.', 'Razón legal falsa: no existe esa reducción.')],
  'Ley 1333 de 2009 (Ley 2387 de 2024)', 'art. 10, parágrafo', 'L2387', d=3, b=4, f='contrastado', r='Iniciado: 5 años para terminar.'),
Q('M08q09', 'Un floricultor de Madrid, antes de que la CAR inicie el procedimiento, reconoce por escrito que hizo un vertimiento sin permiso. Su asesor pregunta qué beneficio obtiene.',
  '¿Qué le indicas?',
  [('Una reducción del 30 % de la multa, por confesar antes del inicio del procedimiento.', 'Ley 2387 de 2024, art. 11 (Guía PGN 5.5.5): 30 % antes del inicio; 15 % antes de la formulación de cargos.'),
   ('Una reducción del 15 %, porque toda confesión da el mismo descuento.', 'Atajo: aplica el porcentaje de la segunda oportunidad.'),
   ('La exoneración total, porque confesar extingue la acción.', 'Razón legal falsa: la confesión reduce la multa, no extingue la responsabilidad.')],
  'Ley 2387 de 2024', 'art. 11', 'L2387', d=2, b=3, f='quepasa', r='Confesión: 30 % antes del inicio; 15 % antes de cargos.'),
Q('M08q10', 'Cambia un hecho: al floricultor lo sorprendiste en flagrancia vertiendo y en el mismo acto reconoció el hecho.',
  '¿Aplica el descuento por confesión?',
  [('No: el beneficio por confesión no aplica en los casos de flagrancia.', 'Ley 2387, art. 11; Guía PGN 5.5.5.'),
   ('Sí, el 30 %, porque confesó antes de que se iniciara el procedimiento.', 'Atajo: ignora la exclusión de la flagrancia.'),
   ('Sí, el 15 %, porque la flagrancia equivale a cargos formulados.', 'Razón legal falsa: inventa una equivalencia.')],
  'Ley 2387 de 2024', 'art. 11', 'L2387', d=2, b=4, f='contrastado', r='Flagrancia: sin descuento por confesión.'),
Q('M08q11', 'Un investigado de escasos recursos, sancionado por tala en ronda en Caparrapí, pide que en lugar de la multa se le imponga servicio comunitario «porque lo prefiere».',
  '¿Cuál es la regla?',
  [('El servicio comunitario y los cursos reemplazan la multa solo si la capacidad socioeconómica del infractor es insuficiente.', 'Ley 1333, art. 49 (mod. art. 21 Ley 2387).'),
   ('Puede elegir libremente entre multa y servicio comunitario.', 'Silla equivocada: la elección no depende de la preferencia del infractor.'),
   ('El servicio comunitario solo procede como medida preventiva.', 'Razón legal falsa: es una sanción.')],
  'Ley 1333 de 2009', 'art. 49', 'L1333', d=2, b=3, f='quepasa', r='Servicio comunitario: solo si no puede pagar.'),
Q('M08q12', 'Una empresa investigada por afectar un humedal en Fúquene propone, antes del fallo, restaurar el humedal y compensar con un plan técnico y una póliza. Pregunta cómo funciona.',
  '¿Qué le explicas?',
  [('Puede pedir la suspensión del procedimiento; la CAR evalúa en 1 mes y, si se suspende, presenta la propuesta con garantía en 5 días hábiles; la suspensión dura hasta 2 años, prorrogable 1.', 'Ley 1333, art. 18A (art. 10 Ley 2387) y Guía PGN 5.5.4.'),
   ('Que la propuesta solo puede presentarse después del fallo, en la etapa de cumplimiento.', 'Razón legal falsa: es antes del fallo.'),
   ('Que la CAR puede imponerle la terminación anticipada de oficio.', 'Razón legal falsa: es a petición del investigado.')],
  'Ley 1333 de 2009 (Ley 2387 de 2024)', 'art. 18A', 'L2387', d=3, b=3, f='quesigue', r='18A: a petición, 1 mes, 5 días, 2 + 1 años.'),
Q('M08q13', 'La sanción impuesta a un balneario de Ricaurte quedó en firme. El abogado de la regional pregunta cuándo debe reportarse al RUIA.',
  '¿Qué respondes?',
  [('Dentro de los 5 últimos días de cada mes, una vez en firme.', 'Guía PGN, cap. VII (RUIA): reporte de sanciones ejecutoriadas dentro de los 5 últimos días de cada mes.'),
   ('Al terminar el año, en un informe consolidado al Ministerio.', 'Atajo: aplaza un reporte periódico.'),
   ('Solo si el sancionado es reincidente.', 'Razón legal falsa: se reportan todas las sanciones.')],
  'Ley 1333 de 2009 y Guía PGN', 'art. 57; Guía PGN cap. VII', 'GPGN', d=2, b=1, f='cuando', r='RUIA: últimos 5 días del mes.'),
Q('M08q14', 'El sancionado interpuso reposición contra la resolución de multa en enero de 2025. En marzo de 2026 la CAR aún no la ha resuelto.',
  '¿Qué ocurrió?',
  [('Se configuró silencio positivo y pérdida de competencia: el recurso se entiende resuelto a favor del recurrente.', 'CPACA, art. 52: los recursos se deciden en un año; si no, se entienden fallados a favor del recurrente (Guía PGN, lecciones aprendidas).'),
   ('Silencio negativo a los 2 meses, y el sancionado ya debió demandar.', 'Norma general desplazada: en sancionatorios rige el art. 52.'),
   ('Nada, porque la CAR puede resolver mientras no haya caducado la acción.', 'Inacción: ignora la pérdida de competencia.')],
  'Ley 1437 de 2011', 'art. 52', 'L1437', d=3, b=4, f='quepasa', r='Recurso sin decidir en 1 año: silencio positivo.'),
Q('M08q15', 'Un compañero afirma que la multa puede imponerse también cuando se incumplen obligaciones de un acto administrativo de la CAR que no tienen contenido ambiental, como no entregar un informe.',
  '¿Qué tan acertado está?',
  [('Lo está: con la Ley 2387, la multa procede por infracciones ambientales y por incumplir obligaciones de actos sin contenido ambiental.', 'Guía PGN 5.5: la reforma permite imponer multa en esos dos supuestos.'),
   ('No lo está: solo se sanciona lo que causa daño ambiental.', 'Razón legal falsa: la infracción incluye la violación de normas y actos administrativos, no solo el daño.'),
   ('Lo está solo si el incumplimiento se repite tres veces.', 'Atajo: inventa una condición.')],
  'Ley 1333 de 2009 (Ley 2387 de 2024)', 'arts. 5 y 40; Guía PGN 5.5', 'GPGN', d=3, b=2, f='comprension', r='Multa: infracción ambiental o incumplimiento de actos.'),
]
m08_cards = [
C('Duración de la indagación preliminar.', 'Máximo 6 meses; termina en archivo o apertura.', 'Ley 1333, art. 17'),
C('Causales de cesación.', 'Muerte o liquidación; no es infracción; no imputable; actividad amparada. Antes de cargos.', 'Ley 1333, arts. 9 y 23'),
C('Recurso contra el pliego de cargos.', 'Ninguno.', 'Ley 1333, art. 24'),
C('Término de descargos.', '10 días hábiles.', 'Ley 1333, art. 25'),
C('Período probatorio.', '30 días; una prórroga hasta 60 con concepto técnico.', 'Ley 1333, art. 26'),
C('Plazo para decidir la responsabilidad.', '80 días; si se excede, informar a la Procuraduría.', 'Ley 1333, art. 27'),
C('Caducidad de la acción sancionatoria.', '20 años; si es continuada, desde que cesó.', 'Ley 1333, art. 10'),
C('Duración máxima del procedimiento iniciado.', '5 años, prorrogables por resolución motivada.', 'Ley 1333, art. 10 par.'),
C('Tope de multa.', '100.000 SMMLV.', 'Ley 1333, art. 40'),
C('Descuentos por confesión.', '30 % antes del inicio; 15 % antes de cargos; no en flagrancia.', 'Ley 2387, art. 11'),
C('Suspensión del art. 18A.', 'A petición; evaluación 1 mes; garantía 5 días hábiles; hasta 2 años + 1.', 'Ley 1333, art. 18A'),
C('Recurso contra la sanción sin decidir en 1 año.', 'Silencio positivo y pérdida de competencia.', 'CPACA, art. 52'),
C('Fórmula de la multa.', 'B + [(α × i) × (1 + A) + Ca] × Cs.', 'Metodología Minambiente · Guía PGN'),
]
M08 = MOD('M08', '8', 'Procedimiento sancionatorio ambiental', 'Indagación, cargos, pruebas, decisión, caducidad, sanciones, confesión, 18A y RUIA.', '#FFC4E1', 'oficial', ['250015','250013'],
  {'250015': [1], '250013': [6]}, 'OPEC 250015 F1 («procedimientos sancionatorios»); transversal a ambas OPEC.', 3,
  m08_micro, m08_mapa, m08_audio, m08_qs, m08_cards)

MODS = [M07, M08]
