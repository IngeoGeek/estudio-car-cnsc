# -*- coding: utf-8 -*-
"""Banco d3 · M09 Planificación del recurso hídrico y gestión del riesgo. Casos propios (X09e15-X09e29).
Ley 1523 de 2012, con las modificaciones de la Ley 2474 de 2025 (arts. 3, 13, 30, 31, 37, 39, 45, 53, 59, 60, 61, 63, 68, 70, 72, 77 y 89),
leída completa en la compilación jurídica de la Procuraduría (dic. 2026)."""
from _h import MQ, BOTH

L = 'Ley 1523 de 2012, '

QS = [
MQ('X09e15', 'En el consejo municipal de gestión del riesgo de Villeta, el delegado de la CAR anuncia que la Corporación no aportará estudios ni apoyo para la temporada de lluvias, porque «el papel de la CAR es solo subsidiario y la responsabilidad es del alcalde». La secretaria de planeación le recuerda que el municipio no tiene equipo técnico para modelar la amenaza por avenidas torrenciales.',
   'Frente a la posición del delegado, y según el artículo 31 de la Ley 1523 de 2012, usted le responde que su planteamiento',
  ('no es correcto, porque el papel subsidiario no exime a la CAR de apoyar los estudios del municipio, y es corresponsable de implementarlos', L + 'art. 31 y pars. 1 y 3: las CAR apoyan a las entidades territoriales en los estudios de conocimiento y reducción del riesgo y, como integrantes de los consejos, son corresponsables en la implementación.'),
  [('es correcto, porque el carácter subsidiario de la corporación la libera de todo deber de apoyo mientras el alcalde no declare la calamidad', 'Lo subsidiario se refiere a la responsabilidad primaria, no elimina el deber de apoyo.'),
   ('no es correcto, porque la CAR debe asumir la gestión del riesgo del municipio y reemplazar al alcalde cuando este carece de equipo técnico', 'La CAR apoya; no reemplaza al alcalde, que conserva la responsabilidad primaria.'),
   ('es correcto, porque el apoyo técnico a los municipios corresponde solo a la UNGRD y al departamento, y nunca a la autoridad ambiental', 'El artículo 31 asigna expresamente ese apoyo a las corporaciones.')],
  L + 'art. 31, pars. 1 y 3', lib='L1523', d=3, b=4, f='contrastado',
  r='La CAR es complementaria y subsidiaria, pero apoya y es corresponsable.', opec=BOTH),

MQ('X09e16', 'La alcaldía de Anapoima radica en la CAR el borrador de su plan municipal de gestión del riesgo de desastres y de su estrategia municipal de respuesta a emergencias, y pide que la Corporación los «apruebe» mediante resolución para poder adoptarlos. El borrador todavía no ha sido discutido en el consejo municipal de gestión del riesgo.',
   'De acuerdo con el artículo 37 de la Ley 1523 de 2012, el profesional de la CAR debe orientar a la alcaldía en el sentido de que',
  ('el plan y la estrategia se conciertan con el consejo municipal y los adopta el alcalde mediante decreto, sin aprobación de la CAR', L + 'art. 37: las autoridades municipales formulan y conciertan con su consejo el plan y la estrategia, que se adoptan mediante decreto del alcalde.'),
  [('el plan y la estrategia los aprueba la CAR por resolución, porque toda la planificación municipal del riesgo es un asunto ambiental concertado', 'La ley no prevé aprobación de la CAR: el alcalde los adopta por decreto.'),
   ('el plan y la estrategia los adopta el concejo municipal por acuerdo, después de recibir el concepto técnico favorable de la UNGRD', 'Se adoptan por decreto del alcalde, no por acuerdo del concejo.'),
   ('el plan puede adoptarse por decreto sin pasar por el consejo municipal, porque la concertación solo se exige para la estrategia', 'La concertación con el consejo se exige para el plan y para la estrategia.')],
  L + 'art. 37', lib='L1523', d=3, b=4, f='quien',
  r='Plan municipal de riesgo: se concierta con el consejo y lo adopta el alcalde por decreto.', opec=BOTH),

MQ('X09e17', 'En la fase de diagnóstico del POMCA del río Sumapaz, el consultor propone no incluir el análisis de amenazas por inundación y movimientos en masa, con el argumento de que «eso lo hacen los municipios en sus POT», y dejar la zonificación ambiental basada solo en las coberturas y los conflictos de uso del suelo.',
   'Teniendo en cuenta el artículo 39 de la Ley 1523 de 2012, en la supervisión del contrato la CAR debe exigir que',
  ('el POMCA integre el análisis del riesgo en su diagnóstico y lo tenga como condicionante para el uso y la ocupación del territorio', L + 'art. 39: los planes de manejo de cuencas deben integrar el análisis del riesgo en el diagnóstico y considerar el riesgo como condicionante del uso y la ocupación.'),
  [('el POMCA remita el análisis del riesgo a los POT municipales, porque el ordenamiento de la cuenca solo se ocupa del recurso hídrico', 'El artículo 39 incluye expresamente los planes de manejo de cuencas.'),
   ('el POMCA incluya el riesgo solo en la fase de formulación, como un programa de inversión, y no en el diagnóstico ni en la zonificación', 'La ley exige integrarlo desde el diagnóstico.'),
   ('el POMCA espere a que la UNGRD entregue sus mapas nacionales de amenaza, porque solo ella puede analizar el riesgo de una cuenca', 'La CAR no depende de mapas nacionales para cumplir el artículo 39.')],
  L + 'art. 39', lib='L1523', d=3, b=4, f='mejor',
  r='POMCA y POT: el riesgo va en el diagnóstico y condiciona el uso del suelo.', opec=BOTH),

MQ('X09e18', 'En octubre, el alcalde de Nimaima anuncia que declarará la calamidad pública «preventiva» por toda la temporada de lluvias del año siguiente, para poder contratar obras con el régimen especial. No hay daños ni un evento en curso, y el consejo municipal no ha conocido ningún informe técnico sobre una amenaza concreta. Le pide al delegado de la CAR que respalde la propuesta.',
   'Considerando los criterios del artículo 59 de la Ley 1523 de 2012, el delegado de la CAR en el consejo debe advertir que',
  ('la inminencia de una calamidad solo justifica la declaratoria si tiene el debido sustento fáctico, y el consejo debe dar su concepto', L + 'arts. 57 y 59, num. 7: la inminencia es criterio solo «con el debido sustento fáctico», y la declaratoria exige concepto favorable del consejo.'),
  [('la declaratoria preventiva procede siempre que llegue la temporada de lluvias, porque la ley la permite para facilitar la contratación', 'La temporada de lluvias por sí sola no es un hecho que sustente la inminencia.'),
   ('la declaratoria la puede hacer el alcalde sin concepto del consejo, siempre que la CAR certifique antes la temporada de lluvias', 'El concepto favorable del consejo es requisito; la CAR no lo reemplaza.'),
   ('la calamidad solo puede declararse cuando ya hay víctimas mortales, porque la ley no contempla la inminencia como criterio', 'La ley sí admite la inminencia, siempre que tenga sustento fáctico.')],
  L + 'arts. 57 y 59', lib='L1523', d=3, b=4, f='mejor',
  r='Inminencia sí, pero con sustento fáctico y concepto del consejo.', opec=BOTH),

MQ('X09e19', 'El municipio de Útica declaró la calamidad pública por una avenida torrencial. El alcalde pide a la CAR que preste una retroexcavadora y un equipo técnico durante dos semanas para retirar material del cauce. Un abogado de la Corporación opina que la CAR no puede colaborar, porque no es una entidad territorial y la ayuda en calamidades corresponde solo al departamento.',
   'De acuerdo con el artículo 60 de la Ley 1523 de 2012, usted le responde al abogado de la Corporación que su opinión',
  ('no es correcta, porque la ley permite a las corporaciones autónomas colaborar con equipos y personal en la calamidad declarada', L + 'art. 60: departamentos, corporaciones autónomas, distritos y municipios pueden colaborar con entidades en situación declarada de desastre o calamidad, incluso con equipos humanos y materiales.'),
  [('es correcta, porque la solidaridad en calamidades opera solo entre entidades territoriales del mismo rango, y no incluye a las CAR', 'El artículo 60 nombra expresamente a las corporaciones autónomas.'),
   ('no es correcta, porque la CAR debe asumir sola la limpieza del cauce y la atención de la calamidad, sin participación del municipio', 'La CAR colabora; la atención sigue a cargo del alcalde.'),
   ('es correcta, porque la CAR solo puede apoyar a un municipio cuando el Presidente declara una situación de desastre nacional', 'La colaboración procede también en la calamidad pública declarada.')],
  L + 'art. 60', lib='L1523', d=3, b=4, f='contrastado',
  r='Solidaridad: las CAR pueden enviar equipos y personal a la calamidad declarada.', opec=BOTH),

MQ('X09e20', 'El alcalde de La Vega declaró la calamidad pública en tres veredas afectadas por movimientos en masa. Un mes después aparecen nuevas grietas en una cuarta vereda, y el alcalde quiere que las medidas del régimen especial también se apliquen allí. El delegado de la CAR en el consejo municipal pregunta cuál es el trámite correcto para hacerlo.',
   'Según el artículo 63 de la Ley 1523 de 2012, para extender las medidas especiales a la cuarta vereda el alcalde debe',
  ('modificar los términos de la declaratoria de calamidad pública, previo concepto del consejo municipal de gestión del riesgo', L + 'art. 63, inc. 2: el gobernador o el alcalde pueden modificar los términos de la declaratoria de calamidad pública, previo concepto del respectivo consejo.'),
  [('pedir al Presidente de la República un decreto que modifique la declaratoria, porque solo él puede cambiar sus términos', 'El Presidente modifica la declaratoria de desastre; la de calamidad la modifica el alcalde.'),
   ('esperar el retorno a la normalidad y expedir una nueva declaratoria, porque una calamidad ya declarada no admite ningún cambio', 'La ley permite modificar la declaratoria mientras está vigente.'),
   ('aplicar las medidas en la cuarta vereda sin ningún acto, porque la declaratoria cubre todo el territorio del municipio', 'La declaratoria cubre las áreas que señala; para ampliarla hay que modificarla.')],
  L + 'art. 63', lib='L1523', d=3, b=4, f='quesigue',
  r='Calamidad declarada: el alcalde la modifica con concepto del consejo.', opec=BOTH),

MQ('X09e21', 'Dentro de la calamidad pública declarada en Guaduas, la alcaldía impuso por acto motivado una servidumbre sobre un predio para construir un canal temporal de desvío de aguas, y fijó en el mismo acto el valor de la indemnización. El propietario, inconforme con el valor, presenta recurso de apelación ante el gobernador. La CAR, que diseñó el canal, recibe copia del escrito.',
   'Teniendo en cuenta el parágrafo del artículo 68 de la Ley 1523 de 2012, frente al recurso del propietario lo procedente es',
  ('tramitar solo la reposición, porque es el único recurso contra el acto de servidumbre, sin perjuicio de las acciones contenciosas', L + 'art. 68, par.: la servidumbre se impone por acto motivado que fija la indemnización; procede únicamente el recurso de reposición, y luego las acciones contencioso-administrativas.'),
  [('tramitar la apelación ante el gobernador, porque toda decisión de un alcalde en calamidad pública tiene un superior departamental', 'La ley limita los recursos a la reposición.'),
   ('suspender la obra del canal hasta que se resuelva la apelación, porque la servidumbre no se ejerce mientras haya recursos', 'La apelación no procede, y la ley no ordena esa suspensión.'),
   ('rechazar cualquier recurso, porque en calamidad pública los actos de servidumbre se cumplen de inmediato y no admiten ningún recurso', 'La reposición sí procede.')],
  L + 'art. 68, par.', lib='L1523', d=3, b=4, f='mejor',
  r='Servidumbre en calamidad: acto motivado con indemnización; solo reposición.', opec=BOTH),

MQ('X09e22', 'En la calamidad por inundaciones de Puerto Salgar, la alcaldía ocupó temporalmente desde el 3 de febrero de 2026 un lote privado para instalar el campamento de maquinaria, con apoyo técnico de la CAR. El 10 de marzo de 2027 el campamento sigue allí, y el propietario reclama. La alcaldía responde que lo devolverá «cuando terminen las obras».',
   'Según los artículos 70 y 72 de la Ley 1523 de 2012, frente al reclamo del propietario la situación jurídica es que',
  ('la ocupación superó el máximo de un año, procede la restitución de oficio y la demora puede ser mala conducta del funcionario', L + 'arts. 70 y 72: la ocupación temporal no puede superar un año; vencido ese tiempo procede la restitución de oficio, y la demora es causal de mala conducta.'),
  [('la ocupación puede mantenerse hasta que terminen las obras, porque su duración depende de lo que fije el plan de acción específico', 'La ley fija un tope de un año, sin importar el avance de las obras.'),
   ('la ocupación vencía a los seis meses, de modo que la alcaldía debió devolver el lote desde agosto del año 2026', 'Los seis meses son el plazo de la calamidad, no el de la ocupación.'),
   ('la ocupación termina solo con el retorno a la normalidad, y mientras tanto el propietario no puede iniciar acciones judiciales', 'Pasado un año, el propietario puede iniciar de inmediato las acciones judiciales.')],
  L + 'arts. 70 y 72', lib='L1523', d=3, b=4, f='cuando',
  r='Ocupación temporal: máximo un año; luego, restitución de oficio.', opec=BOTH),

MQ('X09e23', 'La UNGRD pide a la CAR los registros de las estaciones hidrometeorológicas y los estudios de amenaza por inundación de la cuenca del río Negro, para integrarlos al sistema nacional de información para la gestión del riesgo. Un funcionario propone negarlos porque son «información interna de la entidad» y algunos estudios contienen datos de predios privados.',
   'Considerando el parágrafo del artículo 45 de la Ley 1523 de 2012, la respuesta ajustada a la norma consiste en',
  ('poner la información a disposición del sistema nacional, respetando las limitaciones de habeas data y las reservas que fija la ley', L + 'art. 45, par.: la información sobre gestión del riesgo de las entidades públicas debe estar disponible para el sistema nacional, con observancia de habeas data, privacidad y reservas legales.'),
  [('negar toda la información, porque los datos producidos por la CAR solo pueden usarse para sus propios trámites internos', 'La ley ordena ponerla a disposición del sistema nacional.'),
   ('entregar toda la información sin ningún filtro, porque la gestión del riesgo prevalece sobre el habeas data y sobre cualquier reserva', 'La misma norma exige respetar habeas data y reservas.'),
   ('entregarla solo si la UNGRD paga su costo de producción, porque la información técnica de una corporación es un bien comercial', 'La ley no condiciona la entrega a un pago.')],
  L + 'art. 45, par.', lib='L1523', d=3, b=4, f='mejor',
  r='Información de riesgo: disponible para el sistema nacional, con habeas data y reservas.', opec=BOTH),

MQ('X09e24', 'Durante la calamidad pública declarada en Quebradanegra, un técnico de la CAR visita una casa agrietada por un deslizamiento, que amenaza ruina y pone en peligro a los vecinos. El dueño se niega a desalojarla. El director regional pregunta si la Corporación puede ordenar directamente la demolición de la vivienda con base en su concepto técnico.',
   'De acuerdo con el artículo 77 de la Ley 1523 de 2012, el profesional de la CAR debe explicar que la orden de demolición',
  ('la da el alcalde por resolución motivada, previo informe técnico del consejo, y solo admite reposición dentro de los cinco días', L + 'art. 77 y par. 1: los alcaldes, previo informe técnico de los consejos, pueden ordenar la demolición por resolución motivada; solo procede la reposición, dentro de los cinco días.'),
  [('la da la CAR por resolución motivada, porque el riesgo de la vivienda proviene de un fenómeno natural que es de su competencia ambiental', 'La ley asigna la orden al alcalde; la CAR puede aportar el soporte técnico.'),
   ('la da un juez civil a petición de la CAR, porque demoler un inmueble privado exige siempre una sentencia judicial previa', 'En la calamidad declarada, la orden es administrativa y la da el alcalde.'),
   ('la da el alcalde sin informe técnico ni notificación al dueño, porque la calamidad declarada suspende todas las garantías', 'La ley exige informe técnico, resolución motivada y notificación.')],
  L + 'art. 77', lib='L1523', d=3, b=4, f='quien',
  r='Demolición en calamidad: la ordena el alcalde con informe técnico del consejo.', opec=BOTH),

MQ('X09e25', 'Para atender la calamidad pública por inundaciones en Beltrán, una empresa donó al municipio cemento y tubería. Superada la fase de respuesta, un concejal propone usar parte de los materiales sobrantes para construir un polideportivo que no está en el plan de acción específico. La alcaldía consulta al consejo municipal de gestión del riesgo, del que hace parte la CAR.',
   'Según el artículo 89 de la Ley 1523 de 2012, el delegado de la CAR en el consejo debe advertir que los materiales donados',
  ('deben destinarse según el plan de acción específico de la calamidad, y no a obras ajenas a él como el polideportivo propuesto', L + 'art. 89: los bienes donados para atender una situación de desastre o calamidad pública declarada se destinan conforme al plan de acción específico.'),
  [('pasan al patrimonio libre del municipio al superarse la respuesta, y pueden usarse en cualquier obra que apruebe el concejo', 'Su destino está atado al plan de acción específico.'),
   ('deben devolverse a la empresa donante al terminar la respuesta, porque las donaciones solo cubren la fase de atención inmediata', 'La ley no ordena devolverlos; el plan cubre también la rehabilitación y la reconstrucción.'),
   ('deben transferirse a la CAR, porque los bienes donados en una calamidad por inundaciones los administra la autoridad ambiental', 'La ley no asigna a la CAR la administración de las donaciones.')],
  L + 'art. 89', lib='L1523', d=3, b=4, f='mejor',
  r='Donaciones en calamidad: se usan según el plan de acción específico.', opec=BOTH),

MQ('X09e26', 'Al preparar el anteproyecto de presupuesto de la CAR, un profesional de la oficina de planeación propone eliminar la partida para conocimiento y reducción del riesgo, con el argumento de que «la gestión del riesgo es del alcalde» y de que la Corporación ya aporta lo suyo con el licenciamiento ambiental. La subdirectora pide su opinión.',
   'Considerando el artículo 53 de la Ley 1523 de 2012, usted le responde a la subdirectora que la propuesta del profesional',
  ('no se ajusta a la ley, porque toda entidad del sistema nacional incluye en su presupuesto anual las partidas de sus tareas de riesgo', L + 'art. 53: las entidades de todos los órdenes que hacen parte del sistema nacional incluyen en su presupuesto anual las partidas necesarias para sus tareas de conocimiento, reducción y manejo.'),
  [('se ajusta a la ley, porque las corporaciones autónomas solo financian la gestión del riesgo cuando el municipio declara la calamidad pública', 'El deber presupuestal es anual y permanente, no solo en calamidad.'),
   ('no se ajusta a la ley, porque la CAR debe financiar con su presupuesto la totalidad de los planes municipales de gestión del riesgo', 'La CAR financia sus propias tareas; no todos los planes municipales.'),
   ('se ajusta a la ley, porque las partidas de gestión del riesgo se apropian solo en el Fondo Nacional y no en el presupuesto de la CAR', 'El artículo 53 obliga a cada entidad del sistema, la CAR incluida.')],
  L + 'art. 53', lib='L1523', d=3, b=4, f='contrastado',
  r='Cada entidad del sistema, la CAR incluida, presupuesta sus tareas de riesgo cada año.', opec=BOTH),

MQ('X09e27', 'Un municipio pequeño de la provincia de Rionegro, con un solo ingeniero en planta y sin recursos en su fondo de gestión del riesgo, no puede atender por sí mismo un deslizamiento que amenaza la vía de acceso a la cabecera. Al mismo tiempo, un municipio vecino, con oficina de gestión del riesgo y maquinaria propia, enfrenta un evento menor y lo controla.',
   'Aplicando el principio de subsidiariedad de la Ley 1523 de 2012, la actuación correcta de las autoridades de rango superior es',
  ('apoyar al municipio que carece de medios y abstenerse de intervenir en el vecino, que sí tiene medios para controlar su evento', L + 'art. 3, num. 14: la subsidiariedad negativa ordena abstenerse si la autoridad inferior tiene medios; la positiva obliga a ayudar cuando no los tiene (art. 13, par. 2; art. 31, par. 3).'),
  [('intervenir por igual en los dos municipios, porque la subsidiariedad obliga a las autoridades superiores a asumir todo evento local', 'Donde hay medios, la subsidiariedad negativa pide abstenerse.'),
   ('abstenerse de intervenir en ambos, porque la autonomía territorial impide que el departamento actúe en asuntos municipales', 'La subsidiariedad positiva obliga a ayudar a quien no tiene medios.'),
   ('apoyar al municipio vecino, porque la subsidiariedad positiva favorece al que ya tiene su oficina de gestión del riesgo', 'La ayuda va a quien carece de medios, no a quien ya los tiene.')],
  L + 'arts. 3, num. 14, y 13, par. 2', lib='L1523', d=3, b=4, f='mejor',
  r='Subsidiariedad: ayudar a quien no tiene medios; abstenerse donde sí los hay.', opec=BOTH),

MQ('X09e28', 'Tres municipios de la cuenca del río Negro sufren cada invierno inundaciones causadas por el mismo río, y cada uno ha actuado por separado con obras que trasladan el problema aguas abajo. La CAR, que integra los tres consejos municipales de gestión del riesgo, propone una forma de coordinación para toda la cuenca y pregunta cuál prevé la ley.',
   'De acuerdo con el artículo 30 de la Ley 1523 de 2012, la forma de coordinación que prevé la ley es que los tres consejos',
  ('se asocien para la gestión del riesgo de la cuenca bajo el principio de concurrencia, con actuaciones definidas en un plan de acción', L + 'art. 30: los consejos territoriales deben aunar esfuerzos en áreas que rebasan sus límites, como las cuencas, con actuaciones orientadas por la concurrencia y definidas en un plan de acción.'),
  [('se fusionen en un solo consejo presidido por el director de la CAR, que asume la gestión del riesgo de los tres municipios', 'La ley prevé asociación, no fusión, y no traslada la dirección a la CAR.'),
   ('actúen por separado con sus planes, porque la ley impide que un consejo municipal actúe fuera de sus límites territoriales', 'La ley ordena aunar esfuerzos en áreas como las cuencas.'),
   ('trasladen la gestión del riesgo de la cuenca al consejo nacional, porque todo evento que afecta a varios municipios es nacional', 'Afectar a varios municipios no convierte el evento en nacional.')],
  L + 'art. 30', lib='L1523', d=3, b=4, f='mejor',
  r='Riesgo compartido en una cuenca: asociación de consejos y plan de acción común.', opec=BOTH),

MQ('X09e29', 'En el plan de acción específico de la calamidad por inundación de un barrio ribereño de Girardot, la alcaldía propone reconstruir las viviendas destruidas en el mismo lugar, dentro de la llanura de inundación, con los mismos materiales y sin obras de protección, porque es la opción más rápida y barata. La CAR participa en el consejo municipal que elabora el plan.',
   'Considerando el parágrafo 1 del artículo 61 de la Ley 1523 de 2012, el delegado de la CAR en el consejo debe pedir que el plan',
  ('integre las acciones necesarias para que la reconstrucción de las viviendas no reactive el riesgo de desastre preexistente en ese barrio', L + 'art. 61, par. 1: el plan de acción específico, en rehabilitación y reconstrucción, integra las acciones para que no se reactive el riesgo preexistente, en armonía con la seguridad territorial.'),
  [('reconstruya en el mismo sitio y con los mismos materiales, porque el plan de acción solo busca restablecer lo que existía antes', 'Reproducir las condiciones previas reactiva el riesgo que la ley manda evitar.'),
   ('excluya la reconstrucción de las viviendas, porque el plan de acción específico solo cubre la respuesta y no la rehabilitación', 'El plan cubre la rehabilitación y la reconstrucción.'),
   ('aplace toda decisión hasta el próximo POT, porque la ubicación de las viviendas solo puede definirse en el ordenamiento territorial', 'El plan de acción debe decidir ya cómo evitar el riesgo en la reconstrucción.')],
  L + 'art. 61, par. 1', lib='L1523', d=3, b=4, f='mejor',
  r='Reconstruir sin reactivar el riesgo preexistente.', opec=BOTH),
]

