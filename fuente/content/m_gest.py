# -*- coding: utf-8 -*-
from _h import Q, C, L, T, MOD, BOTH, H, SAC

# ======================= M01 CAR, SINA, CONSTITUCIÓN =======================
m01_micro = [
L('M01L1', 'Constitución ecológica y principios', '''
- **Art. 8:** proteger las riquezas naturales es obligación **del Estado y de las personas**; **art. 95 num. 8:** deber de toda persona de proteger los recursos y velar por un ambiente sano.
- **Art. 79:** derecho a un **ambiente sano** y participación de la comunidad en las decisiones que puedan afectarlo.
- **Art. 80:** el Estado **planifica** el aprovechamiento para el desarrollo sostenible; **previene y controla** el deterioro, **impone sanciones** y **exige reparar** los daños.
- **Art. 150 num. 7:** las CAR funcionan en un **régimen de autonomía**. **Art. 317:** un porcentaje del predial va a las entidades ambientales.

**Principio de precaución** (Ley 99, art. 1 num. 6): ante **peligro de daño grave e irreversible**, la falta de certeza científica absoluta **no** es razón para postergar medidas eficaces.
''', rec='Derecho de todos, deber de todos. Duda + daño grave = actúa.', fuentes=['L99']),
L('M01L2', 'La CAR: naturaleza, funciones y jurisdicción', '''
- **Naturaleza (Ley 99, art. 23):** ente corporativo público, con **autonomía administrativa y financiera**, patrimonio propio y personería jurídica. **No** depende del Ministerio ni de la Gobernación.
- **SINA (art. 4, par.):** jerarquía descendente **Ministerio → CAR → departamentos → distritos o municipios**.
- **Funciones clave (art. 31):** máxima autoridad ambiental en su jurisdicción (num. 2); otorgar concesiones, permisos y licencias (num. 9); evaluación, **control y seguimiento** de usos del agua, suelo y aire, incluidos vertimientos y emisiones (num. 12); imponer **a prevención** medidas y sanciones (num. 17); **directrices de manejo de cuencas** (num. 18).
- **Rigor subsidiario (art. 63):** las normas de policía ambiental pueden hacerse **más rigurosas, nunca más flexibles**, al bajar de nivel.
- **Jurisdicción (art. 33):** Bogotá y Cundinamarca, **excepto** los municipios de CORPOGUAVIO y CORPORINOQUIA, **más** Chiquinquirá, Saboyá, San Miguel de Sema, Caldas, Buenavista y Ráquira (Boyacá).
- **Grandes centros urbanos (art. 66):** con 1.000.000 o más de habitantes urbanos ejercen funciones de CAR **en el perímetro urbano**; la zona rural de Bogotá sigue en la CAR.
- **Participación (arts. 69 a 71):** cualquier persona puede intervenir **sin demostrar interés jurídico**; el inicio y las decisiones se publican en el **boletín**.
''', rec='Autónoma, no subordinada; máxima en su jurisdicción bajo la norma superior.', trampa='Guasca, Fómeque o Choachí no son de la CAR: se remiten en 5 días.', fuentes=['L99']),
]
m01_mapa = T('CAR en el Estado', T('Constitución', 'Art. 8 y 95-8: deber de todos', 'Art. 79: ambiente sano y participación', '!Art. 80: planificar, prevenir, sancionar, reparar', 'Art. 150-7: autonomía'),
  T('Ley 99 de 1993', '!Art. 23: autónoma', 'Art. 4: Ministerio → CAR → departamento → municipio', 'Art. 31: funciones', '!Art. 63: rigor subsidiario', 'Art. 33: jurisdicción', 'Art. 66: grandes centros urbanos', 'Arts. 69-71: participación'),
  T('Principios', '!Precaución', 'Desarrollo sostenible', 'Tarea conjunta'))
