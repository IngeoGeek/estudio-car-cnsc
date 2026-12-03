# -*- coding: utf-8 -*-
"""Complemento con el curso MADS/ANLA de licenciamiento ambiental (2020), módulos 1, 4 y 6.
Se reparte en los módulos existentes: M01 (competencias), M06 (licencia, DAA y PMA), M09 (riesgo y contingencias) y M16 (participación)."""
from _h import MQ, C, L, H, SAC, BOTH

FP = "https://www.funcionpublica.gov.co/eva/gestornormativo/"
def LB(id, norma, titulo, ent, url, arts, vig='', nota='', v=True):
    return {"id": id, "norma": norma, "titulo": titulo, "ent": ent, "url": url, "arts": [{"a": a, "r": r} for a, r in arts], "vig": vig, "nota": nota, "v": v}

LIB = [
 LB("D1076COMP", "Decreto 1076 de 2015, arts. 2.2.2.3.2.2 y 2.2.2.3.2.3 (mod. Decreto 852 de 2024)", "Competencia de la ANLA y de las CAR para licenciar", "Minambiente · conceptos jurídicos sobre competencia",
    "https://www.minambiente.gov.co/wp-content/uploads/2024/09/Concep_220916_010821.pdf",
    [("Minería (ANLA si es igual o mayor; CAR si es menor)", "Carbón: 800.000 t/año · arcillas: 600.000 t/año · otros materiales de construcción y minerales industriales no metálicos: 250.000 m³/año · minerales metálicos y piedras preciosas: 2.000.000 t/año de remoción total · otros minerales: 1.000.000 t/año."),
     ("Energía", "ANLA: centrales generadoras de 100 MW o más. CAR: de 10 MW a menos de 100 MW (Decreto 852 de 2024 ajustó las fuentes no convencionales)."),
     ("Grandes centros urbanos (Ley 99, art. 66)", "En municipios o distritos de más de un millón de habitantes, la autoridad urbana ejerce las funciones dentro del perímetro urbano; en Bogotá, la Secretaría Distrital de Ambiente. La CAR conserva lo rural.")]),
 LB("D050CONT", "Decreto 1076 de 2015, art. 2.2.3.3.4.14 (mod. Decreto 050 de 2018, art. 7) y Resolución 1767 de 2016", "Plan de contingencia por derrames de hidrocarburos o sustancias nocivas y reporte de contingencias", "Función Pública · Decreto 50 de 2018",
    FP + "norma.php?i=85084",
    [("Quién", "Quien explore, explote, manufacture, refine, transforme, procese, transporte o almacene hidrocarburos o sustancias nocivas debe tener plan de contingencia."),
     ("Proyecto licenciado", "El plan va dentro del EIA."),
     ("Transporte sin licencia", "Se entrega a las autoridades ambientales donde se realiza el transporte, al menos 30 días calendario antes de iniciar, para su control y seguimiento. El Decreto 050 eliminó la aprobación previa."),
     ("Resolución 1767 de 2016", "Formato Único de reporte de contingencias: reporte inicial dentro de las 24 horas siguientes a la ocurrencia o al conocimiento del evento, luego reportes parcial y final, y los de recuperación ambiental.")]),
 LB("D2157", "Decreto 2157 de 2017 (Decreto 1081 de 2015, arts. 2.3.1.5.1.1.1 y ss.)", "Plan de Gestión del Riesgo de Desastres de las Entidades Públicas y Privadas (PGRDEPP)", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/decreto_2157_2017.htm",
    [("Objeto", "Reglamenta el art. 42 de la Ley 1523 de 2012: quienes desarrollen actividades que puedan generar riesgo de desastre hacen un análisis específico de riesgo y, con base en él, medidas de reducción y un plan de emergencia y contingencia de obligatorio cumplimiento."),
     ("2.3.1.5.1.2.2, par. 3", "La responsabilidad de implementar el PGRDEPP es del representante legal de la entidad, según sus sistemas de gestión."),
     ("Procesos", "Conocimiento del riesgo, reducción del riesgo (intervención prospectiva, intervención correctiva y protección financiera) y manejo del desastre (preparación y ejecución de la respuesta y de la recuperación).")]),
]

