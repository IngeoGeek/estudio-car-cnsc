# -*- coding: utf-8 -*-
"""Banco d3 · M08 Procedimiento sancionatorio ambiental. Casos propios (X08e13-X08e34).
Ley 1333 de 2009 con las modificaciones de la Ley 2387 de 2024 (arts. 9, 9A, 18A, 20 a 31, 40, 42, 44, 45, 57 y 58),
leída en la compilación jurídica de la Procuraduría (dic. 2026). Fechas comprobadas con Python y los festivos de 2027."""
from _h import MQ, BOTH

L = 'Ley 1333 de 2009, '

QS = [
MQ('X08e13', 'La CAR formuló cargos a un usuario de Sesquilé por captar agua sin concesión. En los descargos, el usuario prueba que desde antes de los hechos tenía una concesión vigente para ese punto y ese caudal. El abogado de la regional propone expedir de inmediato un auto de cesación de procedimiento con base en la causal de actividad legalmente amparada.',
   'Considerando la etapa en que está el procedimiento sancionatorio, la forma correcta de terminarlo frente al usuario es',
  ('exonerar al investigado en la decisión de fondo, porque la cesación de procedimiento ya no procede después del pliego de cargos', L + 'arts. 23 y 27: la cesación solo puede declararse antes del auto de formulación de cargos, salvo fallecimiento del infractor. Después, si no hay lugar a declarar la responsabilidad, la autoridad exonera mediante acto motivado.'),
  [('declarar la cesación de procedimiento, porque la causal de actividad amparada puede alegarse en cualquier etapa hasta la decisión', 'La cesación tiene un límite: antes del pliego de cargos, salvo muerte del infractor.'),
   ('archivar el expediente sin acto motivado, porque al probarse la concesión desaparece el objeto de la investigación sancionatoria', 'La actuación termina con un acto motivado: la exoneración.'),
   ('revocar el pliego de cargos y volver a la indagación preliminar, para que allí se declare la cesación de procedimiento', 'La ley no prevé devolver el proceso a la indagación para habilitar la cesación.')],
  L + 'arts. 23 y 27', lib='L1333', d=3, b=4, f='mejor',
  r='Después del pliego de cargos no hay cesación (salvo muerte): se exonera en el fondo.', opec=BOTH),

MQ('X08e14', 'Un pequeño minero de Lenguazaque, persona natural, fue investigado por la CAR por una descarga de aguas de mina sin permiso. Ya se le habían formulado cargos y se practicaban pruebas cuando la familia aporta el registro civil de defunción. Un compañero sostiene que, como ya hubo pliego de cargos, no puede declararse la cesación.',
   'Frente a la muerte del investigado ocurrida después del pliego de cargos, lo correcto según la Ley 1333 de 2009 es',
  ('declarar la cesación de procedimiento, porque la muerte del infractor es la única excepción al límite temporal legal de la cesación', L + 'arts. 9, num. 1, y 23: la muerte del investigado persona natural es causal de cesación, y es la única que puede declararse después del auto de formulación de cargos.'),
  [('continuar el procedimiento contra sus herederos, porque la responsabilidad ambiental se transmite con el patrimonio del causante', 'La muerte del investigado persona natural es causal de cesación.'),
   ('dictar decisión de fondo declarando la responsabilidad, porque las pruebas recaudadas antes de la muerte ya demostraban la infracción', 'No se puede declarar responsable a una persona fallecida: procede la cesación.'),
   ('suspender el procedimiento hasta que se liquide la sucesión, porque así se garantiza el pago de una eventual multa ambiental', 'La ley no prevé esa suspensión: ordena cesar el procedimiento.')],
  L + 'arts. 9, num. 1, y 23', lib='L1333', d=3, b=4, f='contrastado',
  r='Muerte del investigado: cesación incluso después de los cargos.', opec=BOTH),

MQ('X08e15', 'La CAR inició un sancionatorio contra tres personas por la construcción de un jarillón en la ronda del río Bogotá en Chía. Antes de formular cargos, uno de ellos demuestra que su parte de la obra estaba amparada por un permiso de ocupación de cauce vigente. Los otros dos no tienen ningún permiso y alegan que la cesación «beneficia a todos».',
   'Según el parágrafo del artículo 9 de la Ley 1333 de 2009, frente a los tres investigados la decisión ajustada es',
  ('declarar la cesación solo frente a quien tiene el permiso vigente, y continuar el procedimiento frente a los otros dos investigados', L + 'art. 9, num. 4 y par.: las causales de los numerales 1 y 4 operan sin perjuicio de continuar el procedimiento frente a los otros investigados, si los hubiere.'),
  [('declarar la cesación frente a los tres, porque una causal probada a favor de un investigado se extiende a todos los vinculados', 'La causal no se comunica a quien no tiene el permiso.'),
   ('negar la cesación frente a los tres, porque en un procedimiento con varios investigados la cesación solo procede si todos la acreditan', 'La ley permite cesar frente a uno y continuar frente a los demás.'),
   ('suspender todo el procedimiento hasta que los otros dos tramiten el permiso, para decidir la cesación en un solo acto conjunto', 'Un permiso posterior no ampara la obra ya hecha, y la ley no prevé esa suspensión.')],
  L + 'art. 9, par.', lib='L1333', d=3, b=4, f='mejor',
  r='Cesación por causal 1 o 4: los demás investigados siguen en el proceso.', opec=BOTH),

MQ('X08e16', 'Una profesional revisa el borrador de un pliego de cargos contra una porcícola de Fusagasugá. El texto dice solo que la empresa «infringió la normatividad ambiental vigente sobre vertimientos» y que «se tendrán en cuenta los agravantes que resulten». El expediente muestra un vertimiento sin permiso con afectación de la quebrada y dos infracciones previas.',
   'Según el artículo 24 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, el pliego debe corregirse porque',
  ('debe precisar las acciones u omisiones, individualizar las normas violadas y, si hay afectación, indicarla y explicar los agravantes', L + 'art. 24 (Ley 2387 de 2024): en el pliego deben estar expresamente las acciones u omisiones y las normas que se estiman violadas o el daño; si hay riesgo o afectación, se indica en la motivación, y se indican y explican los agravantes.'),
  [('debe anunciar la multa que se impondrá, porque el investigado tiene derecho a conocer la sanción antes de presentar sus descargos', 'La sanción se define en la decisión final, no en el pliego.'),
   ('debe concederle el recurso de reposición, porque la Ley 2387 de 2024 permitió recurrir el pliego cuando no individualiza las normas', 'Contra el pliego de cargos no procede recurso alguno.'),
   ('no requiere corrección, porque las normas y los agravantes se precisan después, en el auto que decreta las pruebas del procedimiento', 'El pliego debe individualizar las normas y explicar los agravantes desde el inicio.')],
  L + 'art. 24', lib='L1333', d=3, b=4, f='mejor',
  r='Pliego: hechos, normas individualizadas, afectación y agravantes explicados.', opec=BOTH),

MQ('X08e17', 'En un sancionatorio contra un relleno de escombros de Mosquera, la CAR decretó pruebas y prorrogó una vez el término por 60 días, con concepto técnico, porque el laboratorio estaba retrasado. Al vencerse la prórroga faltan aún dos análisis, y el técnico pide una segunda prórroga de 30 días con un nuevo concepto técnico.',
   'Según el artículo 26 de la Ley 1333 de 2009, frente a la solicitud del técnico, la segunda prórroga del período probatorio',
  ('no procede, porque el término de 30 días para practicar pruebas solo puede prorrogarse por una sola vez y hasta por 60 días', L + 'art. 26: las pruebas se practican en 30 días, prorrogables por una sola vez y hasta por 60 días, con un concepto técnico que establezca la necesidad del plazo mayor.'),
  [('procede, porque cada prórroga del período probatorio es válida siempre que esté soportada en un nuevo concepto técnico', 'El concepto técnico soporta la única prórroga permitida; no habilita otras.'),
   ('procede, porque los términos probatorios se suspenden mientras el laboratorio no entregue los resultados de los análisis pedidos', 'La ley no prevé esa suspensión del término probatorio.'),
   ('no procede, porque la primera prórroga solo podía concederse hasta por 30 días y la de 60 días ya fue irregular desde su inicio', 'La única prórroga puede ser hasta por 60 días.')],
  L + 'art. 26', lib='L1333', d=3, b=4, f='cuanto',
  r='Pruebas: 30 días, una sola prórroga de hasta 60 con concepto técnico.', opec=BOTH),

MQ('X08e18', 'En los descargos de un sancionatorio por emisiones, una ladrillera de Soacha pide que se practique un estudio de dispersión de contaminantes con un laboratorio acreditado y que la CAR asuma su costo, «porque la carga de la prueba es de la autoridad». La CAR considera la prueba conducente y pertinente, pero no tiene presupuesto para pagarla.',
   'Según el parágrafo del artículo 25 de la Ley 1333 de 2009, frente al costo del estudio de dispersión pedido por la ladrillera',
  ('los gastos que ocasione la práctica de la prueba son a cargo de la ladrillera, porque fue ella quien la solicitó en sus descargos', L + 'art. 25, par.: los gastos que ocasione la práctica de una prueba serán a cargo de quien la solicite. Además, en materia ambiental se presume la culpa o el dolo y el infractor tiene la carga de desvirtuarla (art. 1, par.).'),
  [('la CAR debe pagarla, porque en el procedimiento sancionatorio ambiental la carga de la prueba corresponde siempre a la autoridad', 'Se presume la culpa o el dolo y el infractor tiene la carga de desvirtuarla.'),
   ('la CAR debe negarla por falta de presupuesto, aunque sea conducente, pertinente y necesaria para resolver la investigación', 'Si es conducente y pertinente se decreta, y la paga quien la pidió.'),
   ('el costo se divide por partes iguales entre la CAR y la ladrillera, porque la prueba beneficia a las dos partes del procedimiento sancionatorio', 'La ley asigna el gasto a quien solicita la prueba.')],
  L + 'arts. 1, par., y 25, par.', lib='L1333', d=3, b=4, f='quien',
  r='La prueba la paga quien la pide.', opec=BOTH),

MQ('X08e19', 'En un sancionatorio por la afectación de un acuífero en la Sabana, la CAR necesita una modelación hidrogeológica que su equipo técnico no puede hacer. El jefe jurídico dice que la única opción es contratar una consultoría, lo que tomaría varios meses, porque sin contrato o convenio no se puede pedir ayuda a una universidad.',
   'Según el artículo 20 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, para obtener la modelación la CAR',
  ('puede pedir el apoyo de universidades o expertos científicos para esa modelación, sin haber suscrito un convenio o contrato específico', L + 'art. 20, par. 1 (Ley 2387 de 2024): para pruebas técnicas especializadas, conceptos o modelaciones, las autoridades podrán solicitar apoyo a universidades públicas o privadas, o a expertos, sin convenio o contrato específico.'),
  [('debe contratar una consultoría por licitación, porque toda prueba técnica externa exige un contrato estatal previo a su práctica', 'La ley permite pedir el apoyo sin contrato ni convenio específico.'),
   ('debe archivar el proceso, porque si la autoridad no puede practicar con su personal una prueba técnica, no puede probar la infracción', 'La ley ofrece la vía de apoyo de universidades y expertos.'),
   ('puede pedir el apoyo de una universidad, pero solo pública y solo si antes firma con ella un convenio interadministrativo para la prueba', 'La norma incluye universidades privadas y no exige convenio.')],
  L + 'art. 20, par. 1', lib='L1333', d=3, b=4, f='mejor',
  r='Pruebas especializadas: apoyo de universidades o expertos sin convenio.', opec=BOTH),

MQ('X08e20', 'Una junta de acción comunal de Guatavita no fue reconocida como interviniente en un sancionatorio por la tala de un bosque de su vereda. Cuando se notifica la decisión que exonera al investigado, la junta presenta a tiempo y con los requisitos legales un recurso de reposición. El abogado propone rechazarlo porque la junta «no es parte».',
   'Según el parágrafo 2 del artículo 20 de la Ley 1333 de 2009, frente al recurso de la junta de acción comunal la CAR debe',
  ('entender el recurso como una solicitud de intervención y darle trámite, porque la junta lo presentó en la oportunidad y con los requisitos', L + 'art. 20, par. 2 (Ley 2387 de 2024): cuando las personas que pueden intervenir presenten los recursos en la oportunidad procesal y con los requisitos de ley, la autoridad entenderá que se trata de una solicitud de intervención y tramitará el recurso.'),
  [('rechazarlo de plano, porque solo pueden recurrir el investigado y los terceros reconocidos como intervinientes antes de la decisión', 'La ley convierte el recurso en solicitud de intervención y lo tramita.'),
   ('remitirlo a la Procuraduría Judicial Ambiental, porque solo el Ministerio Público puede recurrir en nombre de la comunidad afectada', 'La propia CAR debe tramitarlo como intervención.'),
   ('tramitarlo como derecho de petición, porque quien no es parte del procedimiento solo puede pedir información sobre el expediente', 'No es una petición de información: es un recurso que se tramita como intervención.')],
  L + 'art. 20, par. 2', lib='L1333', d=3, b=4, f='quepasa',
  r='Recurso de un no reconocido, a tiempo y en forma: se tramita como intervención.', opec=BOTH),

MQ('X08e21', 'Dentro del trámite de una licencia ambiental en Cogua se celebró una audiencia pública ambiental en la que varios vecinos describieron, con fotos y fechas, vertimientos nocturnos del proyecto. Meses después la CAR abre un sancionatorio por esos vertimientos y el apoderado de la empresa sostiene que lo dicho en la audiencia «no sirve como prueba».',
   'Según la Ley 1333 de 2009, modificada por la Ley 2387 de 2024, la información recaudada en esa audiencia',
  ('se tendrá en cuenta como prueba en el sancionatorio ambiental, valorada bajo los criterios de pertinencia, conducencia y necesidad', L + 'art. 20, par. 3 (Ley 2387 de 2024): la información recaudada en las audiencias públicas ambientales del artículo 72 de la Ley 99 de 1993 será tenida en cuenta como prueba en el procedimiento sancionatorio, bajo los criterios de pertinencia, conducencia y necesidad.'),
  [('no puede usarse, porque la audiencia pública se hizo en un trámite de licencia y no dentro del procedimiento sancionatorio ambiental', 'La ley permite expresamente usarla como prueba en el sancionatorio.'),
   ('prueba por sí sola la infracción, porque lo dicho en audiencia pública tiene el valor de una declaración juramentada de testigos', 'Se valora como prueba con los criterios de pertinencia, conducencia y necesidad, no como prueba plena.'),
   ('solo puede usarse si cada vecino ratifica su declaración ante notario, porque así se garantiza la contradicción de la prueba', 'La ley no exige ratificación notarial para valorarla.')],
  L + 'art. 20, par. 3', lib='L1333', d=3, b=4, f='quepasa',
  r='Lo recaudado en audiencias públicas ambientales sirve de prueba en el sancionatorio.', opec=BOTH),

MQ('X08e22', 'En un sancionatorio por el relleno de un humedal en Funza, las pruebas muestran que se usaron documentos falsos para obtener un permiso de la alcaldía y que un funcionario municipal autorizó la obra a sabiendas. El abogado de la CAR propone suspender el sancionatorio hasta que la Fiscalía y la Procuraduría decidan.',
   'Según el artículo 21 de la Ley 1333 de 2009, frente a los hechos de posible delito y falta disciplinaria la CAR debe',
  ('poner los hechos en conocimiento de la Fiscalía y de la autoridad disciplinaria, con copia de los documentos, y seguir su procedimiento', L + 'art. 21: si los hechos fueren constitutivos de delito, falta disciplinaria u otra infracción administrativa, la autoridad ambiental los pondrá en conocimiento de las autoridades correspondientes con copia de los documentos. Art. 40, par. 1: las sanciones se aplican sin perjuicio de las acciones penales y disciplinarias.'),
  [('suspender el sancionatorio ambiental hasta que la Fiscalía decida, porque la acción penal tiene prelación sobre la administrativa', 'La ley ordena remitir, no suspender; las acciones son independientes.'),
   ('abstenerse de informar a otras autoridades, porque la CAR solo es competente para investigar las infracciones ambientales', 'La ley obliga a poner los hechos en conocimiento de las autoridades correspondientes.'),
   ('archivar el sancionatorio y remitir todo a la Fiscalía, porque cuando la conducta es delito la autoridad ambiental pierde competencia', 'La remisión no hace perder competencia a la autoridad ambiental.')],
  L + 'arts. 21 y 40, par. 1', lib='L1333', d=3, b=4, f='mejor',
  r='Indicios de delito o falta: remitir con copias y seguir el sancionatorio.', opec=BOTH),

MQ('X08e23', 'La CAR expide la resolución que declara responsable a una curtiembre de Chocontá e impone una multa. En el expediente hay un tercero interviniente reconocido: una asociación de pescadores. El proyecto de trámite dice notificar solo al representante legal de la curtiembre y archivar una copia, sin ninguna otra actuación.',
   'Según los artículos 28 y 29 de la Ley 1333 de 2009, el trámite propuesto para la resolución está incompleto porque',
  ('también debe notificarse a la asociación de pescadores y publicarse la decisión en los términos del artículo 71 de la Ley 99 de 1993', L + 'art. 28: el acto que pone fin al proceso se notifica al interesado y a los terceros intervinientes debidamente reconocidos. Art. 29: se publica conforme al artículo 71 de la Ley 99 de 1993.'),
  [('debe notificarse también a la Procuraduría Judicial Ambiental, que es la única que puede representar a los terceros afectados', 'La ley ordena notificar directamente a los terceros intervinientes reconocidos.'),
   ('debe comunicarse a la asociación, pero sin notificarla, porque los terceros intervinientes no pueden interponer recursos contra la sanción', 'La ley ordena notificar a los terceros reconocidos.'),
   ('debe publicarse la decisión en un diario de amplia circulación, aunque no es necesario notificar a la asociación de pescadores', 'Hay que notificar al tercero reconocido; la publicación es según el art. 71 de la Ley 99.')],
  L + 'arts. 28 y 29', lib='L1333', d=3, b=4, f='mejor',
  r='Decisión final: notificar al investigado y a los terceros reconocidos, y publicar.', opec=BOTH),

MQ('X08e24', 'El director general de una corporación autónoma regional firma, como primera instancia, la resolución que sanciona a una empresa con multa y cierre temporal. El apoderado interpone en un mismo escrito reposición y, en subsidio, apelación «ante el superior jerárquico». La entidad no tiene superior jerárquico frente a esa decisión.',
   'Según el artículo 30 de la Ley 1333 de 2009, frente al escrito con los dos recursos, la corporación debe',
  ('tramitar y resolver la reposición, y no conceder la apelación, porque esta procede solo cuando existe superior jerárquico de quien decidió', L + 'art. 30: contra el acto que pone fin a la investigación procede la reposición y, siempre que exista superior jerárquico, la apelación, en los términos del código de procedimiento administrativo.'),
  [('remitir la apelación al Ministerio de Ambiente, porque es el superior jerárquico de todas las corporaciones autónomas regionales', 'Las CAR son autónomas: el Ministerio no es su superior jerárquico para esta decisión.'),
   ('rechazar los dos recursos, porque contra la decisión que impone la sanción ambiental solo procede la acción judicial de nulidad', 'La reposición siempre procede contra la decisión final.'),
   ('resolver la reposición y enviar la apelación al consejo directivo, porque este es el superior del director general en materia sancionatoria', 'La ley condiciona la apelación a que exista superior jerárquico, y aquí no lo hay.')],
  L + 'art. 30', lib='L1333', d=3, b=4, f='mejor',
  r='Contra la decisión final: reposición siempre; apelación solo con superior jerárquico.', opec=BOTH),

MQ('X08e25', 'Vencido el término de descargos en un sancionatorio por tala en Zipaquirá, las pruebas muestran que los árboles estaban dentro de un predio vecino y que la tala la hizo otra persona, sin participación del investigado. Como ya se habían formulado cargos, el profesional no sabe cómo cerrar la actuación frente a él.',
   'Según el artículo 27 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, lo procedente frente al investigado es',
  ('exonerar al investigado mediante un acto administrativo motivado, dentro del término de 80 días previsto para la decisión de fondo', L + 'art. 27 (Ley 2387 de 2024): dentro de los 80 días siguientes al vencimiento del término de descargos o alegatos, la autoridad declara la responsabilidad o, si no hay lugar a ello, exonera a los presuntos infractores mediante acto motivado.'),
  [('declarar la cesación de procedimiento por la causal de conducta no imputable, porque está plenamente demostrada en el expediente', 'Después del pliego de cargos la cesación solo procede por muerte; aquí se exonera.'),
   ('archivar el expediente por inactividad, sin pronunciarse sobre la responsabilidad, porque las pruebas no permiten imponer una sanción', 'La ley exige un acto motivado que exonere, no un archivo sin decisión.'),
   ('imponer una amonestación escrita, porque cuando la responsabilidad no se prueba plenamente procede la sanción de menor gravedad', 'Sin responsabilidad no hay sanción alguna: se exonera.')],
  L + 'arts. 23 y 27', lib='L1333', d=3, b=4, f='quesigue',
  r='Sin responsabilidad después de cargos: exoneración motivada.', opec=BOTH),

MQ('X08e26', 'La CAR sancionó con multa a un particular que drenó parte de un humedal en Suesca y, en la misma resolución, le ordenó restaurar el área afectada con un plan técnico. El sancionado pagó la multa y se niega a restaurar, porque «ya cumplió la sanción» y no puede ser obligado a dos cosas por el mismo hecho.',
   'Según los artículos 31 y 40 de la Ley 1333 de 2009, la posición del sancionado frente a la orden de restaurar',
  ('no es correcta, porque la sanción no lo exime de las medidas para compensar y restaurar el daño, que deben ser proporcionales', L + 'art. 31: la sanción no exime de las medidas para compensar y restaurar el daño; sanción y medidas deben guardar estricta proporcionalidad. Art. 40, par. 1: las sanciones no eximen de ejecutar las obras ordenadas y restaurar los ecosistemas.'),
  [('es correcta, porque la restauración es una sanción adicional y la ley prohíbe imponer dos sanciones por el mismo hecho ambiental', 'La restauración no es sanción: es una medida que se impone sin perjuicio de ella.'),
   ('es correcta, porque al pagar la multa se extinguen todas las obligaciones que nacen de la infracción declarada en la resolución', 'El pago de la multa no extingue la obligación de restaurar.'),
   ('no es correcta, pero la CAR debe abrir un nuevo procedimiento sancionatorio para poder exigirle la restauración del humedal', 'La restauración ya está ordenada; no requiere un nuevo procedimiento.')],
  L + 'arts. 31 y 40, par. 1', lib='L1333', d=3, b=4, f='quepasa',
  r='Multa pagada no exime de restaurar: medidas proporcionales y obligatorias.', opec=BOTH),

MQ('X08e27', 'Un hacendado de Fómeque fue sancionado por la CAR por desviar una quebrada. Un vecino que perdió sus cultivos por la desviación pregunta si la sanción ambiental le impide demandar al hacendado por los perjuicios, y el personero pregunta si la sanción excluye una investigación penal por los mismos hechos.',
   'Según la Ley 1333 de 2009, a las preguntas del vecino afectado y del personero municipal se responde que',
  ('la sanción ambiental se aplica sin perjuicio de las acciones civiles y penales, y el infractor responde ante terceros por los perjuicios', L + 'art. 40, par. 1: las sanciones se aplican sin perjuicio de las acciones civiles, penales, fiscales y disciplinarias. Art. 5, par. 2: el infractor es responsable ante terceros por los daños y perjuicios causados.'),
  [('la sanción ambiental excluye las demás acciones, porque nadie puede ser juzgado dos veces por el mismo hecho, ni en lo civil ni en lo penal', 'La ley prevé expresamente que las acciones son independientes.'),
   ('el vecino puede demandar los perjuicios, pero la sanción ambiental impide abrir una investigación penal por los mismos hechos', 'La sanción tampoco excluye la acción penal.'),
   ('el vecino debe cobrar los perjuicios dentro del mismo procedimiento sancionatorio, que es la única vía para reclamar la reparación', 'La reparación a terceros se reclama por las vías civiles, sin perjuicio del sancionatorio.')],
  L + 'arts. 5, par. 2, y 40, par. 1', lib='L1333', d=3, b=4, f='quien',
  r='La sanción ambiental no excluye acciones civiles, penales, fiscales ni disciplinarias.', opec=BOTH),

MQ('X08e28', 'La CAR ordenó a un infractor de Machetá restaurar con especies nativas una ronda talada. Pasó más de un año sin que cumpliera, y la CAR ejecutó directamente la restauración con un contratista. Ahora el área financiera pregunta cómo recuperar lo gastado, y el abogado dice que primero hay que ganar un proceso judicial ordinario contra el infractor.',
   'Según el parágrafo 3 del artículo 42 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, la CAR',
  ('puede expedir un acto que liquide esos costos, el cual, una vez en firme, presta mérito ejecutivo y se cobra por jurisdicción coactiva', L + 'art. 42 (Ley 2387 de 2024): los actos que imponen sanciones pecuniarias prestan mérito ejecutivo y se cobran por jurisdicción coactiva. Par. 3: también prestan mérito ejecutivo los actos en firme que liquiden los costos de la restauración ejecutada por la autoridad cuando el infractor no cumplió en el año siguiente.'),
  [('debe demandar al infractor en un proceso ordinario, porque los costos de restauración no constan en un acto que preste mérito ejecutivo', 'La ley dio mérito ejecutivo al acto que liquida esos costos.'),
   ('debe asumir el gasto con su presupuesto, porque al ejecutar directamente la restauración renunció a cobrarla al infractor', 'Ejecutar la restauración no implica renunciar a cobrarla.'),
   ('debe sumar esos costos a la multa ya impuesta, porque la restauración solo puede cobrarse como parte de la sanción pecuniaria', 'Los costos se liquidan en su propio acto, que presta mérito ejecutivo.')],
  L + 'art. 42, par. 3', lib='L1333', d=3, b=4, f='mejor',
  r='Restauración hecha por la CAR ante incumplimiento: acto de liquidación con mérito ejecutivo.', opec=BOTH),

MQ('X08e29', 'En la decisión final contra una planta de asfalto de Tocancipá, la CAR impuso multa y «cierre del establecimiento», sin indicar si era temporal ni fijar ningún plazo. Un año después, la empresa pide reabrir porque, según ella, todo cierre que no diga «definitivo» se entiende temporal y ya pasó un tiempo razonable.',
   'Según el artículo 44 de la Ley 1333 de 2009, la petición de la empresa de reabrir la planta de asfalto',
  ('no procede, porque la ley entiende que el cierre es definitivo cuando así se indique o cuando no se fije un límite en el tiempo', L + 'art. 44: el cierre consiste en poner fin a las actividades del establecimiento; es temporal si se impone por un determinado período y definitivo cuando así se indique o no se fije un límite en el tiempo.'),
  [('procede, porque cuando la resolución no fija plazo, el cierre se entiende temporal y dura como máximo un año desde la firmeza', 'La ley dice lo contrario: sin límite en el tiempo, el cierre es definitivo.'),
   ('procede, porque el cierre siempre es una medida transitoria que se levanta cuando desaparecen las causas que en su momento lo originaron', 'Eso describe las medidas preventivas; el cierre aquí es una sanción.'),
   ('no procede, porque el cierre de un establecimiento solo puede imponerse como definitivo y la ley no regula el cierre temporal', 'La ley regula los dos: temporal con período y definitivo.')],
  L + 'art. 44', lib='L1333', d=3, b=4, f='contrastado',
  r='Cierre sin plazo fijado: es definitivo.', opec=BOTH),

MQ('X08e30', 'Una empresa de Ubaté tiene permiso de vertimientos y ha sido sancionada dos veces con multa por superar los límites. En el tercer procedimiento se prueba que sigue vertiendo por encima de lo permitido. El profesional propone, además de la multa, dejar sin efecto el permiso, pero el jefe dice que eso solo puede hacerse como medida preventiva.',
   'Según los artículos 40 y 45 de la Ley 1333 de 2009, dejar sin efecto el permiso de vertimientos de la empresa',
  ('puede imponerse como sanción de revocatoria o caducidad del permiso de vertimientos, junto con la multa, mediante resolución motivada', L + 'art. 40, num. 4: es sanción la revocatoria o caducidad de la licencia, permiso o concesión. Art. 45: consiste en dejar sin efectos el acto que lo otorgó. Las sanciones pueden ser principales o accesorias y se imponen por resolución motivada.'),
  [('solo puede hacerse como medida preventiva, porque la ley no incluye la revocatoria del permiso entre las sanciones ambientales', 'La revocatoria o caducidad es una de las sanciones del artículo 40.'),
   ('requiere un proceso judicial, porque un acto que otorgó un permiso solo puede dejarse sin efectos con el consentimiento del titular', 'La ley lo prevé como sanción administrativa ambiental.'),
   ('solo procede si antes se impone el cierre definitivo, porque la revocatoria del permiso es una sanción accesoria del cierre', 'La revocatoria es una sanción autónoma, que puede acompañar a la multa.')],
  L + 'arts. 40, num. 4, y 45', lib='L1333', d=3, b=4, f='mejor',
  r='Revocar o declarar la caducidad del permiso es una sanción.', opec=BOTH),

MQ('X08e31', 'Una avícola de Fusagasugá investigada por vertimientos pidió suspender el sancionatorio y presentó un plan de corrección técnicamente soportado. La CAR lo aprobó y declaró la suspensión mediante auto del jueves 14 de enero de 2027. La empresa pregunta hasta cuándo debe entregar la garantía de cumplimiento. El 11 de enero fue festivo.',
   'Según el artículo 18A de la Ley 1333 de 2009, adicionado por la Ley 2387 de 2024, la garantía debe presentarse',
  ('a más tardar el 21 de enero de 2027, que es el quinto día hábil siguiente a la declaratoria de la suspensión del procedimiento', L + 'art. 18A (Ley 2387 de 2024): declarada la suspensión, el presunto infractor presenta dentro de los 5 días hábiles siguientes una garantía de cumplimiento a favor de la autoridad. Días: 15, 18, 19, 20 y 21 de enero de 2027.'),
  [('a más tardar el 19 de enero de 2027, porque el término de cinco días se cuenta en días calendario desde el auto de suspensión', 'Son días hábiles: no cuentan el sábado 16 ni el domingo 17.'),
   ('antes de que la CAR declare la suspensión, porque la garantía es un requisito para que se pueda estudiar la propuesta de corrección', 'La garantía se presenta después de declarada la suspensión.'),
   ('al terminar la ejecución de las medidas, porque la garantía solo ampara la verificación final que hace la CAR sobre la corrección', 'Se presenta al inicio, en 5 días hábiles, y ampara obligaciones y costos.')],
  L + 'art. 18A', lib='L1333', d=3, b=4, f='cuando',
  r='18A: garantía en 5 días hábiles después de declarada la suspensión.', opec=BOTH),

MQ('X08e32', 'La CAR suspendió por 18 meses el sancionatorio contra una granja de Silvania para que ejecutara un plan de compensación aprobado. En el seguimiento del mes 10 se verifica que la granja no sembró los árboles ni construyó el sistema de tratamiento previstos. La granja pide que se le deje terminar el plazo «porque aún faltan ocho meses».',
   'Según el parágrafo 2 del artículo 18A de la Ley 1333 de 2009, frente al incumplimiento detectado la CAR debe',
  ('levantar la suspensión del procedimiento sancionatorio por el incumplimiento de las medidas aprobadas y continuar la actuación', L + 'art. 18A, par. 2 (Ley 2387 de 2024): si en la evaluación, control y seguimiento el presunto infractor incumple las medidas aprobadas, se levantará la suspensión del procedimiento sancionatorio.'),
  [('esperar a que venzan los 18 meses, porque el incumplimiento solo puede evaluarse al final del plazo de suspensión que se concedió', 'El incumplimiento verificado en el seguimiento basta para levantar la suspensión.'),
   ('declarar la terminación anticipada, porque al aprobar el plan la CAR ya renunció a continuar el procedimiento sancionatorio', 'La terminación exige verificar que se corrigió o compensó el daño.'),
   ('prorrogar la suspensión por la mitad del plazo, porque la ley permite extenderla cuando el presunto infractor no alcanza a cumplir', 'La prórroga es por necesidad técnica, no para cubrir un incumplimiento.')],
  L + 'art. 18A, par. 2', lib='L1333', d=3, b=4, f='quesigue',
  r='18A: incumplir las medidas aprobadas levanta la suspensión.', opec=BOTH),

MQ('X08e33', 'En febrero de 2027, una empresa de Cajicá investigada por la CAR pide acogerse a la suspensión y terminación anticipada por corrección ambiental. El apéndice del RUIA muestra que la misma empresa obtuvo la terminación anticipada de otro procedimiento por un acto que quedó en firme en marzo de 2025.',
   'Según el parágrafo 4 del artículo 18A de la Ley 1333 de 2009, la nueva solicitud de la empresa de Cajicá',
  ('debe negarse, porque no han pasado cinco años desde la firmeza del acto que le concedió la terminación anticipada anterior', L + 'art. 18A, par. 4 (Ley 2387 de 2024): el beneficio no podrá aplicarse a presuntos infractores que hayan accedido a él dentro de los cinco años anteriores, contados desde la firmeza del acto que declaró la terminación, según el apéndice especial del RUIA (par. 3).'),
  [('debe aceptarse, porque la terminación anterior no es un antecedente y no puede tenerse en cuenta para negar el nuevo beneficio', 'No es antecedente para reincidencia, pero la ley sí la usa para limitar el beneficio.'),
   ('debe negarse, porque el beneficio solo puede usarse una vez en toda la vida de la persona jurídica, sin importar el tiempo transcurrido', 'El límite es de cinco años, no de por vida.'),
   ('debe aceptarse, porque el plazo de cinco años se cuenta desde la fecha de los hechos del primer procedimiento, que fueron en 2020', 'Se cuenta desde la firmeza del acto que declaró la terminación.')],
  L + 'art. 18A, pars. 3 y 4', lib='L1333', d=3, b=4, f='cuando',
  r='18A: no se repite el beneficio dentro de los cinco años siguientes a la firmeza.', opec=BOTH),

MQ('X08e34', 'Una floricultora de Facatativá obtuvo en 2025 la terminación anticipada de un sancionatorio por corrección ambiental verificada. En 2027 la CAR la sanciona por otra infracción y el proyectista quiere aplicar el agravante de reincidencia con base en la decisión de 2025, que figura en el apéndice especial del RUIA.',
   'Comparando la terminación anticipada con una sanción en firme, lo correcto es que la decisión de 2025',
  ('no sirva para aplicar la reincidencia, porque la terminación anticipada se inscribe con la advertencia de no ser un antecedente', L + 'art. 18A (Ley 2387 de 2024): verificada la corrección o compensación, se declara la terminación anticipada y se inscribe con la advertencia de no ser un antecedente. Art. 58: lo que prueba la reincidencia es el registro de sanciones en el RUIA.'),
  [('sirva para aplicar la reincidencia, porque toda decisión inscrita en el RUIA prueba por sí sola la reincidencia en sanciones ambientales', 'La terminación anticipada no es una sanción y se inscribe sin ser antecedente.'),
   ('sirva como atenuante, porque haber corregido antes un daño demuestra la buena disposición de la empresa frente a la autoridad ambiental', 'La ley no la convierte en atenuante de una infracción posterior.'),
   ('se revoque, porque la nueva infracción demuestra que la corrección verificada en 2025 nunca se cumplió de verdad por parte de la empresa', 'Una infracción distinta no revoca la terminación ya declarada.')],
  L + 'arts. 18A y 58', lib='L1333', d=3, b=4, f='contrastado',
  r='La terminación anticipada no es antecedente para la reincidencia.', opec=BOTH),
]