m01_audio = {'t': 'La CAR: quién es y hasta dónde llega', 'txt': '''La Corporación Autónoma Regional de Cundinamarca es un ente autónomo: no depende del Ministerio de Ambiente ni de la Gobernación. Es la máxima autoridad ambiental en su jurisdicción, siempre bajo las normas superiores.
Su jurisdicción es Bogotá y Cundinamarca, menos los municipios de Corpoguavio y Corporinoquia, más seis municipios de Boyacá: Chiquinquirá, Saboyá, San Miguel de Sema, Caldas, Buenavista y Ráquira. Dentro del perímetro urbano de Bogotá actúa la autoridad ambiental del Distrito; en la zona rural, la Corporación.
Recuerda el rigor subsidiario: un municipio puede hacer una norma ambiental más exigente que la de la Corporación, pero nunca más flexible.
Y el principio de precaución: si hay peligro de daño grave e irreversible, la falta de certeza científica no es excusa para no actuar.'''}
m01_qs = [
Q('M01q01', 'Eres Profesional Especializado en la Dirección Regional Almeidas y Guatavita. Un ganadero radica una queja por tala junto a una quebrada en Guasca, porque la sede de la CAR le queda más cerca.',
  '¿Qué procede?',
  [('Remitir la queja a CORPOGUAVIO dentro de los 5 días siguientes, con copia al ganadero.', 'Ley 99, art. 33: Guasca es de CORPOGUAVIO. Ley 1755, art. 21: si no es competente, remite en 5 días con copia.'),
   ('Tramitarla en la CAR, que tiene jurisdicción en todo Cundinamarca.', 'Razón legal falsa: el art. 33 excluye los municipios de CORPOGUAVIO y CORPORINOQUIA.'),
   ('Devolver el escrito para que el ganadero lo radique donde corresponde.', 'Atajo: la entidad tiene el deber de remitir.')],
  'Ley 99 de 1993 y Ley 1755 de 2015', 'art. 33; art. 21', 'L99', d=2, b=3, f='quien', r='Guasca: CORPOGUAVIO, remitir en 5 días.'),
Q('M01q02', 'El concejo de Cota pide comentarios a un proyecto de acuerdo que permitiría talar árboles aislados urbanos con menos requisitos que los exigidos por la CAR.',
  '¿Qué principio orienta la respuesta técnica?',
  [('Rigor subsidiario: la norma municipal puede ser más rigurosa, pero no más flexible.', 'Ley 99, art. 63.'),
   ('Autonomía territorial: el concejo puede flexibilizar si lo aprueba.', 'Razón legal falsa: la autonomía no permite rebajar la protección.'),
   ('Armonía regional, que obliga a la CAR a acoger el acuerdo.', 'Cierta pero no responde: armonía es coordinación, no aceptar normas menos protectoras.')],
  'Ley 99 de 1993', 'art. 63', 'L99', d=2, b=4, f='mejor', r='Más rigurosa sí; más flexible no.'),
Q('M01q03', 'Un agricultor de Fusagasugá anuncia que «apelará ante el Ministerio de Ambiente, que es el jefe de las CAR», contra una resolución de la Dirección Regional.',
  '¿Cómo lo orientas?',
  [('El recurso se presenta ante la propia CAR, en el plazo legal; el Ministerio no es su superior jerárquico.', 'Ley 99, art. 23 y Const. art. 150-7: las CAR son autónomas; los recursos se presentan ante la CAR (CPACA, arts. 74 y 76).'),
   ('Que remita la apelación al Ministerio, superior jerárquico de las CAR.', 'Razón legal falsa: el Ministerio encabeza el SINA pero no resuelve recursos contra actos de la CAR.'),
   ('Que el Ministerio fija la política que ejecutan las corporaciones.', 'Cierta pero no responde: no dice dónde se presenta el recurso.')],
  'Ley 99 de 1993', 'art. 23', 'L99', d=2, b=3, f='quien', r='Autónoma: el recurso va a la CAR.'),
Q('M01q04', 'Una vecina de Chapinero radica en la CAR una queja por un vertimiento a una quebrada dentro del perímetro urbano de Bogotá.',
  '¿Qué procede?',
  [('Remitirla a la autoridad ambiental del Distrito, que ejerce funciones de CAR en el perímetro urbano.', 'Ley 99, art. 66; Ley 1755, art. 21.'),
   ('Tramitarla en la CAR, porque Bogotá está en su jurisdicción.', 'Cierta pero no responde: dentro del perímetro urbano actúa el Distrito.'),
   ('Remitirla a la Superintendencia de Servicios Públicos.', 'Competencia ajena: el control ambiental es de la autoridad ambiental.')],
  'Ley 99 de 1993', 'arts. 33 y 66', 'L99', d=2, b=4, f='quien', r='Bogotá urbana: Distrito. Rural: CAR.'),
Q('M01q05', 'La CAR suspendió una actividad junto a un nacimiento de agua en El Colegio aunque el estudio no es concluyente, porque el informe advierte peligro de daño grave e irreversible. Un socio de la empresa pide explicación.',
  '¿Qué principio sustenta la decisión?',
  [('El de precaución: la falta de certeza científica absoluta no es razón para postergar las medidas.', 'Ley 99, art. 1 num. 6.'),
   ('Ninguno: debía esperarse un estudio concluyente.', 'Razón legal falsa: exige una certeza que la precaución no exige.'),
   ('El de desarrollo sostenible, que obliga a suspender todo uso de recursos.', 'Extralimitación: el desarrollo sostenible no prohíbe todo uso.')],
  'Ley 99 de 1993', 'art. 1 num. 6', 'L99', d=2, b=4, f='cuando', r='Daño grave + duda: se actúa.'),
Q('M01q06', 'Una veeduría de Sopó pide intervenir en el trámite de un permiso de vertimientos de una procesadora de lácteos. Ninguno de sus miembros vive cerca de la planta.',
  '¿Qué procede?',
  [('Reconocerla: cualquier persona puede intervenir sin demostrar interés jurídico.', 'Ley 99, art. 69.'),
   ('Exigir que demuestren afectación directa.', 'Razón legal falsa: en materia ambiental no se exige interés jurídico.'),
   ('Remitirla a la personería de Sopó.', 'Competencia ajena: la intervención se reconoce en el trámite de la CAR.')],
  'Ley 99 de 1993', 'art. 69', 'L99', d=1, b=3, f='quesigue', r='Intervenir: sin probar interés.'),
]
m01_cards = [
C('Jerarquía del SINA.', 'Ministerio → CAR → departamentos → distritos o municipios.', 'Ley 99, art. 4'),
C('¿El Ministerio es superior de la CAR?', 'No: la CAR es autónoma.', 'Ley 99, art. 23'),
C('Municipios de Boyacá en la CAR.', 'Chiquinquirá, Saboyá, San Miguel de Sema, Caldas, Buenavista y Ráquira.', 'Ley 99, art. 33'),
C('Rigor subsidiario.', 'Más rigurosa sí, más flexible no.', 'Ley 99, art. 63'),
C('Precaución.', 'Daño grave e irreversible + falta de certeza: no se posterga la medida.', 'Ley 99, art. 1 num. 6'),
C('Grandes centros urbanos.', '≥ 1.000.000 habitantes urbanos: funciones de CAR en el perímetro urbano.', 'Ley 99, art. 66'),
C('Intervenir en un trámite ambiental.', 'Cualquier persona, sin demostrar interés.', 'Ley 99, art. 69'),
]
M01 = MOD('M01', '1', 'La CAR, el SINA y la Constitución ecológica', 'Autonomía, funciones, jurisdicción, rigor subsidiario y participación.', '#D6E4FF', 'oficial', ['T'],
  {'250015': [3, 4], '250013': [1]}, 'Conocimiento básico «organización, procesos y procedimientos de la Corporación» y «normatividad ambiental».', 1.5,
  m01_micro, m01_mapa, m01_audio, m01_qs, m01_cards)