# ===================== Microlecciones nuevas =====================
MICRO = {
'M01': [L('M01LC1', 'Quién licencia: CAR, ANLA o autoridad urbana', '''
**La licencia ambiental** es la autorización para ejecutar un proyecto, obra o actividad que pueda producir deterioro grave a los recursos naturales o al ambiente, o modificar de forma considerable el paisaje (Decreto 1076, art. 2.2.2.3.1.3).
- Se obtiene **antes** de iniciar el proyecto.
- Lleva implícitos los permisos, concesiones y autorizaciones de uso de recursos que se pidan en el trámite.
- Cubre la vida útil del proyecto: construcción, operación, desmantelamiento y abandono.

**¿ANLA o CAR?** El reparto está en los arts. 2.2.2.3.2.2 (ANLA) y 2.2.2.3.2.3 (CAR). En minería y energía manda el tamaño:

| Actividad | ANLA si es igual o mayor a… | Si es menor, la CAR |
|---|---|---|
| Carbón | 800.000 t/año | ✓ |
| Arcillas | 600.000 t/año | ✓ |
| Otros materiales de construcción | 250.000 m³/año | ✓ |
| Metálicos y piedras preciosas | 2.000.000 t/año removidas | ✓ |
| Otros minerales | 1.000.000 t/año | ✓ |
| Centrales eléctricas | 100 MW | De 10 a menos de 100 MW |

**Bogotá:** en los grandes centros urbanos, la autoridad urbana ejerce las funciones dentro del **perímetro urbano**; en Bogotá es la **Secretaría Distrital de Ambiente** (Ley 99, art. 66). La CAR conserva lo rural.

**La silla correcta:** en minería, la competencia ambiental no la da el título minero ni la Agencia Nacional de Minería: la da la **producción proyectada**.
''', rec='Carbón 800 mil · arcillas 600 mil · construcción 250 mil m³ · 100 MW. Bogotá urbana: SDA.', trampa='Pensar que la ANM, el título minero o el municipio deciden quién otorga la licencia ambiental.', fuentes=['D1076COMP', 'D1076L'])],
'M06': [L('M06LC1', 'DAA, EIA y PMA en la práctica', '''
**DAA (Diagnóstico Ambiental de Alternativas):** compara opciones de localización y diseño, sus riesgos y efectos, y su costo-beneficio ambiental. La autoridad **escoge la alternativa** y fija los **términos de referencia** del EIA. El interesado debe pedir **pronunciamiento sobre la necesidad de DAA** en proyectos como presas y embalses, centrales generadoras de energía, carreteras, puertos, aeropuertos, vías férreas y trasvases entre cuencas (art. 2.2.2.3.4.2).

**EIA (Estudio de Impacto Ambiental):** obligatorio para todo proyecto con licencia. Contiene como mínimo:
- caracterización del área de influencia por medio: abiótico, biótico y socioeconómico;
- demanda de recursos, evaluación de impactos y análisis de riesgos, y zonificación de manejo;
- plan de manejo, seguimiento y monitoreo, plan de contingencia, desmantelamiento y abandono;
- plan de compensación por pérdida de biodiversidad y elementos y costos para estimar el 1 %.

**Medidas del PMA (art. 2.2.2.3.1.1):**

| Medida | Para qué |
|---|---|
| **Prevención** | Evitar que el impacto ocurra |
| **Mitigación** | Minimizar el impacto que no se puede evitar |
| **Corrección** | Recuperar, restaurar o reparar lo afectado |
| **Compensación** | Resarcir lo que no se pudo evitar, mitigar ni corregir |

**Participación en el EIA:** el solicitante informa a autoridades locales, comunidades y propietarios del área de influencia, abre espacios para discutir impactos y medidas, y **socializa los resultados antes de radicar**. Todo se documenta con actas, listados y registros.
''', rec='DAA: elige alternativa y fija TdR. PMA: prevenir, mitigar, corregir, compensar (en ese orden).', trampa='Llamar «compensación» a cualquier medida, o creer que la socialización del EIA puede hacerse después de radicarlo.', fuentes=['D1076L'])],
'M09': [L('M09LC1', 'Riesgo en proyectos: PGRDEPP y contingencias', '''
**Ley 1523 de 2012, art. 42:** quien desarrolle actividades que puedan generar riesgo de desastre hace un **análisis específico de riesgo** y, con base en él, **medidas de reducción** y un **plan de emergencia y contingencia** de obligatorio cumplimiento. El **Decreto 2157 de 2017** lo reglamenta como **PGRDEPP**; la responsabilidad de implementarlo es del **representante legal**.

**Los tres procesos:**
1. **Conocimiento:** contexto, amenazas (naturales, socionaturales, antrópicas), escenarios, valoración del riesgo.
2. **Reducción:** intervención **prospectiva** (evitar riesgo nuevo), **correctiva** (bajar el riesgo que ya existe) y **protección financiera** (pólizas y otros instrumentos contratados antes del evento).
3. **Manejo del desastre:** preparación y ejecución de la respuesta y de la recuperación.

**Derrames de hidrocarburos o sustancias nocivas (art. 2.2.3.3.4.14, Decreto 050 de 2018):**
- Proyecto **licenciado**: el plan de contingencia va **dentro del EIA**.
- **Transporte sin licencia**: el plan se **entrega** a la autoridad ambiental donde se transporta, **30 días calendario antes** de empezar, para control y seguimiento. **Ya no se aprueba.**

**Cuando ocurre la contingencia (Resolución 1767 de 2016):** reporte inicial con el Formato Único **dentro de las 24 horas**, luego reportes parcial y final, y plan de recuperación con monitoreos hasta que el medio quede igual o mejor que antes.
''', rec='PGRDEPP: lo implementa el representante legal. Transporte: entregar 30 días antes, sin aprobación. Contingencia: reporte en 24 h.', trampa='Exigir aprobación del plan de contingencia de transporte, o esperar al informe periódico para reportar un derrame.', fuentes=['D2157', 'D050CONT', 'L1523'])],
'M16': [L('M16LC1', 'Consulta previa, denuncias y control social', '''
**Consulta previa:** derecho fundamental de los pueblos indígenas, negros, afrocolombianos, raizales, palenqueros y rom frente a decisiones que los afecten directamente, como una licencia ambiental (Ley 21 de 1991; Ley 99, art. 76).
- La **certificación sobre presencia de comunidades étnicas** la expide el Ministerio del Interior, por la Dirección de la Autoridad Nacional de Consulta Previa, y es requisito de la solicitud de licencia.
- La comunidad participa en la **identificación de impactos y en las medidas**; los acuerdos **protocolizados son vinculantes**.
- Ni la audiencia pública ni la socialización del EIA la sustituyen.

**Tercero interviniente (Ley 99, art. 69):** cualquier persona, **sin demostrar interés jurídico**, puede intervenir en trámites de **expedición, modificación o cancelación** de permisos o licencias y en los de **imposición o revocación de sanciones**. Puede presentar recursos contra las decisiones.

**Denuncia ambiental:** se recibe por cualquier canal y puede ser **anónima**. Si describe hechos concretos y verificables (qué, dónde, cuándo, evidencias), la autoridad verifica y, si encuentra mérito, actúa: medida preventiva o indagación preliminar (Ley 1333 de 2009).

**Control social:** veedurías (Ley 850 de 2003) y participación (Ley 1757 de 2015) pueden vigilar el cumplimiento de licencias y la gestión de la autoridad. Se alimentan de información pública: actos de licencia, informes de seguimiento y respuestas a peticiones.
''', rec='Consulta previa ≠ audiencia ≠ socialización. Tercero: sin interés jurídico, también en sancionatorios. Denuncia anónima con hechos concretos: se verifica.', trampa='Archivar una denuncia por anónima o negar a un tercero su intervención en un proceso sancionatorio.', fuentes=['L99', 'L1333'])],
}

