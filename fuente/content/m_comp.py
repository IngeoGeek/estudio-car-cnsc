# -*- coding: utf-8 -*-
from _h import Q, C, L, T, MOD, BOTH, H, SAC

# ======================= M14 COMPETENCIAS COMPORTAMENTALES =======================
m14_micro = [
L('M14L1', 'Las competencias de tu OPEC', '''
**Comunes (art. 2.2.4.7):**
| Competencia | En una frase |
|---|---|
| Aprendizaje continuo | Se actualiza en normas, tecnologías y métodos; comparte lo que sabe |
| Orientación a resultados | Cumple con eficacia, calidad y oportunidad; mide y reduce riesgos |
| Orientación al usuario y al ciudadano | Atiende a tiempo, escucha, informa con veracidad, lenguaje incluyente |
| Compromiso con la organización | Alinea su conducta con las metas; antepone lo institucional a lo personal |
| Trabajo en equipo | Cumple compromisos, respeta opiniones, se comunica directo y con respeto |
| Adaptación al cambio | Asume con flexibilidad nuevas decisiones y procedimientos |

**Nivel profesional (art. 2.2.4.8):**
| Competencia | En una frase |
|---|---|
| Aporte técnico-profesional | Pone su saber especializado al servicio de la entidad; anticipa problemas y propone soluciones |
| Comunicación efectiva | Escribe y habla con claridad; responde de inmediato cada comunicación |
| Gestión de procedimientos | Ejecuta según procedimientos y propone mejoras |
| Instrumentación de decisiones | Decide lo suyo con información válida; sabe qué elevar al superior |

Con personal a cargo: **dirección y desarrollo de personal** y **toma de decisiones**.
''', rec='La mejor respuesta: norma + procedimiento + ciudadano + registro + escalar por el canal formal.', fuentes=['D815']),
L('M14L2', 'Cómo se responde un juicio situacional', '''
**Regla de los 30 segundos:**
1. Descarta lo **pasivo**: esperar, trasladar sin gestionar, «eso no me toca».
2. Descarta lo **extralimitado**: decidir lo que no le corresponde, saltarse el procedimiento «para agilizar», amenazar sin tener mando.
3. Elige la conducta que **cumple la norma**, **no perjudica al ciudadano**, **deja registro** y **escala por el canal formal** cuando no es su decisión.

**Silla correcta:** respondes como servidor de la CAR, no como consultor del usuario. La opción que «le soluciona la vida al particular» suele ser el distractor.

**Escala de acuerdo (si la prueba usa ese formato):** si el ítem habla de **aprender** más allá de sus funciones, de acuerdo; si habla de **actuar o decidir** fuera de sus funciones, en desacuerdo (Constitución, arts. 6 y 121).
''', rec='Ni pasivo ni extralimitado: procedimiento, ciudadano, registro y canal formal.', trampa='«Para ayudar al usuario» no justifica alterar fechas, saltar turnos ni decidir sin competencia.', fuentes=['D815'], tipo='mixto'),
]
m14_mapa = T('Competencias comportamentales', T('Comunes', 'Aprendizaje continuo', 'Orientación a resultados', '!Orientación al usuario y al ciudadano', 'Compromiso con la organización', 'Trabajo en equipo', 'Adaptación al cambio'),
  T('Nivel profesional', '!Aporte técnico-profesional', 'Comunicación efectiva', 'Gestión de procedimientos', '!Instrumentación de decisiones'),
  T('Cómo responder', 'Descartar lo pasivo', 'Descartar lo extralimitado', '!Norma + ciudadano + registro + canal formal'))