# ======================= M06 LICENCIAS, SEGUIMIENTO Y COBRO =======================
m06_micro = [
L('M06L1', 'Licencia ambiental: DAA y EIA', '''
La licencia ambiental la otorga la **ANLA** o la **CAR** según el tipo y tamaño del proyecto (arts. 2.2.2.3.2.2 y 2.2.2.3.2.3). Lleva implícitos los permisos de uso de recursos (concesión, vertimientos, ocupación de cauce, etc.).

### DAA (art. 2.2.2.3.6.1)
| Paso | Término |
|---|---|
| Pronunciamiento sobre si se exige DAA | 15 días hábiles |
| Evaluación y visita | 15 días hábiles |
| Información adicional (una sola vez) | El interesado tiene 1 mes, prorrogable |
| Decisión: alternativa y términos de referencia del EIA | 10 días hábiles |

### EIA (art. 2.2.2.3.6.3)
| Paso | Término |
|---|---|
| Acto de inicio | Inmediato con la radicación completa |
| Visita (si se requiere) | Dentro de 20 días hábiles |
| Reunión de información adicional (una sola vez) | Dentro de 10 días hábiles |
| Respuesta del solicitante | 1 mes, prorrogable; si no responde, archivo |
| Conceptos de otras entidades | Se piden en 10 días hábiles; responden en 20 |
| Decisión | Hasta 30 días hábiles |
| Recursos | Los del CPACA |

Si se convoca **audiencia pública ambiental**, los términos se **suspenden** hasta el acta (par. 3).
''', rec='EIA: 20 (visita) · 10 (reunión) · 1 mes (respuesta) · 30 (decisión).', fuentes=['D1076L']),
L('M06L2', 'Modificación, seguimiento e ICA', '''
**Modificación (art. 2.2.2.3.7.1):** procede, entre otros, cuando el proyecto cambia y genera **impactos adicionales**, cuando se necesitan **recursos naturales no contemplados**, cuando aumenta la intensidad de uso de un recurso, o cuando el seguimiento revela impactos no previstos. Para cambios menores sin impactos nuevos, la autoridad dice en **20 días hábiles** si requiere modificación.

**Control y seguimiento (art. 2.2.2.3.9.1):** verificar la eficacia del plan de manejo, el cumplimiento de la licencia y de los permisos, impactos acumulativos y contingencias, e **imponer medidas adicionales** ante impactos no previstos.
- **Primera visita:** a más tardar **2 meses** después de iniciar la construcción.
- **ICA (Informes de Cumplimiento Ambiental):** la autoridad se pronuncia en **máximo 3 meses** desde que se allegan.

**Información ambiental:** cualquier persona puede pedir información sobre el estado de un trámite; la petición se responde en **10 días hábiles** (Ley 99, art. 74; art. 2.2.2.3.10.4).
''', rec='Seguimiento: primera visita en 2 meses; ICA, pronunciamiento en 3 meses.', fuentes=['D1076L']),
L('M06L3', 'Cobro de evaluación y seguimiento', '''
Las autoridades ambientales **cobran** la evaluación y el seguimiento de licencias, permisos, concesiones y demás instrumentos (Ley 633 de 2000, art. 96, que modificó el art. 28 de la Ley 344 de 1996). Es una **tasa**.

**La tarifa incluye:** honorarios de los profesionales, viáticos y gastos de viaje, análisis y estudios, y un porcentaje por gastos de administración.

**Topes sobre el valor del proyecto:**
| Valor del proyecto | Tarifa máxima |
|---|---|
| Hasta 2.115 SMMLV | 0,6 % |
| Más de 2.115 y menos de 8.458 SMMLV | 0,5 % |
| Más de 8.458 SMMLV | 0,4 % |

Para proyectos de menos de 2.115 SMMLV aplica la **Resolución 1280 de 2010** (escala y tabla única). La constancia de pago es requisito de la solicitud (por ejemplo, art. 2.2.3.3.5.2 num. 21 para vertimientos).

**Conexión con el cargo:** la F8 de la OPEC 250013 es liquidar el cobro de evaluación. La CAR expresa sus tarifas en su propia resolución anual; revisa la vigente antes de liquidar.
''', rec='Tarifa = honorarios + viáticos + análisis + administración; topes 0,6 · 0,5 · 0,4 %.', trampa='El tope es un máximo sobre el valor del proyecto, no la tarifa que siempre se cobra.', fuentes=['L633']),
]
m06_mapa = T('Licencia y seguimiento', T('Competencia', 'ANLA o CAR según tipo y tamaño', 'Lleva implícitos los permisos'),
  T('DAA', '15 días: ¿se exige?', '15 días: evaluación', '1 mes: información', '10 días: decisión'),
  T('!EIA', 'Visita en 20 días hábiles', 'Reunión de información en 10', 'Respuesta en 1 mes', 'Conceptos 10 + 20', '!Decisión en 30 días hábiles', 'Audiencia suspende términos'),
  T('Seguimiento', '!Primera visita ≤ 2 meses', '!ICA: pronunciamiento ≤ 3 meses', 'Medidas adicionales'),
  T('Cobro', 'Honorarios, viáticos, análisis, administración', '!Topes 0,6 · 0,5 · 0,4 %', 'Res. 1280 de 2010'))