CARDS = {
'M01': [C('Mina de carbón: ¿ANLA o CAR?', 'ANLA si proyecta 800.000 t/año o más; si es menos, la CAR.', 'Decreto 1076, arts. 2.2.2.3.2.2 y 2.2.2.3.2.3'),
        C('Materiales de construcción: umbral ANLA.', '250.000 m³/año (arcillas: 600.000 t/año).', 'Decreto 1076, art. 2.2.2.3.2.2'),
        C('Central eléctrica de 40 MW.', 'CAR (ANLA desde 100 MW).', 'Decreto 1076, art. 2.2.2.3.2.3'),
        C('Fábrica en el perímetro urbano de Bogotá.', 'Autoridad: Secretaría Distrital de Ambiente.', 'Ley 99, art. 66')],
'M06': [C('¿Qué decide la autoridad al evaluar el DAA?', 'La alternativa y los términos de referencia del EIA.', 'Decreto 1076, art. 2.2.2.3.6.1'),
        C('Orden de las medidas del PMA.', 'Prevenir, mitigar, corregir, compensar.', 'Decreto 1076, art. 2.2.2.3.1.1'),
        C('Socialización de resultados del EIA.', 'Antes de radicar la solicitud.', 'Metodología General de Estudios Ambientales')],
'M09': [C('¿Quién implementa el PGRDEPP?', 'El representante legal.', 'Decreto 2157 de 2017'),
        C('Plan de contingencia de transporte de combustibles sin licencia.', 'Se entrega 30 días calendario antes; no se aprueba.', 'Decreto 050 de 2018, art. 7'),
        C('Reporte de una contingencia.', 'Formato Único dentro de las 24 horas; luego parcial y final.', 'Resolución 1767 de 2016'),
        C('Póliza contra inundación.', 'Protección financiera.', 'Ley 1523, art. 4')],
'M16': [C('¿Quién certifica presencia de comunidades étnicas?', 'Mininterior, Dirección de la Autoridad Nacional de Consulta Previa.', 'Requisito de la solicitud de licencia'),
        C('¿La audiencia pública reemplaza la consulta previa?', 'No.', 'Ley 99, arts. 72 y 76'),
        C('Tercero interviniente en un sancionatorio.', 'Sí: el art. 69 incluye imposición o revocación de sanciones.', 'Ley 99, art. 69')],
}