m14_audio = {'t': 'Juicio situacional en tres pasos', 'txt': '''En las preguntas de comportamiento casi siempre hay una opción pasiva, una extralimitada y una correcta. La pasiva espera, traslada sin gestionar o dice «eso no me toca». La extralimitada decide lo que no le corresponde o se salta el procedimiento para agilizar. La correcta cumple la norma, no perjudica al ciudadano, deja registro y escala por el canal formal cuando la decisión no es suya.
Ejemplo: tu coordinador te pide usar una plantilla de notificación que omite los recursos. La respuesta correcta no es usarla en silencio ni cambiarla por tu cuenta: es advertir por escrito, con la norma, y proponer el ajuste. Eso es aporte técnico profesional y comunicación efectiva.'''}
m14_qs = [
Q('M14q01', 'Eres Profesional Especializado de recurso hídrico. Tu jefe te pide firmar un informe técnico de una visita que hizo otro profesional, porque él salió a vacaciones y «el informe ya está listo».',
  '¿Cuál es la actuación más adecuada?',
  [('Explicar que solo puedes firmar lo que verificaste; proponer revisar el expediente o hacer una visita de verificación y dejar constancia.', 'Instrumentación de decisiones y gestión de procedimientos: decide con información válida y rigurosa; el informe técnico es prueba.'),
   ('Firmarlo, porque el jefe lo ordenó y el informe parece correcto.', 'Inacción crítica: asume responsabilidad sobre hechos que no constató.'),
   ('Negarte y no hacer nada más.', 'Pasivo: no propone solución ni gestiona.')],
  'Decreto 815 de 2018 (Decreto 1083 de 2015)', 'arts. 2.2.4.7 y 2.2.4.8', 'D815', d=2, b=5, f='mejor', r='Firmo lo que verifiqué; propongo cómo verificar.', k='comp'),
Q('M14q02', 'En una reunión de la Dirección Regional Sumapaz se adopta un nuevo procedimiento digital de seguimiento a concesiones. Varios compañeros se quejan y dicen que seguirán con el formato en papel.',
  '¿Qué conducta refleja la adaptación al cambio?',
  [('Aplicar el nuevo procedimiento, aprender la herramienta y apoyar a los compañeros a adoptarla, reportando las fallas por el canal formal.', 'Adaptación al cambio: apoya la implementación de nuevas decisiones y procedimientos e impulsa al grupo.'),
   ('Usar ambos formatos indefinidamente para no generar conflicto.', 'Atajo: duplica el trabajo y no adopta el cambio.'),
   ('Seguir con el papel hasta que el sistema funcione perfecto.', 'Resistencia pasiva.')],
  'Decreto 815 de 2018 (Decreto 1083 de 2015)', 'arts. 2.2.4.7 y 2.2.4.8', 'D815', d=1, b=3, f='mejor', r='Cambio: lo adopto, aprendo y ayudo.', k='comp'),
Q('M14q03', 'Un usuario de Fusagasugá llega molesto porque lleva dos meses esperando la visita de su concesión. Te grita en la ventanilla.',
  '¿Cuál es la actuación más adecuada?',
  [('Escucharlo con respeto, revisar el estado del trámite en el sistema, informarle con claridad la etapa y el plazo, y dejar registro de la atención.', 'Orientación al usuario y al ciudadano y comunicación efectiva: escucha activa, información veraz y oportuna.'),
   ('Pedirle que se calme o que vuelva otro día.', 'Pasivo: no resuelve la necesidad.'),
   ('Prometerle la visita para mañana aunque no esté programada.', 'Extralimitación: promete lo que no depende de él y afecta a otros usuarios.')],
  'Decreto 815 de 2018 (Decreto 1083 de 2015)', 'arts. 2.2.4.7 y 2.2.4.8', 'D815', d=1, b=3, f='mejor', r='Escucho, verifico, informo y registro.', k='comp'),
Q('M14q04', 'Detectas que en los informes de seguimiento de tu regional se usa una tabla de límites de vertimiento que corresponde a otro sector productivo.',
  '¿Qué demuestra aporte técnico-profesional?',
  [('Informar por escrito al jefe con la tabla correcta de la Resolución 631 y proponer revisar los informes afectados.', 'Aporte técnico-profesional: anticipa problemas desde su conocimiento y propone soluciones.'),
   ('Corregir solo tus propios informes.', 'Parcial: deja el error en los demás.'),
   ('Publicar el error en el chat general del área.', 'Comunicación inadecuada: no usa el canal formal.')],
  'Decreto 815 de 2018 (Decreto 1083 de 2015)', 'arts. 2.2.4.7 y 2.2.4.8', 'D815', d=2, b=5, f='mejor', r='Detecto, sustento y propongo.', k='comp'),
Q('M14q05', 'Debes decidir si recomiendas una medida preventiva en una visita. Tienes evidencia fotográfica y un aforo, pero el usuario presiona para que «lo dejes pasar esta vez».',
  '¿Qué conducta corresponde a instrumentación de decisiones?',
  [('Decidir con base en la evidencia y la norma, con criterios objetivos, y asumir la decisión dejando constancia.', 'Instrumentación de decisiones: información válida y rigurosa, criterios objetivos, asume los efectos.'),
   ('Consultar al usuario qué medida prefiere.', 'Silla equivocada.'),
   ('Postergar la decisión hasta tener la opinión de todos los compañeros.', 'Pasivo: dilata una decisión que es suya.')],
  'Decreto 815 de 2018 (Decreto 1083 de 2015)', 'arts. 2.2.4.7 y 2.2.4.8', 'D815', d=2, b=5, f='mejor', r='Evidencia + norma + criterio objetivo.', k='comp'),
Q('M14q06', 'Un compañero nuevo de la Dirección Regional Gualivá no sabe hacer aforos con correntómetro y debe salir mañana a campo.',
  '¿Qué conducta refleja trabajo en equipo?',
  [('Explicarle el método, acompañarlo en el primer aforo si es posible y compartir el formato que usas.', 'Trabajo en equipo: integra a los nuevos y facilita su adaptación; aprendizaje continuo: comparte conocimientos.'),
   ('Decirle que lea el manual, porque cada uno responde por sus tareas.', 'Pasivo.'),
   ('Hacer tú su visita para evitar errores.', 'Extralimitación: asume funciones ajenas y no desarrolla al compañero.')],
  'Decreto 815 de 2018 (Decreto 1083 de 2015)', 'arts. 2.2.4.7 y 2.2.4.8', 'D815', d=1, b=3, f='mejor', r='Integro y enseño.', k='comp'),
]
m14_cards = [
C('Competencias comunes (6).', 'Aprendizaje continuo, orientación a resultados, orientación al usuario, compromiso, trabajo en equipo, adaptación al cambio.', 'Decreto 1083, art. 2.2.4.7'),
C('Competencias del nivel profesional (4).', 'Aporte técnico-profesional, comunicación efectiva, gestión de procedimientos, instrumentación de decisiones.', 'Decreto 1083, art. 2.2.4.8'),
C('Instrumentación de decisiones.', 'Decidir lo propio con información válida; saber qué elevar al superior.', 'Decreto 1083, art. 2.2.4.8'),
C('Aporte técnico-profesional.', 'Pone su saber especializado; anticipa problemas y propone soluciones.', 'Decreto 1083, art. 2.2.4.8'),
C('Regla del juicio situacional.', 'Ni pasivo ni extralimitado: norma, ciudadano, registro y canal formal.', 'Método'),
]
M14 = MOD('M14', '14', 'Competencias comportamentales', 'Decreto 815 de 2018: comunes y del nivel profesional, con juicio situacional.', '#F6D6FF', 'oficial', ['T'],
  {}, 'Listadas en ambas OPEC (Decreto 815 de 2018).', 1, m14_micro, m14_mapa, m14_audio, m14_qs, m14_cards)