m06_audio = {'t': 'Licencias, seguimiento y cobro', 'txt': '''Para el examen, la licencia ambiental se juega en tiempos. En el estudio de impacto ambiental: acto de inicio inmediato; visita dentro de veinte días hábiles; reunión de información adicional dentro de diez; el solicitante tiene un mes, prorrogable, para responder; y la autoridad decide en treinta días hábiles. Si hay audiencia pública ambiental, los términos se suspenden.
En seguimiento: la primera visita, a más tardar dos meses después de iniciar la construcción; y frente a los informes de cumplimiento ambiental, pronunciamiento en máximo tres meses.
Y el cobro: la tarifa de evaluación y seguimiento suma honorarios, viáticos, análisis y gastos de administración, con topes sobre el valor del proyecto: cero coma seis por ciento hasta dos mil ciento quince salarios mínimos, cero coma cinco hasta ocho mil cuatrocientos cincuenta y ocho, y cero coma cuatro por encima.'''}
m06_qs = [
Q('M06q01', 'Eres Profesional Especializado de recurso hídrico y participas en la evaluación de un EIA radicado completo en la CAR. El acto de inicio se expidió hoy y el proyecto requiere visita.',
  '¿En qué término debe hacerse la visita?',
  [('Dentro de los 20 días hábiles siguientes al acto de inicio.', 'Decreto 1076, art. 2.2.2.3.6.3 num. 2.'),
   ('Dentro de los 30 días hábiles, igual que en el permiso de vertimientos.', 'Atajo: trae el término de otro trámite.'),
   ('Cuando el solicitante entregue la información adicional.', 'Invierte el orden: la información adicional se pide en la reunión posterior a la visita.')],
  'Decreto 1076 de 2015', 'art. 2.2.2.3.6.3', 'D1076L', d=2, b=1, f='cuando', r='EIA: visita en 20 días hábiles.', opec=H),
Q('M06q02', 'En la reunión de información adicional de un EIA, el solicitante pide 3 meses para entregar un estudio hidrológico.',
  '¿Qué término tiene para allegar la información?',
  [('Un mes, prorrogable a solicitud del interesado; si no la entrega, se archiva.', 'Decreto 1076, art. 2.2.2.3.6.3 nums. 3 y 4.'),
   ('Los 3 meses que pida, porque la información es compleja.', 'Silla equivocada: el término es legal, no lo fija el solicitante.'),
   ('Diez días hábiles, como en el permiso de vertimientos.', 'Atajo: aplica el término de otro trámite.')],
  'Decreto 1076 de 2015', 'art. 2.2.2.3.6.3', 'D1076L', d=2, b=3, f='cuando', r='Información adicional: 1 mes prorrogable.', opec=H),
Q('M06q03', 'Una empresa con licencia ambiental de la CAR para una planta de concreto en Tocancipá quiere tomar agua de una quebrada que no estaba prevista en la licencia.',
  '¿Qué trámite corresponde?',
  [('Modificar la licencia, porque se requiere un recurso natural no contemplado.', 'Decreto 1076, art. 2.2.2.3.7.1.'),
   ('Una concesión independiente, sin tocar la licencia.', 'Atajo: la licencia lleva implícitos los permisos; el uso nuevo se incorpora por modificación.'),
   ('Ninguno: la licencia autoriza todos los usos necesarios.', 'Razón legal falsa: solo autoriza lo evaluado.')],
  'Decreto 1076 de 2015', 'art. 2.2.2.3.7.1', 'D1076L', d=2, b=3, f='quesigue', r='Recurso nuevo: modificar la licencia.', opec=H),
Q('M06q04', 'Un proyecto licenciado por la CAR inició construcción el 1 de marzo. El coordinador quiere programar la primera visita de seguimiento para septiembre.',
  '¿Qué le adviertes?',
  [('Que la primera visita debe hacerse a más tardar 2 meses después del inicio de la construcción.', 'Decreto 1076, art. 2.2.2.3.9.1.'),
   ('Que está bien: la primera visita se hace al radicar el primer ICA.', 'Atajo: subordina la visita al informe del usuario.'),
   ('Que no hay término: depende de la disponibilidad de la regional.', 'Razón legal falsa: el decreto fija un plazo.')],
  'Decreto 1076 de 2015', 'art. 2.2.2.3.9.1', 'D1076L', d=2, b=3, f='cuando', r='Primera visita: ≤ 2 meses.', opec=H),
Q('M06q05', 'Liquidas el cobro de evaluación de un proyecto cuyo valor es de 5.000 SMMLV. El usuario reclama que la tarifa supera el 0,5 % del valor del proyecto.',
  '¿Cuál es el tope aplicable?',
  [('0,5 % del valor del proyecto, porque está entre 2.115 y 8.458 SMMLV.', 'Ley 633 de 2000, art. 96.'),
   ('0,6 %, porque es el tope general de todos los proyectos.', 'Atajo: aplica el tope de los proyectos pequeños.'),
   ('0,4 %, porque supera los 2.115 SMMLV.', 'Error de rango: el 0,4 % es para más de 8.458 SMMLV.')],
  'Ley 633 de 2000', 'art. 96', 'L633', d=2, b=3, f='calculo', r='Topes: 0,6 / 0,5 / 0,4 %.', opec=SAC + ['250015']),
Q('M06q06', 'Un usuario del SAC pregunta qué conceptos componen la tarifa de evaluación de su permiso.',
  '¿Qué le respondes?',
  [('Honorarios, viáticos y gastos de viaje, análisis y estudios, más un porcentaje de gastos de administración.', 'Ley 633 de 2000, art. 96.'),
   ('Un valor fijo igual para todos los permisos, que fija el Ministerio.', 'Razón legal falsa: depende del sistema y método legal.'),
   ('Solo el valor de la visita técnica.', 'Respuesta incompleta.')],
  'Ley 633 de 2000', 'art. 96', 'L633', d=1, b=2, f='comprension', r='Tarifa = honorarios + viáticos + análisis + administración.', opec=BOTH),
Q('M06q07', 'Un ciudadano pide en el SAC información sobre el estado de un trámite de licencia ambiental de una cantera vecina.',
  '¿En qué término debe responderse?',
  [('Dentro de los 10 días hábiles.', 'Ley 99, art. 74 y Decreto 1076, art. 2.2.2.3.10.4.'),
   ('En 15 días, como toda petición.', 'Atajo: hay término especial para información ambiental.'),
   ('En 30 días, porque es un expediente técnico.', 'Confunde con el término de consultas.')],
  'Ley 99 de 1993 y Decreto 1076 de 2015', 'art. 74; art. 2.2.2.3.10.4', 'D1076L', d=2, b=1, f='cuando', r='Información ambiental: 10 días hábiles.', opec=BOTH),
]
m06_cards = [
C('EIA: término para la visita.', '20 días hábiles tras el acto de inicio.', 'Decreto 1076, art. 2.2.2.3.6.3'),
C('EIA: término para decidir.', 'Hasta 30 días hábiles.', 'Decreto 1076, art. 2.2.2.3.6.3'),
C('Información adicional del EIA.', 'Una sola vez; 1 mes prorrogable; si no, archivo.', 'Decreto 1076, art. 2.2.2.3.6.3'),
C('Audiencia pública ambiental en un trámite de licencia.', 'Suspende los términos hasta el acta.', 'Decreto 1076, art. 2.2.2.3.6.3 par. 3'),
C('Primera visita de seguimiento.', 'Máximo 2 meses tras iniciar la construcción.', 'Decreto 1076, art. 2.2.2.3.9.1'),
C('Pronunciamiento sobre ICA.', 'Máximo 3 meses.', 'Decreto 1076, art. 2.2.2.3.9.1'),
C('Topes de tarifa de evaluación.', '0,6 % (≤ 2.115 SMMLV), 0,5 % (2.115-8.458), 0,4 % (> 8.458).', 'Ley 633, art. 96'),
]
M06 = MOD('M06', '6', 'Licencias, seguimiento y cobro de evaluación', 'DAA, EIA, modificación, seguimiento, ICA y tarifas de evaluación.', '#FFD7A8', 'oficial', ['250015','250013'],
  {'250015': [1, 6], '250013': [8]}, 'OPEC 250015 F1 y F6; OPEC 250013 F8 (liquidación del cobro de evaluación).', 2,
  m06_micro, m06_mapa, m06_audio, m06_qs, m06_cards)