# ===================== Casos estilo examen =====================
QS = {
'M01': [
MQ('X01c01', 'Un particular radica en la Dirección Regional Almeidas y Guatavita una solicitud de licencia ambiental para explotar materiales de construcción en Guasca, con una producción proyectada de 180.000 m³/año. Un funcionario sugiere remitirla a la ANLA porque «toda la minería es de competencia nacional».',
   'Frente a la sugerencia, el profesional debe concluir que la licencia',
   ('le corresponde a la CAR, porque la producción proyectada es menor a 250.000 m³/año', 'Decreto 1076, arts. 2.2.2.3.2.2 lit. b y 2.2.2.3.2.3.'),
   [('le corresponde a la ANLA, porque las explotaciones mineras siempre son de competencia nacional', 'Razón legal falsa: el reparto depende de la producción proyectada.'),
    ('le corresponde a la Agencia Nacional de Minería, porque otorga el título que ampara la explotación', 'Competencia ajena: la ANM es autoridad minera, no ambiental.'),
    ('le corresponde a la alcaldía de Guasca, porque el uso del suelo es una competencia municipal', 'Competencia ajena.')],
   'Decreto 1076 de 2015', 'arts. 2.2.2.3.2.2 y 2.2.2.3.2.3', 'D1076COMP', b=3, f='quien', r='Materiales de construcción: ANLA desde 250.000 m³/año.', opec=BOTH),
MQ('X01c02', 'En Sutatausa, una empresa con título minero vigente solicita a la CAR la licencia ambiental para una mina de carbón subterránea con una explotación proyectada de 900.000 toneladas al año. Argumenta que la CAR conoce mejor la zona.',
   'Ante esta solicitud, lo que procede es',
   ('remitirla a la ANLA, porque una explotación de carbón proyectada de 800.000 t/año o más es de su competencia', 'Decreto 1076, art. 2.2.2.3.2.2, num. 2, lit. a; Ley 1755, art. 21 (remisión por competencia).'),
   [('tramitarla en la CAR, porque la mina se ubica dentro de su jurisdicción territorial', 'La jurisdicción no prevalece sobre el umbral de competencia.'),
    ('tramitarla en la CAR si la empresa renuncia a la ANLA mediante escrito', 'La competencia no es renunciable por el particular.'),
    ('negarla de plano, porque la CAR no puede pronunciarse sobre proyectos de carbón', 'Desconoce la remisión por competencia.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.2.2', 'D1076COMP', b=3, f='contrastado', r='Carbón: ANLA desde 800.000 t/año.', opec=BOTH),
MQ('X01c03', 'Un inversionista pregunta en el SAC de la Dirección Regional Gualivá ante quién debe tramitar la licencia ambiental de una pequeña central hidroeléctrica de 40 MW, interconectada al sistema, sobre el río Tobia.',
   'Para orientarlo, usted debe indicar que la licencia la otorga',
   ('la CAR, porque las centrales generadoras de 10 a menos de 100 MW son de competencia de las corporaciones', 'Decreto 1076, art. 2.2.2.3.2.3 (con el ajuste del Decreto 852 de 2024).'),
   [('la ANLA, porque todo proyecto de generación eléctrica es de interés nacional y estratégico', 'Razón falsa: la ANLA licencia desde 100 MW.'),
    ('el Ministerio de Minas y Energía, que es quien autoriza la conexión al sistema interconectado', 'Competencia ajena.'),
    ('la CAR, pero solo después de que la ANLA expida un concepto previo favorable', 'Requisito inventado.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.2.3', 'D1076COMP', b=3, f='quien', r='Centrales: CAR de 10 a menos de 100 MW.', opec=BOTH),
MQ('X01c04', 'Llega a la CAR una solicitud de permiso de vertimiento de una industria de alimentos ubicada en el barrio Fontibón, dentro del perímetro urbano de Bogotá. El peticionario dice que la radicó en la CAR porque «es la autoridad ambiental de Cundinamarca».',
   'Frente a esta solicitud, el servidor debe',
   ('remitirla dentro del término legal a la Secretaría Distrital de Ambiente, autoridad ambiental en el perímetro urbano de Bogotá, e informar al peticionario', 'Ley 99, art. 66 (grandes centros urbanos) y Ley 1755, art. 21.'),
   [('tramitarla en la CAR, porque Bogotá hace parte de su jurisdicción para todos los efectos ambientales', 'Desconoce la autoridad ambiental urbana.'),
    ('devolverla al peticionario para que la radique él mismo en la entidad competente', 'La Ley 1755 ordena remitirla, no devolverla.'),
    ('tramitarla en la CAR y pedir luego a la Secretaría Distrital que ratifique el permiso', 'Competencia compartida inventada.')],
   'Ley 99 de 1993 y Ley 1755 de 2015', 'art. 66 y art. 21', 'L99', b=3, f='quien', r='Bogotá urbana: SDA; la CAR, lo rural.', opec=BOTH),
MQ('X01c05', 'Una empresa obtuvo de la CAR licencia ambiental para una planta de triturado, en cuyo trámite pidió y le fueron otorgadas la concesión de aguas y el permiso de vertimiento. Ahora radica por separado una solicitud de concesión de aguas para el mismo caudal y la misma fuente, «para tener el permiso en un documento aparte».',
   'Frente a esta solicitud, el profesional debe tener en cuenta que',
   ('la licencia ambiental ya lleva implícita la concesión pedida en su trámite, por lo que no se requiere un trámite independiente', 'Decreto 1076, art. 2.2.2.3.1.3.'),
   [('la concesión debe tramitarse siempre por separado, porque la licencia solo autoriza las obras del proyecto', 'Razón falsa.'),
    ('la concesión debe renovarse en trámite aparte cada cinco años, aunque la licencia siga vigente', 'Regla inventada para recursos incluidos en la licencia.'),
    ('la solicitud debe tramitarse y cobrarse de nuevo para que la concesión tenga validez propia', 'Duplica un trámite sin base.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.1.3', 'D1076L', b=3, f='quien', r='La licencia lleva implícitos los permisos pedidos en su trámite.', opec=BOTH),
MQ('X01c06', 'En una visita a la vereda Pasoancho, usted encuentra que una empresa empezó a construir vías internas y a remover cobertura para un proyecto cuyo trámite de licencia ambiental todavía está en evaluación en la CAR. El ingeniero le dice que «la licencia está prácticamente aprobada».',
   'Ante esta situación, la actuación más adecuada es',
   ('imponer medida preventiva de suspensión de obra, porque la licencia debe obtenerse antes de iniciar el proyecto', 'Decreto 1076, art. 2.2.2.3.1.3 (licencia previa); Ley 1333, arts. 36 y 39.'),
   [('permitir que continúen las obras, porque el trámite avanzado demuestra la viabilidad del proyecto', 'Silla equivocada.'),
    ('dejar constancia y esperar la decisión de la licencia para valorar si hubo infracción', 'Inacción frente a una obra sin licencia.'),
    ('negar la licencia en la misma visita, como sanción por haber iniciado sin autorización', 'Mezcla trámites y omite el procedimiento.')],
   'Decreto 1076 de 2015 y Ley 1333 de 2009', 'art. 2.2.2.3.1.3; arts. 36 y 39', 'L1333', b=4, f='quesigue', r='Sin licencia no se empieza: medida preventiva.', opec=H),
],
'M06': [
MQ('X06c01', 'Un promotor prepara el EIA de una central hidroeléctrica de 35 MW en la jurisdicción de la CAR sin haber pedido antes ningún pronunciamiento. En la cita de radicación, el profesional revisa si el trámite se inició correctamente.',
   'Frente a este proyecto, el profesional debe advertir que',
   ('antes del EIA el interesado debía pedir pronunciamiento sobre la necesidad de presentar Diagnóstico Ambiental de Alternativas', 'Decreto 1076, art. 2.2.2.3.4.2: las centrales generadoras están en la lista de proyectos que lo piden.'),
   [('el DAA solo se exige en proyectos de competencia de la ANLA, nunca en los de la CAR', 'Razón falsa: la lista no distingue la autoridad.'),
    ('el DAA es opcional y depende de que el promotor quiera comparar alternativas de localización', 'Desconoce la exigibilidad.'),
    ('el DAA se presenta después de otorgada la licencia, como parte del plan de manejo', 'Invierte el orden del trámite.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.4.2', 'D1076L', b=3, f='quesigue', r='Centrales, presas, vías, puertos: pedir pronunciamiento sobre DAA.', opec=H),
MQ('X06c02', 'Usted termina la evaluación del DAA de un embalse para riego, que presentó tres alternativas de localización. El jefe le pide proyectar el acto administrativo de pronunciamiento.',
   'El acto que pone fin a esta etapa debe',
   ('elegir la alternativa sobre la cual se elaborará el EIA y fijar los términos de referencia para ese estudio', 'Decreto 1076, art. 2.2.2.3.6.1.'),
   [('otorgar la licencia ambiental para la alternativa con menor costo de construcción', 'El DAA no licencia.'),
    ('aprobar las tres alternativas para que el titular escoja la que prefiera al construir', 'Elude la decisión que le corresponde a la autoridad.'),
    ('archivar el DAA y pedir directamente el EIA de la alternativa que sugirió el promotor', 'Omite el pronunciamiento.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.6.1', 'D1076L', b=3, f='quesigue', r='DAA: alternativa + términos de referencia.', opec=H),
MQ('X06c03', 'En el plan de manejo de una vía, el titular reconoce que perderá 2 hectáreas de bosque de galería que no puede evitar, mitigar ni restaurar en el sitio. Propone restaurar 6 hectáreas en un predio de la misma subzona hidrográfica, con mantenimiento por cinco años.',
   'Según su finalidad, esta medida se clasifica como de',
   ('compensación, porque resarce un impacto que no pudo evitarse, mitigarse ni corregirse', 'Decreto 1076, art. 2.2.2.3.1.1 (definiciones).'),
   [('mitigación, porque reduce la magnitud del impacto sobre el bosque de galería', 'La mitigación reduce el impacto en el sitio; aquí ya ocurrió.'),
    ('prevención, porque evita que el impacto de la vía se extienda a otras áreas', 'La prevención actúa antes del impacto.'),
    ('corrección, porque restaura las condiciones del bosque intervenido', 'La corrección repara el sitio afectado, no otro predio.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.1.1', 'D1076L', b=3, f='comprension', r='Lo inevitable se compensa.', opec=H),
MQ('X06c04', 'En la visita de evaluación de un EIA, varios propietarios de la vereda afectada le dicen a usted que nunca fueron informados del proyecto. El estudio solo anexa un acta de una reunión con la alcaldía, firmada después de radicada la solicitud.',
   'Frente a esta situación, el profesional debe',
   ('dejarlo en el concepto y requerir que se acredite la información y la participación de los actores del área de influencia, con la socialización de resultados', 'La participación en la elaboración del EIA es un requisito de los términos de referencia y de la Metodología General de Estudios Ambientales.'),
   [('darlo por cumplido, porque la reunión con la alcaldía representa a toda la comunidad del municipio', 'Atajo: la alcaldía no reemplaza a los actores del área de influencia.'),
    ('convocar de oficio una audiencia pública ambiental para suplir la falta de socialización', 'Confunde mecanismos: la audiencia no subsana el proceso del EIA.'),
    ('negar la licencia en la misma visita, por violación del derecho a la participación', 'Decisión precipitada y fuera del momento procesal.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.6.3', 'D1076L', b=4, f='quesigue', r='Participación en el EIA: con los actores del área de influencia y antes de radicar.', opec=H),
],
'M09': [
MQ('X09c01', 'Una empresa transportadora de combustibles líquidos, que no requiere licencia ambiental, empezará en un mes a operar rutas por Zipaquirá y Cogua. Su representante llama a la Dirección Regional Sabana Centro para pedir cita y obtener la aprobación del plan de contingencia.',
   'Para orientarlo, usted debe indicarle que',
   ('debe entregar el plan a la autoridad ambiental al menos 30 días calendario antes de iniciar, para control y seguimiento, sin que se requiera aprobación', 'Decreto 1076, art. 2.2.3.3.4.14 (mod. Decreto 050 de 2018, art. 7).'),
   [('debe esperar la resolución que apruebe el plan antes de iniciar cualquier transporte', 'Requisito eliminado por el Decreto 050 de 2018.'),
    ('debe tramitar una licencia ambiental, porque el transporte de combustibles genera riesgo de derrame', 'Exige un instrumento que no aplica.'),
    ('no debe presentar nada a la CAR, porque los planes de contingencia los revisa la UNGRD', 'Competencia ajena.')],
   'Decreto 1076 de 2015', 'art. 2.2.3.3.4.14', 'D050CONT', b=3, f='cuando', r='Transporte sin licencia: entregar 30 días antes; no se aprueba.', opec=BOTH),
MQ('X09c02', 'El solicitante de una licencia ambiental para una planta de asfalto, que almacenará combustibles, pregunta si debe presentar su plan de contingencia por derrames en un trámite separado ante la CAR.',
   'Para responder, usted debe indicar que',
   ('en los proyectos sujetos a licencia el plan de contingencia hace parte del estudio de impacto ambiental', 'Decreto 1076, art. 2.2.3.3.4.14 (mod. Decreto 050 de 2018).'),
   [('el plan se tramita aparte y se aprueba antes de radicar la solicitud de licencia', 'Trámite inventado.'),
    ('el plan solo se exige después de la primera contingencia que ocurra en la planta', 'Inacción: es preventivo.'),
    ('el plan se entrega 30 días antes de iniciar la operación, como en el transporte sin licencia', 'Confunde los dos supuestos.')],
   'Decreto 1076 de 2015', 'art. 2.2.3.3.4.14', 'D050CONT', b=3, f='contrastado', r='Con licencia: el plan de contingencia va en el EIA.', opec=H),
MQ('X09c03', 'Un sábado en la tarde, en un proyecto licenciado por la CAR, se rompe una línea de conducción y se derraman unos 300 litros de ACPM que llegan a una quebrada. El coordinador ambiental de la empresa propone contenerlo e incluir el evento en el informe de cumplimiento del semestre.',
   'Frente a esa propuesta, usted debe advertir que el titular debe',
   ('atender la contingencia y reportarla con el formato único dentro de las 24 horas siguientes, y luego presentar los reportes parcial y final', 'Resolución 1767 de 2016, art. 2.'),
   [('reportarla en el siguiente informe de cumplimiento ambiental, porque allí se consolidan todos los eventos', 'Atajo: hay un plazo especial de 24 horas.'),
    ('reportarla solo si el derrame supera los 1.000 litros o afecta una bocatoma de acueducto', 'Umbral inventado.'),
    ('reportarla a la alcaldía, que es la única autoridad que atiende emergencias en el municipio', 'Competencia ajena: el reporte va a la autoridad ambiental.')],
   'Resolución 1767 de 2016', 'art. 2', 'D050CONT', b=3, f='cuando', r='Contingencia: reporte en 24 horas.', opec=H),
MQ('X09c04', 'Una empresa de servicios públicos opera una planta de tratamiento de agua potable en zona de amenaza por avenida torrencial. En una mesa técnica, su gerente afirma que la formulación e implementación del plan de gestión del riesgo de desastres le corresponde al consejo municipal de gestión del riesgo.',
   'Frente a esa afirmación, el profesional de la CAR debe aclarar que',
   ('la responsabilidad de implementar ese plan es del representante legal de la entidad', 'Decreto 2157 de 2017 (Decreto 1081, art. 2.3.1.5.1.2.2, par. 3) y Ley 1523, art. 42.'),
   [('la responsabilidad es del consejo municipal, porque coordina la gestión del riesgo en el municipio', 'Competencia ajena.'),
    ('la responsabilidad es de la CAR, porque la planta usa agua de una fuente de su jurisdicción', 'Silla equivocada.'),
    ('la responsabilidad es del coordinador de seguridad y salud en el trabajo de la empresa', 'Confunde con el SG-SST.')],
   'Decreto 2157 de 2017', 'art. 2.3.1.5.1.2.2, par. 3', 'D2157', b=3, f='quien', r='PGRDEPP: el representante legal.', opec=BOTH),
MQ('X09c05', 'En el plan de gestión del riesgo de una planta industrial junto al río Bogotá se proponen tres acciones: no construir la nueva bodega en la zona inundable, elevar el muro perimetral existente y contratar una póliza que cubra daños por inundación.',
   'La póliza contra inundación corresponde a una medida de',
   ('protección financiera, porque dispone recursos contratados antes del evento para cubrir daños y recuperación', 'Ley 1523, art. 4; Decreto 2157 de 2017.'),
   [('intervención prospectiva, porque evita que surjan nuevas condiciones de riesgo en la planta', 'Esa es no construir en zona inundable.'),
    ('intervención correctiva, porque reduce el riesgo que ya existe en la infraestructura', 'Esa es elevar el muro.'),
    ('manejo del desastre, porque se activa cuando la inundación ya ocurrió', 'Confunde el momento de uso con la naturaleza del instrumento.')],
   'Ley 1523 de 2012', 'art. 4', 'L1523', b=3, f='comprension', r='Prospectiva evita · correctiva reduce · póliza = protección financiera.', opec=BOTH),
MQ('X09c06', 'Tres semanas después de un derrame de aceite en un proyecto licenciado por la CAR, el titular retiró el producto visible y pide cerrar el caso. Los monitoreos que presentó muestran hidrocarburos en los sedimentos de la quebrada por encima de los valores previos al evento.',
   'Ante esta solicitud, el profesional debe',
   ('requerir el plan de recuperación ambiental con monitoreos hasta que el medio vuelva a condiciones iguales o mejores que las previas', 'Resolución 1767 de 2016 (reportes de recuperación) y Decreto 1076, art. 2.2.2.3.9.1.'),
   [('cerrar el caso, porque ya se retiró el producto visible y terminó la atención de la emergencia', 'Atajo: falta la recuperación.'),
    ('cerrar el caso y abrir un sancionatorio, sin exigir más acciones al titular', 'Sancionar no reemplaza la recuperación.'),
    ('ordenar a la alcaldía que asuma la limpieza de los sedimentos con cargo al fondo de gestión del riesgo', 'Silla equivocada: la obligación es del titular.')],
   'Resolución 1767 de 2016', '', 'D050CONT', b=4, f='quesigue', r='Después de la emergencia viene la recuperación, con monitoreo.', opec=H),
],
'M16': [
MQ('X16c01', 'Un solicitante radica en la CAR un EIA para un proyecto en un área donde, según la comunidad, existe un cabildo indígena. El expediente no trae ningún documento sobre presencia de comunidades étnicas.',
   'Para continuar el trámite, el profesional debe requerir',
   ('la certificación del Ministerio del Interior, por la Dirección de la Autoridad Nacional de Consulta Previa, sobre la presencia de comunidades étnicas', 'Requisito de la solicitud de licencia (Decreto 1076, art. 2.2.2.3.6.2).'),
   [('una constancia de la alcaldía municipal sobre los grupos étnicos registrados en el municipio', 'Autoridad equivocada.'),
    ('un concepto de la propia CAR sobre la existencia del cabildo, basado en la visita', 'Competencia ajena.'),
    ('una declaración juramentada del solicitante de que no hay comunidades en el área', 'No sustituye la certificación.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.6.2', 'D1076L', b=3, f='quien', r='Presencia de comunidades: la certifica Mininterior.', opec=BOTH),
MQ('X16c02', 'En un proyecto que afecta directamente a una comunidad afrodescendiente, el solicitante propone reemplazar la consulta previa por una audiencia pública ambiental, «que es más amplia y abierta a todos».',
   'Frente a esta propuesta, el profesional debe advertir que',
   ('la consulta previa es un derecho fundamental de la comunidad étnica que no se sustituye con la audiencia pública ni con la socialización del EIA', 'Ley 21 de 1991; Ley 99, art. 76; jurisprudencia constitucional.'),
   [('la propuesta es válida, porque la audiencia pública garantiza mayor participación que la consulta', 'Confunde mecanismos.'),
    ('la propuesta es válida si la comunidad asiste y no se opone de forma expresa en la audiencia', 'Atajo.'),
    ('la consulta solo procede si el proyecto es de competencia de la ANLA', 'Razón falsa.')],
   'Ley 99 de 1993', 'arts. 72 y 76', 'L99', b=3, f='mejor', r='Consulta previa ≠ audiencia pública.', opec=BOTH),
MQ('X16c03', 'Llega al SAC una denuncia anónima por correo electrónico: indica que una curtiembre de Villapinzón descarga de noche al río Bogotá por un tubo que sale detrás de su planta, adjunta fotografías y la dirección del predio. Un compañero propone archivarla porque no tiene firma.',
   'Frente a la propuesta del compañero, lo que procede es',
   ('darle trámite y verificar los hechos, porque la denuncia anónima que describe hechos concretos e identificables permite actuar a la autoridad', 'Ley 962 de 2005, art. 81; Ley 1333, art. 17 (indagación preliminar de oficio).'),
   [('archivarla, porque toda petición debe identificar al peticionario para ser tramitada', 'Desconoce la excepción para hechos concretos.'),
    ('pedir al denunciante que se identifique antes de cualquier actuación', 'Imposible y dilatorio.'),
    ('remitirla a la Fiscalía, porque solo un juez puede actuar con base en una denuncia anónima', 'Competencia ajena.')],
   'Ley 962 de 2005 y Ley 1333 de 2009', 'art. 81; art. 17', 'L1333', b=4, f='quesigue', r='Anónima con hechos concretos: se verifica.', opec=SAC),
MQ('X16c04', 'En un proceso sancionatorio por tala en ronda hídrica, una vecina radica un escrito pidiendo ser reconocida como tercera interviniente. El abogado del investigado sostiene que esa figura solo existe en los trámites de licencias y permisos.',
   'Frente a la petición, la CAR debe',
   ('reconocerla, porque la ley permite intervenir sin demostrar interés jurídico también en los trámites de imposición o revocación de sanciones', 'Ley 99 de 1993, art. 69.'),
   [('negarla, porque la intervención de terceros solo procede en trámites de licencias y permisos', 'Lectura incompleta del art. 69.'),
    ('reconocerla solo si demuestra que la tala le causó un perjuicio directo y personal', 'El art. 69 no exige interés jurídico.'),
    ('tramitarla como derecho de petición, sin vincularla al proceso sancionatorio', 'Evade la figura.')],
   'Ley 99 de 1993', 'art. 69', 'L99', b=3, f='quien', r='Tercero interviniente: también en sancionatorios.', opec=BOTH),
],
}

# ===================== Ensayo =====================
ENS = [
{'id': 'E17', 'g': 'entidad', 't': 'Competencias, riesgo y participación: lo que deja el curso de la ANLA', 'mods': ['M01', 'M09', 'M16'], 'min': 7, 'md': '''
El curso de licenciamiento del Ministerio de Ambiente y la ANLA está escrito desde la autoridad nacional, pero tres de sus temas se preguntan en clave de CAR: quién es competente, cómo se gestiona el riesgo en los proyectos y qué mecanismos tiene el ciudadano. Aquí van, con un caso cada uno.

## 1. ¿Quién licencia? El tamaño manda

La licencia ambiental se obtiene antes de empezar, cubre la vida útil del proyecto y lleva implícitos los permisos de uso de recursos que se pidan en el trámite. Quién la otorga lo dicen los arts. 2.2.2.3.2.2 y 2.2.2.3.2.3 del Decreto 1076. En minería, la regla es la producción proyectada: la ANLA licencia el carbón desde 800.000 t/año, las arcillas desde 600.000 t/año, los demás materiales de construcción desde 250.000 m³/año, los minerales metálicos desde 2 millones de toneladas removidas y los otros minerales desde 1 millón de toneladas. Por debajo, la CAR. En energía, la ANLA licencia desde 100 MW y la CAR de 10 a menos de 100 MW.

**Caso.** Una mina de carbón en Sutatausa proyecta 900.000 t/año y pide la licencia a la CAR. Aunque esté en su jurisdicción, la CAR la remite a la ANLA (Ley 1755, art. 21). Si proyectara 500.000 t/año, la licencia sería de la CAR. El título minero y la Agencia Nacional de Minería no deciden nada de esto.

**Bogotá:** dentro del perímetro urbano la autoridad es la Secretaría Distrital de Ambiente (Ley 99, art. 66); la CAR conserva lo rural.

## 2. Riesgo: analizar, reducir y responder

La Ley 1523 de 2012 (art. 42) obliga a quien pueda generar riesgo de desastre a analizarlo y a adoptar medidas de reducción y un plan de emergencia y contingencia. El Decreto 2157 de 2017 lo llama PGRDEPP y pone su implementación en cabeza del representante legal. Para distinguir las medidas de reducción:
- **Prospectiva:** no construir la bodega en la zona inundable.
- **Correctiva:** elevar el muro que ya existe.
- **Protección financiera:** la póliza.

En derrames de hidrocarburos y sustancias nocivas (art. 2.2.3.3.4.14, modificado por el Decreto 050 de 2018):
- **Proyecto licenciado:** el plan de contingencia va dentro del EIA.
- **Transporte sin licencia:** el plan se entrega a la autoridad ambiental al menos 30 días calendario antes de empezar. La autoridad hace control y seguimiento, pero ya no lo aprueba.
- **Cuando ocurre el evento:** reporte con el formato único dentro de las 24 horas (Resolución 1767 de 2016), luego reportes parcial y final y la recuperación ambiental, con monitoreos.

**Caso.** Un sábado se derraman 300 litros de ACPM a una quebrada. «Lo ponemos en el informe del semestre» es la respuesta equivocada: el reporte inicial vence a las 24 horas. Y retirar la mancha visible no cierra el caso si los sedimentos siguen contaminados: falta la recuperación.

## 3. Participación: cada mecanismo tiene su función

- **Tercero interviniente (Ley 99, art. 69):** cualquiera, sin demostrar interés jurídico. Aplica en licencias y permisos, y también en los procesos que imponen o revocan sanciones.
- **Audiencia pública ambiental (art. 72):** la piden ciertas autoridades, 100 personas o 3 entidades sin ánimo de lucro.
- **Consulta previa:** derecho fundamental de las comunidades étnicas afectadas directamente. Requiere la certificación del Ministerio del Interior sobre presencia de comunidades. La audiencia y la socialización no la sustituyen, y sus acuerdos protocolizados obligan.
- **Denuncia ambiental:** puede ser anónima. Si trae hechos concretos e identificables, se verifica.
- **Control social:** veedurías (Ley 850 de 2003) que vigilan licencias y gestión con información pública.

**Caso.** Una denuncia anónima por correo, con fotos y dirección, describe un tubo que descarga de noche al río Bogotá. No se archiva por falta de firma: se verifica en campo y, si hay mérito, se actúa con medida preventiva o indagación preliminar.

> Para recordarlo: **el tamaño decide la competencia** · **el representante legal responde por el PGRDEPP** · **24 horas para reportar** · **la consulta previa no se reemplaza**.

*Base de estudio: curso de licenciamiento ambiental del Ministerio de Ambiente y la ANLA (2020), módulos 1, 4 y 6, contrastado con las normas vigentes citadas.*
'''},
]

# ===================== Balance de longitud =====================
SHORT = {
 'X01c02': 'remitirla a la ANLA, competente para carbón desde 800.000 t/año',
 'X01c04': 'remitirla a la Secretaría Distrital de Ambiente, autoridad en el perímetro urbano, e informar al peticionario',
 'X01c05': 'la concesión pedida en el trámite ya está implícita en la licencia ambiental',
 'X01c06': 'imponer medida preventiva de suspensión, porque la licencia es previa al inicio del proyecto',
 'X06c01': 'el interesado debía pedir antes pronunciamiento sobre la necesidad de DAA',
 'X06c04': 'requerir que se acredite la participación de los actores del área de influencia, con socialización previa',
 'X09c01': 'debe entregar el plan 30 días calendario antes de iniciar; la autoridad lo sigue pero no lo aprueba',
 'X09c03': 'atenderla y reportarla con el formato único dentro de las 24 horas, y luego los reportes parcial y final',
 'X09c06': 'requerir la recuperación ambiental con monitoreos hasta volver a las condiciones previas',
 'X16c01': 'la certificación de Mininterior sobre presencia de comunidades étnicas en el área',
 'X16c02': 'la consulta previa es un derecho fundamental que no se reemplaza con una audiencia pública',
 'X16c03': 'darle trámite y verificar los hechos, porque describe hechos concretos e identificables',
 'X16c04': 'reconocerla, porque el art. 69 también cubre los trámites sancionatorios',
 'X09c05': 'protección financiera: recursos contratados antes del evento para cubrir los daños',
 'X06c03': 'compensación, porque resarce un impacto que no se pudo evitar, mitigar ni corregir',
 'X01c03': 'la CAR, competente para centrales de 10 a menos de 100 MW',
}
for _lst in QS.values():
    for _q in _lst:
        if _q['id'] in SHORT: _q['o'][0]['t'] = SHORT[_q['id']]
