# -*- coding: utf-8 -*-
"""Ensayos de estudio por tema, con casos resueltos. Se leen en la pestaña «Leer»."""

GRUPOS = [
 ('agua', 'Recurso hídrico', ['M02', 'M03', 'M04', 'M05', 'M13']),
 ('control', 'Control, licencias y sanción', ['M07', 'M08', 'M06', 'M20', 'M15']),
 ('ciudadano', 'Ciudadano y procedimiento', ['M10', 'M16', 'M19', 'M22']),
 ('entidad', 'La entidad y la planeación', ['M01', 'M09', 'M17', 'M18', 'M21']),
 ('herr', 'Herramientas del profesional', ['M11', 'M12']),
 ('comp', 'Competencias y método', ['M14']),
]

def E(id, grupo, t, mods, min_, md):
    return {'id': id, 'g': grupo, 't': t, 'mods': mods, 'min': min_, 'md': md.strip()}

ENSAYOS = [
E('E00', 'comp', 'Cómo resolver un caso del examen', ['M14', 'M15'], 7, '''
El examen de la CNSC no pregunta definiciones: pone al aspirante en la silla del servidor público y le pide decidir. Cada pregunta es un caso corto que termina en una frase incompleta, y las cuatro opciones la completan. Tres de ellas suenan razonables; solo una aplica la norma a los hechos del caso. Por eso no basta con «saberse» la ley: hay que leer con método.

## El método V-N-C-D

1. **Verbo.** Lee primero la frase incompleta. «Lo que procede es…», «usted debe advertir que…», «la actuación más adecuada es…». El verbo dice si te piden un paso, un plazo, una competencia o un juicio.
2. **Norma.** Identifica la regla que gobierna la situación: ¿es un trámite de concesión, un sancionatorio, una petición, una notificación?
3. **Condiciones.** Subraya mentalmente los hechos que activan la regla: fechas, quién actúa, si hay flagrancia, si el usuario aceptó notificación electrónica, si hay más de 10 peticiones iguales. Los datos de relleno (el municipio, la profesión del usuario) no deciden.
4. **Decisión.** Elige la opción que aplica la regla a esas condiciones, desde la silla de la entidad.

## Las siete trampas que se repiten

- **El atajo:** resuelve rápido saltándose un paso («archivarla de una vez», «darlo por notificado»).
- **La competencia ajena:** la actuación es buena, pero le corresponde a otra autoridad (alcaldía, Ministerio, Fiscalía).
- **Cierta pero no responde:** dice algo verdadero que no contesta lo preguntado.
- **La razón legal falsa:** inventa una regla con apariencia jurídica («porque es de orden público»).
- **La norma vieja:** aplica una regla que cambió (por ejemplo, la amonestación como solo medida preventiva, antes de la Ley 2387).
- **La extralimitación o la inacción:** decide lo que no le toca o espera sin hacer nada.
- **La silla equivocada:** le soluciona el problema al usuario o al regulado y no a la entidad.

## Caso resuelto 1

*En la regional Sumapaz, un avicultor pide verbalmente que le «dejen captar el doble» durante diciembre y ofrece pagar la tasa sobre el mayor volumen. El técnico debe…*

- Verbo: qué debe hacer el técnico.
- Norma: inalterabilidad de las condiciones de la concesión (Decreto 1076, art. 2.2.3.2.8.6).
- Condiciones: la concesión tiene un caudal fijado; el cambio es temporal pero real.
- Decisión: explicar que el aumento exige solicitud formal y autorización previa. La opción «el pago de la tasa legaliza el aumento» es un **atajo**; «puede hacerlo si no afecta a los vecinos» es la **silla equivocada**.

## Caso resuelto 2

*Un compañero afirma: «Si la CAR no contesta una petición en tres meses, el usuario ya tiene lo que pidió». Usted debe concluir que…*

- Verbo: juicio sobre una afirmación.
- Norma: silencio administrativo (CPACA, arts. 83 y 84).
- Condiciones: no hay ley especial que prevea silencio positivo.
- Decisión: no tiene razón; la regla general es el silencio **negativo** y la entidad sigue obligada a decidir. La opción «tiene razón, porque la demora no puede perjudicar al usuario» suena justa, pero es la **silla equivocada**.

## Las preguntas comportamentales

En los casos de comportamiento no hay artículo que memorizar, pero sí un patrón: la mejor respuesta **resuelve el problema por el canal formal, con respeto y con evidencia**. Descarta lo que falsea registros, lo que trata distinto a los usuarios por presión, lo que se queda quieto y lo que pasa por encima del jefe sin avisar.

> Para recordarlo: lee la frase final primero, busca la regla, subraya los hechos que la activan y elige desde la silla de la CAR.
'''),

E('E01', 'agua', 'Las concesiones de aguas, de principio a fin', ['M02'], 9, '''
El agua es un bien de uso público. Nadie es dueño de ella por tener un predio junto a la quebrada: lo que la CAR otorga es un **derecho de uso**, sujeto a condiciones y a un plazo. Entender las concesiones es entender esa idea.

## ¿Cuándo no hace falta concesión?

El **uso por ministerio de la ley** permite a cualquier persona usar el agua que corre por cauces naturales para beber, bañarse, abrevar animales, lavar ropa y fines similares, **sin derivaciones ni máquinas** (Decreto 1076, art. 2.2.3.2.6.1). El balde sí; la manguera con motobomba, no. Además, el uso doméstico de **viviendas rurales dispersas** no requiere concesión, pero sí inscripción en el Registro de Usuarios del Recurso Hídrico (Ley 1955 de 2019, art. 279).

## El trámite

1. Solicitud con fuente, uso, predio, caudal en L/s y el **programa de uso eficiente y ahorro del agua** (PUEAA).
2. Visita ocular a costa del interesado, anunciada con **aviso al menos 10 días antes** en la CAR y en la alcaldía.
3. **Oposición** antes o durante la visita; pruebas en un término que no exceda **30 días**.
4. Decisión dentro de los **15 días** siguientes a la visita o al vencimiento de las pruebas.
5. No se puede usar el agua hasta **construir y obtener aprobación de las obras** de captación.

## Plazo, prelación y cambios

- Plazo máximo de **10 años**; hasta **50** para servicios públicos u obras de interés público o social.
- La **prórroga** se pide en el último año del periodo.
- **Prelación:** primero el consumo humano colectivo, luego el doméstico individual, los usos agropecuarios, la generación eléctrica, la industria, la minería y la recreación. La CAR puede variarla motivadamente según las necesidades de la región.
- Las condiciones no se cambian sin autorización previa; quien compra el predio pide el **traspaso dentro de 60 días**.
- Causales de **caducidad**: entre otras, destinar el agua a otro uso sin autorización y **no usar la concesión durante dos años** (Decreto-ley 2811, art. 62), con derecho de defensa.

## Caso resuelto 1

*Una floricultora pidió concesión antes que el acueducto veredal, pero el caudal no alcanza para ambos.* La prelación manda: primero el acueducto. El orden de radicación no es criterio. Distractor típico: «repartir en partes iguales».

## Caso resuelto 2

*Un ganadero compró una finca con concesión y cuatro meses después sigue captando sin avisar.* El traspaso requería autorización y debía pedirse en 60 días. Distractor: «la concesión viene con el predio», que es la lógica del regulado.

## Caso resuelto 3

*Un hotel capta con motobomba temporal mientras «termina la obra» aprobada en la concesión.* No podía usar el agua sin obra aprobada. Distractor: «la resolución ya está en firme».

> Para recordarlo: balde sí, motobomba no; aviso 10 días antes; 30 para pruebas, 15 para decidir; 10 años la regla; traspaso en 60; dos años sin uso, caducidad.
'''),

E('E02', 'agua', 'Vertimientos: permiso, plazos y prohibiciones', ['M03', 'M05'], 9, '''
Verter es incorporar aguas residuales a un cuerpo de agua o al suelo. La regla de oro: **quien vierte a aguas superficiales, marinas o al suelo necesita permiso** (Decreto 1076, art. 2.2.3.3.5.1). Quien vierte al alcantarillado público responde ante el **prestador del servicio**, que le exige la norma y le informa a la autoridad ambiental cuando hay incumplimiento.

## El permiso y sus plazos

La secuencia de días hábiles se memoriza como **10 · 10 · 30 · 8 · 20**:

| Etapa | Término |
|---|---|
| Revisar que la documentación esté completa | 10 días hábiles |
| El usuario completa lo que falte | 10 días hábiles |
| Estudio y visita técnica | 30 días hábiles |
| Informe técnico | 8 días hábiles |
| Resolución, después del auto de trámite | Máximo 20 días hábiles |

El permiso dura **máximo 10 años** y su **renovación** se pide en el **primer trimestre del último año**. Entre los requisitos están la caracterización del vertimiento y el **plan de gestión del riesgo para el manejo del vertimiento**, que prepara la respuesta ante fallas del sistema de tratamiento. Si el permiso se otorga con una caracterización presuntiva, la resolución fija el plazo para validarla. En vertimientos al suelo se delimita el **polígono** con coordenadas.

## Lo que está prohibido

No se admiten vertimientos en las cabeceras de las fuentes ni **aguas arriba de bocatomas** de agua potable, en el tramo que fije la autoridad, aunque el efluente cumpla los límites. Cumplir la Resolución 631 no levanta una prohibición de ubicación.

## La Resolución 631 de 2015

Fija los límites para vertimientos a **aguas superficiales y alcantarillado**, por sector productivo. **No aplica al suelo ni al mar.**

## La tasa retributiva

Es un **instrumento económico**, no una sanción: se cobra por la **carga contaminante** vertida (DBO5 y SST) aunque el usuario cumpla la norma, y su recaudo se destina a descontaminación y monitoreo. Carga = caudal × concentración × tiempo. Ejemplo: 5 L/s con DBO5 de 200 mg/L durante 24 horas da 86,4 kg/día.

## Caso resuelto 1

*Un hotel propone verter tratado unos metros arriba de la bocatoma de un acueducto veredal.* Se recomienda negar en ese punto. Distractor: «otorgarlo con mejor tratamiento».

## Caso resuelto 2

*Un avicultor con permiso vigente se niega a pagar la tasa porque cumple la norma.* La tasa grava la carga, tenga o no permiso.

## Caso resuelto 3

*Una curtiembre presenta caracterización de un laboratorio no acreditado.* No sirve como prueba de cumplimiento; se requiere una nueva con laboratorio acreditado por el IDEAM.

> Para recordarlo: 10·10·30·8·20; 10 años; renovación en el primer trimestre del último año; bocatoma: prohibido; la 631 no aplica al suelo; la tasa no es sanción.
'''),

E('E03', 'agua', 'Cauces, rondas y áreas forestales protectoras', ['M04'], 6, '''
Los cauces y sus orillas cumplen funciones hidráulicas y ecológicas que el ordenamiento protege con tres figuras que conviene no confundir.

## Las tres figuras

- **Faja paralela (bien del Estado):** hasta **30 metros** de ancho junto al cauce permanente de ríos y lagos; es inalienable e imprescriptible (Decreto-ley 2811, art. 83, lit. d).
- **Áreas forestales protectoras (deber del propietario):** al menos **100 metros a la redonda de los nacimientos**; una faja no inferior a **30 metros a cada lado** de ríos y quebradas, **permanentes o no**; y terrenos con pendientes superiores al **100 %** (Decreto 1076, art. 2.2.1.1.18.2).
- **Ronda hídrica:** la faja de hasta 30 metros **más un área aferente** de protección que la autoridad ambiental **acota** con criterios técnicos (Ley 1450 de 2011, art. 206; Decreto 2245 de 2017).

## Ocupar el cauce

Toda obra que ocupe el cauce de una corriente requiere **autorización** de la autoridad ambiental, también si la ejecuta un municipio o un departamento. Hay excepciones puntuales, como la ocupación transitoria de playas para la pesca de subsistencia o los dragados de navegabilidad del Ministerio de Transporte, que se coordinan con la autoridad.

## Caso resuelto 1

*Un propietario quiere construir a 40 metros de un nacimiento porque «la ronda es de 30».* Alrededor de los nacimientos la protección es de al menos 100 metros. Distractor: aplicar los 30 metros de las quebradas.

## Caso resuelto 2

*Un constructor alega que una quebrada intermitente no necesita franja.* La norma protege los cauces «permanentes o no». Distractor: «solo en invierno».

## Caso resuelto 3

*Un finquero levantó un muro dentro del cauce tras una creciente.* Se documenta en el informe técnico con localización y evidencia, y se recomiendan las medidas preventivas y el sancionatorio. Distractor: «legalizar la obra con fecha anterior».

> Para recordarlo: 100 m nacimientos; 30 m cauces, aunque sean intermitentes; ronda = faja + área aferente; obra en cauce = autorización, aunque sea pública.
'''),

E('E04', 'agua', 'Muestreo, calidad del agua y aforos para el profesional', ['M05', 'M13'], 8, '''
Un concepto técnico vale lo que valgan sus datos. El profesional de recurso hídrico debe saber **qué muestra tomar, cómo conservarla y cuánto tiempo tiene** para llevarla al laboratorio, y debe saber aforar.

## Tipo de muestra

- **Puntual:** representa un instante. Sirve para parámetros que cambian rápido o que no se pueden mezclar (grasas y aceites, coliformes, pH).
- **Compuesta:** mezcla alícuotas durante la jornada; si el caudal varía, las alícuotas deben ser **proporcionales al caudal**. Es la adecuada para DBO5, DQO y SST en vertimientos variables.

## Preservación y tiempos (referencia EPA, 40 CFR 136)

| Parámetro | Preservación | Tiempo máximo |
|---|---|---|
| pH, temperatura, oxígeno con sonda | — | Inmediato, en campo |
| Coliformes | Refrigerar | 8 horas |
| DBO5 | Refrigerar, **sin ácido** | 48 horas |
| SST | Refrigerar | 7 días |
| DQO | Refrigerar y acidificar | 28 días |
| Grasas y aceites | Vidrio, acidificar | 28 días |
| Metales | Acidificar con HNO3 | 6 meses |

La **cadena de custodia** documenta quién tomó, preservó, transportó y recibió cada muestra. Sin ella, los resultados pierden valor probatorio. Los análisis deben venir de **laboratorios acreditados por el IDEAM**.

## Lectura de resultados

La DQO debe ser **mayor o igual** que la DBO5. Una relación DBO5/DQO cercana a 0,5 indica agua biodegradable (típica de aguas domésticas); una relación baja indica aportes difíciles de degradar biológicamente.

## Aforos

- **Volumétrico:** Q = volumen ÷ tiempo. Ideal para caudales pequeños en tuberías o mangueras (20 litros en 8 segundos = 2,5 L/s).
- **Área-velocidad:** Q = área × velocidad media. Una sección de 2,0 m × 0,4 m con 0,5 m/s da 0,4 m³/s = **400 L/s**.
- Conversión clave: 1 m³/s = 1.000 L/s; un día tiene 86.400 segundos.

## Caso resuelto

*Las muestras de un vertimiento llegarán al laboratorio 30 horas después de tomadas.* El parámetro comprometido son los **coliformes** (8 horas). La DBO5 todavía estaría en su plazo de 48 horas. Distractor: «la DQO debe analizarse en 24 horas».

> Para recordarlo: coliformes 8 h, DBO 48 h, SST 7 d, DQO 28 d; la DBO no se acidifica; DQO ≥ DBO; Q = V/t o Q = A × v.
'''),

E('E05', 'control', 'Medidas preventivas y flagrancia', ['M07'], 7, '''
La medida preventiva es la herramienta para **detener el riesgo ya**. No es una sanción ni un juicio sobre la responsabilidad: es una actuación transitoria, de ejecución inmediata, contra la que **no procede recurso alguno** (Ley 1333, art. 32).

## Las medidas

Decomiso preventivo, aprehensión preventiva de especímenes, suspensión de obra, proyecto o actividad, y realización de estudios y evaluaciones del daño (Ley 1333, art. 36, modificado por la Ley 2387). La amonestación escrita **pasó a ser una sanción** con la Ley 2387.

## La flagrancia, paso a paso

1. En el sitio se levanta un **acta**, firmada por el presunto infractor. Si se niega, firma un testigo; si no hay testigo, firma **solo el funcionario**, dejando constancia.
2. La medida se **legaliza** por acto administrativo en un término **no mayor a 3 días**.
3. Dentro de los **10 días** siguientes se evalúa si hay **mérito** para iniciar el procedimiento sancionatorio; si no lo hay, se levanta la medida.

Cuando otra autoridad (Policía, inspección, alcaldía) impone una medida **a prevención**, debe **trasladar** lo actuado a la autoridad ambiental competente dentro de los **5 días hábiles** siguientes.

Las medidas se **levantan** cuando se comprueba que desaparecieron las causas que las originaron.

## Caso resuelto 1

*Una retroexcavadora extrae material del cauce sin permiso; el operario se niega a firmar y no hay vecinos.* El acta queda válida con la sola firma del funcionario y la constancia. Distractor: «sin firma del infractor no hay medida».

## Caso resuelto 2

*El dueño de un trapiche ofrece «pagar ya una multa» para que no le suspendan el vertimiento.* Se suspende con acta; la sanción solo llega al final del procedimiento. Distractor: aceptar el pago.

## Caso resuelto 3

*Se encuentra una tala reciente sin nadie en el predio.* No hay flagrancia ni infractor identificado: informe técnico e **indagación preliminar**.

> Para recordarlo: medida = inmediata, transitoria y sin recurso; acta en el sitio; 3 días para legalizar; 10 para el mérito; 5 hábiles para trasladar lo impuesto a prevención.
'''),

E('E06', 'control', 'El procedimiento sancionatorio ambiental', ['M08', 'M15'], 10, '''
La Ley 1333 de 2009, modificada por la Ley 2387 de 2024, regula cómo el Estado sanciona las infracciones ambientales. Es un procedimiento **especial**: donde dice algo distinto del CPACA, manda ella. Su rasgo más particular es que **se presume la culpa o el dolo** del infractor, quien puede desvirtuarla.

## La ruta

| Etapa | Término y regla |
|---|---|
| Indagación preliminar | Máximo **6 meses**; termina en archivo o apertura. No procede en flagrancia ni es obligatoria si los hechos y el autor ya son claros |
| Inicio | Auto motivado; cualquier persona puede intervenir y aportar pruebas |
| Formulación de cargos | Motivada; **no admite recurso** |
| Descargos | **10 días hábiles** desde la notificación del pliego |
| Pruebas | **30 días**, prorrogables una vez hasta **60** con concepto técnico |
| Alegatos | 10 días (CPACA, art. 48) |
| Decisión | **80 días**; si se excede, se informa a la Procuraduría |
| Recursos contra la sanción | Se resuelven en **1 año** o hay silencio positivo y pérdida de competencia (CPACA, art. 52) |

## Tiempo: dos plazos distintos

- **Caducidad de la acción:** **20 años** desde el hecho; si la conducta es continuada, desde el día siguiente a que cesó.
- **Duración máxima del procedimiento iniciado:** **5 años**, prorrogables por resolución motivada.

## Beneficios y alternativas

- **Confesión:** reduce la multa **30 %** si es antes del inicio y **15 %** si es antes de los cargos. **No aplica en flagrancia.**
- **Corrección o compensación (art. 18A):** a petición del investigado, desde el inicio y antes del fallo; la CAR evalúa en **1 mes**; garantía en 5 días hábiles; suspensión hasta **2 años**, prorrogable 1; mientras tanto no corre la caducidad.
- **Servicio comunitario y cursos:** reemplazan la multa solo si la **capacidad socioeconómica** del infractor es insuficiente.

## Cesación y registro

El procedimiento cesa por muerte del investigado o liquidación de la persona jurídica, porque el hecho no es infracción, porque la conducta no es imputable o porque la **actividad estaba legalmente amparada**. Las sanciones en firme se reportan al **RUIA** del Ministerio dentro de los últimos 5 días de cada mes.

## Caso resuelto 1

*Un vertimiento empezó hace 22 años y siguió hasta hace 3 meses.* No hay caducidad: en conductas continuadas se cuenta desde que cesó.

## Caso resuelto 2

*La abogada de una ladrillera interpone reposición contra el pliego de cargos.* No procede; sus argumentos van en los descargos, en 10 días hábiles.

## Caso resuelto 3

*Un procedimiento lleva más de cinco años sin prórroga motivada.* El riesgo es la pérdida de competencia; la caducidad de 20 años no lo salva.

> Para recordarlo: 6 meses de indagación · 10 hábiles de descargos · 30 (+60) de pruebas · 80 para decidir · 20 años de caducidad · 5 años de duración.
'''),

E('E07', 'control', 'Licencias, seguimiento y cobro de servicios', ['M06'], 6, '''
La licencia ambiental autoriza un proyecto con impactos significativos y fija las obligaciones para prevenirlos, mitigarlos, corregirlos y compensarlos. El profesional de la CAR participa en su evaluación y, sobre todo, en su **seguimiento**.

## Evaluación del estudio de impacto ambiental

Acto de inicio; visita, si se requiere, dentro de **20 días hábiles**; reunión para pedir **información adicional por una sola vez**, que el solicitante entrega en **1 mes** prorrogable; decisión en **30 días hábiles**. Si se convoca audiencia pública ambiental, los términos se suspenden.

## Seguimiento

Primera visita a más tardar **2 meses** después de iniciada la construcción; pronunciamiento sobre los informes de cumplimiento ambiental en máximo **3 meses**. Si el titular quiere usar recursos no previstos, generar impactos adicionales o intensificar el uso, debe tramitar la **modificación de la licencia** antes de hacerlo; el informe de cumplimiento no sirve para eso.

## Compensaciones

Las compensaciones por pérdida de biodiversidad se hacen con acciones ecológicas en **ecosistemas equivalentes** al afectado y con **adicionalidad**, según el manual de compensaciones del componente biótico; no se reemplazan por pagos en dinero.

## Cobro de evaluación y seguimiento

La tarifa recupera el costo del servicio: honorarios, viáticos, análisis y un porcentaje de administración (Ley 633, art. 96). Sus topes dependen del valor del proyecto: **0,6 %** hasta 2.115 SMMLV, **0,5 %** entre 2.115 y 8.458, y **0,4 %** por encima.

## Caso resuelto

*Una planta de concreto licenciada quiere captar de una quebrada no prevista.* Debe modificar la licencia. Distractores: «tramitar una concesión aparte sin tocar la licencia» o «informarlo en el ICA».

> Para recordarlo: información adicional una sola vez; visita de seguimiento en 2 meses; ICA en 3; cambio relevante = modificación; topes 0,6 / 0,5 / 0,4 %.
'''),

E('E08', 'ciudadano', 'El derecho de petición sin enredos', ['M10'], 9, '''
**Toda actuación que una persona inicia ante la autoridad es una petición**, aunque no la llame así ni cite la Constitución. La queja, el reclamo, la solicitud de documentos o la consulta son modalidades del mismo derecho, y cada una tiene su término (Ley 1755 de 2015).

## Términos

| Modalidad | Término |
|---|---|
| Regla general (quejas, reclamos, solicitudes) | **15 días** |
| Documentos e información | **10 días**; si no responde, ya no puede negarlos y entrega copias en **3 días** |
| Consultas (conceptos) | **30 días**; el concepto no es obligatorio |
| Entre autoridades | **10 días** |
| Información ambiental | **10 días hábiles** (Ley 99, art. 74) |

Si no se puede responder a tiempo, se avisa **antes del vencimiento**, con los motivos y un nuevo plazo que **no supere el doble** del inicial. Un acuse de «remitido al área técnica» no es respuesta: la respuesta debe ser **de fondo, clara y congruente**.

## Peticiones con problemas

- **Incompleta:** se requiere dentro de los 10 días; el peticionario tiene **1 mes** (prorrogable por otro igual si lo pide a tiempo). Si no completa, **desistimiento tácito** por acto motivado, contra el que solo procede reposición. Nunca se devuelve por incompleta, ni se pide lo que ya está en los archivos de la entidad.
- **Oscura:** se pide aclarar en 10 días; si no, se archiva.
- **Irrespetuosa:** se rechaza.
- **Reiterativa ya resuelta:** se remite a la respuesta anterior.
- **Sin competencia:** si es verbal, se informa de inmediato; si es escrita, se **remite en 5 días** con copia al peticionario.
- **Más de 10 peticiones análogas:** una respuesta única publicada en un diario y en la web.

## Reserva

La información pública solo se niega con una **norma legal** que la proteja, en decisión **motivada**. Si el peticionario **insiste**, el expediente va al juez administrativo, que decide en 10 días. Cuando solo una parte es reservada, se entrega el resto (divulgación parcial).

## Caso resuelto 1

*Un usuario pidió copia de un informe y pasaron 11 días hábiles sin respuesta.* Ya no puede negarse; copias en 3 días. Distractor: «silencio negativo».

## Caso resuelto 2

*Ocho vecinos presentan peticiones idénticas.* No se puede usar la respuesta única publicada, que exige más de 10; se responde a cada uno.

## Caso resuelto 3

*Un expediente tiene un anexo con secreto industrial.* Se entrega el expediente y se niega motivadamente solo el anexo.

> Para recordarlo: 15 · 10 · 30; 3 días tras el silencio de documentos; prórroga antes de vencer y hasta el doble; incompleta: 10 días para requerir y 1 mes para completar; sin competencia: 5 días.
'''),

E('E09', 'ciudadano', 'Notificación, recursos y silencio administrativo', ['M10', 'M19'], 9, '''
Una decisión que no se notifica bien **no produce efectos** frente al interesado. Por eso la notificación es el puente entre el acto y su cumplimiento, y su error más común es pensar que basta con «subirlo al sistema».

## Cómo se notifica (CPACA)

1. **Electrónica**, solo si el usuario **aceptó** ese medio; queda surtida cuando **accede** al acto (art. 56).
2. Si no hay otro medio más eficaz, **citación dentro de los 5 días** siguientes a la expedición (art. 68).
3. Si a los 5 días del envío de la citación no comparece, **aviso** con copia íntegra; se entiende surtido **al finalizar el día siguiente a la entrega** (art. 69).
4. En la notificación personal se indican los **recursos, ante quién y en qué plazo**; si falta algo, la notificación es inválida (art. 67).
5. Si el usuario recurre o muestra que conoce el acto, queda notificado por **conducta concluyente** (art. 72).
6. Terceros afectados de domicilio desconocido: parte resolutiva en la web y en un medio masivo (art. 73).

## Recursos

- **Reposición** ante quien decidió; **apelación** ante el superior; **queja** cuando se rechaza la apelación, en 5 días.
- Se presentan **en la diligencia o dentro de los 10 días** siguientes; contra el silencio, en cualquier tiempo si no se acudió al juez.
- No proceden contra actos de **trámite**, preparatorios o de ejecución, ni contra el que decide pruebas.
- Efecto **suspensivo**: el acto no se ejecuta mientras se resuelven. Pruebas en el recurso: máximo **30 días**; si hay otra parte, traslado de 5 días.
- Si quien debe recibirlo se niega, se presenta ante el **personero o el procurador**.
- El acto queda **en firme** el día siguiente al vencimiento del plazo si no se recurrió.

## Silencio

- Petición sin decisión en **3 meses**: **negativo**.
- Recurso sin decisión en **2 meses**: negativo.
- Positivo solo donde una **ley especial** lo diga; en los sancionatorios, los recursos se deciden en 1 año o se entienden a favor del recurrente.

## Caso resuelto

*Una floricultura aceptó notificación electrónica; abrió el correo cuatro días después del envío y recurrió nueve días después de abrirlo.* El recurso es oportuno: la notificación se surtió al acceder. Distractor: contar desde el envío.

> Para recordarlo: citación en 5, aviso tras 5, surtida al día siguiente; 10 días para recurrir; queja en 5; petición 3 meses y recurso 2 meses: el silencio dice no.
'''),

E('E10', 'ciudadano', 'Servicio al ciudadano y participación ambiental', ['M16'], 7, '''
El servidor del SAC es la cara de la Corporación. Su trabajo no es decidir el fondo de los asuntos, sino **recibir bien, orientar con claridad, radicar y remitir**, de modo que nadie se quede sin respuesta.

## La petición verbal (Decreto 1166 de 2016)

Lo que el ciudadano dice en la ventanilla o por teléfono **es una petición**. Se deja **constancia** y se radica de inmediato: radicado, fecha y hora, peticionario, objeto, funcionario responsable y la anotación de que fue verbal. Si faltan documentos, se le dice, **sin rechazar** la radicación. Nunca se le exige «traerlo por escrito». Si solo pregunta a dónde ir, se le orienta sin constancia. Si la CAR no es competente y el ciudadano insiste, se radica y se remite. Si habla en su **lengua nativa** y no hay intérprete, se graba para traducir y responder.

## Deberes de atención (CPACA, arts. 5 y 7)

Atención personal mínimo **40 horas** a la semana; se atiende a **todos los que ingresaron** dentro del horario; turnos, pero **sin perjuicio de la atención preferente** a gestantes, adultos mayores, personas con discapacidad y niños; **carta de trato digno actualizada cada año**.

## Quejas y control (Ley 1474, art. 76)

Al menos una dependencia tramita quejas, sugerencias y reclamos; la **oficina de control interno** vigila e informa **cada semestre**; en la web hay un enlace para quejas y un espacio para **denunciar corrupción**.

## Participación ambiental

Cualquier persona puede **intervenir** en un trámite ambiental sin demostrar interés (Ley 99, art. 69). La **audiencia pública ambiental** la piden, entre otros, el alcalde, el gobernador, el Procurador o el Defensor del Pueblo, o **100 personas o 3 entidades sin ánimo de lucro**. La información ambiental se entrega en **10 días hábiles**; el Acuerdo de Escazú fija un máximo regional de 30, pero **no rebaja** la garantía nacional.

## Caso resuelto 1

*A las 4:58 p. m. hay seis personas dentro de la sede, que cierra a las 5:00.* Se atiende a las seis.

## Caso resuelto 2

*Dieciocho quejas de distintos vecinos por los mismos olores de porcícolas.* No son reiterativas: son un patrón que se consolida y se propone atender con el área técnica.

> Para recordarlo: verbal = petición; nunca «tráigalo por escrito»; 40 horas; turno + preferente; carta cada año; control interno cada semestre; audiencia: 100 personas o 3 ESAL.
'''),

E('E11', 'ciudadano', 'Procedimiento administrativo general y revocación directa', ['M19'], 7, '''
El CPACA es la norma general de las actuaciones administrativas. Se aplica cuando no hay una ley especial; por eso conviene saber dónde coincide y dónde se separa de la Ley 1333.

## Principios que más se preguntan (art. 3)

- **Economía:** obtener el resultado con el mínimo de actuaciones y gastos.
- **Celeridad:** impulsar de oficio, sin dilaciones; **no** autoriza a decidir sin competencia.
- **Eficacia:** remover los obstáculos puramente formales; lo formal no tumba lo sustancial.
- **Imparcialidad e igualdad:** sin preferencias por presión, cercanía o influencia.

## El sancionatorio general (arts. 47 a 52)

Descargos en **15 días**; pruebas hasta **30 días** (60 si hay tres o más investigados o pruebas en el exterior); alegatos **10 días**; decisión en **30 días**; caducidad de **3 años**. Aceptar la infracción antes del decreto de pruebas es un **atenuante**. En lo ambiental **no** se usan estos plazos: rige la Ley 1333 (10 días hábiles de descargos y 20 años de caducidad).

## Corrección de errores (art. 45)

Los errores aritméticos, de digitación o de transcripción se corrigen **en cualquier tiempo**, sin cambiar el sentido de la decisión y **sin revivir términos** para demandar.

## Revocación directa (arts. 93 a 97)

- Causales: oposición manifiesta a la Constitución o a la ley, contrariedad con el interés público y agravio injustificado.
- A solicitud de parte **no procede por ilegalidad** si el peticionario usó los recursos.
- Procede aun demandado el acto, **mientras no se haya notificado el auto admisorio**.
- Se resuelve en **2 meses** y **no revive términos**.
- Un acto particular que reconoció un derecho no se revoca sin el **consentimiento previo, expreso y escrito** del titular; si se niega y el acto es ilegal, la entidad lo **demanda**.

## Caso resuelto

*La CAR advierte que una resolución que reconoció un derecho a un usuario es ilegal, y el usuario se niega a consentir la revocación.* La CAR debe demandar su propio acto. Distractor: «revocarlo porque prima la legalidad».

> Para recordarlo: CPACA 15 · 30/60 · 10 · 30 y 3 años; Ley 1333 10 hábiles y 20 años; revocación: 2 meses, consentimiento y nunca revive términos.
'''),

E('E12', 'entidad', 'La CAR dentro del SINA', ['M01'], 6, '''
La Corporación Autónoma Regional de Cundinamarca es la **máxima autoridad ambiental en su jurisdicción**. Entender su naturaleza evita caer en la trampa más común del examen: suponer que la gobernación, el municipio o el Ministerio son sus «jefes».

## Naturaleza

Las CAR son entes corporativos públicos con **autonomía administrativa y financiera**, patrimonio propio y personería jurídica (Ley 99, art. 23). No están subordinadas a la gobernación ni al Ministerio: el Ministerio fija la política, pero **no resuelve sus recursos**.

## Jurisdicción

Bogotá y Cundinamarca, salvo los municipios de CORPOGUAVIO y CORPORINOQUIA, más seis municipios de Boyacá (Chiquinquirá, Saboyá, San Miguel de Sema, Caldas, Buenavista y Ráquira). En el **perímetro urbano de Bogotá**, la autoridad ambiental es la **distrital** (Ley 99, arts. 33 y 66).

## Funciones clave (art. 31)

Otorgar concesiones, permisos y licencias; evaluar, controlar y hacer seguimiento a los usos del agua, el suelo y el aire; imponer medidas preventivas y sanciones; fijar directrices de manejo de cuencas.

## Principios

- **Rigor subsidiario:** las normas locales pueden ser **más estrictas, nunca más flexibles** (art. 63).
- **Precaución:** ante peligro de daño grave e irreversible, la falta de certeza científica no impide actuar.
- **Participación:** cualquier persona puede intervenir sin demostrar interés.

## Caso resuelto

*Un ganadero de Guasca radica una queja en la sede de Almeidas y Guatavita porque le queda más cerca.* Guasca es jurisdicción de CORPOGUAVIO: la queja se remite en 5 días, con copia.

> Para recordarlo: autónoma, no subordinada; Bogotá urbana = autoridad distrital; seis municipios de Boyacá; local más estricta sí, más flexible no.
'''),

E('E13', 'entidad', 'Planificación ambiental, ordenamiento y riesgo', ['M09', 'M17'], 8, '''
La CAR planifica en varios horizontes y, además, influye en el ordenamiento de los municipios. Estas piezas encajan así:

## Los instrumentos de la CAR

- **PGAR:** largo plazo, **mínimo 10 años**, aprobado por el Consejo Directivo.
- **Plan de Acción Cuatrienal:** el director lo presenta en **audiencia pública** y para aprobación del Consejo Directivo dentro de los **4 primeros meses** del periodo; cada **abril** hay audiencia de seguimiento. Si el director cambia a mitad de periodo, el nuevo **continúa** el plan y puede proponer ajustes en el mes siguiente.
- **Presupuesto anual**, concordante con el plan de acción.

## Cuencas y agua

El **POMCA** es norma de superior jerarquía y **determinante ambiental** del ordenamiento territorial. Sus fases: aprestamiento, diagnóstico, prospectiva y zonificación ambiental, formulación, ejecución, y seguimiento y evaluación. El **programa de uso eficiente y ahorro del agua** es **quinquenal**.

## El POT y la CAR

El municipio somete a la CAR los asuntos ambientales de su POT; la CAR tiene **30 días** para concertarlos y **no hay silencio positivo** si no se pronuncia (Sentencia C-431 de 2000).

## Gestión del riesgo

Es responsabilidad de todas las autoridades. La CAR apoya a los municipios en el conocimiento y la reducción del riesgo de forma **complementaria y subsidiaria**: no los reemplaza en la atención de emergencias (Ley 1523, art. 31).

## Planes territoriales y de la entidad

El plan de desarrollo municipal va al Consejo Territorial de Planeación a más tardar **2 meses** después de la posesión; el consejo conceptúa en **1 mes** y su concepto **no obliga**; el plan va al concejo en los **4 primeros meses** y, si no decide en un mes, el alcalde lo adopta por decreto. Cada entidad integra sus doce planes institucionales al plan de acción y lo publica a más tardar el **31 de enero**.

## Caso resuelto

*Un concejo propone suelo de expansión urbana en una zona que el POMCA clasifica como de protección.* La CAR sostiene que el POMCA prevalece como determinante ambiental.

> Para recordarlo: PGAR ≥ 10 años; PAC en 4 meses con audiencia y seguimiento en abril; POMCA manda sobre el POT; 30 días de concertación sin silencio positivo; en riesgo, la CAR apoya y no reemplaza.
'''),

E('E14', 'herr', 'Informes técnicos, SIG y datos', ['M11', 'M12'], 6, '''
El informe técnico es la prueba sobre la que se decide un permiso o una sanción. Si es vago, todo lo que se construye encima es débil.

## Un buen informe técnico

- **Hechos medibles**, no adjetivos: punto georreferenciado, tipo de captación, caudal aforado, fotos con fecha y hora.
- **Coordenadas con su sistema de referencia** (el oficial es Magna-Sirgas, origen nacional). Sin sistema de referencia, el punto no se puede ubicar con certeza.
- **Conclusión técnica** separada de la recomendación jurídica: el técnico describe y recomienda; decide quien tiene la competencia.

## Datos que no se equivocan

- En Excel, las búsquedas por clave van con **coincidencia exacta** (BUSCARX o BUSCARV con FALSO). La fecha de vencimiento a 15 días hábiles se calcula con **DIA.LAB** y una lista de festivos.
- En bases de datos, la información que se repite (titulares, expedientes) va en **tablas relacionadas** unidas por claves; para filtrar resultados agrupados se usa **HAVING**.
- En Power BI, los totales que deben responder a filtros son **medidas DAX**; los porcentajes se calculan como **cociente de sumas**, no como promedio de porcentajes; para que cada regional vea solo lo suyo se usa **seguridad a nivel de filas**.
- Para compartir capas con atributos consultables, el servicio adecuado es **WFS**; WMS solo entrega imágenes.

## Caso resuelto

*Un tablero de PQRSD muestra un porcentaje de oportunidad distinto al filtrar por regional y al ver el total.* La medida está sumando o promediando porcentajes; debe calcularse como respondidas en término entre vencidas.

> Para recordarlo: hechos medibles y coordenadas con sistema; búsqueda exacta; tablas relacionadas; medidas DAX; porcentaje = suma ÷ suma.
'''),
]