# ======================= M09 PLANIFICACIÓN Y RIESGO =======================
m09_micro = [
L('M09L1', 'POMCA, determinantes ambientales y POT', '''
- El **POMCA** es **norma de superior jerarquía y determinante ambiental** para elaborar y adoptar los planes de ordenamiento territorial (art. 2.2.3.1.5.6; Ley 388 de 1997, art. 10).
- Una vez aprobado, los municipios deben tenerlo en cuenta en su ordenamiento (concepto de Minambiente 2024).
- La CAR **fija las directrices de manejo de cuencas** de su jurisdicción (Ley 99, art. 31 num. 18) y participa en la concertación de los asuntos ambientales del POT.

**Conexión con el cargo:** F8 (OPEC 250015): participar en los planes de ordenamiento y hacer seguimiento a lo asociado al recurso hídrico. En la práctica: revisar que el POT incorpore rondas, áreas de recarga, zonas de amenaza por inundación y determinantes del POMCA.
''', rec='POMCA manda sobre el POT: es determinante y de superior jerarquía.', trampa='El concejo no puede apartarse del POMCA alegando autonomía territorial.', fuentes=['D1076PL', 'L99']),
L('M09L2', 'Uso eficiente del agua y planificación institucional', '''
- **PUEAA (Ley 373 de 1997):** todo plan ambiental regional y municipal incorpora un programa de uso eficiente y ahorro del agua, de carácter **quinquenal**. Los usuarios que piden concesión presentan su PUEAA (Decreto 1090 de 2018).
- **PGAR y Plan de Acción:** la CAR planifica con un **Plan de Gestión Ambiental Regional** de largo plazo y un **Plan de Acción** para el periodo del director, en el que se programan metas y presupuesto (Decreto 1076, Libro 2, Parte 2, Título 8, Cap. 6, antes Decreto 1200 de 2004).
''', rec='PUEAA: quinquenal. PGAR: largo plazo. Plan de Acción: el periodo del director.', fuentes=['D1076PL'], v=False),
L('M09L3', 'Gestión del riesgo por inundaciones', '''
- La gestión del riesgo es **responsabilidad de todas las autoridades y habitantes** (Ley 1523 de 2012, art. 2).
- Las **CAR** apoyan a las entidades territoriales en los **estudios** de conocimiento y reducción del riesgo y los **integran** a la planificación ambiental y al ordenamiento. Su papel es **complementario y subsidiario** respecto de **alcaldías y gobernaciones**, enfocado en la sostenibilidad ambiental (art. 31). Deben articular la **adaptación al cambio climático** con la gestión del riesgo.
- La Ley 2474 de 2025 modificó los artículos 1 a 3 de la Ley 1523.

**Conexión con el cargo:** F9 (OPEC 250015): apoyar planes y proyectos de atención y prevención de desastres por inundaciones. Tus insumos: rondas, zonas de amenaza, obras en cauce autorizadas, información hidrometeorológica.
''', rec='En riesgo, el alcalde primero; la CAR apoya, complementa y subsidia.', trampa='La CAR no asume la atención de la emergencia en reemplazo del alcalde.', fuentes=['L1523']),
]
m09_mapa = T('Planificación y riesgo', T('Ordenamiento', '!POMCA: determinante y superior jerarquía', 'POT, PBOT, EOT incorporan determinantes', 'CAR: directrices de cuencas (art. 31-18)'),
  T('Uso eficiente', 'PUEAA quinquenal (Ley 373)', 'PUEAA del usuario con la concesión'),
  T('Institucional', 'PGAR (largo plazo)', 'Plan de Acción (periodo del director)'),
  T('Riesgo (Ley 1523)', 'Responsabilidad de todos', '!CAR: complementaria y subsidiaria', 'Estudios para conocer y reducir el riesgo', 'Adaptación al cambio climático'))
m09_audio = {'t': 'POMCA, POT y riesgo de inundación', 'txt': '''El plan de ordenación y manejo de la cuenca es norma de superior jerarquía y determinante ambiental para los planes de ordenamiento territorial. Si el municipio quiere urbanizar una zona que el plan de cuenca define como de protección, el plan de cuenca prevalece.
En gestión del riesgo, la ley dice que todos somos responsables. Pero el papel de la Corporación es complementario y subsidiario frente a alcaldías y gobernaciones: apoya con estudios de conocimiento y reducción del riesgo y los integra a la planificación y al ordenamiento. No reemplaza al alcalde en la atención de la emergencia.
Y el programa de uso eficiente y ahorro del agua es quinquenal: va en los planes ambientales regionales y municipales y lo presentan los usuarios que piden concesión.'''}
m09_qs = [
Q('M09q01', 'Eres Profesional Especializado de recurso hídrico en la Dirección Regional Sabana Centro. En la concertación del POT de un municipio, el concejo propone suelo de expansión urbana en una zona que el POMCA aprobado clasifica como de protección.',
  '¿Qué debes sostener en la concertación?',
  [('Que el POMCA es norma de superior jerarquía y determinante ambiental que el POT debe respetar.', 'Decreto 1076, art. 2.2.3.1.5.6; Ley 388 de 1997, art. 10.'),
   ('Que el concejo decide libremente el uso del suelo por autonomía territorial.', 'Razón legal falsa: la autonomía está limitada por las determinantes.'),
   ('Que basta con exigir compensación forestal para permitir la expansión.', 'Atajo: compensar no levanta una determinante de protección.')],
  'Decreto 1076 de 2015 y Ley 388 de 1997', 'art. 2.2.3.1.5.6; art. 10', 'D1076PL', d=2, b=4, f='mejor', r='POMCA > POT.', opec=H),
Q('M09q02', 'Tras una creciente en Fusagasugá, el alcalde pide a la CAR que asuma la atención de los damnificados y la reubicación, porque «el río es de la Corporación».',
  '¿Cuál es el papel de la CAR?',
  [('Apoyar de manera complementaria y subsidiaria a la alcaldía, en especial con estudios y en lo ambiental; la atención es responsabilidad de la entidad territorial.', 'Ley 1523 de 2012, art. 31.'),
   ('Asumir la atención y la reubicación, porque es la autoridad del río.', 'Extralimitación y competencia ajena.'),
   ('Ninguno: la gestión del riesgo es solo de la UNGRD.', 'Razón legal falsa: la ley asigna a las CAR un papel de apoyo.')],
  'Ley 1523 de 2012', 'art. 31', 'L1523', d=2, b=3, f='quien', r='CAR: complementaria y subsidiaria.', opec=H),
Q('M09q03', 'Un compañero sostiene que el programa de uso eficiente y ahorro del agua de la Ley 373 de 1997 se formula «cada año».',
  '¿Qué tan acertado está?',
  [('No lo está: el programa es quinquenal.', 'Ley 373 de 1997, art. 2.'),
   ('Lo está: se actualiza con el presupuesto anual.', 'Razón legal falsa.'),
   ('Lo está a medias: es anual para municipios y quinquenal para la CAR.', 'Atajo: inventa una distinción.')],
  'Ley 373 de 1997', 'art. 2', 'D1076PL', d=1, b=1, f='comprension', r='PUEAA: quinquenal.', opec=BOTH),
Q('M09q04', 'Un municipio de la Dirección Regional Magdalena Centro pide asistencia técnica para identificar zonas inundables antes de ajustar su EOT. El jefe pregunta si eso es función de la regional.',
  '¿Qué respondes?',
  [('Sí: la CAR apoya a las entidades territoriales con estudios de conocimiento del riesgo y los integra al ordenamiento.', 'Ley 1523, art. 31; OPEC 250015, funciones 4 y 9.'),
   ('No: los estudios de riesgo son exclusivos del municipio.', 'Razón legal falsa.'),
   ('Solo si el municipio paga la tarifa de evaluación.', 'Atajo: la asistencia técnica no es un trámite tarifado.')],
  'Ley 1523 de 2012', 'art. 31', 'L1523', d=2, b=3, f='quien', r='Asistencia técnica en riesgo: sí, apoyo.', opec=H),
]
m09_cards = [
C('Jerarquía del POMCA frente al POT.', 'Norma de superior jerarquía y determinante ambiental.', 'Decreto 1076, art. 2.2.3.1.5.6'),
C('Papel de la CAR en gestión del riesgo.', 'Complementario y subsidiario de alcaldías y gobernaciones.', 'Ley 1523, art. 31'),
C('Periodicidad del PUEAA.', 'Quinquenal.', 'Ley 373, art. 2'),
C('¿Quién fija directrices de manejo de cuencas?', 'La CAR en su jurisdicción.', 'Ley 99, art. 31 num. 18'),
]
M09 = MOD('M09', '9', 'Planificación del recurso hídrico y gestión del riesgo', 'POMCA, determinantes, POT, PUEAA, PGAR y riesgo por inundaciones.', '#C2F0EA', 'oficial', ['250015'],
  {'250015': [3, 4, 8, 9]}, 'OPEC 250015: funciones 3, 4, 8 y 9; conocimientos «PGAR y Plan de Acción» y «POT de los municipios».', 2,
  m09_micro, m09_mapa, m09_audio, m09_qs, m09_cards)

