# -*- coding: utf-8 -*-
"""M16 · Servicio al ciudadano, peticiones verbales y participación ambiental (OPEC 250013 sobre todo)."""
from _h import Q, C, L, T, MOD

FP = "https://www.funcionpublica.gov.co/eva/gestornormativo/"

def LB(id, norma, titulo, ent, url, arts, vig='', nota='', v=True):
    return {"id": id, "norma": norma, "titulo": titulo, "ent": ent, "url": url, "arts": [{"a": a, "r": r} for a, r in arts], "vig": vig, "nota": nota, "v": v}

LIB = [
 LB("D1166", "Decreto 1166 de 2016 (Decreto 1069 de 2015, arts. 2.2.3.12.1 a 2.2.3.12.14)", "Peticiones verbales: presentación, radicación y constancia", "Función Pública · Gestor Normativo",
    FP + "norma_pdf.php?i=73693",
    [("2.2.3.12.1", "Regula las peticiones verbales presentadas en persona, por teléfono, por medios electrónicos o por cualquier medio idóneo para transferir la voz."),
     ("2.2.3.12.2", "Cada autoridad centraliza en una sola oficina o dependencia la recepción de las peticiones verbales, con personal suficiente que conozca las competencias de la entidad; las telefónicas, en la línea de atención; los medios tecnológicos se habilitan aun fuera del horario."),
     ("2.2.3.12.3", "Constancia que se radica de inmediato, con mínimo: radicado, fecha y hora, identificación y dirección del peticionario, objeto, razones (su omisión no impide radicar), anexos (si faltan, se le dice sin rechazar la radicación), funcionario responsable y constancia explícita de que fue verbal. Si el peticionario la pide, se le entrega copia."),
     ("2.2.3.12.4", "La respuesta se da en los plazos legales; si es verbal, se deja en la constancia. No se exige constancia cuando solo se orienta sobre a dónde acudir."),
     ("2.2.3.12.6", "Sistema de turnos para la atención ordenada de peticiones verbales."),
     ("2.2.3.12.7", "Si la autoridad no es competente, lo informa en el mismo acto y orienta; si el peticionario insiste, la petición se radica y se tramita."),
     ("2.2.3.12.8", "Medidas de inclusión: atención prioritaria y diferencial para personas con discapacidad, en situación de vulnerabilidad o de especial protección."),
     ("2.2.3.12.9", "Peticiones verbales en lengua nativa o dialecto oficial; si no hay intérprete, se deja constancia y se graba la petición para traducirla y responderla."),
     ("2.2.3.12.10", "La solicitud verbal de acceso a información pública, una vez radicada, se responde por escrito (Ley 1712, art. 26)."),
     ("2.2.3.12.12", "El funcionario no puede negar la recepción y radicación con la excusa de que se exige un documento escrito, salvo que la petición lo requiera; en ese caso ofrece formularios sin costo.")]),
 LB("L1474", "Ley 1474 de 2011 (Estatuto Anticorrupción), art. 76", "Oficina de quejas, sugerencias y reclamos", "Función Pública · Gestor Normativo",
    FP + "norma.php?i=43292",
    [("Art. 76", "En toda entidad pública debe existir al menos una dependencia que reciba, tramite y resuelva las quejas, sugerencias y reclamos relacionados con la misión. La Oficina de Control Interno vigila que la atención se preste conforme a la ley y rinde a la administración un informe semestral. La página web principal debe tener un enlace de quejas, sugerencias y reclamos de fácil acceso y un espacio para denunciar actos de corrupción de los funcionarios.")],
    nota="El Decreto 2641 de 2012 reglamentó los artículos 73 y 76."),
 LB("ESCAZU", "Ley 2273 de 2022 (Acuerdo de Escazú)", "Acceso a la información, participación pública y acceso a la justicia en asuntos ambientales", "Minambiente",
    "https://www.minambiente.gov.co/acuerdo-de-escazu/",
    [("Pilares", "Acceso a la información ambiental (arts. 5 y 6), participación pública en decisiones ambientales (art. 7), acceso a la justicia (art. 8) y protección de personas defensoras de derechos humanos en asuntos ambientales (art. 9)."),
     ("Art. 5", "Respuesta a solicitudes de información ambiental con la máxima celeridad, en un plazo no superior a 30 días hábiles, prorrogable en circunstancias excepcionales hasta 10 días hábiles. En Colombia rige el plazo nacional más garantista de 10 días hábiles (Ley 99, art. 74)."),
     ("Vigencia", "Declarada exequible por la Corte Constitucional en la Sentencia C-359 de 2024.")]),
 LB("APA", "Decreto 1076 de 2015, arts. 2.2.2.4.1.1 y ss. (antes Decreto 330 de 2007); Ley 99 de 1993, art. 72", "Audiencias públicas ambientales", "ANLA · Eureka (instructivo APA)",
    "https://www.anla.gov.co/wanla/eureka/gestion-del-conocimiento/cartillas/instructivo-audiencias-publicas-ambientales-apa-participacion-ciudadana-en-materia-ambiental",
    [("Objeto", "Dar a conocer a la comunidad y a las entidades la solicitud de licencias, permisos o concesiones ambientales, o un proyecto, obra o actividad, sus impactos y medidas de manejo, y recibir opiniones, informaciones y documentos."),
     ("Quién la solicita", "El Procurador General o el delegado para asuntos ambientales y agrarios, el Defensor del Pueblo, el Ministro de Ambiente, los directores de las demás autoridades ambientales, los gobernadores, los alcaldes, o por lo menos 100 personas o 3 entidades sin ánimo de lucro."),
     ("Convocatoria", "Por acto motivado y edicto, expedido con al menos 30 días de anticipación a la toma de la decisión; el edicto se fija 10 días."),
     ("Costos", "Los asume el responsable o interesado en el proyecto, obra o actividad.")]),
]

