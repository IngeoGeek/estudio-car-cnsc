# -*- coding: utf-8 -*-
"""Banco d3 · M07 Medidas preventivas y flagrancia. Casos propios (X07e09-X07e25).
Ley 1333 de 2009 con las modificaciones de la Ley 2387 de 2024 (arts. 2, 4, 6, 7, 9, 13 a 18, 32, 34 a 36, 38, 39, 41 y 47),
leída en la compilación jurídica de la Procuraduría (dic. 2026). Fechas comprobadas con Python y los festivos de 2026."""
from _h import MQ, BOTH

L = 'Ley 1333 de 2009, '

QS = [
MQ('X07e09', 'En una visita de control en una vereda de Supatá, usted sorprende a una persona descapotando con una retroexcavadora la ronda de una quebrada, sin ningún permiso, e impone en el sitio la suspensión de la actividad. Al terminar el acta, el presunto infractor se niega a firmarla y en el lugar no hay ninguna otra persona que pueda servir de testigo. El conductor de la camioneta oficial ya se fue.',
   'Según el procedimiento para imponer medidas preventivas en flagrancia, frente a la firma del acta usted debe',
  ('firmarla usted solo como funcionario, dejar constancia de la negativa y de la falta de testigo, y legalizarla en no más de tres días', L + 'art. 15: el acta la suscribe el presunto infractor o, si se rehúsa, un testigo; si ninguno es factible, basta la firma del funcionario encargado, con la constancia respectiva. Se legaliza por acto administrativo en un término no mayor a tres días.'),
  [('levantar la medida, porque sin la firma del presunto infractor o de un testigo el acta de flagrancia no produce ningún efecto jurídico', 'La ley prevé que, sin infractor ni testigo, basta la firma del funcionario con la constancia.'),
   ('esperar a que llegue un testigo o un agente de Policía para firmar, y mientras tanto permitir que la persona continúe con la actividad', 'La medida es de ejecución inmediata; la falta de testigo se resuelve con la firma del funcionario.'),
   ('firmarla usted solo y dejar la constancia, pero legalizarla dentro de los diez días siguientes, que es el término de la actuación', 'Diez días es el término para evaluar el mérito después de legalizar; la legalización es en no más de tres días.')],
  L + 'art. 15', lib='L1333', d=3, b=4, f='mejor',
  r='Acta de flagrancia: firma el infractor, o un testigo, o solo el funcionario con constancia.', opec=BOTH),

MQ('X07e10', 'La CAR impuso en flagrancia la suspensión de una captación con motobomba en una quebrada de Nimaima y la legalizó al día siguiente. Al evaluar si hay mérito para iniciar el procedimiento sancionatorio, el profesional encuentra en el sistema una concesión de aguas vigente a nombre del usuario, con ese mismo punto y un caudal mayor al que se estaba captando. El usuario no la llevaba consigo el día de la visita.',
   'Con esa información, la actuación que sigue según la continuidad de la actuación de la Ley 1333 de 2009 es',
  ('levantar la medida preventiva, porque al no existir mérito para iniciar el procedimiento sancionatorio la ley ordena levantarla enseguida', L + 'arts. 16 y 9, num. 4: legalizada la medida, se evalúa en no más de 10 días si hay mérito; si no lo hay, se levanta la medida. Una actividad legalmente amparada o autorizada no es infracción.'),
  [('mantener la medida hasta que termine el procedimiento sancionatorio, porque el usuario no portaba la concesión en el momento de la visita', 'Si no hay mérito para iniciar el procedimiento, la ley ordena levantar la medida.'),
   ('iniciar el procedimiento y mantener la medida, porque una medida legalizada solo se levanta con la decisión final que ponga fin al proceso', 'Esa regla aplica cuando hay procedimiento; aquí no hay mérito para iniciarlo.'),
   ('levantar la medida solo si el usuario paga primero una multa por no portar la concesión, porque la medida impuesta ya está legalizada', 'No hay multa sin procedimiento sancionatorio; la medida se levanta por falta de mérito.')],
  L + 'arts. 9, num. 4, y 16', lib='L1333', d=3, b=4, f='quesigue',
  r='Sin mérito para el sancionatorio: se levanta la medida preventiva.', opec=BOTH),

MQ('X07e11', 'El viernes 18 de diciembre de 2026, la delegación de asuntos ambientales del Ejército Nacional suspendió a prevención una extracción ilegal de material de arrastre en un río de la jurisdicción de la CAR. El comandante pregunta hasta cuándo tiene para remitir lo actuado y si el Ejército puede después imponer la sanción. Tenga en cuenta que el 25 de diciembre es festivo.',
   'Con la facultad a prevención reformada por la Ley 2387 de 2024, la respuesta correcta al comandante es que',
  ('debe dar traslado a la CAR a más tardar el 28 de diciembre de 2026, y la sanción solo la impone la autoridad ambiental competente', L + 'art. 2 (Ley 2387 de 2024): las delegaciones ambientales de la Fuerza Pública tienen facultad a prevención y deben dar traslado a la autoridad ambiental competente dentro de los 5 días hábiles siguientes (21, 22, 23, 24 y 28 de diciembre). Par. 1: las sanciones las impone la autoridad ambiental competente.'),
  [('debe dar traslado a la CAR a más tardar el 23 de diciembre de 2026, porque el término de cinco días se cuenta en días calendario', 'Son cinco días hábiles: no cuentan el fin de semana ni el festivo del 25.'),
   ('debe dar traslado a la CAR a más tardar el 28 de diciembre de 2026, y luego el Ejército adelanta el procedimiento y sanciona', 'La facultad a prevención no incluye sancionar: eso es de la autoridad ambiental competente.'),
   ('puede conservar el expediente hasta que termine el operativo, porque la ley no fija término y el Ejército también sanciona', 'La ley fija 5 días hábiles para el traslado, y la sanción es de la autoridad ambiental.')],
  L + 'arts. 2 y 13, par. 2', lib='L1333', d=3, b=4, f='cuando',
  r='A prevención: traslado en 5 días hábiles; sanciona la autoridad ambiental competente.', opec=BOTH),

MQ('X07e12', 'En un recorrido, un profesional de la CAR verifica que un proyecto con licencia ambiental otorgada por la ANLA, ubicado en la jurisdicción de la corporación, está vertiendo sin tratamiento a un río, en contra de las obligaciones de la licencia. La CAR impone de inmediato la suspensión del vertimiento. El director regional quiere además abrir el procedimiento sancionatorio y sancionar.',
   'Según la facultad a prevención y la competencia para sancionar de la Ley 1333 de 2009, lo correcto es que',
  ('la CAR podía imponer la medida, pero debe trasladar lo actuado a la ANLA, competente para sancionar por haber otorgado la licencia', L + 'art. 2 y par. 1 (Ley 2387 de 2024): las CAR tienen facultad a prevención; la sanción la impone la autoridad competente para otorgar la licencia, previo procedimiento sancionatorio, y quien impone a prevención da traslado en 5 días hábiles.'),
  [('la CAR abra el procedimiento y sancione, porque la infracción ocurrió en su jurisdicción y fue ella quien impuso la medida preventiva', 'Cuando hay licencia, sanciona la autoridad que la otorgó; la jurisdicción decide solo si no hay instrumento.'),
   ('la CAR levante la medida, porque no podía imponer medidas preventivas sobre un proyecto cuya licencia ambiental otorgó la ANLA', 'La CAR sí tiene facultad a prevención sobre ese proyecto.'),
   ('la CAR y la ANLA adelanten procedimientos separados y cada una imponga su propia sanción por los mismos hechos ocurridos en la jurisdicción', 'La sanción corresponde a una sola autoridad: la que otorgó la licencia.')],
  L + 'art. 2, par. 1', lib='L1333', d=3, b=4, f='quien',
  r='Proyecto con licencia: sanciona quien la otorgó; la CAR puede actuar a prevención.', opec=BOTH),

MQ('X07e13', 'La CAR suspendió preventivamente un relleno en la ronda de un humedal e inició el procedimiento sancionatorio. Tres años después, el profesional jurídico proyecta la resolución que declara responsable al infractor e impone multa y demolición, pero el borrador no dice nada sobre la suspensión preventiva, que sigue vigente. El revisor duda si eso importa.',
   'Según el parágrafo 2 del artículo 36 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, la resolución que pone fin al procedimiento debe',
  ('pronunciarse expresamente sobre el levantamiento de la medida preventiva, porque la ley permite mantenerla hasta la decisión que pone fin al proceso', L + 'art. 36, par. 2 (Ley 2387 de 2024): la medida se levanta cuando se cumplan las condiciones impuestas (art. 35) o hasta la decisión que ponga fin al procedimiento, la cual se pronunciará sobre su levantamiento.'),
  [('guardar silencio sobre la medida, porque la medida preventiva se extingue sola al quedar en firme la resolución que impone la sanción', 'La ley exige que la decisión final se pronuncie sobre su levantamiento.'),
   ('convertir la suspensión preventiva en sanción definitiva, porque la medida se transforma en sanción cuando se declara la responsabilidad', 'La medida y la sanción son distintas; la decisión se pronuncia sobre levantarla.'),
   ('mantener la medida sin límite de tiempo, porque la suspensión preventiva solo se levanta cuando el infractor paga la multa impuesta', 'La medida se levanta por cumplir sus condiciones o con la decisión final, no por pagar la multa.')],
  L + 'arts. 35 y 36, par. 2', lib='L1333', d=3, b=4, f='mejor',
  r='La decisión final se pronuncia sobre el levantamiento de la medida.', opec=BOTH),

MQ('X07e14', 'La CAR suspendió una ladrillera de Nemocón que operaba sin permiso de emisiones y, para asegurar la medida, contrató vigilancia y retiró a un parqueadero la retroexcavadora del lugar. Cinco meses después la ladrillera obtiene el permiso y la CAR verifica que desaparecieron las causas. El propietario pide reabrir y recibir la máquina el mismo día, y dice que los gastos los discutirá en el procedimiento.',
   'Según las reglas de costos y de levantamiento de las medidas preventivas de la Ley 1333 de 2009, la CAR debe',
  ('levantar la medida, pero exigir que el infractor pague los costos de vigilancia y parqueadero antes de reabrir y de devolverle la máquina', L + 'arts. 34, 35 y 36, par. 1: los costos de las medidas (transporte, almacenamiento, vigilancia, parqueadero, entre otros) son a cargo del infractor y, si se levanta la medida, deben pagarse antes de devolver el bien o reabrir la obra.'),
  [('levantar la medida y devolver la máquina de inmediato, porque los costos de la medida solo pueden cobrarse si al final se declara la responsabilidad', 'La ley exige pagar los costos antes de devolver el bien o reabrir.'),
   ('mantener la medida hasta que termine el procedimiento sancionatorio, aunque ya se haya verificado que desaparecieron las causas', 'Las medidas se levantan cuando desaparecen las causas que las originaron.'),
   ('levantar la medida y asumir los costos con su presupuesto, porque los gastos de vigilancia y parqueadero son propios de la función de control', 'Los costos de las medidas corren por cuenta del infractor.')],
  L + 'arts. 34, 35 y 36, par. 1', lib='L1333', d=3, b=4, f='quesigue',
  r='Levantar la medida no exime: los costos se pagan antes de devolver o reabrir.', opec=BOTH),

MQ('X07e15', 'La CAR aprehendió preventivamente en Pacho 18 m³ de madera de roble que provenía de una tala sin permiso en un predio de la vereda. Meses después, el transportador pide la devolución de la madera: ofrece pagar el almacenamiento y dice que ahora sí tramitará el permiso de aprovechamiento forestal para ese predio, con lo cual la madera «quedaría legalizada».',
   'Frente a la solicitud de devolución de la madera aprehendida, la respuesta ajustada a la Ley 1333 de 2009 es que',
  ('no procede la devolución, porque la madera es resultado de una explotación ilegal y en ese caso la ley prohíbe devolverla al infractor', L + 'art. 41: cuando la flora, fauna u otros recursos aprehendidos o decomisados preventivamente sean resultado de explotaciones ilegales, no procede en ningún caso su devolución al infractor (salvo la excepción del art. 52, num. 6, para fauna).'),
  [('procede la devolución si paga el almacenamiento, porque los costos de la medida son la única condición para entregar los bienes aprehendidos', 'El pago de costos no habilita la devolución de lo que proviene de una explotación ilegal.'),
   ('procede la devolución cuando obtenga el permiso, porque el permiso posterior legaliza el aprovechamiento forestal realizado antes', 'Un permiso posterior no convierte en legal una tala ya hecha sin permiso.'),
   ('procede la devolución si la medida se levanta, porque al levantarse la aprehensión preventiva los bienes vuelven siempre a su dueño', 'Para recursos de explotaciones ilegales la devolución está prohibida en todo caso.')],
  L + 'art. 41', lib='L1333', d=3, b=4, f='quepasa',
  r='Recursos de explotación ilegal aprehendidos: nunca se devuelven al infractor.', opec=BOTH),

MQ('X07e16', 'Por una queja anónima sobre vertimientos a una quebrada de Subachoque, la CAR ordenó una indagación preliminar. Pasan siete meses sin que se decida nada y, mientras tanto, el técnico aprovecha las visitas para investigar también una captación sin concesión del mismo usuario en otra cuenca, que nadie había denunciado ni guarda relación con los vertimientos.',
   'Según el artículo 17 de la Ley 1333 de 2009, las dos irregularidades de esa indagación preliminar son que',
  ('superó el máximo de seis meses, que termina con archivo o auto de apertura, y se extendió a hechos distintos de la queja y no conexos', L + 'art. 17: la indagación preliminar dura máximo seis meses y culmina con el archivo definitivo o el auto de apertura; no puede extenderse a hechos distintos del denunciado o de la iniciación oficiosa y los conexos.'),
  [('superó el máximo de tres meses, y debió decidirse con una sanción provisional mientras se reunían las pruebas de la captación', 'El máximo es de seis meses y la indagación termina con archivo o apertura, no con sanciones.'),
   ('superó el máximo de seis meses, pero la ampliación a la captación es válida porque se trata del mismo usuario y de la misma corporación', 'No puede extenderse a hechos distintos y no conexos, aunque sea el mismo usuario.'),
   ('no hay irregularidad, porque la indagación preliminar no tiene término y puede abarcar todas las conductas que se descubran', 'La ley fija un máximo de seis meses y limita los hechos que pueden indagarse.')],
  L + 'art. 17', lib='L1333', d=3, b=4, f='contrastado',
  r='Indagación preliminar: máximo 6 meses y solo los hechos denunciados y conexos.', opec=BOTH),

MQ('X07e17', 'Un funcionario de la CAR sorprendió en flagrancia a un señor quemando llantas a cielo abierto en Tocancipá, impuso la suspensión, la legalizó a tiempo y encontró mérito. El abogado del área propone abrir primero una indagación preliminar de seis meses «para conocer mejor los hechos» antes de cualquier otra actuación.',
   'Considerando que se trata de un caso de flagrancia, la actuación que la Ley 1333 de 2009 prevé a continuación es',
  ('expedir el acto que inicia el procedimiento sancionatorio, porque en los casos de flagrancia o confesión se procede a recibir descargos', L + 'art. 18: el procedimiento se inicia de oficio, a petición de parte o como consecuencia de una medida preventiva, por acto motivado que se notifica personalmente; en casos de flagrancia o confesión se procede a recibir descargos. La indagación (art. 17) es solo cuando hubiere lugar.'),
  [('abrir la indagación preliminar de seis meses, porque en todo caso es un paso obligatorio antes de iniciar el procedimiento sancionatorio', 'La indagación se ordena solo cuando hubiere lugar; la flagrancia permite avanzar a descargos.'),
   ('imponer de inmediato una multa al infractor, porque la flagrancia releva a la autoridad de adelantar el procedimiento sancionatorio', 'La flagrancia no elimina el procedimiento: lo agiliza hacia los descargos.'),
   ('archivar la actuación, porque al estar legalizada la medida preventiva ya se cumplió la finalidad de la intervención de la autoridad', 'La medida no reemplaza el procedimiento; con mérito, se inicia.')],
  L + 'arts. 17 y 18', lib='L1333', d=3, b=4, f='quesigue',
  r='Flagrancia o confesión: se inicia el procedimiento y se pasa a descargos.', opec=BOTH),

MQ('X07e18', 'Un funcionario de la CAR sorprendió a un comerciante de Guaduas transportando 30 bultos de carbón vegetal sin salvoconducto y le impuso el decomiso preventivo. En los descargos, el comerciante reconoce todo por escrito y pide que se le aplique el atenuante por confesar la infracción, porque «nunca negó los hechos».',
   'Según las causales de atenuación de la Ley 1333 de 2009, modificadas por la Ley 2387 de 2024, ese atenuante',
  ('no procede, porque la confesión atenúa solo si es anterior al inicio del procedimiento, y la ley excluye en todo caso la flagrancia', L + 'art. 6, num. 1 (Ley 2387 de 2024): es atenuante confesar la infracción antes de haberse iniciado el procedimiento sancionatorio; se exceptúan los casos de flagrancia.'),
  [('procede, porque la confesión atenúa en cualquier etapa del procedimiento, siempre que el infractor reconozca todos los hechos', 'La confesión debe ser anterior al inicio del procedimiento, y no aplica en flagrancia.'),
   ('procede, porque la flagrancia solo excluye el atenuante cuando el infractor intenta huir o negar los hechos ante el funcionario', 'La ley excluye la flagrancia sin esa distinción.'),
   ('no procede, porque la ley eliminó la confesión como atenuante y dejó solo el resarcimiento del daño antes del procedimiento', 'La confesión sigue siendo atenuante, pero con los límites de tiempo y de flagrancia.')],
  L + 'art. 6, num. 1', lib='L1333', d=3, b=4, f='mejor',
  r='Confesar atenúa solo antes del procedimiento y nunca en flagrancia.', opec=BOTH),

MQ('X07e19', 'La CAR suspendió preventivamente el vertimiento de una curtiembre de Villapinzón y colocó sellos. En una visita posterior comprueba que la empresa rompió los sellos y siguió vertiendo durante dos meses. En el procedimiento sancionatorio, el profesional que tasa la sanción pregunta qué efecto tiene ese hecho, porque la medida preventiva «no es una sanción».',
   'Frente al incumplimiento de la medida preventiva, en el procedimiento sancionatorio contra la curtiembre se debe',
  ('tenerlo como circunstancia agravante de la responsabilidad, porque la ley lo incluye entre las causales de agravación ambiental', L + 'art. 7, num. 10: es circunstancia agravante el incumplimiento total o parcial de las medidas preventivas. Además, la obstaculización de la acción de las autoridades es agravante (num. 9).'),
  [('ignorarlo, porque la medida preventiva no es sanción y su incumplimiento no tiene consecuencia dentro del procedimiento sancionatorio', 'El incumplimiento de las medidas preventivas es agravante expreso.'),
   ('tenerlo como causal de cesación del procedimiento, porque al romper los sellos el infractor hizo imposible verificar los hechos', 'Romper los sellos no es causal de cesación; agrava la responsabilidad.'),
   ('tenerlo como atenuante, porque al seguir vertiendo la empresa demostró que no podía suspender su operación sin un daño económico', 'No es atenuante; la ley lo trata como agravante.')],
  L + 'art. 7, nums. 9 y 10', lib='L1333', d=3, b=4, f='quepasa',
  r='Incumplir la medida preventiva agrava la responsabilidad.', opec=BOTH),

MQ('X07e20', 'Un profesional de la CAR sorprende en flagrancia a un hombre extrayendo musgo de un bosque de niebla de Guasca, sin permiso, para venderlo en diciembre. El hombre no porta documentos, dice vivir en otro departamento y anuncia que regresará a su ciudad esa misma noche. El profesional aprehende el musgo y se pregunta qué más prevé la ley frente a la persona.',
   'Según el artículo 14 de la Ley 1333 de 2009, cuando un agente es sorprendido en flagrancia, la autoridad ambiental',
  ('impondrá medidas cautelares que garanticen la presencia del agente durante el procedimiento sancionatorio', L + 'art. 14: cuando un agente es sorprendido en flagrancia causando daños o violando normas ambientales sin permiso, la autoridad impondrá medidas cautelares que garanticen su presencia durante el proceso sancionatorio.'),
  [('debe ordenar la captura del agente y ponerlo a disposición del juez, porque toda infracción ambiental en flagrancia es delito', 'La ley ambiental prevé medidas cautelares administrativas; no toda infracción es delito.'),
   ('no puede hacer nada frente a la persona, porque las medidas preventivas solo recaen sobre bienes, productos y actividades', 'El artículo 14 prevé medidas cautelares sobre la presencia del agente.'),
   ('le impondrá de una vez la multa en el sitio, porque si se va del departamento ya no podrá ser vinculado al procedimiento', 'La multa es sanción y exige procedimiento; en el sitio se aseguran medidas y presencia.')],
  L + 'art. 14', lib='L1333', d=3, b=4, f='mejor',
  r='Flagrancia: medidas cautelares que aseguren la presencia del agente.', opec=BOTH),

MQ('X07e21', 'Un usuario de Tabio tiene concesión de aguas por 1 L/s. En temporada seca, una visita comprueba que capta 3,5 L/s con una bomba más grande. El técnico propone no imponer ninguna medida preventiva, porque el usuario «sí tiene concesión» y la suspensión solo se aplica a quien empieza sin permiso, y porque aún no hay estudio que pruebe un daño.',
   'Según el numeral 3 del artículo 36 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, la suspensión',
  ('procede también cuando la actividad se ejecuta incumpliendo los términos de la concesión, sin tener que esperar a que se pruebe el daño', L + 'art. 36, num. 3: la suspensión procede cuando pueda derivarse daño o peligro, cuando se inició sin permiso, o cuando se ejecuta incumpliendo sus términos. Art. 39: es la orden de cesar por un tiempo que fija la autoridad.'),
  [('solo procede contra quien inicia una actividad sin permiso, porque el titular de una concesión responde únicamente en el sancionatorio', 'La ley incluye expresamente el incumplimiento de los términos del permiso.'),
   ('procede solo cuando un estudio técnico haya probado el daño, porque la medida preventiva requiere certeza del daño ambiental causado', 'Basta que pueda derivarse daño o peligro, o el incumplimiento de los términos.'),
   ('no procede, porque frente a un titular de concesión la única medida posible es la realización de estudios y evaluaciones del daño', 'La suspensión procede frente a quien incumple los términos del permiso.')],
  L + 'arts. 36, num. 3, y 39', lib='L1333', d=3, b=4, f='mejor',
  r='Se suspende también a quien tiene permiso pero incumple sus términos.', opec=BOTH),

MQ('X07e22', 'Una vecina de Cajicá llama a la CAR para denunciar que un predio vecino está rellenando un vallado con escombros. Sin visitar el sitio ni comprobar nada, el coordinador le pide al profesional que llame por teléfono al propietario y le ordene «suspender todo» desde ese momento, y que no hace falta ningún documento porque «la medida preventiva no tiene recursos».',
   'Fuera de la flagrancia, el procedimiento que exige la Ley 1333 de 2009 para imponer la medida preventiva es',
  ('comprobar el hecho, establecer la necesidad de la medida e imponerla mediante acto administrativo motivado', L + 'art. 13: conocido el hecho, de oficio o a petición de parte, la autoridad procede a comprobarlo y a establecer la necesidad de la medida, que se impone mediante acto administrativo motivado. Que no proceda recurso (art. 32) no elimina el acto.'),
  [('ordenar la suspensión por teléfono, porque las medidas preventivas son de ejecución inmediata y contra ellas no procede recurso', 'Ejecución inmediata no significa sin comprobación ni sin acto motivado.'),
   ('imponer la suspensión mediante acta firmada por la denunciante como testigo, sin necesidad de visitar el predio del presunto infractor', 'El acta con testigo es del procedimiento en flagrancia, que exige estar en el lugar.'),
   ('abrir primero el procedimiento sancionatorio, porque la medida preventiva solo puede imponerse después de formular cargos', 'La medida preventiva se impone antes y con independencia de los cargos.')],
  L + 'arts. 13 y 32', lib='L1333', d=3, b=4, f='mejor',
  r='Sin flagrancia: comprobar, establecer la necesidad e imponer por acto motivado.', opec=BOTH),

MQ('X07e23', 'La CAR suspendió el vertimiento de una porcícola de Tena. En cuatro meses, la empresa construyó un sistema de tratamiento, la CAR verificó que funciona y levantó la medida. Luego, el apoderado pide archivar también el procedimiento sancionatorio, porque la empresa «ya fue castigada» con cuatro meses de suspensión y no puede ser sancionada dos veces por los mismos hechos.',
   'Según el carácter de las medidas preventivas en la Ley 1333 de 2009, la petición de archivo del apoderado',
  ('no procede, porque las medidas preventivas son transitorias y se aplican sin perjuicio de las sanciones a que haya lugar', L + 'art. 32: las medidas preventivas son de ejecución inmediata, de carácter preventivo y transitorio, y se aplican sin perjuicio de las sanciones. Art. 4: medidas y sanciones tienen funciones distintas.'),
  [('procede, porque cumplir la medida preventiva equivale a cumplir una sanción, y sancionar después violaría la prohibición de doble sanción', 'La medida no es sanción; por eso no hay doble sanción.'),
   ('procede, porque el levantamiento de la medida por haber desaparecido sus causas pone fin también al procedimiento sancionatorio', 'Levantar la medida no termina el procedimiento sancionatorio.'),
   ('no procede, pero los meses de suspensión deben descontarse de la sanción, porque la medida preventiva es un anticipo de la sanción', 'La ley no prevé descontar la medida de la sanción: son figuras distintas.')],
  L + 'arts. 4 y 32', lib='L1333', d=3, b=4, f='mejor',
  r='Medida preventiva no es sanción: se aplica sin perjuicio de ella.', opec=BOTH),

MQ('X07e24', 'En una visita a una finca de El Rosal, la CAR encuentra que hace seis meses se terminó un relleno en la ronda de un humedal: no hay maquinaria, ni obras en curso, ni actividad que continúe. El jefe pide imponer una suspensión preventiva «para que el dueño sienta el castigo». El profesional considera que, además, nadie sabe todavía qué tan grave es la afectación.',
   'Considerando la función de las medidas preventivas en la Ley 1333 de 2009, frente al relleno consumado lo más ajustado es',
  ('no usar la suspensión como castigo; si se requiere, ordenar estudios para establecer el daño y evaluar el mérito del sancionatorio', L + 'arts. 4 y 12: las medidas preventivas buscan prevenir, impedir o evitar la continuación de un hecho; el castigo es función de la sanción. Art. 36, num. 4: es medida la realización de estudios y evaluaciones para establecer la naturaleza de los daños.'),
  [('imponer la suspensión de todas las actividades de la finca, porque la medida preventiva sirve para que el infractor sienta el reproche', 'La función de castigar corresponde a la sanción, no a la medida preventiva.'),
   ('archivar el asunto, porque si el hecho ya terminó la autoridad pierde toda competencia para actuar frente a un relleno consumado', 'Un hecho consumado puede investigarse en el procedimiento sancionatorio.'),
   ('imponer la demolición del relleno como medida preventiva, porque así se previene que el humedal siga afectado mientras se investiga', 'La demolición de obra es una sanción, no una medida preventiva.')],
  L + 'arts. 4, 12 y 36, num. 4', lib='L1333', d=3, b=4, f='mejor',
  r='La medida previene; la sanción castiga. Para medir el daño: estudios.', opec=BOTH),

MQ('X07e25', 'La CAR decomisó preventivamente cuatro motosierras usadas en una tala ilegal en Zipacón; el procedimiento sancionatorio apenas se inició. El alcalde ofrece firmar un convenio para usar las motosierras en mantenimiento de parques, y un funcionario propone entregárselas ya, porque «de todas formas el infractor las va a perder».',
   'Comparando el decomiso preventivo con el decomiso definitivo, lo correcto es que las cuatro motosierras decomisadas',
  ('se conserven bajo la medida, que es temporal, y solo tras el decomiso definitivo como sanción la CAR pueda entregarlas por convenio', L + 'art. 38: el decomiso preventivo es la aprehensión material y temporal. Art. 47: una vez decretado el decomiso definitivo, la autoridad puede disponer de los bienes o entregarlos a entidades públicas mediante convenios.'),
  [('se entreguen ya al municipio por convenio, porque el decomiso preventivo transfiere la propiedad de los bienes a la autoridad ambiental', 'El decomiso preventivo es temporal; no transfiere la propiedad.'),
   ('se devuelvan al infractor, porque mientras no haya decomiso definitivo la autoridad no puede retener los elementos usados en la tala', 'La medida preventiva permite retenerlos temporalmente mientras dura.'),
   ('se rematen de inmediato para cubrir los costos de la medida, porque los gastos de almacenamiento corren por cuenta del infractor', 'Que los costos sean del infractor no autoriza rematar los bienes.')],
  L + 'arts. 38 y 47', lib='L1333', d=3, b=4, f='contrastado',
  r='Decomiso preventivo: temporal. Disponer de los bienes: solo tras el definitivo.', opec=BOTH),
]