# ======================= M15 TÉRMINOS COMPARADOS =======================
m15_micro = [
L('M15L1', 'Términos que se confunden', '''
| Se confunde… | …con | La diferencia |
|---|---|---|
| Caducidad (20 años) | Duración máxima (5 años) | Caducidad: para **iniciar**. Duración: para **terminar** lo iniciado |
| Legalizar flagrancia (3 días) | Traslado a prevención (5 días hábiles) | 3 días: la CAR legaliza su acta. 5 días: otra autoridad traslada a la CAR |
| Mérito tras flagrancia (10 días) | Descargos (10 días hábiles) | Uno lo cumple la CAR; el otro, el investigado |
| Pruebas sancionatorio (30 + 60) | Pruebas en recursos CPACA (≤ 30) | Distinta norma |
| Estudio del vertimiento (30 días hábiles) | Visita del EIA (20 días hábiles) | Distinto trámite |
| Decisión de concesión (15 días) | Decisión de vertimiento (20 días hábiles) | Distinto trámite |
| Petición documentos (10 días) | Información ambiental (10 días hábiles) | Coinciden en 10 |
| Silencio en peticiones (3 meses, negativo) | Silencio en recursos sancionatorios (1 año, positivo) | CPACA arts. 83 y 52 |

Abre **Más → Tabla de términos** para ver todos en una sola pantalla.
''', rec='Pregúntate siempre: ¿quién cumple el plazo y en qué trámite?', fuentes=['L1333', 'L1755', 'D1076V', 'D1076P', 'D1076L', 'L1437']),
]
m15_mapa = T('Términos clave', T('Sancionatorio', '3 días legalizar', '5 días hábiles traslado', '10 días mérito', '6 meses indagación', '10 días hábiles descargos', '30 + 60 pruebas', '80 días decisión', '!5 años duración / 20 años caducidad'),
  T('Agua', 'Concesión: aviso 10, pruebas 30, decisión 15', '!Vertimiento: 10·10·30·8·20', 'Permisos ≤ 10 años'),
  T('Peticiones', '15 / 10 / 30', 'Remisión 5', 'Incompleta: 10 y 1 mes'),
  T('Licencia', 'Visita 20', 'Reunión 10', 'Decisión 30', 'ICA 3 meses'))