L1437_EXTRA = [
 ("Art. 5 num. 6", "Atención especial y preferente a personas en situación de discapacidad, niños, niñas, adolescentes, mujeres gestantes, adultos mayores y, en general, personas en estado de indefensión o debilidad manifiesta."),
 ("Art. 7", "Deberes en la atención al público: trato respetuoso, considerado y diligente; atención personal mínimo 40 horas a la semana; atender a todas las personas que ingresaron dentro del horario; sistema de turnos (sin perjuicio de la atención preferente); expedir, hacer visible y actualizar anualmente la carta de trato digno; dependencias especializadas para quejas, reclamos y orientación."),
]

micro = [
L('M16L1', 'Deberes de atención al ciudadano', '''
| Deber | Regla | Norma |
|---|---|---|
| Horario | Atención personal **mínimo 40 horas a la semana** | CPACA, art. 7 num. 2 |
| Cierre | Se atiende a **todos los que ingresaron dentro del horario** | art. 7 num. 3 |
| Turnos | Sistema de turnos, **sin perjuicio de la atención preferente** | art. 7 num. 4 |
| Carta de trato digno | Expedir, hacer visible y **actualizar cada año** | art. 7 num. 5 |
| Atención preferente | Discapacidad, niños, gestantes, adultos mayores, indefensión | art. 5 num. 6 |
| Quejas y reclamos | Al menos una dependencia que reciba, tramite y resuelva; **control interno vigila e informa cada semestre**; enlace web y espacio para denunciar corrupción | Ley 1474, art. 76 |

**La lógica:** el turno ordena, pero no anula la atención preferente; y quien vigila el servicio no es el mismo que lo presta (control interno).

**Conexión con el cargo (250013, F1, F5 y F7):** orientar a los usuarios por los medios habilitados, participar en jornadas de servicio al ciudadano y responder las peticiones asignadas.
''', rec='40 horas · todos los que entraron · turno + preferente · carta cada año · control interno cada semestre.',
  trampa='Cerrar la puerta a las 5:00 con gente adentro; creer que la carta de trato digno se actualiza «cuando cambie la ley».', fuentes=['L1437', 'L1474']),
L('M16L2', 'Peticiones verbales (Decreto 1166 de 2016)', '''
- **Medios:** en persona, por teléfono, por medios electrónicos o por cualquier medio que transmita la voz.
- **Centralización:** una sola oficina recibe las verbales; las telefónicas, en la línea de atención.
- **Constancia** que se radica de inmediato. Lleva, como mínimo: radicado, fecha y hora, peticionario y su dirección, **objeto**, razones (si faltan, igual se radica), anexos (si faltan, se le dice, **sin rechazar**), **funcionario responsable** y **constancia explícita de que fue verbal**. Si la pide, se le da copia.
- **No se puede exigir escrito** como excusa para no recibir (2.2.3.12.12).
- **Solo orientar** («¿dónde tramito esto?») no exige constancia (2.2.3.12.4).
- **No competente:** se informa en el acto y se orienta; **si insiste, se radica y se tramita** (2.2.3.12.7), y luego se remite (Ley 1755, art. 21).
- **Lengua nativa:** se recibe; sin intérprete, **se graba** para traducir y responder (2.2.3.12.9).
- **Acceso a información pedido de palabra:** se radica y **se responde por escrito** (2.2.3.12.10).
''', rec='Verbal = petición: se radica con constancia; nunca «tráigalo por escrito».',
  trampa='Pedir que «lo traiga por escrito»; rechazar porque falta un anexo; no recibir porque no es competencia de la CAR cuando el ciudadano insiste.', fuentes=['D1166', 'L1755']),
L('M16L3', 'Participación y democracia ambiental', '''
| Mecanismo | Quién y cómo | Norma |
|---|---|---|
| Intervención en trámites | **Cualquier persona**, sin demostrar interés jurídico | Ley 99, art. 69 |
| Información ambiental | Respuesta en **10 días hábiles** | Ley 99, art. 74 |
| Audiencia pública ambiental | La piden Procuraduría, Defensoría, Minambiente, gobernador, alcalde, **100 personas o 3 entidades sin ánimo de lucro**; edicto con al menos **30 días** de anticipación a la decisión | Ley 99, art. 72; Decreto 1076, 2.2.2.4.1.1 y ss. |
| Acuerdo de Escazú | Información, participación, justicia y protección de defensores; información en **≤ 30 días hábiles (+10)**, pero en Colombia rige el plazo más garantista | Ley 2273 de 2022 |

**La lógica:** Escazú fija un piso regional; no rebaja las garantías nacionales que ya son mejores.

**Conexión con el cargo:** las quejas y peticiones de comunidades sobre concesiones y vertimientos suelen venir con solicitudes de intervención o de audiencia; el SAC orienta y radica, y decide el competente.
''', rec='Intervenir: cualquiera. Audiencia: 100 personas o 3 ESAL. Información ambiental: 10 días hábiles.',
  trampa='Aplicar los 30 días de Escazú en lugar de los 10 de la Ley 99; creer que la audiencia solo procede para licencias.', fuentes=['L99', 'APA', 'ESCAZU']),
L('M16L4', 'Consolidar quejas y medir la atención', '''
La función 6 de la OPEC 250013 pide **analizar y consolidar la atención de las quejas ambientales para proponer acciones** que disminuyan infracciones e impactos. En la práctica:

1. **Consolidar** por periodo: tipo (petición, queja, reclamo, sugerencia, denuncia), recurso afectado, municipio y vereda, dependencia, estado.
2. **Medir la oportunidad:** PQRSD respondidas dentro del término ÷ PQRSD cuyo término venció en el periodo × 100. Las que aún están en término no entran en el denominador.
3. **Buscar patrones:** varias quejas de distintos ciudadanos por el mismo hecho **no son reiterativas** (el art. 19 de la Ley 1755 se refiere a peticiones ya resueltas del mismo asunto); son una señal para el área técnica.
4. **Proponer acciones** con el área competente: visitas focalizadas, control y seguimiento, educación ambiental. El SAC propone; no decide el sancionatorio.
5. **Reportar** en los aplicativos corporativos (SAE, SIDCAR, SAC) y alimentar el informe semestral de control interno.

> La fórmula del indicador es una práctica de gestión, no un artículo de ley; verifica la ficha del indicador en el sistema de gestión de la CAR.
''', rec='Oportunidad = en término ÷ vencidas. Muchas quejas iguales = patrón, no reiteración.',
  trampa='Archivar como «reiterativas» quejas de distintos vecinos; meter en el denominador las PQRSD que aún están en término.', fuentes=['L1474', 'L1755'], tipo='inferido'),
]