# ======================= M10 PQRSD Y CPACA =======================
m10_micro = [
L('M10L1', 'Términos del derecho de petición', '''
| Modalidad | Término (Ley 1755, art. 14) |
|---|---|
| Regla general | **15 días** |
| Documentos e información | **10 días**; si no responde, no puede negarlos y entrega copias en **3 días** |
| Consultas | **30 días** |
| Entre autoridades (art. 30) | **10 días** |

**Prórroga:** si no puede responder a tiempo, informa **antes del vencimiento**, explica el motivo y fija un plazo razonable que **no exceda el doble** del inicial.

**Información ambiental:** 10 días hábiles (Ley 99, art. 74).
''', rec='15 general · 10 documentos · 30 consultas · prórroga ≤ doble, avisada antes.', fuentes=['L1755']),
L('M10L2', 'Incompletas, desistimiento y falta de competencia', '''
- **Incompleta (art. 17):** se requiere al peticionario **dentro de los 10 días** siguientes a la radicación; tiene **1 mes** para completarla, prorrogable **por un término igual** si lo pide antes de vencer. Si no cumple, **desistimiento tácito** por **acto motivado**, notificado personalmente, contra el que solo procede **reposición**. Nunca se devuelve una petición por estar incompleta.
- **Falta de competencia (art. 21):** si es verbal, se informa de inmediato; si es escrita, se **remite dentro de los 5 días** siguientes al competente, **con copia al peticionario**.

**Conexión con el cargo:** el profesional de recurso hídrico responde peticiones técnicas (visitas por queja, F11) con los mismos términos. La respuesta debe ser **de fondo, clara y congruente**.
''', rec='Incompleta: requiero en 10 días, 1 mes para completar. No soy competente: remito en 5.', fuentes=['L1755']),
L('M10L3', 'Notificación y recursos (CPACA)', '''
- **Citación** para notificación personal: dentro de los **5 días** siguientes a la expedición del acto (art. 68).
- **Aviso**: si a los 5 días del envío de la citación no hubo notificación personal; se entiende surtida al finalizar el **día siguiente** a la entrega (art. 69).
- **Electrónica:** solo si el administrado la **aceptó** (art. 56).
- **Recursos (arts. 74 a 76):** reposición ante quien decidió; apelación ante el superior; **queja** si se rechaza la apelación (5 días). Se interponen en la diligencia o **dentro de los 10 días** siguientes.
- **Sin recurso:** actos de trámite, preparatorios o de ejecución (art. 75).
- **Silencio negativo:** petición sin decisión en **3 meses** (art. 83); recurso sin decisión en **2 meses** (art. 86). En sancionatorios, el art. 52 da **1 año** y silencio **positivo**.
''', rec='Citación en 5, aviso tras 5, recursos en 10.', fuentes=['L1437']),
]
m10_mapa = T('PQRSD y CPACA', T('!Términos', '15 general', '10 documentos (+3 si silencio)', '30 consultas', '10 entre autoridades', 'Prórroga ≤ doble, antes de vencer'),
  T('Incompleta', 'Requerir en 10 días', '1 mes (+1)', 'Desistimiento tácito motivado'),
  T('No competente', '!Remitir en 5 días con copia'),
  T('Notificación', 'Citación 5 días', 'Aviso: surtida al día siguiente', 'Electrónica solo si se aceptó'),
  T('Recursos', '10 días', 'Trámite: sin recurso', 'Silencio: petición 3 meses, recurso 2 meses'))
