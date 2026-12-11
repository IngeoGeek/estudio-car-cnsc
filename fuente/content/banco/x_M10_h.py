# -*- coding: utf-8 -*-
"""Banco d3 · M10 Derecho de petición, PQRSD y CPACA. Casos propios (X10e01-X10e11).
Ley 1437 de 2011, arts. 10, 18, 40, 91, 92, 93, 94, 95, 96 y 97, leídos en la compilación jurídica
de la Procuraduría (dic. 2026), con la nota de la Sentencia C-634 de 2011 sobre el art. 10."""
from _h import MQ, BOTH

C = 'Ley 1437 de 2011, '

QS = [
MQ('X10e01', 'La CAR negó a una avícola de Pacho una concesión de aguas subterráneas. El representante legal interpuso reposición y apelación, que fueron resueltas y confirmaron la negativa. Dos meses después radica una solicitud de revocación directa en la que alega que la resolución es «manifiestamente contraria a la ley», con los mismos argumentos de los recursos, y no invoca ninguna otra causal.',
   'Según los artículos 93 y 94 de la Ley 1437 de 2011, frente a esta solicitud la CAR debe concluir que',
  ('la revocación a solicitud de parte no procede por la causal de oposición a la ley, porque el peticionario ya interpuso los recursos', C + 'art. 94: la revocación directa a solicitud de parte no procede por la causal del numeral 1 del art. 93 cuando el peticionario interpuso los recursos.'),
  [('la revocación procede, porque puede pedirse en cualquier tiempo y por cualquier causal, aunque el interesado haya agotado los recursos', 'El art. 94 cierra la causal 1 a quien ya usó los recursos.'),
   ('la solicitud reabre los términos de los recursos, de modo que debe tramitarse como una nueva apelación ante el superior jerárquico', 'La revocación no es un recurso ni revive términos (art. 96).'),
   ('la revocación solo puede iniciarse de oficio, por lo que toda solicitud de parte debe rechazarse sin estudio por falta de legitimación', 'El art. 93 permite revocar de oficio o a solicitud de parte.')],
  C + 'arts. 93 y 94', lib='L1437', d=3, b=4, f='mejor',
  r='Revocación por ilegalidad a solicitud de parte: no procede si ya se usaron los recursos.', opec=BOTH),

MQ('X10e02', 'Un usuario de Sesquilé pidió la revocación directa de la resolución que redujo el caudal de su concesión. Sin esperar la respuesta, presentó demanda de nulidad y restablecimiento del derecho. El juzgado ya admitió la demanda, pero el auto admisorio todavía no ha sido notificado a la CAR. La jefe jurídica, que encuentra fundada la solicitud, pregunta si la Corporación aún puede revocar.',
   'Frente a la pregunta de la jefe jurídica, y de acuerdo con el artículo 95 de la Ley 1437 de 2011, usted le responde que la CAR',
  ('sí puede revocar el acto, porque la revocación cabe aun después de acudir al juez mientras no se haya notificado el auto admisorio', C + 'art. 95: la revocación directa puede cumplirse aun cuando se haya acudido a la jurisdicción, siempre que no se haya notificado el auto admisorio de la demanda.'),
  [('ya no puede revocar el acto, porque perdió la competencia sobre él desde el momento en que el usuario presentó la demanda ante el juzgado', 'El límite es la notificación del auto admisorio, no la presentación de la demanda.'),
   ('sí puede revocar el acto por sí sola en cualquier etapa del proceso, aunque ya se haya notificado el auto admisorio de la demanda', 'Notificado el auto admisorio, solo cabe la oferta de revocatoria aprobada por el Comité de Conciliación (par.).'),
   ('ya no puede revocar el acto, porque la falta de respuesta a la solicitud configuró silencio negativo y agotó su competencia', 'La revocación no da lugar a silencio administrativo (art. 96).')],
  C + 'art. 95', lib='L1437', d=3, b=4, f='contrastado',
  r='Revocar con demanda en curso: se puede hasta que se notifique el auto admisorio.', opec=BOTH),

MQ('X10e03', 'La CAR negó a una ladrillera de Nemocón la prórroga de su concesión de aguas. Al gerente le quedan pocas semanas para demandar la resolución ante el juez. Su asesor radica una solicitud de revocación directa y le dice que puede esperar tranquilo: «mientras la CAR resuelve, el plazo para demandar queda quieto, y si no responde en dos meses habrá silencio y un plazo nuevo».',
   'Conforme al artículo 96 de la Ley 1437 de 2011, si el gerente sigue ese consejo, lo que ocurre es que',
  ('el plazo para demandar sigue corriendo, porque ni la solicitud ni su decisión reviven los términos ni dan lugar al silencio', C + 'art. 96: ni la petición de revocación ni su decisión reviven los términos para demandar ni dan lugar al silencio administrativo.'),
  [('el plazo para demandar se suspende hasta que la CAR resuelva, y vuelve a contarse completo desde la notificación de la decisión', 'La ley dice lo contrario: la solicitud no revive ni suspende términos.'),
   ('si la CAR no resuelve en dos meses, se configura silencio negativo y el gerente tiene un plazo nuevo para demandar el acto ficto', 'El art. 96 excluye el silencio administrativo en la revocación.'),
   ('el plazo se interrumpe solo si se invoca la causal de agravio injustificado, y sigue corriendo si se alega ilegalidad', 'Ninguna causal revive los términos; la distinción es inventada.')],
  C + 'art. 96', lib='L1437', d=3, b=4, f='quepasa',
  r='Pedir revocación no detiene el reloj para demandar.', opec=BOTH),

MQ('X10e04', 'La Dirección Jurídica de la CAR advierte que hace un año se otorgó a una piscícola de Fusagasugá un permiso de vertimientos sin uno de los documentos que exige el reglamento. El permiso está en firme. La CAR pidió a la empresa su consentimiento para revocarlo, y la empresa respondió por escrito que no lo da.',
   'Si la CAR considera que el permiso es contrario a la ley, según el artículo 97 de la Ley 1437 de 2011, lo que sigue es',
  ('demandar el acto ante la jurisdicción de lo contencioso administrativo, porque sin el consentimiento del titular no puede revocarlo', C + 'art. 97: un acto particular no se revoca sin el consentimiento previo, expreso y escrito del titular; si lo niega y el acto es contrario a la ley, la autoridad debe demandarlo.'),
  [('revocar el permiso de oficio sin consentimiento, porque la causal de oposición a la ley permite prescindir de la voluntad del titular', 'Para actos particulares, la negativa del titular obliga a demandar.'),
   ('declarar la pérdida de ejecutoriedad del permiso, porque un acto expedido con un vicio de legalidad deja de ser obligatorio', 'La ilegalidad no está entre las causales del art. 91; el acto sigue siendo obligatorio.'),
   ('suspender el permiso mientras la empresa tramita una nueva solicitud, porque la negativa del titular obliga a repetir la evaluación', 'La ley no prevé esa suspensión: el camino es la demanda.')],
  C + 'art. 97', lib='L1437', d=3, b=4, f='quesigue',
  r='Acto particular sin consentimiento del titular: la autoridad demanda su propio acto.', opec=BOTH),

MQ('X10e05', 'La CAR comprueba que una curtiembre de Villapinzón obtuvo su permiso de vertimientos con una caracterización de laboratorio falsificada. El permiso está en firme. La empresa, a la que se pidió su consentimiento para revocarlo, responde por escrito que no lo da. Un abogado de la CAR propone convocar primero a conciliación extrajudicial.',
   'Frente a la propuesta del abogado, y según el artículo 97 de la Ley 1437 de 2011, la actuación correcta de la CAR es',
  ('demandar el permiso sin agotar la conciliación previa y pedir al juez su suspensión provisional, porque se obtuvo con medios ilegales', C + 'art. 97: si el acto ocurrió por medios ilegales o fraudulentos, la administración lo demanda sin acudir a la conciliación previa y solicita su suspensión provisional.'),
  [('convocar primero a conciliación extrajudicial, porque es requisito para demandar cualquier acto de carácter particular y concreto', 'Ante medios fraudulentos, la ley exime expresamente de la conciliación.'),
   ('anular el permiso mediante un oficio de la dirección general, porque el fraude vuelve inexistente el acto y no hace falta acudir al juez', 'La ley ordena demandar el acto; no prevé anularlo por oficio.'),
   ('esperar a que el juez penal condene la falsedad, porque sin sentencia penal la CAR no puede cuestionar la legalidad del permiso', 'La demanda administrativa no depende del resultado penal.')],
  C + 'art. 97', lib='L1437', d=3, b=4, f='contrastado',
  r='Acto obtenido con fraude: demanda sin conciliación y con petición de suspensión.', opec=BOTH),

MQ('X10e06', 'En 2024 la CAR ordenó a un ganadero de Simijaca sellar un pozo profundo porque lo usaba sin concesión. La orden quedó en firme, pero no se ejecutó. En 2026, después del trámite completo, la misma CAR le otorgó concesión de aguas subterráneas para ese pozo. Un técnico propone cumplir ahora la orden de sellamiento «porque sigue en firme».',
   'De acuerdo con el artículo 91 de la Ley 1437 de 2011, frente a la orden de sellamiento lo que ocurre es que',
  ('perdió obligatoriedad y no puede ejecutarse, porque desaparecieron sus fundamentos de hecho al otorgarse la concesión del pozo', C + 'art. 91 num. 2: el acto en firme pierde obligatoriedad cuando desaparecen sus fundamentos de hecho o de derecho.'),
  [('debe ejecutarse, porque un acto en firme es obligatorio mientras la jurisdicción no lo anule, aunque después cambien los hechos', 'El art. 91 prevé causales de pérdida de ejecutoriedad distintas de la nulidad.'),
   ('debe ejecutarse primero y luego revocarse la concesión, porque la orden anterior prevalece sobre el permiso otorgado después', 'La concesión eliminó el fundamento de la orden; no hay prevalencia de la orden.'),
   ('solo pierde fuerza si el ganadero obtiene la suspensión provisional del juez, que es la única causal de pérdida de ejecutoriedad', 'La suspensión provisional es una de cinco causales.')],
  C + 'art. 91 num. 2', lib='L1437', d=3, b=4, f='quepasa',
  r='Si desaparece el motivo de la orden, la orden pierde fuerza.', opec=BOTH),

MQ('X10e07', 'Una resolución de la CAR que ordenó a una empresa de Tocancipá retirar una tubería instalada sin autorización en la ronda de una quebrada quedó en firme el 14 de septiembre de 2021. Desde entonces la CAR no ha realizado ningún acto para ejecutarla. Hoy, 11 de diciembre de 2026, el director regional quiere ordenar el retiro con base en esa resolución.',
   'Antes de que se expida la orden, y con base en el artículo 91 de la Ley 1437 de 2011, el profesional debe advertir que',
  ('la resolución perdió su ejecutoriedad, porque pasaron más de cinco años en firme sin que la CAR hiciera los actos para ejecutarla', C + 'art. 91 num. 3: el acto pierde obligatoriedad cuando, al cabo de cinco años de estar en firme, la autoridad no ha realizado los actos que le correspondan para ejecutarlo.'),
  [('la resolución puede ejecutarse, porque los actos en firme solo pierden fuerza cuando el juez los anula', 'El art. 91 trae causales de pérdida de ejecutoriedad sin sentencia.'),
   ('la resolución puede ejecutarse hasta el 31 de diciembre de 2026, porque el término de cinco años se cuenta por vigencias fiscales', 'Los años se cuentan por calendario, desde la firmeza.'),
   ('la resolución puede ejecutarse, porque el término de cinco años solo empieza a contarse desde que el usuario recibe un requerimiento', 'El término corre desde la firmeza, no desde un requerimiento.')],
  C + 'art. 91 num. 3', lib='L1437', d=3, b=4, f='cuando',
  r='Cinco años en firme sin ejecutar: el acto ya no se puede ejecutar.', opec=BOTH),

MQ('X10e08', 'La CAR se dispone a ejecutar una resolución que ordenó demoler un muro construido en la ronda del embalse de Tominé. El propietario radica un escrito en el que se opone a la ejecución y alega que el acto perdió su fuerza ejecutoria. El profesional de la regional duda sobre el trámite que debe dar a ese escrito.',
   'Frente al escrito del propietario, y según el artículo 92 de la Ley 1437 de 2011, lo que sigue es que la CAR',
  ('puede suspender la ejecución y debe resolver la excepción en quince días, mediante un acto contra el que no proceden recursos', C + 'art. 92: quien produjo el acto puede suspender la ejecución y debe resolver en 15 días; la decisión no admite recurso, pero puede impugnarse ante la jurisdicción.'),
  [('debe tramitar el escrito como una petición de interés particular y resolverlo en quince días, con reposición y apelación', 'La decisión sobre la excepción no admite recurso alguno.'),
   ('debe continuar con la demolición, porque la excepción de pérdida de ejecutoriedad solo puede alegarse ante el juez administrativo', 'La excepción se presenta ante quien produjo el acto.'),
   ('debe remitir el escrito al tribunal administrativo, que decide en única instancia si el acto conserva su fuerza ejecutoria', 'Resuelve la autoridad que expidió el acto, no el tribunal.')],
  C + 'art. 92', lib='L1437', d=3, b=4, f='quesigue',
  r='Excepción de pérdida de ejecutoriedad: la resuelve quien expidió el acto, en 15 días, sin recursos.', opec=BOTH),

MQ('X10e09', 'En el trámite de una concesión de aguas para un condominio de La Calera, una junta de acción comunal reconocida como interviniente pide que se practique un aforo en época seca. La CAR niega la prueba porque ya obran aforos suficientes. La junta interpone reposición contra ese auto y, además, pide conocer el informe de aforos antes de la decisión de fondo.',
   'Frente al recurso y a la petición de la junta, y de acuerdo con el artículo 40 de la Ley 1437 de 2011, la actuación más adecuada de la CAR es',
  ('rechazar por improcedente el recurso, porque el auto de pruebas no admite recursos, y permitir que la junta controvierta los aforos', C + 'art. 40: contra el acto que decide la solicitud de pruebas no proceden recursos; el interesado puede controvertir las pruebas antes de la decisión de fondo.'),
  [('resolver la reposición y suspender el trámite hasta que quede en firme, porque toda decisión sobre pruebas admite los recursos ordinarios', 'El art. 40 excluye los recursos contra el acto que decide sobre pruebas.'),
   ('rechazar el recurso y negar el informe de aforos, porque las pruebas solo se dan a conocer después de la decisión de fondo', 'El interesado tiene derecho a controvertir las pruebas antes de la decisión.'),
   ('practicar de inmediato el aforo pedido, porque toda prueba solicitada por un interviniente reconocido debe decretarse sin valorar su utilidad', 'La autoridad valora la prueba; la negó con razones.')],
  C + 'art. 40', lib='L1437', d=3, b=4, f='mejor',
  r='Auto de pruebas: sin recursos, pero con derecho a controvertir antes de decidir.', opec=BOTH),

MQ('X10e10', 'Una vecina de Chía presentó una queja porque una lavadora de carros vierte aguas jabonosas a un vallado que desemboca en el río Frío. Una semana después radica un escrito en el que desiste de la queja, porque llegó a un acuerdo con el dueño del negocio. La visita técnica ya había encontrado indicios del vertimiento al vallado.',
   'Frente al escrito de desistimiento de la vecina, y según el artículo 18 de la Ley 1437 de 2011, la CAR',
  ('puede continuar de oficio la actuación por razones de interés público, mediante resolución motivada, pese al desistimiento', C + 'art. 18 (Ley 1755 de 2015): los interesados pueden desistir en cualquier tiempo, pero la autoridad puede continuar de oficio por razones de interés público, con resolución motivada.'),
  [('debe archivar la actuación, porque el desistimiento expreso termina el trámite y la CAR pierde la facultad de seguir actuando', 'La ley permite seguir de oficio por interés público.'),
   ('debe rechazar el desistimiento, porque una queja ambiental ya no puede retirarse una vez la CAR realizó la visita técnica', 'Se puede desistir en cualquier tiempo; lo que cambia es la facultad de seguir de oficio.'),
   ('debe decretar el desistimiento tácito y archivar, porque la peticionaria dejó de mostrar interés en el trámite que inició', 'El tácito es otra figura (art. 17), para quien no completa una petición.')],
  C + 'art. 18', lib='L1755', d=3, b=4, f='contrastado',
  r='Desistir de una queja no impide que la CAR siga de oficio por interés público.', opec=BOTH),

MQ('X10e11', 'La CAR debe decidir veinte solicitudes de usuarios que plantean la misma cuestión jurídica sobre el cobro de la tasa por utilización de aguas de un mismo periodo. El Consejo de Estado profirió una sentencia de unificación que interpreta las normas aplicables a esos casos. Un abogado propone que cada profesional decida con su propio criterio, «porque la sentencia solo obliga a las partes del proceso».',
   'Frente a la propuesta del abogado, y según el artículo 10 de la Ley 1437 de 2011, la actuación correcta de la CAR es',
  ('decidir de manera uniforme los casos con iguales supuestos y tener en cuenta la sentencia de unificación que interpreta esas normas', C + 'art. 10: las autoridades aplican las normas de manera uniforme a situaciones con los mismos supuestos y tienen en cuenta las sentencias de unificación del Consejo de Estado.'),
  [('decidir cada caso según el criterio del profesional que lo tramite, porque la sentencia de unificación solo obliga a las partes', 'El art. 10 impone aplicación uniforme y tener en cuenta la unificación.'),
   ('suspender las veinte decisiones hasta que cada usuario obtenga su propia sentencia, porque la CAR no puede aplicar la jurisprudencia ajena', 'La ley ordena a las autoridades tener en cuenta la jurisprudencia de unificación.'),
   ('aplicar la sentencia de unificación solo a los usuarios que la citen en su solicitud, porque la autoridad no la considera de oficio', 'El deber es de la autoridad, no depende de que el usuario la cite.')],
  C + 'art. 10', lib='L1437', d=3, b=4, f='mejor',
  r='Casos iguales, decisión igual, con la unificación del Consejo de Estado.', opec=BOTH),
]