EX = {
'X07e09': """**La regla.** El artículo 15 de la Ley 1333 de 2009 ordena levantar un acta en la que consten los motivos de la medida, la autoridad que la impone, el lugar, la fecha y la hora, el funcionario competente y la persona, proyecto u obra a la que se impone. El acta la suscribe el presunto infractor; si se rehúsa, firma un testigo, y si no es factible la firma de ninguno de los dos, basta la del funcionario encargado, con la constancia respectiva. La medida se legaliza por acto administrativo en un término no mayor a tres días.

**Interpretación.** La ley no deja la medida en el aire por falta de firmas: prevé una escala (infractor, testigo, funcionario) para que la medida de flagrancia sea eficaz aun cuando el infractor no colabora.

**En este caso.** El infractor se negó y no hay testigo posible. Usted firma solo, deja constancia de la negativa y de la imposibilidad de contar con testigo, y la medida se legaliza dentro de los tres días siguientes.

**Las trampas.** Levantar la medida inventa un requisito que la ley no exige. Esperar un testigo mientras sigue la actividad contradice la ejecución inmediata. Los diez días son el término para evaluar el mérito, no para legalizar.""",

'X07e10': """**La regla.** El artículo 16 de la Ley 1333 de 2009 dispone que, legalizada la medida preventiva, la autoridad debe evaluar en un término no mayor a 10 días si existe mérito para iniciar el procedimiento sancionatorio. Si no lo hay, se procede a levantar la medida. El artículo 9, numeral 4, señala como causal de cesación que la actividad esté legalmente amparada o autorizada.

**Interpretación.** La medida preventiva existe para impedir la continuación de un hecho que puede constituir infracción. Si la verificación muestra que la actividad está autorizada, desaparece la razón de ser de la medida y no hay procedimiento al cual vincularla.

**En este caso.** La concesión vigente cubre el mismo punto y un caudal mayor al captado. No portar el documento en la visita no convierte en ilegal la captación. No hay mérito, de modo que la medida se levanta.

**Las trampas.** Mantener la medida por no portar el papel confunde un asunto probatorio con una infracción. La regla de que la medida dura hasta la decisión final supone que hay procedimiento. Exigir una multa previa es imponer sanción sin proceso.""",

'X07e11': """**La regla.** El artículo 2 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, da facultad a prevención para imponer medidas preventivas, entre otros, a las delegaciones de asuntos ambientales de la Armada, el Ejército, la Fuerza Aérea y la Policía. Quien actúa a prevención debe dar traslado de lo actuado a la autoridad ambiental competente dentro de los 5 días hábiles siguientes (también art. 13, par. 2). El parágrafo 1 precisa que las sanciones las impone la autoridad ambiental competente, previo procedimiento sancionatorio.

**Interpretación.** La facultad a prevención permite actuar de inmediato, pero no traslada la potestad sancionatoria.

**Paso a paso.** Medida el viernes 18 de diciembre de 2026. Días hábiles: lunes 21 (1), martes 22 (2), miércoles 23 (3), jueves 24 (4); el viernes 25 es festivo y el 26 y 27 son fin de semana; lunes 28 (5). Fecha límite: 28 de diciembre de 2026.

**En este caso.** El Ejército remite a la CAR a más tardar el 28 de diciembre, y la CAR adelanta el procedimiento y decide.

**Las trampas.** Contar días calendario da el 23. Decir que el Ejército sanciona confunde prevención con sanción. Afirmar que no hay término ignora los cinco días hábiles.""",

'X07e12': """**La regla.** El artículo 2 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, otorga facultad a prevención a las corporaciones autónomas regionales, entre otras autoridades. Su parágrafo 1 dispone que la sanción la impone la autoridad ambiental competente para otorgar la respectiva licencia, permiso o concesión, previo procedimiento sancionatorio; solo cuando no existe instrumento, la competencia es de la autoridad con jurisdicción donde ocurrió la infracción.

**Interpretación.** La ley separa dos cosas: quién puede detener de inmediato el hecho (cualquiera con facultad a prevención) y quién sanciona (la autoridad del instrumento). Así se evitan decisiones contradictorias y dobles sanciones.

**En este caso.** El proyecto tiene licencia de la ANLA. La CAR actuó bien al suspender el vertimiento, pero debe trasladar lo actuado a la ANLA dentro de los 5 días hábiles, y es la ANLA la que adelanta el procedimiento y sanciona.

**Las trampas.** La jurisdicción territorial decide solo cuando no hay instrumento. Decir que la CAR no podía actuar niega su facultad a prevención. Dos procedimientos paralelos por los mismos hechos no tienen base legal.""",

'X07e13': """**La regla.** El parágrafo 2 del artículo 36 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, dispone que las medidas preventivas se levantan cuando se cumplan las condiciones impuestas para ello (art. 35) o hasta la decisión que ponga fin al procedimiento sancionatorio, la cual se pronunciará sobre su levantamiento.

**Interpretación.** La medida preventiva es transitoria y no puede quedar viva indefinidamente por olvido. La reforma obliga a que la decisión final defina expresamente su suerte, lo que da seguridad jurídica al investigado y a la autoridad.

**En este caso.** La suspensión sigue vigente y el borrador de la resolución sancionatoria no la menciona. Debe agregarse un resuelve que se pronuncie sobre el levantamiento de la medida.

**Las trampas.** Suponer que se extingue sola contradice el mandato expreso de pronunciarse. Convertir la medida en sanción mezcla dos figuras distintas: la sanción se impone por sus propias reglas (art. 40). Atar el levantamiento al pago de la multa inventa una condición que la ley no prevé.""",

'X07e14': """**La regla.** Según el artículo 34 de la Ley 1333 de 2009, los costos en que incurra la autoridad por la imposición de las medidas preventivas (transporte, almacenamiento, seguros, entre otros) corren por cuenta del infractor y, si se levanta la medida, deben pagarse antes de devolver el bien o reabrir la obra. El parágrafo 1 del artículo 36, modificado por la Ley 2387 de 2024, incluye la vigilancia y el parqueadero. El artículo 35 ordena levantar la medida cuando desaparecen las causas que la originaron.

**Interpretación.** Levantar la medida y cobrar sus costos son dos decisiones compatibles: la primera atiende a que desapareció el riesgo; la segunda, a que el infractor asume lo que su conducta generó.

**En este caso.** La ladrillera ya tiene permiso y la CAR verificó que desaparecieron las causas. Procede levantar la medida, pero la reapertura y la devolución de la retroexcavadora quedan sujetas al pago previo de la vigilancia y el parqueadero.

**Las trampas.** Devolver primero y discutir después invierte el orden legal. Mantener la medida pese a desaparecer las causas viola el artículo 35. Asumir los costos con presupuesto público contradice la regla de cargo al infractor.""",

'X07e15': """**La regla.** El artículo 41 de la Ley 1333 de 2009 establece que, si los especímenes de flora o fauna u otros recursos aprehendidos o decomisados preventivamente son resultado de explotaciones ilegales, no procede en ningún caso su devolución al infractor, salvo la excepción del artículo 52, numeral 6, prevista para la fauna.

**Interpretación.** La regla impide que el producto de una conducta ilegal vuelva al circuito comercial de quien lo obtuvo. No depende del pago de costos ni del levantamiento de la medida: es una prohibición específica para recursos de origen ilegal.

**En este caso.** La madera salió de una tala sin permiso. Un permiso que se tramite después solo cubriría aprovechamientos futuros, no la tala ya hecha. Por eso no procede la devolución, aunque se ofrezca pagar el almacenamiento.

**Las trampas.** El pago de costos es condición para devolver bienes cuya devolución procede, no para lo que proviene de una explotación ilegal. El permiso posterior no tiene efecto retroactivo. Afirmar que al levantarse la medida todo vuelve a su dueño ignora la prohibición expresa del artículo 41.""",

'X07e16': """**La regla.** El artículo 17 de la Ley 1333 de 2009 regula la indagación preliminar: tiene por objeto verificar la ocurrencia de la conducta, determinar si es constitutiva de infracción ambiental o si se ha actuado al amparo de una causal eximente. Su término máximo es de seis meses y culmina con el archivo definitivo o con el auto de apertura de la investigación. No puede extenderse a hechos distintos del que fue objeto de denuncia, queja o iniciación oficiosa y los que le sean conexos.

**Interpretación.** La indagación es una etapa corta y delimitada, para decidir si se abre o no el procedimiento. No es una licencia para investigar al usuario en general.

**En este caso.** Hay dos irregularidades: ya pasaron siete meses sin decisión, y el técnico extendió la indagación a una captación en otra cuenca, que no fue denunciada ni guarda conexión con los vertimientos. Esa captación, si hay mérito, requiere su propia actuación.

**Las trampas.** El término no es de tres meses ni termina con sanciones provisionales. Que sea el mismo usuario no hace conexo un hecho distinto. Decir que no tiene término contradice el texto del artículo 17.""",

'X07e17': """**La regla.** El artículo 18 de la Ley 1333 de 2009 dispone que el procedimiento sancionatorio se adelanta de oficio, a petición de parte o como consecuencia de haberse impuesto una medida preventiva, mediante acto administrativo motivado que se notifica personalmente. Agrega que en casos de flagrancia o confesión se procederá a recibir descargos. El artículo 17 prevé la indagación preliminar solo con el fin de establecer si existe o no mérito, cuando hubiere lugar a ella.

**Interpretación.** La flagrancia acorta el camino: los hechos y su autor ya están establecidos, de modo que no tiene sentido una indagación larga para conocerlos.

**En este caso.** Hubo flagrancia, la medida se legalizó a tiempo y la CAR encontró mérito. Lo que sigue es el acto que inicia el procedimiento, con notificación personal, y avanzar hacia los descargos.

**Las trampas.** La indagación preliminar no es obligatoria en todos los casos. La flagrancia no autoriza saltarse el procedimiento e imponer la multa de una vez. Archivar porque la medida ya se legalizó confunde la medida con el proceso sancionatorio, que son independientes.""",

'X07e18': """**La regla.** El artículo 6 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, enumera las causales de atenuación. La del numeral 1 es confesar a la autoridad ambiental la infracción antes de haberse iniciado el procedimiento sancionatorio, y la misma norma exceptúa los casos de flagrancia.

**Interpretación.** El atenuante premia la colaboración que le ahorra trabajo a la autoridad. En flagrancia, la autoridad ya tiene los hechos; y después de iniciado el procedimiento, reconocerlos ya no aporta lo mismo. Por eso la ley fija dos límites: tiempo (antes del inicio) y modo (sin flagrancia).

**En este caso.** El comerciante fue sorprendido en flagrancia y reconoció los hechos en los descargos, es decir, ya iniciado el procedimiento. Falla por los dos lados, y el atenuante no procede.

**Las trampas.** Decir que la confesión atenúa en cualquier etapa ignora el límite temporal. Inventar que la flagrancia solo excluye el atenuante si el infractor huye agrega una condición que la ley no trae. Afirmar que la ley eliminó la confesión como atenuante es falso: la conservó con esos límites.""",

'X07e19': """**La regla.** El artículo 7 de la Ley 1333 de 2009 enumera las circunstancias agravantes. El numeral 10 es el incumplimiento total o parcial de las medidas preventivas, y el numeral 9 la obstaculización de la acción de las autoridades ambientales.

**Interpretación.** Aunque la medida preventiva no es una sanción, desconocerla sí tiene consecuencias en el procedimiento: la ley la convierte en un motivo para graduar con mayor severidad la responsabilidad.

**En este caso.** La curtiembre rompió los sellos y siguió vertiendo dos meses. Ese hecho debe valorarse como agravante al tasar la sanción, sin perjuicio de que pueda configurar además obstaculización de la acción de la autoridad.

**Las trampas.** Ignorarlo porque la medida «no es sanción» desconoce el numeral 10. Romper los sellos no es una causal de cesación: las causales son las del artículo 9. Presentar la dificultad económica como atenuante no tiene apoyo en el artículo 6.""",

'X07e20': """**La regla.** El artículo 14 de la Ley 1333 de 2009 dispone que cuando un agente sea sorprendido en flagrancia causando daños al ambiente, a los recursos naturales o violando disposiciones que favorecen el ambiente, sin que medie ninguna permisión de las autoridades ambientales, la autoridad impondrá medidas cautelares que garanticen la presencia del agente durante el proceso sancionatorio.

**Interpretación.** La norma busca que el procedimiento no se frustre porque el infractor desaparezca. Las medidas cautelares sobre la persona se suman a las medidas preventivas sobre los bienes y actividades.

**En este caso.** El extractor de musgo fue sorprendido en flagrancia, no porta documentos y anuncia que se irá del departamento. Además de aprehender el musgo, la CAR debe imponer medidas cautelares que aseguren su presencia en el procedimiento.

**Las trampas.** No toda infracción ambiental es delito: la ley prevé medidas administrativas, sin perjuicio de la denuncia penal cuando proceda. Decir que nada se puede hacer frente a la persona contradice el artículo 14. La multa es una sanción y exige procedimiento; no se impone en el sitio.""",

'X07e21': """**La regla.** El numeral 3 del artículo 36 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, prevé la suspensión de obra, proyecto o actividad cuando pueda derivarse daño o peligro para el medio ambiente, los recursos naturales, el paisaje o la salud humana, cuando se haya iniciado sin permiso, concesión, autorización o licencia, o cuando se ejecute incumpliendo los términos de estos. El artículo 39 la define como la orden de cesar por un tiempo determinado que fijará la autoridad ambiental.

**Interpretación.** Tener un permiso no inmuniza frente a la suspensión: el permiso fija límites, y salirse de ellos es una de las hipótesis expresas de la medida. Además, la medida es preventiva: basta el riesgo, no se exige la prueba del daño.

**En este caso.** El usuario capta 3,5 veces el caudal concedido en temporada seca. La suspensión procede por ejecutar la actividad incumpliendo los términos de la concesión.

**Las trampas.** Limitar la suspensión a quien empieza sin permiso deja por fuera la tercera hipótesis. Exigir certeza del daño desnaturaliza la medida preventiva. La realización de estudios es otra medida posible, no la única.""",

'X07e22': """**La regla.** El artículo 13 de la Ley 1333 de 2009 dispone que, una vez conocido un hecho, de oficio o a petición de parte, la autoridad ambiental procederá a comprobarlo y a establecer la necesidad de imponer medida preventiva, la cual se impondrá mediante acto administrativo motivado. El artículo 32 señala que las medidas son de ejecución inmediata y que contra ellas no procede recurso alguno.

**Interpretación.** Fuera de la flagrancia, que tiene su propio camino con acta (arts. 15 y 18), la medida exige tres pasos: comprobar el hecho, justificar su necesidad y expedir un acto motivado. Que no admita recurso no elimina la obligación de motivarla por escrito.

**En este caso.** Una llamada no basta. La CAR debe visitar el predio, verificar el relleno del vallado y, si se justifica, imponer la suspensión mediante acto administrativo motivado.

**Las trampas.** Ejecución inmediata no significa sin acto. El acta con firma de testigo pertenece al procedimiento en flagrancia, que exige estar en el lugar. Formular cargos no es requisito previo de la medida preventiva.""",

'X07e23': """**La regla.** El artículo 32 de la Ley 1333 de 2009 dispone que las medidas preventivas son de ejecución inmediata, tienen carácter preventivo y transitorio, surten efectos inmediatos, contra ellas no procede recurso alguno y se aplicarán sin perjuicio de las sanciones a que hubiere lugar. El artículo 4 distingue las funciones: las sanciones son preventivas, correctivas y compensatorias; las medidas preventivas buscan prevenir, impedir o evitar la continuación de un hecho.

**Interpretación.** La medida y la sanción responden a momentos y fines distintos. Por eso cumplir una medida no equivale a cumplir una sanción, y no hay doble sanción cuando después se impone la que corresponda.

**En este caso.** Levantar la suspensión fue correcto porque desaparecieron las causas (art. 35). El procedimiento sancionatorio sigue su curso y definirá si hay responsabilidad y sanción.

**Las trampas.** Ver la suspensión como castigo cumplido confunde las figuras. El levantamiento de la medida no pone fin al procedimiento. La ley no prevé descontar los meses de suspensión de la sanción, como si fuera un anticipo.""",

'X07e24': """**La regla.** El artículo 4 de la Ley 1333 de 2009 dispone que las medidas preventivas tienen como función prevenir, impedir o evitar la continuación de la ocurrencia de un hecho, la realización de una actividad o la existencia de una situación que atente contra el medio ambiente. El artículo 12 reitera ese objeto. Entre las medidas, el numeral 4 del artículo 36 prevé la realización de estudios y evaluaciones para establecer la naturaleza y características de los daños.

**Interpretación.** El castigo es función de la sanción, que exige procedimiento. Una medida preventiva sin nada que prevenir pierde su razón de ser.

**En este caso.** El relleno terminó hace seis meses y no hay actividad en curso. Suspender «para que sienta el castigo» desvía la medida. Lo adecuado es, si se necesita, ordenar estudios para establecer el daño, y evaluar el mérito del procedimiento sancionatorio.

**Las trampas.** Suspender toda la finca por reproche convierte la medida en sanción. Archivar porque el hecho ya terminó desconoce que un hecho consumado puede investigarse. La demolición de obra es una sanción del artículo 40, no una medida preventiva.""",

'X07e25': """**La regla.** El artículo 38 de la Ley 1333 de 2009 define el decomiso y la aprehensión preventivos como la aprehensión material y temporal de los productos, elementos, medios o implementos utilizados para cometer la infracción. El artículo 47 regula el decomiso definitivo como sanción y permite que, una vez decretado, la autoridad disponga de los bienes o los entregue a entidades públicas mediante convenios.

**Interpretación.** La diferencia es de naturaleza y de momento: la medida preventiva retiene temporalmente mientras se decide; la sanción definitiva, al final del procedimiento, es la que permite disponer de los bienes.

**En este caso.** El procedimiento apenas se inició. Las motosierras se conservan bajo la medida. Solo si al final se impone el decomiso definitivo, la CAR podrá entregarlas al municipio por convenio.

**Las trampas.** El decomiso preventivo no transfiere la propiedad. Devolverlas porque aún no hay decomiso definitivo desconoce que la medida permite retenerlas mientras dura. Que los costos corran por cuenta del infractor no autoriza rematar los bienes antes de la decisión.""",
}