m10_audio = {'t': 'Peticiones y notificaciones', 'txt': '''Quince, diez y treinta. Quince días para la regla general, diez para documentos e información y treinta para consultas. Si la entidad no entrega los documentos en diez días, ya no puede negarlos y debe entregar copias en tres días. Si no alcanza a responder, avisa antes del vencimiento, explica por qué y fija un nuevo plazo que no supere el doble.
Si la petición está incompleta, se requiere dentro de los diez días siguientes a la radicación y el peticionario tiene un mes, prorrogable por otro mes si lo pide a tiempo. Nunca se devuelve una petición por incompleta.
Si la Corporación no es competente, remite dentro de los cinco días, con copia al ciudadano.
Y en notificaciones: citación dentro de los cinco días; si no viene en cinco días, aviso; y los recursos, en la diligencia o dentro de los diez días siguientes.'''}
m10_qs = [
Q('M10q01', 'Eres Profesional Especializado de recurso hídrico en la Dirección Regional Sumapaz. Un usuario pidió copia del informe técnico de una visita y a los 10 días la regional no ha respondido ni comunicado prórroga.',
  '¿Qué consecuencia se configura?',
  [('La entidad ya no puede negar la entrega y debe dar las copias dentro de los 3 días siguientes.', 'Ley 1755, art. 14 num. 1.'),
   ('Silencio negativo que habilita a demandar.', 'Razón legal falsa: el silencio negativo general opera a los 3 meses.'),
   ('Se amplía a 15 días porque no invocó el derecho de petición.', 'Razón legal falsa: no hay que invocarlo.')],
  'Ley 1755 de 2015', 'art. 14 num. 1', 'L1755', d=2, b=3, f='quepasa', r='Documentos: 10 días; si no, copias en 3.'),
Q('M10q02', 'Una petición técnica sobre el caudal de una concesión vence mañana y el área no termina el análisis. El coordinador propone «responder cuando esté listo».',
  '¿Qué procede?',
  [('Informar hoy al peticionario el motivo de la demora y el plazo de respuesta, que no puede exceder el doble del inicial.', 'Ley 1755, art. 14, parágrafo.'),
   ('Responder cuando esté listo, porque la respuesta de fondo es lo importante.', 'Inacción: incumple el término y el deber de informar.'),
   ('Archivar la petición y pedirle que la radique de nuevo.', 'Atajo sin sustento legal.')],
  'Ley 1755 de 2015', 'art. 14, parágrafo', 'L1755', d=2, b=3, f='mejor', r='Prórroga: antes de vencer, motivada, ≤ doble.'),
Q('M10q03', 'Una solicitud de visita por presunta captación ilegal llega sin la ubicación del predio. Pasaron 4 días desde la radicación.',
  '¿Qué debes hacer?',
  [('Requerir al peticionario dentro de los 10 días siguientes a la radicación para que la complete en un mes.', 'Ley 1755, art. 17.'),
   ('Devolverla por incompleta.', 'Razón legal falsa: no se devuelven peticiones incompletas.'),
   ('Archivarla por desistimiento tácito.', 'Atajo: el desistimiento solo procede tras el requerimiento y el vencimiento del plazo.')],
  'Ley 1755 de 2015', 'art. 17', 'L1755', d=2, b=3, f='quesigue', r='Incompleta: requerir en 10 días.'),
Q('M10q04', 'Se expidió hoy una resolución que impone obligaciones a un usuario de vertimientos de La Mesa, que no aceptó notificación electrónica y cuya dirección consta en el expediente.',
  '¿Qué procede?',
  [('Enviarle citación dentro de los 5 días siguientes para notificarlo personalmente.', 'CPACA, arts. 56 y 68.'),
   ('Darlo por notificado al cargar el acto en el aplicativo.', 'Atajo: sin aceptación del medio electrónico no hay notificación.'),
   ('Publicar la resolución en la web por cinco días.', 'Razón legal falsa: la publicación es para destinatarios desconocidos.')],
  'Ley 1437 de 2011', 'arts. 56 y 68', 'L1437', d=2, b=3, f='quesigue', r='Citación en 5 días.'),
Q('M10q05', 'Un usuario presenta reposición contra el auto que dio inicio a su trámite de permiso de vertimientos y ordenó una visita.',
  '¿Qué procede?',
  [('Indicar que no procede: es un acto de trámite.', 'CPACA, art. 75.'),
   ('Resolverlo de fondo en dos meses.', 'Razón legal falsa.'),
   ('Tramitarlo como apelación.', 'Cambiar el recurso no cambia la naturaleza del acto.')],
  'Ley 1437 de 2011', 'art. 75', 'L1437', d=2, b=3, f='quepasa', r='Acto de trámite: sin recurso.'),
]
m10_cards = [
C('Término general de petición.', '15 días.', 'Ley 1755, art. 14'),
C('Petición de documentos sin respuesta en 10 días.', 'No puede negarlos; copias en 3 días.', 'Ley 1755, art. 14'),
C('Término de consultas.', '30 días.', 'Ley 1755, art. 14'),
C('Prórroga de respuesta.', 'Antes de vencer, motivada, máximo el doble.', 'Ley 1755, art. 14 par.'),
C('Petición incompleta.', 'Requerir en 10 días; 1 mes (+1) para completar.', 'Ley 1755, art. 17'),
C('Petición que no es de la CAR.', 'Remitir en 5 días con copia.', 'Ley 1755, art. 21'),
C('Plazo para recurrir.', 'En la diligencia o 10 días siguientes.', 'CPACA, art. 76'),
]
M10 = MOD('M10', '10', 'Derecho de petición, PQRSD y CPACA', 'Términos, incompletas, remisión por competencia, notificación, recursos y silencio.', '#E8D9FF', 'mixto', ['250013','T'],
  {'250013': [1, 7], '250015': [11]}, 'Oficial para la OPEC 250013 (conocimiento «normatividad de PQRSD»); transversal e inferido para la 250015 (F11: peticiones asignadas).', 2,
  m10_micro, m10_mapa, m10_audio, m10_qs, m10_cards)