EX = {
'X09e15': """**La regla.** El artículo 31 de la Ley 1523 de 2012 ordena a las corporaciones autónomas regionales apoyar a las entidades territoriales de su jurisdicción en todos los estudios necesarios para el conocimiento y la reducción del riesgo, e integrarlos a los planes de ordenamiento de cuencas, de gestión ambiental, de ordenamiento territorial y de desarrollo. El parágrafo 1 dice que su papel es complementario y subsidiario y que no exime a alcaldes y gobernadores de su responsabilidad primaria. El parágrafo 3 agrega que, como integrantes de los consejos territoriales, deben apoyar a las entidades territoriales y serán corresponsables en la implementación.

**Interpretación.** «Subsidiario» describe quién tiene la responsabilidad primaria, no autoriza a la CAR a retirarse.

**En este caso.** El municipio no puede modelar la amenaza por avenidas torrenciales. La CAR debe apoyar esos estudios, sin reemplazar al alcalde.

**Las trampas.** Exigir una calamidad para apoyar no tiene base legal. Reemplazar al alcalde contradice el parágrafo 1. Atribuir el apoyo técnico solo a la UNGRD y al departamento ignora el texto del artículo 31.""",

'X09e16': """**La regla.** El artículo 37 de la Ley 1523 de 2012 dispone que las autoridades departamentales, distritales y municipales formularán y concertarán con sus respectivos consejos de gestión del riesgo un plan de gestión del riesgo de desastres y una estrategia para la respuesta a emergencias, en armonía con los nacionales. El plan, la estrategia y sus actualizaciones se adoptan mediante decreto del gobernador o del alcalde. El parágrafo 2 ordena integrar sus programas en los POT, en los planes de manejo de cuencas y en los planes de desarrollo.

**Interpretación.** La concertación ocurre dentro del consejo municipal, donde la CAR tiene un delegado. La CAR no tiene una función de aprobación separada.

**En este caso.** Primero debe discutirse el borrador en el consejo municipal; luego el alcalde adopta el plan y la estrategia por decreto. La CAR aporta en el consejo y después integra los programas a sus instrumentos.

**Las trampas.** La aprobación por resolución de la CAR no existe en la ley. El concejo no adopta estos instrumentos por acuerdo. La concertación con el consejo se exige para los dos instrumentos, no solo para la estrategia.""",

'X09e17': """**La regla.** El artículo 39 de la Ley 1523 de 2012 dispone que los planes de ordenamiento territorial, de manejo de cuencas hidrográficas y de planificación del desarrollo deben integrar el análisis del riesgo en el diagnóstico biofísico, económico y socioambiental, y considerar el riesgo de desastres como un condicionante para el uso y la ocupación del territorio, para evitar nuevas condiciones de riesgo. El artículo 31 ordena a las CAR integrar los estudios de riesgo en los planes de ordenamiento de cuencas.

**Interpretación.** El riesgo no es un capítulo adicional: entra desde el diagnóstico y pesa en la zonificación, que define dónde se puede usar y ocupar el suelo.

**En este caso.** La CAR, como supervisora, debe exigir que el diagnóstico del POMCA incluya el análisis de amenazas por inundación y movimientos en masa, y que la zonificación lo tenga en cuenta.

**Las trampas.** Remitir todo a los POT desconoce que el artículo 39 nombra expresamente los planes de cuencas. Dejarlo para la formulación omite el diagnóstico. Esperar mapas nacionales no es requisito y deja sin cumplir la obligación de la CAR.""",

'X09e18': """**La regla.** El artículo 57 de la Ley 1523 de 2012 permite a gobernadores y alcaldes declarar la calamidad pública, previo concepto favorable del consejo de gestión del riesgo. El artículo 59 fija los criterios que debe considerar la autoridad: bienes jurídicos en peligro o dañados, dinamismo y tendencia de la emergencia, capacidad de las autoridades, urgencia y, en el numeral 7, «la inminencia de desastre o calamidad pública con el debido sustento fáctico». La Ley 2474 de 2025 añadió el numeral 8, sobre animales en peligro.

**Interpretación.** La ley admite declarar ante una inminencia, pero exige hechos concretos que la soporten. El régimen especial no puede usarse como un atajo de contratación.

**En este caso.** No hay daños, ni evento en curso, ni informe técnico. Una temporada de lluvias futura, por sí sola, no es sustento fáctico. El delegado debe advertirlo, y el consejo debe emitir su concepto.

**Las trampas.** La declaratoria «preventiva» por temporada no está prevista. El concepto del consejo no lo reemplaza un certificado de la CAR. Exigir víctimas mortales ignora que la inminencia sí es criterio.""",

'X09e19': """**La regla.** El artículo 60 de la Ley 1523 de 2012 dispone que los departamentos, las corporaciones autónomas, los distritos y los municipios pueden colaborar con otras entidades territoriales de su mismo rango o de rango inferior o superior cuando estas se encuentren en situaciones declaradas de desastre o de calamidad pública. La colaboración puede incluir el envío de equipos humanos y materiales, la elaboración conjunta de obras y, en general, todo lo que haga efectivos los principios de concurrencia y subsidiariedad positiva.

**Interpretación.** La solidaridad no se limita a las entidades territoriales: la ley nombra expresamente a las corporaciones autónomas.

**En este caso.** Hay una calamidad declarada en Útica. La CAR puede prestar la retroexcavadora y el equipo técnico, mientras el alcalde conserva la dirección de la atención.

**Las trampas.** Excluir a las CAR contradice el texto expreso. Asumir sola toda la atención desplaza la responsabilidad primaria del alcalde (art. 31, par. 1). Exigir un desastre nacional ignora que la colaboración procede también en la calamidad pública.""",

'X09e20': """**La regla.** El artículo 63 de la Ley 1523 de 2012 dispone que el Presidente de la República puede modificar los términos de la declaratoria de desastre mediante decreto, y que el gobernador o el alcalde pueden modificar los términos de la declaratoria de calamidad pública, previo concepto del respectivo consejo para la gestión del riesgo. El artículo 62 ordena que la declaratoria señale las entidades, labores y formas de participación.

**Interpretación.** La declaratoria no es un acto rígido: puede ajustarse a la evolución del evento, con el mismo control que la originó, que es el concepto del consejo.

**En este caso.** Las grietas en la cuarta vereda justifican ampliar el área cubierta. El alcalde modifica la declaratoria, previo concepto del consejo municipal, donde la CAR puede aportar su análisis técnico.

**Las trampas.** El Presidente solo modifica la declaratoria de desastre. Esperar el retorno a la normalidad deja sin cobertura la nueva zona afectada. Aplicar las medidas sin acto alguno supone que la declaratoria cubre todo el municipio, cuando cubre las áreas que señala.""",

'X09e21': """**La regla.** El artículo 68 de la Ley 1523 de 2012 dispone que los bienes fiscales y particulares en las áreas de la declaratoria de desastre o calamidad pública deben soportar las servidumbres legales necesarias para atender la emergencia y adelantar la rehabilitación y la reconstrucción. Su parágrafo ordena imponerlas mediante acto administrativo motivado que fije el valor de la indemnización y se notifique al propietario, poseedor o tenedor, quien podrá interponer únicamente el recurso de reposición. Contra ese acto proceden las acciones contencioso-administrativas.

**Interpretación.** La ley equilibra la urgencia con las garantías: hay indemnización y un recurso, pero solo uno, para no frenar la atención.

**En este caso.** El propietario presentó apelación ante el gobernador. Ese recurso no procede; la inconformidad con el valor se tramita por reposición, y luego puede acudir a la jurisdicción.

**Las trampas.** No hay superior jerárquico departamental para estos actos municipales. La ley no ordena suspender la obra por los recursos. Negar todo recurso desconoce la reposición que la norma reconoce.""",

'X09e22': """**La regla.** El artículo 70 de la Ley 1523 de 2012 dispone que la ocupación temporal de un inmueble en desastre o calamidad pública dura el tiempo probable que se comunique al propietario, «que en ningún caso podrá ser superior a un (1) año». El artículo 72 agrega que, transcurrido un año sin que la ocupación haya terminado, procede la restitución de oficio; la demora es causal de mala conducta, y los propietarios pueden iniciar de inmediato las acciones judiciales.

**Interpretación.** El tope es objetivo: no depende del avance de las obras ni de la vigencia de la calamidad.

**Paso a paso.** Inicio de la ocupación: 3 de febrero de 2026. Un año después: 3 de febrero de 2027. Fecha del reclamo: 10 de marzo de 2027, más de un mes después del tope.

**En este caso.** La alcaldía debe restituir el lote de oficio, y el propietario puede acudir a los jueces.

**Las trampas.** Mantener la ocupación hasta terminar las obras desconoce el tope. Los seis meses son el plazo del artículo 64 para la calamidad, no el de la ocupación. El retorno a la normalidad no condiciona las acciones judiciales del propietario.""",

'X09e23': """**La regla.** El artículo 45 de la Ley 1523 de 2012 ordena a la UNGRD poner en marcha un sistema nacional de información para la gestión del riesgo de desastres, alimentado con los contenidos de todas las entidades nacionales y territoriales. Su parágrafo dispone que la información relacionada con la gestión del riesgo que las entidades públicas desarrollan, procesan, almacenan y comunican debe estar disponible para su uso por el sistema nacional, y que productores y usuarios deben observar las limitaciones de habeas data, privacidad, reserva estadística, defensa y seguridad nacional y demás reservas legales.

**Interpretación.** La regla general es compartir; la excepción es lo protegido por la ley. No es una opción del funcionario.

**En este caso.** Los registros hidrometeorológicos y los estudios de amenaza deben entregarse. Si contienen datos personales de propietarios, se protegen esos datos, sin negar el resto.

**Las trampas.** Calificar la información como «interna» no la excluye. Entregar todo sin filtro desconoce la segunda parte del parágrafo. Cobrar por ella es una condición que la ley no establece.""",

'X09e24': """**La regla.** El artículo 77 de la Ley 1523 de 2012 dispone que los alcaldes de los municipios comprendidos en la declaratoria de desastre o calamidad pública, previo informe técnico de los respectivos consejos, pueden ordenar, conforme a las normas de policía, la demolición de toda construcción que amenace ruina o ponga en peligro la seguridad o la salubridad. La orden se da por resolución motivada que se notifica al dueño, poseedor o tenedor dentro de los tres días hábiles siguientes. Según el parágrafo 1, solo procede la reposición, dentro de los cinco días siguientes, ante el alcalde. El parágrafo 2 ordena incluir a los afectados en el plan de acción.

**Interpretación.** La competencia es del alcalde; el soporte técnico es colectivo, del consejo, donde la CAR participa.

**En este caso.** La CAR no ordena la demolición. Su técnico puede aportar al informe del consejo, y el alcalde decide por resolución motivada.

**Las trampas.** El riesgo natural no da a la CAR competencia de policía. En calamidad, la orden es administrativa, no judicial. La calamidad no suprime el informe técnico ni la notificación.""",

'X09e25': """**La regla.** El artículo 89 de la Ley 1523 de 2012 dispone que los bienes de cualquier naturaleza donados a entidades públicas, privadas o comunitarias para atender una situación de desastre o calamidad pública declarada se destinarán conforme a lo dispuesto en el plan de acción específico. Los donados al Fondo Nacional siguen las directrices de su junta directiva y de la UNGRD. El artículo 61 ordena que ese plan cubra la rehabilitación y la reconstrucción.

**Interpretación.** La donación tiene un destino amarrado a la emergencia. El plan de acción es el instrumento que fija ese destino, también después de la respuesta inmediata.

**En este caso.** El polideportivo no está en el plan de acción específico. Los materiales sobrantes deben usarse en las acciones del plan, por ejemplo en la rehabilitación o la reconstrucción.

**Las trampas.** Superar la respuesta no libera los bienes para cualquier obra. La ley no ordena devolverlos al donante. La CAR no administra las donaciones por el hecho de que la calamidad sea por inundación.""",

'X09e26': """**La regla.** El artículo 53 de la Ley 1523 de 2012 dispone que las entidades del orden nacional, regional, departamental, distrital y municipal que hacen parte del sistema nacional incluirán en su presupuesto anual las partidas necesarias para las tareas que les competen en conocimiento y reducción de riesgos y en manejo de desastres. El artículo 31 asigna a las CAR el apoyo a los estudios de riesgo y su integración en los instrumentos de planificación.

**Interpretación.** La gestión del riesgo es responsabilidad de todas las autoridades (art. 2). Que el alcalde tenga la responsabilidad primaria no quita a la CAR sus propias tareas ni su deber de financiarlas.

**En este caso.** Eliminar la partida dejaría a la CAR sin recursos para los estudios y el apoyo que la ley le asigna. La propuesta no se ajusta al artículo 53.

**Las trampas.** El deber presupuestal es anual, no depende de una calamidad. La CAR financia sus tareas, no todos los planes municipales. El Fondo Nacional no reemplaza las apropiaciones de cada entidad del sistema.""",

'X09e27': """**La regla.** El numeral 14 del artículo 3 de la Ley 1523 de 2012 define la subsidiariedad en dos formas. La negativa obliga a la autoridad de rango superior a abstenerse de intervenir el riesgo en el ámbito de las autoridades inferiores si estas tienen los medios. La positiva le impone el deber de acudir en ayuda cuando no los tengan. El parágrafo 2 del artículo 13 asigna a los gobernadores la subsidiariedad positiva respecto de sus municipios, y el parágrafo 3 del artículo 31 la extiende al apoyo de las CAR.

**Interpretación.** La subsidiariedad respeta la autonomía y, a la vez, evita dejar solo a quien no puede.

**En este caso.** El municipio sin medios debe recibir apoyo del departamento, con el soporte de la CAR. El vecino, que controla su evento, no necesita intervención.

**Las trampas.** Intervenir en todo caso viola la subsidiariedad negativa. Abstenerse en ambos olvida la positiva. Ayudar a quien ya tiene medios invierte el sentido del principio.""",

'X09e28': """**La regla.** El artículo 30 de la Ley 1523 de 2012 dispone que los consejos territoriales deben aunar esfuerzos, de manera permanente o transitoria, para coordinar y mantener los procesos de gestión del riesgo en áreas que rebasan sus límites o que se definen por un elemento físico, como las cuencas hidrográficas. Sus actuaciones se orientan por el principio de concurrencia y se definen en un plan de acción. El parágrafo 2 encarga a los consejos departamentales promover y hacer seguimiento a estas asociaciones.

**Interpretación.** El riesgo de una cuenca no respeta límites municipales. Las obras aisladas que trasladan el problema aguas abajo son justamente lo que la asociación busca evitar.

**En este caso.** Los tres consejos deben asociarse para la cuenca del río Negro, con un plan de acción común. La CAR, integrante de los tres, puede impulsarlo y aportar el análisis de cuenca.

**Las trampas.** La ley prevé asociación, no fusión ni dirección de la CAR. Actuar por separado contradice el mandato de aunar esfuerzos. Afectar a varios municipios no vuelve el asunto nacional.""",

'X09e29': """**La regla.** El artículo 61 de la Ley 1523 de 2012 ordena que, declarada la calamidad, se elabore un plan de acción específico para la rehabilitación y la reconstrucción, que en la calamidad municipal elabora y coordina el consejo municipal. Su parágrafo 1 dispone que el plan, en relación con la rehabilitación y la reconstrucción, deberá integrar las acciones requeridas para asegurar que no se reactive el riesgo de desastre preexistente, en armonía con el concepto de seguridad territorial.

**Interpretación.** Reconstruir no es copiar lo que había. La ley define la recuperación como el restablecimiento de condiciones de vida «evitando reproducir situaciones de riesgo» (art. 4, num. 20).

**En este caso.** Reconstruir en la llanura de inundación, con los mismos materiales y sin protección, reproduce el riesgo. El delegado de la CAR debe pedir que el plan incluya las acciones para evitarlo, como reubicación u obras de reducción, según el análisis técnico.

**Las trampas.** Restablecer lo anterior sin más es lo que el parágrafo prohíbe. El plan sí cubre la reconstrucción. Aplazar todo al POT deja a las familias sin solución y no cumple el plan.""",
}