mapa = T('Servicio al ciudadano en la CAR',
  T('!Atención (CPACA)', '40 h/semana', 'Todos los que entraron', 'Turnos + preferente', 'Carta de trato digno anual'),
  T('!Petición verbal (D. 1166)', 'Constancia y radicado', 'Nunca exigir escrito', 'Solo orientar: sin constancia', 'No competente: si insiste, radicar', 'Lengua nativa: grabar'),
  T('Quejas (Ley 1474, art. 76)', 'Dependencia que tramita', 'Control interno: informe semestral', 'Enlace web y denuncias de corrupción'),
  T('Participación ambiental', 'Intervención: cualquier persona', 'Audiencia: 100 personas o 3 ESAL', 'Información: 10 días hábiles', 'Escazú: piso regional'),
  T('Gestión', 'Consolidar por tipo y lugar', 'Oportunidad = en término ÷ vencidas', 'Proponer acciones al área técnica'))

audio = {'t': 'Servicio al ciudadano', 'txt': '''Una petición verbal es una petición. Se recibe, se deja constancia y se radica de inmediato, con el objeto, el funcionario responsable y la anotación expresa de que fue verbal. Nunca se le dice al ciudadano que lo traiga por escrito, y si falta un anexo se le informa, pero no se rechaza la radicación.
Si solo pregunta a dónde ir, se le orienta y no hace falta constancia. Si la CAR no es competente, se le dice en el acto; si insiste, se radica y se tramita. Si habla en su lengua nativa y no hay intérprete, se graba para traducirla y responderla.
En la ventanilla: cuarenta horas de atención a la semana, se atiende a todos los que entraron dentro del horario, turnos sin perjuicio de la atención preferente, y la carta de trato digno se actualiza cada año.
Las quejas tienen una dependencia que las tramita y la oficina de control interno vigila y rinde un informe cada semestre.
En participación ambiental: cualquier persona puede intervenir en un trámite; la audiencia pública la piden cien personas o tres entidades sin ánimo de lucro, entre otros; y la información ambiental se entrega en diez días hábiles, porque la ley colombiana es más garantista que los treinta días del Acuerdo de Escazú.'''}