EX = {
'X08e13': """**La regla.** El artículo 23 de la Ley 1333 de 2009 permite declarar la cesación de procedimiento cuando aparezca plenamente demostrada una causal del artículo 9, pero solo antes del auto de formulación de cargos, excepto en el caso de fallecimiento del infractor. El artículo 27, modificado por la Ley 2387 de 2024, ordena que, si no hay lugar a declarar la responsabilidad, la autoridad exonere a los presuntos infractores mediante acto administrativo motivado.

**Interpretación.** La ley ofrece dos salidas distintas según la etapa: antes del pliego, cesación; después del pliego, decisión de fondo, que puede ser de responsabilidad o de exoneración.

**En este caso.** El pliego ya se formuló. Aunque la concesión prueba que la actividad estaba amparada (art. 9, num. 4), ya no cabe la cesación: la CAR debe exonerar en la decisión de fondo.

**Las trampas.** Decir que la causal se alega «en cualquier etapa» ignora el límite del artículo 23. Archivar sin acto motivado deja la actuación sin decisión. Volver a la indagación preliminar es una figura inventada para eludir el límite temporal.""",

'X08e14': """**La regla.** El artículo 9 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, señala como primera causal de cesación la muerte del investigado cuando es persona natural. El artículo 23 establece que la cesación solo puede declararse antes del auto de formulación de cargos, excepto en el caso de fallecimiento del infractor.

**Interpretación.** La responsabilidad sancionatoria es personal: no se puede declarar responsable ni sancionar a quien ya murió. Por eso la muerte es la única causal que rompe el límite temporal de la cesación.

**En este caso.** El minero, persona natural, murió después del pliego de cargos. Su compañero olvida la excepción: la CAR debe declarar la cesación mediante acto motivado, notificarlo y publicarlo.

**Las trampas.** La sanción no se traslada a los herederos como si fuera una deuda. Declarar responsable a un fallecido viola el carácter personal de la sanción. Suspender hasta la sucesión no tiene base en la ley, que ordena cesar.""",

'X08e15': """**La regla.** El parágrafo del artículo 9 de la Ley 1333 de 2009 dispone que las causales de cesación de los numerales 1 (muerte o liquidación definitiva) y 4 (actividad legalmente amparada o autorizada) operan sin perjuicio de continuar el procedimiento frente a los otros investigados, si los hubiere.

**Interpretación.** La cesación es individual cuando la causal es personal. El permiso ampara a su titular y a la parte de la obra que cubre, no a quienes actuaron sin él.

**En este caso.** Solo uno de los tres tiene permiso de ocupación de cauce vigente para su parte. Como todavía no se han formulado cargos, la CAR declara la cesación frente a él y continúa contra los otros dos.

**Las trampas.** Extender la cesación a todos favorece a quienes no tienen permiso. Negarla a los tres por no acreditarla todos castiga a quien sí probó la causal. Un permiso que se tramite después no ampara la obra ya construida, y la ley no prevé suspender para esperarlo.""",

'X08e16': """**La regla.** El artículo 24 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, exige que en el pliego de cargos estén expresamente consagradas las acciones u omisiones que constituyen la infracción e individualizadas las normas ambientales que se estiman violadas o el daño causado. Si hay riesgo o afectación ambiental, debe indicarse en la motivación del pliego, y deben indicarse y explicarse los tipos de agravantes. Contra el pliego no procede recurso.

**Interpretación.** El pliego fija el marco de la defensa. Si es genérico, el investigado no sabe de qué defenderse, lo que afecta el debido proceso.

**En este caso.** «Infringió la normatividad sobre vertimientos» no individualiza normas, y anunciar «los agravantes que resulten» no los explica. El expediente muestra afectación de la quebrada y dos infracciones previas (posible reincidencia): todo eso debe estar en el pliego.

**Las trampas.** La sanción concreta se define en la decisión final, no en el pliego. Contra el pliego no procede recurso, ni siquiera tras la reforma. Dejar la precisión para el auto de pruebas viola el mandato expreso del artículo 24.""",

'X08e17': """**La regla.** El artículo 26 de la Ley 1333 de 2009 dispone que las pruebas ordenadas se practicarán en un término de treinta (30) días, el cual podrá prorrogarse por una sola vez y hasta por 60 días, soportado en un concepto técnico que establezca la necesidad de un plazo mayor.

**Interpretación.** El período probatorio tiene dos topes: el número de prórrogas (una) y su duración (hasta 60 días). El concepto técnico es el soporte de esa única prórroga, no una llave para abrir otras.

**En este caso.** La CAR ya usó la única prórroga, y por el máximo de 60 días. Una segunda prórroga no procede. Los análisis pendientes no se podrán incorporar por esa vía, y la decisión se tomará con las pruebas recaudadas.

**Las trampas.** Pensar que cada concepto técnico habilita una prórroga nueva ignora la expresión «por una sola vez». No hay suspensión del término por demoras del laboratorio. La prórroga de 60 días era válida: el error está en pedir otra, no en la primera.""",

'X08e18': """**La regla.** El parágrafo del artículo 25 de la Ley 1333 de 2009 dispone que los gastos que ocasione la práctica de una prueba serán a cargo de quien la solicite. El parágrafo del artículo 1 establece que en materia ambiental se presume la culpa o el dolo del infractor, quien tiene la carga de la prueba para desvirtuarla.

**Interpretación.** La autoridad decreta las pruebas conducentes, pertinentes y necesarias (art. 26), pero eso no la obliga a pagar las que pide el investigado. Además, el argumento de que «la carga de la prueba es de la autoridad» parte de un supuesto falso en este régimen.

**En este caso.** El estudio de dispersión es conducente y pertinente, de modo que se decreta, pero su costo lo asume la ladrillera, que lo solicitó.

**Las trampas.** La carga de la prueba no es siempre de la autoridad: hay presunción de culpa o dolo. Negar una prueba útil por falta de presupuesto ignora que la paga quien la pide. Dividir el costo por partes iguales es una regla que la ley no trae.""",

'X08e19': """**La regla.** El parágrafo 1 del artículo 20 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, dispone que, en el caso de pruebas técnicas especializadas, conceptos o modelaciones, las autoridades podrán solicitar el apoyo de universidades públicas o privadas, o de expertos científicos y técnicos, sin que se haya realizado convenio o contrato específico para ello. La universidad decide las condiciones en el marco de su autonomía.

**Interpretación.** La reforma busca que la falta de capacidad técnica propia no paralice los procedimientos ni los demore por trámites contractuales.

**En este caso.** La modelación hidrogeológica es justamente una prueba técnica especializada. La CAR puede pedir el apoyo a una universidad o a expertos sin esperar un contrato.

**Las trampas.** Exigir una licitación previa desconoce la autorización expresa de la ley. Archivar porque la CAR no puede hacer la prueba con su personal es una inacción. Limitar el apoyo a universidades públicas con convenio agrega dos requisitos que la norma no exige.""",

'X08e20': """**La regla.** El artículo 20 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, permite que, iniciado el procedimiento, cualquier persona natural o jurídica intervenga para aportar pruebas o auxiliar al funcionario, en los términos de los artículos 69 y 70 de la Ley 99 de 1993. Su parágrafo 2 dispone que, cuando esas personas presenten los recursos procedentes en la oportunidad procesal y con los requisitos de ley, la autoridad entenderá que se trata de una solicitud de intervención y dará trámite al recurso.

**Interpretación.** La reforma evita que la falta de reconocimiento previo impida a la comunidad cuestionar la decisión final.

**En este caso.** La junta de acción comunal presentó la reposición a tiempo y en forma. La CAR debe entenderla como solicitud de intervención y resolver el recurso.

**Las trampas.** Rechazar de plano porque «no es parte» contradice el parágrafo 2. El Ministerio Público puede intervenir, pero no desplaza a la comunidad. Tratar el recurso como simple petición de información le quita su efecto.""",

'X08e21': """**La regla.** El parágrafo 3 del artículo 20 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, dispone que la información recaudada en las audiencias públicas ambientales del artículo 72 de la Ley 99 de 1993 será tenida en cuenta como prueba en el procedimiento sancionatorio ambiental, bajo los criterios de pertinencia, conducencia y necesidad.

**Interpretación.** La reforma conecta la participación ciudadana con el control: lo que la comunidad denuncia en la audiencia no se pierde, pero tampoco se vuelve prueba plena. Se valora como cualquier otra prueba, con los criterios generales.

**En este caso.** Los relatos con fotos y fechas sobre vertimientos nocturnos pueden incorporarse al sancionatorio y valorarse junto con las visitas, muestreos y demás pruebas.

**Las trampas.** Que la audiencia se haya hecho en otro trámite no impide usar su información: la norma lo prevé. Darle valor de declaración juramentada exagera su fuerza. La ratificación notarial es un requisito inventado.""",

'X08e22': """**La regla.** El artículo 21 de la Ley 1333 de 2009 ordena que, si los hechos materia del procedimiento sancionatorio fueren constitutivos de delito, falta disciplinaria u otro tipo de infracción administrativa, la autoridad ambiental los ponga en conocimiento de las autoridades correspondientes y acompañe copia de los documentos pertinentes. El parágrafo 1 del artículo 40 dispone que las sanciones ambientales se aplican sin perjuicio de las acciones civiles, penales, fiscales y disciplinarias.

**Interpretación.** Cada autoridad conserva su competencia: la CAR sanciona lo ambiental, la Fiscalía investiga los delitos y la autoridad disciplinaria a los servidores. La remisión no suspende ni desplaza el sancionatorio.

**En este caso.** Los documentos falsos y la actuación del funcionario municipal se remiten a la Fiscalía y a la autoridad disciplinaria con copias. La CAR sigue con su procedimiento por el relleno del humedal.

**Las trampas.** No hay prejudicialidad penal que obligue a suspender. Callar los hechos incumple el artículo 21. Archivar por remitir a la Fiscalía confunde competencias que son independientes.""",

'X08e23': """**La regla.** El artículo 28 de la Ley 1333 de 2009 ordena notificar el acto administrativo que pone fin al proceso sancionatorio al interesado y a los terceros intervinientes debidamente reconocidos, en los términos del código de procedimiento administrativo. El artículo 29 dispone que ese acto se publique conforme al artículo 71 de la Ley 99 de 1993.

**Interpretación.** La notificación garantiza que quienes participaron puedan conocer y recurrir la decisión; la publicación da transparencia frente a la comunidad.

**En este caso.** La asociación de pescadores fue reconocida como tercera interviniente. El trámite propuesto omite su notificación y la publicación de la decisión. Debe completarse con ambas actuaciones.

**Las trampas.** La Procuraduría no reemplaza la notificación a los terceros reconocidos. Comunicar en lugar de notificar les recorta el derecho a recurrir. Publicar sin notificar a la asociación deja incompleta la actuación del artículo 28.""",

'X08e24': """**La regla.** El artículo 30 de la Ley 1333 de 2009 dispone que contra el acto que pone fin a una investigación sancionatoria ambiental procede el recurso de reposición y, siempre que exista superior jerárquico, el de apelación, en los términos y condiciones del código de procedimiento administrativo.

**Interpretación.** La apelación depende de la estructura de la entidad. Las corporaciones autónomas regionales gozan de autonomía, y el Ministerio de Ambiente no es su superior jerárquico para estas decisiones.

**En este caso.** La decisión la tomó el director general y no hay superior jerárquico frente a ella. La corporación tramita y resuelve la reposición; la apelación no procede.

**Las trampas.** Enviar la apelación al Ministerio desconoce la autonomía de las CAR. Rechazar ambos recursos niega la reposición, que siempre procede contra la decisión final. El consejo directivo es un órgano de dirección, no el superior jerárquico al que la ley se refiere para decidir la apelación en este caso.""",

'X08e25': """**La regla.** El artículo 27 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, dispone que dentro de los ochenta (80) días siguientes al vencimiento del término para presentar descargos o alegatos de conclusión, según el caso, la autoridad declarará la responsabilidad e impondrá las sanciones y medidas a que haya lugar, y que, si no hay lugar a declarar la responsabilidad, exonerará a los presuntos infractores mediante acto administrativo motivado. El artículo 23 limita la cesación a la etapa anterior al pliego de cargos, salvo muerte.

**Interpretación.** Después del pliego, la forma de terminar sin sanción es la exoneración, que es una decisión de fondo.

**En este caso.** Las pruebas muestran que la conducta no es imputable al investigado. Ya hubo cargos, así que la CAR lo exonera mediante acto motivado dentro de los 80 días.

**Las trampas.** La cesación por conducta no imputable solo procede antes del pliego. Archivar sin pronunciarse deja la actuación sin decisión. Imponer una amonestación sin responsabilidad probada es sancionar sin fundamento.""",

'X08e26': """**La regla.** El artículo 31 de la Ley 1333 de 2009 dispone que la imposición de una sanción no exime al infractor del cumplimiento de las medidas que la autoridad estime pertinentes para compensar y restaurar el daño o el impacto causado, y que sanción y medidas deben guardar estricta proporcionalidad. El parágrafo 1 del artículo 40 reitera que las sanciones no eximen de ejecutar las obras o acciones ordenadas ni de restaurar los ecosistemas afectados.

**Interpretación.** La multa castiga; la restauración repara. Son obligaciones con fines distintos, por eso no hay doble sanción al exigir las dos.

**En este caso.** El sancionado pagó la multa, pero sigue obligado a restaurar el humedal según el plan técnico ordenado en la misma resolución.

**Las trampas.** La restauración no es una segunda sanción. El pago de la multa no extingue la obligación de reparar. No se necesita un nuevo procedimiento para exigir lo que ya está ordenado en la decisión.""",

'X08e27': """**La regla.** El parágrafo 1 del artículo 40 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, dispone que las sanciones se aplican sin perjuicio de las acciones civiles, penales, fiscales y disciplinarias a que hubiere lugar. El parágrafo 2 del artículo 5 establece que el infractor es responsable ante terceros de la reparación de los daños y perjuicios causados por su acción u omisión.

**Interpretación.** El sancionatorio protege el interés ambiental colectivo. Los perjuicios de los particulares se reclaman por la vía civil, y la conducta, si es delito, se investiga en lo penal. Cada vía tiene un objeto propio.

**En este caso.** El vecino puede demandar los perjuicios por sus cultivos, y la sanción ambiental no impide una investigación penal por los mismos hechos.

**Las trampas.** El principio de no ser juzgado dos veces opera dentro de una misma naturaleza de responsabilidad, no entre la ambiental, la civil y la penal. Excluir solo la penal también es incorrecto. El sancionatorio no es la vía para cobrar los perjuicios del vecino.""",

'X08e28': """**La regla.** El artículo 42 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, dispone que los actos que imponen sanciones pecuniarias prestan mérito ejecutivo y se cobran por jurisdicción coactiva. Su parágrafo 3 agrega que también prestan mérito ejecutivo los actos en firme en los que se liquiden los costos de las medidas de restauración ejecutadas directamente por la autoridad, cuando el infractor no las cumplió en el año siguiente a su imposición.

**Interpretación.** La reforma da a la autoridad una vía rápida para recuperar lo que invirtió en restaurar, sin pasar por un proceso ordinario.

**En este caso.** El infractor no restauró en más de un año y la CAR lo hizo directamente. La CAR expide el acto de liquidación de costos; una vez en firme, lo cobra por jurisdicción coactiva.

**Las trampas.** El proceso ordinario es innecesario porque la ley dio mérito ejecutivo al acto. Ejecutar la restauración no implica renunciar a cobrarla. Los costos no se suman a la multa: se liquidan en su propio acto.""",

'X08e29': """**La regla.** El artículo 44 de la Ley 1333 de 2009 define el cierre del establecimiento, edificación o servicio como poner fin a las actividades que allí se desarrollan por la existencia de hechos o conductas contrarias a las disposiciones ambientales. Es temporal si se impone por un determinado período de tiempo, y es definitivo cuando así se indique o no se fije un límite en el tiempo.

**Interpretación.** La regla resuelve la duda en contra de la temporalidad: si la autoridad no fija plazo, el cierre es definitivo.

**En este caso.** La resolución impuso el cierre sin decir si era temporal y sin plazo. Por mandato legal es definitivo, y la empresa no puede reabrir porque haya pasado un año.

**Las trampas.** Suponer que todo cierre sin la palabra «definitivo» es temporal invierte la regla. El levantamiento cuando desaparecen las causas es propio de las medidas preventivas (art. 35), no de la sanción de cierre. La ley sí regula el cierre temporal, con período determinado.""",

'X08e30': """**La regla.** El artículo 40 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, dispone que la autoridad impondrá, de acuerdo con la gravedad de la infracción y mediante resolución motivada, alguna o algunas de sus sanciones, como principales o accesorias. El numeral 4 es la revocatoria o caducidad de la licencia, permiso, concesión, autorización o registro, y el artículo 45 la define como dejar sin efectos el acto que los otorgó.

**Interpretación.** La revocatoria del permiso es una sanción, y puede combinarse con la multa, que según el parágrafo 3 del mismo artículo debe ir acompañada de otras sanciones si queda como sanción.

**En este caso.** Ante una tercera infracción por superar los límites del permiso, la CAR puede imponer la multa y la revocatoria o caducidad del permiso de vertimientos en la decisión final.

**Las trampas.** La revocatoria no es una medida preventiva: está en el catálogo de sanciones. No exige proceso judicial ni consentimiento del titular. Tampoco depende de imponer antes el cierre definitivo.""",

'X08e31': """**La regla.** El artículo 18A de la Ley 1333 de 2009, adicionado por la Ley 2387 de 2024, permite suspender el procedimiento sancionatorio a petición del presunto infractor que presente medidas técnicamente soportadas para corregir o compensar el daño. Declarada la suspensión, el presunto infractor debe presentar dentro de los cinco (5) días hábiles siguientes una garantía de cumplimiento a favor de la autoridad, que ampare las obligaciones y los costos de las medidas.

**Interpretación.** El plazo se cuenta en días hábiles y empieza al día siguiente del auto que declara la suspensión. La garantía protege a la autoridad desde el comienzo de la ejecución de las medidas.

**Paso a paso.** Auto de suspensión: jueves 14 de enero de 2027. Días hábiles: viernes 15 (1), lunes 18 (2), martes 19 (3), miércoles 20 (4) y jueves 21 (5). El sábado 16 y el domingo 17 no cuentan; el festivo del 11 de enero es anterior al auto.

**En este caso.** La avícola debe entregar la garantía a más tardar el 21 de enero de 2027.

**Las trampas.** Contar días calendario da el 19 de enero. La garantía no es requisito para estudiar la propuesta: se exige una vez declarada la suspensión. Dejarla para el final la vaciaría de sentido, porque ampara el cumplimiento desde el comienzo.""",

'X08e32': """**La regla.** El parágrafo 2 del artículo 18A de la Ley 1333 de 2009, adicionado por la Ley 2387 de 2024, dispone que, en caso de incumplimiento por el presunto infractor de las medidas aprobadas durante la evaluación, control y seguimiento ambiental, se levantará la suspensión del procedimiento sancionatorio. La suspensión es de máximo dos años, prorrogable hasta por la mitad, cuando sea técnicamente necesario.

**Interpretación.** El beneficio depende del cumplimiento durante su ejecución, no solo al final. El seguimiento existe precisamente para detectar el incumplimiento a tiempo.

**En este caso.** En el mes 10 la granja no ha ejecutado las medidas. La CAR levanta la suspensión y reanuda el procedimiento sancionatorio.

**Las trampas.** Esperar a que venzan los 18 meses contradice el parágrafo 2. La terminación anticipada exige que la autoridad verifique que se corrigió o compensó el daño. La prórroga es para necesidades técnicas de evaluación y verificación, no para premiar un incumplimiento.""",

'X08e33': """**La regla.** El parágrafo 4 del artículo 18A de la Ley 1333 de 2009, adicionado por la Ley 2387 de 2024, dispone que el beneficio de suspensión y terminación del procedimiento no podrá aplicarse a presuntos infractores que hayan accedido a él dentro de los cinco (5) años anteriores, contados desde la firmeza del acto que declaró la terminación, según el apéndice especial del RUIA previsto en el parágrafo 3.

**Interpretación.** El beneficio no es un salvoconducto repetible: la ley lo limita en el tiempo para que no se convierta en una forma habitual de evitar la sanción.

**Paso a paso.** Firmeza de la terminación anterior: marzo de 2025. Cinco años después: marzo de 2030. Solicitud nueva: febrero de 2027, dentro del período de exclusión.

**En este caso.** La solicitud debe negarse.

**Las trampas.** Que la terminación no sea antecedente para la reincidencia no impide usarla para este límite, que la ley prevé expresamente. El límite no es de por vida, sino de cinco años. Se cuenta desde la firmeza del acto, no desde los hechos.""",

'X08e34': """**La regla.** El artículo 18A de la Ley 1333 de 2009, adicionado por la Ley 2387 de 2024, dispone que, verificada la corrección o compensación, la autoridad declara la terminación anticipada del procedimiento y ordena inscribirla en los registros que disponga, con la advertencia de no ser un antecedente. El artículo 58 establece que la información del RUIA es prueba suficiente para demostrar la reincidencia en sanciones ambientales.

**Interpretación.** La terminación anticipada no declara responsabilidad ni impone sanción. Por eso no puede contarse como sanción previa para la reincidencia, aunque figure en el apéndice especial.

**En este caso.** La decisión de 2025 no sirve para agravar la sanción de 2027 por reincidencia. Solo sirve para el límite de cinco años del parágrafo 4 del artículo 18A.

**Las trampas.** No toda inscripción en el RUIA prueba reincidencia: la terminación se inscribe sin ser antecedente. Convertirla en atenuante es una regla inventada. Una infracción distinta no revoca una terminación ya declarada y en firme.""",
}