m15_audio = {'t': 'La cadena de números del examen', 'txt': '''Repite conmigo. Sancionatorio: tres días para legalizar el acta de flagrancia; cinco días hábiles para que otra autoridad traslade su medida; diez días para decidir si hay mérito; seis meses de indagación; diez días hábiles de descargos; treinta días de pruebas, prorrogables hasta sesenta; ochenta días para decidir; cinco años de duración máxima y veinte de caducidad.
Vertimientos: diez, diez, treinta, ocho y veinte días hábiles, y hasta diez años de permiso.
Concesión: aviso diez días antes de la visita, pruebas hasta treinta días, decisión en quince, y hasta diez años, o cincuenta si es servicio público.
Peticiones: quince, diez y treinta; remisión en cinco.
Licencia: visita en veinte días hábiles, reunión en diez, decisión en treinta.'''}
m15_qs = [
Q('M15q01', 'Un investigado sostiene que, como la caducidad es de 20 años, la CAR puede tardar lo que quiera en terminar el sancionatorio que inició hace 6 años.',
  '¿Qué le respondes?',
  [('Que una cosa es la caducidad para iniciar (20 años) y otra la duración máxima del procedimiento iniciado (5 años, prorrogables).', 'Ley 1333, art. 10 y su parágrafo (Ley 2387, art. 18).'),
   ('Que tiene razón: mientras no pasen 20 años no hay límite.', 'Confunde las dos figuras.'),
   ('Que el límite es de 3 años, como en el CPACA.', 'Norma general desplazada.')],
  'Ley 1333 de 2009 (Ley 2387 de 2024)', 'art. 10', 'L2387', d=3, b=4, f='contrastado', r='20 para iniciar; 5 para terminar.'),
Q('M15q02', 'Un compañero confunde los plazos: dice que el acta de flagrancia se legaliza en 5 días hábiles.',
  '¿Cuál es la corrección?',
  [('El acta de flagrancia se legaliza en máximo 3 días; los 5 días hábiles son para que otra autoridad traslade su medida a prevención.', 'Ley 1333, arts. 15 y 2 parágrafo.'),
   ('Tiene razón: ambos plazos son de 5 días hábiles.', 'Atajo.'),
   ('El acta se legaliza en 10 días, junto con la decisión de mérito.', 'Confunde con el art. 16.')],
  'Ley 1333 de 2009', 'arts. 2 par. y 15', 'L1333', d=2, b=4, f='contrastado', r='3 legalizo; 5 me trasladan.'),
Q('M15q03', 'En la misma semana te llegan: una solicitud de permiso de vertimiento con auto de inicio publicado y una concesión con visita ya practicada sin pruebas.',
  '¿Qué plazos corren?',
  [('30 días hábiles para estudiar y visitar el vertimiento; 15 días para decidir la concesión.', 'Decreto 1076, arts. 2.2.3.3.5.5 num. 3 y 2.2.3.2.9.8.'),
   ('15 días para ambos, por ser trámites de agua.', 'Atajo: iguala trámites distintos.'),
   ('20 días hábiles para ambos, como la resolución del vertimiento.', 'Mezcla etapas.')],
  'Decreto 1076 de 2015', 'arts. 2.2.3.3.5.5 y 2.2.3.2.9.8', 'D1076V', d=3, b=4, f='contrastado', r='Vertimiento: 30 para estudiar. Concesión: 15 para decidir.', opec=H),
]
m15_cards = [
C('Caducidad vs. duración máxima.', '20 años para iniciar; 5 años para terminar lo iniciado.', 'Ley 1333, art. 10'),
C('3 días vs. 5 días hábiles.', '3: legalizar flagrancia. 5: traslado de medida a prevención.', 'Ley 1333, arts. 15 y 2'),
C('Silencio en petición vs. en recurso sancionatorio.', 'Petición: 3 meses, negativo. Recurso sancionatorio: 1 año, positivo.', 'CPACA, arts. 83 y 52'),
]
M15 = MOD('M15', '15', 'Términos comparados', 'Los plazos que más se confunden, lado a lado.', '#E2E2E2', 'oficial', ['T'],
  {}, 'Síntesis de los módulos oficiales.', 0.5, m15_micro, m15_mapa, m15_audio, m15_qs, m15_cards)

MODS = [M14, M15]