qs = [
Q('M16q01', 'Eres Profesional Especializado del SAC en la Dirección Regional Ubaté. Un campesino de Tausa llega a la ventanilla y cuenta, de palabra, que en la finca vecina están talando un relicto de bosque junto a un nacimiento. No sabe escribir bien y viene con su nieta. Un compañero le dice que «lo traiga por escrito para poderlo radicar».',
  '¿Qué procede?',
  [('Recibirla como petición verbal, radicarla de inmediato con su constancia y entregarle copia de esta si la pide.', 'Decreto 1166, arts. 2.2.3.12.3 y 2.2.3.12.12: la petición verbal se radica con constancia (objeto, funcionario responsable, anotación de que fue verbal) y no se puede negar su recepción con la excusa de exigir un escrito.'),
   ('Pedirle que la nieta la redacte en el formato de PQRSD y vuelvan otro día a radicarla en la ventanilla.', 'Atajo: traslada al ciudadano una carga que la norma prohíbe; la petición verbal ya es petición.'),
   ('Orientarlo hacia la Policía, porque la tala en curso es un asunto de orden público y no de la CAR.', 'Competencia ajena: la afectación de un nacimiento y de un relicto boscoso es de la autoridad ambiental, que además puede imponer medidas preventivas.')],
  'Decreto 1166 de 2016', 'arts. 2.2.3.12.3 y 2.2.3.12.12', 'D1166', d=2, b=3, f='quesigue', r='Verbal es petición: constancia y radicado.'),
Q('M16q02', 'Mismo caso de Tausa. Al diligenciar la constancia, notas que el campesino no trae ni fotografías ni el número de la cédula catastral del predio vecino, y no sabe la dirección exacta. Tu compañero propone «no radicar hasta que complete los datos».',
  '¿Qué haces?',
  [('Radicar ya, indicarle en ese momento qué documentos faltan y dejarlo anotado en la constancia.', 'Decreto 1166, art. 2.2.3.12.3 nums. 5 y 6: la omisión de razones no impide radicar y, si faltan documentos, se le indica en el momento del recibo sin que eso sea causa de rechazo.'),
   ('No radicar: sin ubicación ni pruebas la petición no cumple los requisitos mínimos de la Ley 1755.', 'Razón legal falsa: la falta de anexos no impide la radicación; si luego resulta incompleta, se usa el requerimiento del art. 17 de la Ley 1755.'),
   ('Radicarla y archivarla de inmediato por desistimiento, para que la presente de nuevo completa.', 'Atajo: el desistimiento tácito exige requerimiento previo y vencimiento del plazo (Ley 1755, art. 17).')],
  'Decreto 1166 de 2016', 'art. 2.2.3.12.3', 'D1166', d=2, b=3, f='contrastado', r='Faltan anexos: se dice, no se rechaza.'),
Q('M16q03', 'Eres Profesional Especializado del SAC en la Dirección Regional Sabana Centro. Una señora de Chía pregunta en la ventanilla dónde se tramita la licencia de construcción de su casa. Le explicas que es en la curaduría o la oficina de planeación del municipio, pero insiste en que la CAR le reciba la solicitud «para que quede constancia».',
  '¿Qué procede?',
  [('Radicarla, porque insiste, y remitirla al competente dentro de los 5 días con copia a ella.', 'Decreto 1166, art. 2.2.3.12.7: si no es competente, se informa en el mismo acto y se orienta; si el peticionario insiste, se radica y se tramita. Ley 1755, art. 21: se remite al competente dentro de los 5 días con copia al peticionario.'),
   ('Negar la radicación, porque la licencia de construcción no es una competencia de la CAR.', 'Atajo: la falta de competencia no autoriza a no recibir cuando el ciudadano insiste.'),
   ('Radicarla y responderle de fondo con las normas urbanísticas del municipio.', 'Extralimitación: la CAR no decide asuntos ajenos; su deber es remitir.')],
  'Decreto 1166 de 2016; Ley 1755 de 2015', 'art. 2.2.3.12.7; art. 21', 'D1166', d=2, b=4, f='quien', r='No competente: si insiste, radico y remito.'),
Q('M16q04', 'Eres Profesional Especializado del SAC en la Dirección Regional Sabana Centro. Un comunero del cabildo muisca de Cota se acerca a la sede y expone, en su lengua, una petición sobre el estado de una quebrada que usa la comunidad. Ningún funcionario de la sede habla la lengua y hoy no hay intérprete.',
  '¿Cuál es la actuación más adecuada?',
  [('Dejar constancia y grabar la petición para traducirla.', 'Decreto 1166, art. 2.2.3.12.9: se pueden presentar peticiones verbales en lengua nativa; si no hay intérpretes, se deja constancia y se graba la petición para su posterior traducción y respuesta.'),
   ('Pedirle que regrese cuando pueda venir acompañado de una persona que traduzca al español.', 'Atajo: traslada al peticionario una carga que la norma resuelve con la grabación.'),
   ('Recibir un resumen en español que haga un acompañante, aunque no se pueda verificar que sea fiel a lo que pidió.', 'Cierta pero insuficiente: el resumen sin registro puede distorsionar la petición; la norma pide grabarla.')],
  'Decreto 1166 de 2016', 'art. 2.2.3.12.9', 'D1166', d=2, b=3, f='quesigue', r='Lengua nativa sin intérprete: constancia y grabación.'),
Q('M16q05', 'Eres Profesional Especializado del SAC en la Dirección Regional Gualivá. Un veedor ciudadano de Villeta pide por teléfono copia del último informe de seguimiento a la planta de tratamiento del municipio. Quien atiende la línea le lee algunas conclusiones del informe y cierra la llamada.',
  '¿Qué debió hacerse?',
  [('Radicar la solicitud verbal como petición de documentos y responderla por escrito, con la copia del informe.', 'Decreto 1166, art. 2.2.3.12.10: la solicitud verbal de acceso a información pública, una vez radicada, se responde por escrito (Ley 1712, art. 26); el término para documentos es de 10 días (Ley 1755, art. 14).'),
   ('Nada más: la información se entregó de palabra durante la misma llamada y eso agota la solicitud.', 'Cierta a medias: leer apartes no es entregar la copia pedida ni deja registro de la respuesta.'),
   ('Exigirle que la presente por escrito en la sede, porque las copias de informes solo se piden personalmente.', 'Razón legal falsa: las solicitudes de acceso a información se pueden hacer de palabra y no se puede negar su recepción por falta de un escrito.')],
  'Decreto 1166 de 2016', 'art. 2.2.3.12.10', 'D1166', d=2, b=3, f='quesigue', r='Información pedida de palabra: se responde por escrito.'),
Q('M16q06', 'Eres Profesional Especializado del SAC en la Dirección Regional Tequendama. La coordinación propone que, para «ahorrar trámites», el propio grupo de servicio al ciudadano evalúe una vez al año si la atención de quejas y reclamos cumplió la ley, y que ese documento reemplace cualquier otro seguimiento.',
  '¿Qué debes advertir?',
  [('Que esa vigilancia corresponde a la oficina de control interno, que debe rendir un informe cada semestre.', 'Ley 1474, art. 76: la Oficina de Control Interno vigila que la atención se preste conforme a la ley y rinde a la administración un informe semestral.'),
   ('Que basta con la autoevaluación anual, siempre que se publique en la página web de la Corporación.', 'Atajo: la autoevaluación no sustituye la vigilancia independiente ni cumple la periodicidad semestral.'),
   ('Que esa evaluación le corresponde a la Procuraduría, que la hace cada año sobre todas las entidades.', 'Competencia ajena: la ley asigna la vigilancia interna a la oficina de control interno de la propia entidad.')],
  'Ley 1474 de 2011', 'art. 76', 'L1474', d=2, b=3, f='quien', r='Vigila control interno: informe semestral.'),
Q('M16q07', 'Eres Profesional Especializado del SAC en la Dirección Regional Soacha. Una ciudadana de Sibaté cuenta en la ventanilla que un contratista de la CAR le ofreció «agilizar» su concesión a cambio de dinero. Tiene capturas de los mensajes y teme represalias.',
  '¿Cuál es la actuación más adecuada?',
  [('Recibir y radicar la denuncia por el canal de corrupción.', 'Ley 1474, art. 76: las entidades deben contar con un espacio para que los ciudadanos denuncien actos de corrupción; se recibe, se protege la información del denunciante y se traslada a quien debe investigar.'),
   ('Sugerirle que primero hable con el contratista para aclarar el malentendido, antes de acusarlo formalmente.', 'Silla equivocada: protege al señalado y expone a la denunciante.'),
   ('Decirle que la CAR no recibe ese tipo de quejas y que debe acudir directamente a la Fiscalía con las capturas.', 'Competencia ajena: la Fiscalía puede conocer el delito, pero la entidad está obligada a recibir y tramitar la denuncia.')],
  'Ley 1474 de 2011', 'art. 76', 'L1474', d=2, b=4, f='mejor', r='Denuncia de corrupción: se recibe y se tramita.'),
Q('M16q08', 'Eres Profesional Especializado del SAC en la Dirección Regional Almeidas y Guatavita. Revisas la cartelera de la sede de Chocontá y encuentras que la carta de trato digno publicada es de hace tres años. Un compañero dice que «sigue vigente porque no ha cambiado la ley».',
  '¿Qué procede?',
  [('Actualizarla y dejarla visible en la sede, porque la ley exige expedirla y renovarla cada año.', 'CPACA, art. 7 num. 5: las autoridades deben expedir, hacer visible y actualizar anualmente la carta de trato digno al usuario.'),
   ('Dejarla como está, porque solo se actualiza cuando hay una reforma a los derechos de los usuarios.', 'Razón legal falsa: la ley fija una periodicidad anual.'),
   ('Retirarla de la cartelera y dejarla solo en la página web.', 'Atajo: la carta debe estar visible para quienes acuden a la sede.')],
  'Ley 1437 de 2011', 'art. 7 num. 5', 'L1437', d=1, b=2, f='cuando', r='Carta de trato digno: cada año.'),
Q('M16q09', 'Eres Profesional Especializado del SAC en la Dirección Regional Alto Magdalena. Son las 4:58 p. m. y la sede de Girardot cierra a las 5:00 p. m. Hay seis personas haciendo fila dentro de la sede. Un compañero propone decirles que vuelvan mañana.',
  '¿Qué procede?',
  [('Atender a las seis personas, aunque se pase la hora.', 'CPACA, art. 7 num. 3: se debe atender a todas las personas que hubieran ingresado a las oficinas dentro del horario normal de atención.'),
   ('Entregarles un turno preferencial para mañana a primera hora, porque así nadie pierde su lugar.', 'Atajo: suena razonable, pero la ley ordena atender a quien entró dentro del horario.'),
   ('Atender solo a quienes vengan a radicar, porque las consultas pueden hacerse por la línea telefónica.', 'Razón legal falsa: el deber cubre a todas las personas, no solo a un tipo de trámite.')],
  'Ley 1437 de 2011', 'art. 7 nums. 2 y 3', 'L1437', d=1, b=2, f='quesigue', r='Quien entró en horario, se atiende.'),
Q('M16q10', 'Eres Profesional Especializado del SAC en la Dirección Regional Sumapaz. La sede de Fusagasugá funciona con turnos digitales. Llega una mujer en embarazo avanzado con un trámite de concesión; su turno es el 34 y van en el 12. Otro usuario reclama que «todos deben respetar la fila».',
  '¿Cuál es la actuación más adecuada?',
  [('Darle atención preferente y explicar con respeto a los demás usuarios por qué la ley lo ordena.', 'CPACA, art. 5 num. 6 y art. 7 num. 4: el sistema de turnos opera sin perjuicio de la atención especial y preferente a mujeres gestantes y otros grupos.'),
   ('Mantenerle el turno 34, porque el sistema digital garantiza la igualdad de trato entre todos los usuarios.', 'Razón legal falsa: la igualdad material exige la atención preferente que la ley ordena.'),
   ('Atenderla antes, pero solo si los demás usuarios que esperan aceptan cederle el lugar.', 'Atajo: la atención preferente es un deber legal, no depende del consentimiento de la fila.')],
  'Ley 1437 de 2011', 'art. 5 num. 6; art. 7 num. 4', 'L1437', d=2, b=3, f='mejor', r='Turno sí, pero sin perjuicio de la preferente.'),
Q('M16q11', 'Eres Profesional Especializado del SAC en la Dirección Regional Rionegro. Un compañero responde a una veeduría de Pacho que pidió información sobre los vertimientos de un frigorífico: «Con el Acuerdo de Escazú ahora tenemos hasta 30 días hábiles para contestar».',
  '¿Tiene razón?',
  [('No: rige el plazo nacional de 10 días hábiles.', 'Ley 99, art. 74: la información ambiental se entrega en 10 días hábiles. El Acuerdo de Escazú (Ley 2273) fija un máximo regional de 30 días hábiles, pero no rebaja las garantías nacionales más favorables.'),
   ('Sí: el Acuerdo de Escazú es un tratado ratificado y por eso prevalece sobre la Ley 99 de 1993 en todo lo que regule.', 'Razón legal falsa: el tratado es un piso; no autoriza a desmejorar el plazo nacional más protector.'),
   ('Sí, siempre que la CAR le avise a la veeduría antes de que venzan los 10 días que señalaba la Ley 99.', 'Atajo: mezcla la prórroga del derecho de petición con un plazo que el tratado no impone.')],
  'Ley 99 de 1993; Ley 2273 de 2022', 'art. 74; art. 5 del Acuerdo', 'ESCAZU', d=2, b=4, f='comprension', r='Información ambiental: 10 días hábiles; Escazú es piso.'),
Q('M16q12', 'Eres Profesional Especializado del SAC en la Dirección Regional Magdalena Centro. Cuarenta vecinos de San Juan de Rioseco radican una solicitud firmada para que se celebre una audiencia pública ambiental antes de decidir una concesión de aguas para un proyecto avícola. No hay ninguna entidad sin ánimo de lucro entre los firmantes.',
  '¿Qué les informas?',
  [('Que no reúnen el número de solicitantes que exige la norma y que, mientras tanto, pueden intervenir en el trámite.', 'Decreto 1076, 2.2.2.4.1.x (antes Decreto 330 de 2007) y Ley 99, art. 72: la audiencia la piden, entre otros, el alcalde o el gobernador, o al menos 100 personas o 3 entidades sin ánimo de lucro; mientras tanto, pueden intervenir en el trámite (Ley 99, art. 69).'),
   ('Que la audiencia pública solo procede en trámites de licencia ambiental, no en concesiones de aguas.', 'Razón legal falsa: la audiencia cubre licencias, permisos y concesiones.'),
   ('Que se convocará, porque basta con que un grupo de vecinos afectados la pida por escrito.', 'Atajo: omite el requisito de legitimación de la solicitud.')],
  'Ley 99 de 1993; Decreto 1076 de 2015', 'art. 72; arts. 2.2.2.4.1.1 y ss.', 'APA', d=3, b=4, f='quepasa', r='Audiencia: 100 personas o 3 ESAL (o autoridad).'),
Q('M16q13', 'Eres Profesional Especializado del SAC en la Dirección Regional Bogotá-La Calera. Preparas el consolidado semestral. De las PQRSD cuyo término venció en el semestre, 240 en total, 204 se respondieron dentro del término; además hay 30 que aún están en término.',
  '¿Cuál es el indicador de oportunidad del semestre?',
  [('85 %.', 'Oportunidad = 204 ÷ 240 × 100 = 85 %. Las 30 que siguen en término no entran en el denominador porque su plazo no ha vencido.'),
   ('75,6 %, porque deben sumarse al denominador las 30 PQRSD que aún están en término.', 'Error de método: incluye solicitudes cuyo plazo no ha vencido y castiga sin razón el indicador (204 ÷ 270).'),
   ('15 %, que corresponde a las PQRSD que se respondieron fuera del término legal en el semestre.', 'Cierta pero no responde: 15 % es la proporción fuera de término, no el indicador de oportunidad.')],
  'Ley 1474 de 2011 (informe semestral); fórmula de gestión', 'art. 76', 'L1474', d=2, b=3, f='quepasa', r='Oportunidad = en término ÷ vencidas.', v=False),
Q('M16q14', 'Eres Profesional Especializado del SAC en la Dirección Regional Chiquinquirá. En tres meses llegaron 18 quejas de distintos vecinos de una misma vereda de Simijaca por olores y vertimientos de porcícolas. Un compañero propone contestar las nuevas remitiendo a la primera respuesta «por ser reiterativas».',
  '¿Cuál es la actuación más adecuada?',
  [('Consolidarlas como un patrón de la vereda y proponer al área técnica visitas y acciones focalizadas.', 'Función 6 de la OPEC 250013: analizar y consolidar las quejas para proponer acciones; quejas de distintos ciudadanos sobre un hecho que persiste no son peticiones reiterativas ya resueltas (Ley 1755, art. 19).'),
   ('Contestarlas remitiendo a la primera respuesta, porque todas tratan sobre el mismo asunto.', 'Razón legal falsa: la remisión a respuestas anteriores aplica a peticiones reiterativas ya resueltas, no a nuevas quejas sobre un hecho que sigue ocurriendo.'),
   ('Abrir de inmediato un proceso sancionatorio contra todas las porcícolas de la vereda, sin visita previa.', 'Extralimitación: el SAC propone; la verificación técnica y la decisión de iniciar el procedimiento corresponden al área competente.')],
  'OPEC 250013, función 6; Ley 1755 de 2015', 'art. 19', 'L1755', d=2, b=5, f='mejor', r='Muchas quejas iguales: patrón, no reiteración.'),
Q('M16q15', 'En la sede de Zipaquirá, un usuario al que se le negó una prórroga empieza a gritar en la ventanilla, dice que «la CAR solo sirve para cobrar» y graba con el celular. Hay otras diez personas esperando.',
  '¿Cuál es la actuación más adecuada?',
  [('Mantener la calma, escucharlo, explicarle con lenguaje claro sus opciones y el canal formal para reclamar.', 'Orientación al usuario y al ciudadano (Decreto 815 de 2018): trato respetuoso, lenguaje claro y orientación sobre los recursos y canales; si hay amenazas, se activa el protocolo de seguridad de la sede.'),
   ('Pedirle que deje de grabar, porque está prohibido registrar a los servidores públicos dentro de la sede.', 'Razón falsa y escalamiento: no responde a lo que el usuario necesita y aumenta el conflicto.'),
   ('Suspender la atención a todos hasta que el usuario se calme y salga de la sede por su propia voluntad.', 'Inacción: afecta a los demás usuarios y no resuelve la situación.')],
  'Decreto 815 de 2018 (Decreto 1083 de 2015)', 'arts. 2.2.4.7 y 2.2.4.8', 'D815', d=2, b=5, f='mejor', r='Calma, escucha, opciones y canal formal.', k='comp'),
]