EX = {
'X10e01': """**La regla.** El artículo 93 de la Ley 1437 de 2011 ordena revocar los actos administrativos, de oficio o a solicitud de parte, en tres casos: (1) cuando sea manifiesta su oposición a la Constitución o a la ley; (2) cuando no estén conformes con el interés público o social, o atenten contra él; (3) cuando causen agravio injustificado a una persona. El artículo 94 dice que la revocación a solicitud de parte no procede por la causal del numeral 1 cuando el peticionario haya interpuesto los recursos, ni respecto de actos cuyo control judicial ya caducó.

**Interpretación.** La revocación no es una tercera instancia. Quien ya discutió la legalidad con los recursos no puede repetir la misma discusión por esta vía.

**En este caso.** La avícola usó reposición y apelación y ahora invoca solo la ilegalidad, con los mismos argumentos. La solicitud no procede por esa causal.

**Las trampas.** La revocación no es libre en tiempo ni en causal. No reabre términos de recursos. Y la ley admite la solicitud de parte: lo que la limita es el artículo 94.""",

'X10e02': """**La regla.** El artículo 95 de la Ley 1437 de 2011 dispone que la revocación directa puede cumplirse aun cuando se haya acudido a la jurisdicción de lo contencioso administrativo, siempre que no se haya notificado el auto admisorio de la demanda. Las solicitudes deben resolverse dentro de los dos meses siguientes a su presentación, y contra la decisión no procede recurso. El parágrafo agrega que, en el curso del proceso, la entidad demandada puede formular oferta de revocatoria, previa aprobación del Comité de Conciliación.

**Interpretación.** El corte no es la presentación de la demanda ni su admisión: es la notificación del auto admisorio a la entidad.

**En este caso.** El auto admisorio no ha sido notificado a la CAR. Si la solicitud es fundada, la Corporación todavía puede revocar.

**Las trampas.** Presentar la demanda no quita competencia. Después de la notificación del auto, la CAR ya no revoca por sí sola; solo puede hacer oferta de revocatoria aprobada por su comité. Y la revocación no genera silencio administrativo (art. 96).""",

'X10e03': """**La regla.** El artículo 96 de la Ley 1437 de 2011 dispone que ni la petición de revocación de un acto ni la decisión que sobre ella recaiga revivirán los términos legales para demandar el acto ante la jurisdicción de lo contencioso administrativo, ni darán lugar a la aplicación del silencio administrativo.

**Interpretación.** La revocación directa corre por un carril propio. Pedirla no suspende el plazo de caducidad de la demanda.

**En este caso.** Al gerente le quedan pocas semanas para demandar. Si espera la respuesta de la CAR confiando en que el plazo «queda quieto», puede perder la oportunidad de acudir al juez. El consejo de su asesor es equivocado.

**Las trampas.** El plazo no se suspende ni vuelve a contarse completo. No hay acto ficto ni silencio negativo en la revocación. Y ninguna causal (ilegalidad, interés público o agravio) cambia esa regla: la distinción entre causales es inventada.""",

'X10e04': """**La regla.** El artículo 97 de la Ley 1437 de 2011 dispone que, salvo las excepciones legales, un acto expreso o ficto que haya creado o modificado una situación jurídica de carácter particular y concreto, o reconocido un derecho de igual categoría, no puede revocarse sin el consentimiento previo, expreso y escrito del titular. Si el titular lo niega y la autoridad considera que el acto es contrario a la Constitución o a la ley, debe demandarlo ante la jurisdicción. El parágrafo garantiza audiencia y defensa en el trámite.

**Interpretación.** Los derechos particulares otorgados por la administración tienen protección: la entidad no puede deshacerlos por sí sola, aunque haya errado.

**En este caso.** El permiso de vertimientos crea una situación particular. La piscícola negó su consentimiento. Si la CAR lo considera ilegal, debe demandar su propio acto.

**Las trampas.** La causal de ilegalidad no permite revocar sin consentimiento. La ilegalidad no es causal de pérdida de ejecutoriedad del artículo 91. Y la ley no prevé suspender el permiso para repetir la evaluación.""",

'X10e05': """**La regla.** El artículo 97 de la Ley 1437 de 2011 exige el consentimiento previo, expreso y escrito del titular para revocar un acto particular. Si el titular lo niega y el acto es contrario a la ley, la autoridad debe demandarlo. Y si la administración considera que el acto ocurrió por medios ilegales o fraudulentos, lo demandará sin acudir al procedimiento previo de conciliación y solicitará al juez su suspensión provisional.

**Interpretación.** Frente al fraude, la ley acelera el camino judicial: elimina la conciliación previa y ordena pedir la medida cautelar. No autoriza a la entidad a revocar por sí sola.

**En este caso.** La caracterización falsificada es un medio fraudulento. La CAR debe demandar el permiso, sin conciliación, y pedir su suspensión provisional.

**Las trampas.** La conciliación no se exige en este supuesto. La ley no prevé anular el acto por oficio ni lo trata como inexistente. Y la demanda administrativa no espera una condena penal, aunque los hechos puedan denunciarse.""",

'X10e06': """**La regla.** El artículo 91 de la Ley 1437 de 2011 dispone que, salvo norma expresa en contrario, los actos en firme son obligatorios mientras no hayan sido anulados. Pierden obligatoriedad y no pueden ser ejecutados: (1) cuando sean suspendidos provisionalmente; (2) cuando desaparezcan sus fundamentos de hecho o de derecho; (3) cuando al cabo de cinco años de estar en firme la autoridad no haya realizado los actos para ejecutarlos; (4) cuando se cumpla la condición resolutoria; (5) cuando pierdan vigencia.

**Interpretación.** Un acto se apoya en unos hechos. Si esos hechos cambian de forma que el motivo desaparece, el acto queda sin sustento y no puede ejecutarse.

**En este caso.** La orden de sellar el pozo se basaba en que se usaba sin concesión. La CAR otorgó la concesión para ese mismo pozo. El fundamento de hecho desapareció y la orden ya no puede cumplirse.

**Las trampas.** La firmeza no impide la pérdida de ejecutoriedad. No hay prevalencia de la orden vieja sobre la concesión nueva. La suspensión provisional es solo una de cinco causales.""",

'X10e07': """**La regla.** El numeral 3 del artículo 91 de la Ley 1437 de 2011 dispone que el acto en firme pierde obligatoriedad y no puede ser ejecutado cuando, al cabo de cinco años de estar en firme, la autoridad no ha realizado los actos que le correspondan para ejecutarlo. Los plazos en años se cuentan por el calendario (Ley 4 de 1913, art. 62).

**Interpretación.** La ley castiga la inacción de la administración: si deja pasar cinco años sin ejecutar, pierde la posibilidad de hacerlo.

**Paso a paso.** Firmeza: 14 de septiembre de 2021. Cinco años después: 14 de septiembre de 2026. Fecha actual: 11 de diciembre de 2026, casi tres meses después del límite. No hubo actos de ejecución en ese lapso.

**En este caso.** La resolución perdió su ejecutoriedad. El retiro no puede ordenarse con base en ella, sin perjuicio de que la CAR evalúe si los hechos actuales justifican una nueva actuación.

**Las trampas.** No se necesita sentencia para que opere esta causal. Los años no se cuentan por vigencias fiscales. Y el término corre desde la firmeza, no desde un requerimiento al usuario.""",

'X10e08': """**La regla.** El artículo 92 de la Ley 1437 de 2011 dispone que, cuando el interesado se oponga a la ejecución de un acto alegando que perdió fuerza ejecutoria, quien lo produjo podrá suspender la ejecución y deberá resolver dentro de los quince días siguientes. El acto que decida la excepción no es susceptible de recurso alguno, pero puede impugnarse ante la jurisdicción.

**Interpretación.** La excepción es una defensa rápida ante la misma autoridad que expidió el acto. Por eso se resuelve en un término corto y sin recursos administrativos.

**En este caso.** La CAR puede suspender la demolición mientras estudia el escrito, debe decidir en quince días si el acto conserva su fuerza ejecutoria y, contra esa decisión, el propietario solo tiene la vía judicial.

**Las trampas.** No se tramita como una petición con reposición y apelación. No se alega solo ante el juez: se presenta ante quien expidió el acto. Y no se remite al tribunal, figura propia de la insistencia en materia de reserva (Ley 1755, art. 26).""",

'X10e09': """**La regla.** El artículo 40 de la Ley 1437 de 2011 dispone que, durante la actuación administrativa y hasta antes de la decisión de fondo, pueden aportarse, pedirse y practicarse pruebas de oficio o a petición del interesado sin requisitos especiales. Contra el acto que decide la solicitud de pruebas no proceden recursos. El interesado puede controvertir las pruebas aportadas o practicadas antes de que se dicte la decisión de fondo.

**Interpretación.** La ley evita que la discusión sobre pruebas paralice el trámite, pero protege la contradicción: lo que se usa para decidir debe poder discutirse.

**En este caso.** La reposición contra el auto que negó el aforo es improcedente. La junta, como interviniente, sí tiene derecho a conocer el informe de aforos y controvertirlo antes de la decisión.

**Las trampas.** Las decisiones sobre pruebas no admiten recursos y no suspenden el trámite. Negar el acceso a las pruebas viola la contradicción. Y la autoridad no está obligada a decretar toda prueba pedida: puede negarla con razones.""",

'X10e10': """**La regla.** El artículo 18 de la Ley 1437 de 2011, sustituido por la Ley 1755 de 2015, dispone que los interesados pueden desistir en cualquier tiempo de sus peticiones, sin perjuicio de presentarlas de nuevo, pero que las autoridades pueden continuar de oficio la actuación si la consideran necesaria por razones de interés público, en cuyo caso expedirán resolución motivada.

**Interpretación.** El desistimiento pone fin al interés de la peticionaria, no al interés público. Si hay un posible daño a un recurso natural, la autoridad puede seguir.

**En este caso.** La visita encontró indicios de vertimiento al vallado que llega al río Frío. La CAR puede continuar de oficio, con resolución motivada, aunque la vecina haya desistido.

**Las trampas.** El desistimiento no obliga a archivar. Tampoco puede rechazarse: se puede desistir en cualquier tiempo. Y el desistimiento tácito es otra figura (art. 17), para quien no completa su petición tras un requerimiento.""",

'X10e11': """**La regla.** El artículo 10 de la Ley 1437 de 2011 ordena a las autoridades aplicar las disposiciones constitucionales, legales y reglamentarias de manera uniforme a situaciones con los mismos supuestos fácticos y jurídicos y, con ese propósito, tener en cuenta las sentencias de unificación del Consejo de Estado que interpreten y apliquen esas normas. La Corte Constitucional lo declaró condicionalmente exequible (C-634 de 2011): las autoridades también tendrán en cuenta, de manera preferente, las decisiones de la Corte que interpreten las normas constitucionales aplicables.

**Interpretación.** La igualdad y la seguridad jurídica exigen que casos iguales reciban decisiones iguales. La unificación del Consejo de Estado no es solo para las partes del proceso.

**En este caso.** Las veinte solicitudes plantean la misma cuestión. La CAR debe decidirlas con un mismo criterio, que tenga en cuenta la sentencia de unificación.

**Las trampas.** El criterio de cada profesional no reemplaza la aplicación uniforme. No hay que esperar sentencias individuales. Y la autoridad considera la unificación de oficio, la cite o no el usuario.""",
}