# ======================= M11 INFORMES TÉCNICOS Y VISITAS =======================
m11_micro = [
L('M11L1', 'El informe técnico de visita', '''
El informe técnico es la **prueba** que sostiene una concesión, un permiso, una medida preventiva o un pliego de cargos (la Guía PGN exige que la medida tenga **justificación técnica** y que los cargos se motiven en el **informe técnico**). Estructura útil:

1. **Antecedentes:** radicado, expediente, solicitud o queja, actos previos.
2. **Objetivo** de la visita.
3. **Localización:** municipio, vereda, predio y **coordenadas** con su sistema de referencia (MAGNA-SIRGAS), más fecha y hora.
4. **Metodología:** recorrido, equipos, mediciones (aforo, parámetros de campo), muestras y cadena de custodia.
5. **Observaciones y hallazgos:** hechos verificables, no opiniones.
6. **Registro fotográfico** georreferenciado con descripción.
7. **Análisis técnico y normativo:** comparación con el acto administrativo o la norma.
8. **Conclusiones** y **concepto o recomendaciones** (otorgar, negar, requerir, imponer medida, iniciar sancionatorio).

| Bien escrito | Mal escrito |
|---|---|
| «Se observó una manguera de 2" que capta en el punto X; caudal aforado 1,8 L/s» | «Se capta mucha agua» |
| «No se evidenció sistema de tratamiento» | «El usuario es irresponsable» |
''', rec='Hechos medibles, ubicados y fotografiados; la norma al lado; la recomendación al final.', trampa='Opinar sobre la persona en lugar de describir el hecho debilita la prueba.', fuentes=['GPGN'], tipo='mixto'),
L('M11L2', 'Información geográfica y sistemas corporativos', '''
- **Sistema de referencia oficial:** MAGNA-SIRGAS; la proyección cartográfica oficial vigente es el **Origen Nacional** (CTM12), adoptada por el IGAC. Registra siempre el sistema en el informe.
- **Formatos:** GeoPackage o shapefile para vectores; GeoTIFF para ráster. **WMS** entrega imágenes de mapas; **WFS** entrega los objetos con sus atributos.
- **Análisis típicos:** buffer de 30 m o 100 m para áreas forestales protectoras; intersección de predios con rondas o POMCA; cálculo de áreas intervenidas.
- **Sistemas de la CAR** (OPEC 250013): SAE, SIDCAR y SAC, donde se reportan las gestiones; en el nivel nacional, el SIAC y el SIRH con el Registro de Usuarios del Recurso Hídrico.
''', rec='Coordenadas sin sistema de referencia no sirven como prueba.', fuentes=[], v=False, tipo='inferido'),
]
m11_mapa = T('Informe técnico', T('Estructura', 'Antecedentes', 'Objetivo', '!Localización con coordenadas y sistema', 'Metodología', '!Hallazgos verificables', 'Fotos georreferenciadas', 'Análisis normativo', 'Concepto'),
  T('Usos', 'Otorgar o negar', 'Medida preventiva', 'Cargos', 'Respuesta a petición'),
  T('SIG', 'MAGNA-SIRGAS / Origen Nacional', 'WMS (imagen) y WFS (datos)', 'Buffer de rondas', 'Intersección con POMCA'))
m11_audio = {'t': 'Cómo se escribe un informe que aguanta un sancionatorio', 'txt': '''Un informe técnico es una prueba. Por eso describe hechos, no opiniones. En lugar de «se capta mucha agua», escribe: «manguera de dos pulgadas en el punto con coordenadas tal, caudal aforado de uno coma ocho litros por segundo». En lugar de «el usuario es irresponsable», escribe: «no se evidenció sistema de tratamiento».
La estructura que funciona: antecedentes, objetivo, localización con coordenadas y su sistema de referencia, metodología, hallazgos, registro fotográfico, análisis frente a la norma o al acto administrativo, y al final el concepto: otorgar, negar, requerir, imponer medida o iniciar el procedimiento.
Si el informe va a soportar una medida preventiva o un pliego de cargos, cada hallazgo debe poder verificarse: dónde, cuándo, cómo se midió y con qué evidencia.'''}
m11_qs = [
Q('M11q01', 'Revisas el borrador de un informe de visita en Villeta que concluye: «el usuario capta demasiada agua y es irresponsable con la comunidad». No hay coordenadas ni aforo.',
  '¿Qué ajuste es prioritario?',
  [('Reemplazar las apreciaciones por hechos medibles: punto georreferenciado, tipo de captación y caudal aforado.', 'Un informe técnico que soporta decisiones y sanciones describe hechos verificables (Guía PGN: justificación técnica de la medida y motivación de cargos).'),
   ('Agregar más adjetivos para reforzar la gravedad.', 'Atajo: refuerza la opinión, no la prueba.'),
   ('Mantenerlo, porque el profesional tiene la experiencia para concluir.', 'Inacción: la experiencia no suple la evidencia.')],
  'Guía PGN 2024 (motivación técnica)', 'informe técnico', 'GPGN', d=2, b=4, f='mejor', r='Hechos, no adjetivos.', opec=BOTH),
Q('M11q02', 'Un contratista entrega coordenadas de un punto de vertimiento sin indicar el sistema de referencia ni la proyección.',
  '¿Cuál es el problema?',
  [('Que no se puede ubicar el punto con certeza ni cruzarlo con otras capas; hay que registrar el sistema (MAGNA-SIRGAS y su proyección).', 'Sin sistema de referencia, las coordenadas pueden corresponder a lugares distintos.'),
   ('Ninguno, porque todas las coordenadas en Colombia son iguales.', 'Razón técnica falsa.'),
   ('Que debe expresarlas en grados, minutos y segundos.', 'Cierta pero no responde: el formato no sustituye la referencia.')],
  'Conocimiento técnico SIG', 'sistema de referencia', '', d=1, b=3, f='quepasa', r='Coordenada sin sistema = dato inválido.', opec=BOTH, fuente='Conocimiento técnico (IGAC)'),
Q('M11q03', 'Necesitas mostrar en una reunión con la alcaldía de Fusagasugá las rondas y los predios para que puedan consultar los atributos de cada polígono desde su propio SIG.',
  '¿Qué servicio geográfico es el adecuado?',
  [('Un servicio WFS, que entrega los objetos vectoriales con sus atributos.', 'WFS publica entidades con atributos; WMS publica imágenes del mapa.'),
   ('Un servicio WMS, que es suficiente para consultar atributos.', 'Confunde: el WMS entrega una imagen.'),
   ('Un PDF del mapa con la tabla de atributos impresa.', 'Atajo: no permite integrar los datos en el SIG de la alcaldía.')],
  'Conocimiento técnico SIG (OGC)', 'WMS y WFS', '', d=2, b=3, f='mejor', r='WMS: imagen. WFS: datos.', opec=BOTH, fuente='Conocimiento técnico (estándares OGC)'),
]
m11_cards = [
C('Partes del informe técnico.', 'Antecedentes, objetivo, localización, metodología, hallazgos, fotos, análisis normativo, concepto.', 'Buenas prácticas'),
C('Sistema de referencia oficial en Colombia.', 'MAGNA-SIRGAS; proyección Origen Nacional (CTM12).', 'IGAC'),
C('WMS frente a WFS.', 'WMS: imagen del mapa. WFS: objetos con atributos.', 'OGC'),
C('Buffer para área forestal protectora de nacimiento.', '100 m a la redonda.', 'Decreto 1076, art. 2.2.1.1.18.2'),
]
M11 = MOD('M11', '11', 'Visitas, informes técnicos y SIG', 'Estructura del informe, evidencia, coordenadas, servicios geográficos y sistemas corporativos.', '#F0E2C8', 'mixto', ['T'],
  {'250015': [5, 10, 11], '250013': [2, 4]}, 'Conocimientos «elaboración de informes técnicos y normativos» y «sistemas de información ambiental, geográfico y corporativos».', 1,
  m11_micro, m11_mapa, m11_audio, m11_qs, m11_cards)

MODS = [M01, M06, M09, M10, M11]