cards = [
C('Ciudadano expone de palabra una queja en la ventanilla.', 'Es petición verbal: constancia y radicado; nunca «tráigalo por escrito».', 'Decreto 1166, 2.2.3.12.3 y 2.2.3.12.12'),
C('Contenido mínimo distintivo de la constancia verbal.', 'Funcionario responsable y anotación expresa de que fue verbal (además de radicado, fecha, objeto, anexos).', 'Decreto 1166, 2.2.3.12.3'),
C('Solo pregunta a dónde ir.', 'Se orienta; no exige constancia.', 'Decreto 1166, 2.2.3.12.4'),
C('No es competencia de la CAR y el ciudadano insiste.', 'Se radica y se tramita (remisión en 5 días con copia).', 'Decreto 1166, 2.2.3.12.7; Ley 1755, art. 21'),
C('Petición en lengua nativa sin intérprete.', 'Constancia y grabación para traducir y responder.', 'Decreto 1166, 2.2.3.12.9'),
C('Solicitud verbal de acceso a información.', 'Se radica y se responde por escrito.', 'Decreto 1166, 2.2.3.12.10'),
C('Horario mínimo de atención personal.', '40 horas a la semana; se atiende a todos los que entraron.', 'CPACA, art. 7'),
C('Carta de trato digno.', 'Expedirla, hacerla visible y actualizarla cada año.', 'CPACA, art. 7 num. 5'),
C('¿Quién vigila la atención de quejas y reclamos?', 'Control interno, con informe semestral a la administración.', 'Ley 1474, art. 76'),
C('¿Quién puede pedir una audiencia pública ambiental?', 'Procuraduría, Defensoría, Minambiente, gobernador, alcalde, 100 personas o 3 ESAL, entre otros.', 'Ley 99, art. 72; Decreto 1076'),
C('Plazo para entregar información ambiental en Colombia.', '10 días hábiles (Escazú fija un máximo regional de 30).', 'Ley 99, art. 74; Ley 2273'),
C('Indicador de oportunidad de PQRSD.', 'Respondidas en término ÷ vencidas en el periodo × 100.', 'Práctica de gestión'),
]

M16 = MOD('M16', '16', 'Servicio al ciudadano y participación ambiental', 'Peticiones verbales, deberes de atención, quejas y control interno, audiencias públicas y Escazú.', '#FFD9E6', 'mixto', ['250013', 'T'],
          {'250013': [1, 5, 6, 7]}, 'Oficial para la OPEC 250013 (funciones 1, 5, 6 y 7 y conocimiento «normatividad de PQRSD»); transversal para la 250015.', 2, micro, mapa, audio, qs, cards,
          comp=['Orientación al usuario y al ciudadano', 'Comunicación efectiva', 'Gestión de procedimientos'])
MODS = [M16]
