# -*- coding: utf-8 -*-
"""Preguntas estilo examen · petición, servicio al ciudadano, comportamentales, datos, y módulos nuevos M17-M19."""
from _h import MQ, Q, C, L, T, MOD, H, SAC, BOTH

FP = "https://www.funcionpublica.gov.co/eva/gestornormativo/"
def LB(id, norma, titulo, ent, url, arts, vig='', nota='', v=True):
    return {"id": id, "norma": norma, "titulo": titulo, "ent": ent, "url": url, "arts": [{"a": a, "r": r} for a, r in arts], "vig": vig, "nota": nota, "v": v}

LIB = [
 LB("L152", "Ley 152 de 1994", "Ley Orgánica del Plan de Desarrollo", "Función Pública · Gestor Normativo", FP + "norma.php?i=327",
    [("Art. 39", "El proyecto de plan territorial se presenta al Consejo Territorial de Planeación a más tardar dentro de los 2 meses siguientes a la posesión; el consejo tiene 1 mes para emitir su concepto, que no es vinculante."),
     ("Art. 40", "El plan se somete a la asamblea o al concejo dentro de los primeros 4 meses del periodo; si no decide dentro del mes siguiente, el gobernador o alcalde puede adoptarlo por decreto.")]),
 LB("PLANCAR", "Decreto 1076 de 2015, arts. 2.2.8.5.1.4 y 2.2.8.6.4.1 y ss. (Decretos 1200 de 2004 y 1540 de 2020)", "Instrumentos de planificación de las CAR: PGAR, Plan de Acción Cuatrienal y presupuesto", "Función Pública · Decreto 1540 de 2020",
    FP + "norma_pdf.php?i=149259",
    [("PGAR (2.2.8.5.1.4)", "Vigencia mínima de 10 años; lo aprueba el Consejo Directivo; componentes mínimos: diagnóstico ambiental, visión regional, líneas estratégicas e instrumentos de seguimiento y evaluación."),
     ("Plan de Acción Cuatrienal (2.2.8.4.1.22, Decreto 1540 de 2020)", "Dentro de los 4 primeros meses del periodo institucional, el director general lo presenta para aprobación del Consejo Directivo; se presenta en audiencia pública dentro de ese mismo plazo para recibir comentarios."),
     ("Componentes del PAC", "Marco general, síntesis ambiental de la jurisdicción, acciones operativas, plan financiero e instrumentos de seguimiento y evaluación."),
     ("Seguimiento", "Audiencia pública de seguimiento al Plan de Acción en abril de cada año; el presupuesto anual guarda concordancia con el PAC (2.2.8.6.4.13)."),
     ("Cambio de director", "Quien llega por el periodo restante continúa la ejecución del PAC y puede presentar ajustes justificados dentro del mes siguiente a su designación.")],
    nota="Verifica si hay modificaciones posteriores al horizonte del PGAR."),
 LB("D612", "Decreto 612 de 2018 (Decreto 1083 de 2015, art. 2.2.22.3.14)", "Integración de los planes institucionales y estratégicos al Plan de Acción", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/decreto_0612_2018.htm",
    [("2.2.22.3.14", "Las entidades integran al Plan de Acción (Ley 1474, art. 74) doce planes institucionales y estratégicos y los publican en su página web a más tardar el 31 de enero de cada año: PINAR, Plan Anual de Adquisiciones, Plan Anual de Vacantes, Previsión de Recursos Humanos, Estratégico de Talento Humano, Institucional de Capacitación, Incentivos, Seguridad y Salud en el Trabajo, Anticorrupción y de Atención al Ciudadano, PETI, Tratamiento de Riesgos de Seguridad de la Información y Seguridad y Privacidad de la Información."),
     ("Parágrafo 1", "La integración no afecta las competencias de las instancias que formulan y adoptan cada plan.")]),
 LB("L1437S", "Ley 1437 de 2011 · procedimiento sancionatorio general, principios y revocación directa", "CPACA, arts. 3, 47 a 52 y 93 a 97", "Cancillería · Normograma (CPACA)",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr001.htm",
    [("Art. 3", "Principios: debido proceso, igualdad, imparcialidad, buena fe, moralidad, participación, responsabilidad, transparencia, publicidad, coordinación, eficacia, economía y celeridad."),
     ("Art. 47", "Averiguaciones preliminares; formulación de cargos notificada personalmente; descargos y pruebas dentro de los 15 días siguientes. Aplica cuando no hay procedimiento especial (en lo ambiental rige la Ley 1333)."),
     ("Art. 48", "Periodo probatorio no mayor de 30 días; hasta 60 si son 3 o más investigados o hay pruebas en el exterior; luego traslado de 10 días para alegatos."),
     ("Art. 49", "Decisión dentro de los 30 días siguientes a la presentación de los alegatos."),
     ("Art. 50", "Graduación: daño o peligro, beneficio, reincidencia, resistencia u obstrucción, ocultamiento, diligencia, renuencia, y reconocimiento o aceptación expresa de la infracción antes del decreto de pruebas."),
     ("Art. 52", "La facultad sancionatoria general caduca a los 3 años del hecho; los recursos se deciden en 1 año o se entienden fallados a favor del recurrente."),
     ("Art. 93", "Causales de revocación: oposición manifiesta a la Constitución o a la ley; no conformidad con el interés público o social; agravio injustificado a una persona."),
     ("Art. 94", "A solicitud de parte no procede por la causal 1 si el peticionario interpuso los recursos procedentes."),
     ("Art. 95", "La revocación puede cumplirse aun acudiendo al juez, siempre que no se haya notificado auto admisorio de la demanda; las solicitudes se resuelven dentro de los 2 meses."),
     ("Art. 96", "Ni la petición ni la decisión de revocación reviven términos para demandar."),
     ("Art. 97", "El acto particular que creó o modificó una situación jurídica o reconoció un derecho no se revoca sin el consentimiento previo, expreso y escrito del titular; si se niega y el acto es ilegal, la autoridad debe demandarlo.")]),
 LB("L507", "Ley 507 de 1999, art. 1, par. 6; Sentencia C-431 de 2000", "Concertación de los asuntos ambientales del POT con la CAR", "Corte Constitucional · ANLA Eureka",
    "https://www.anla.gov.co/wanla/eureka/jurisprudencia/sentencias/sentencia-c-431-de-2000-de-la-corte-constitucional-plan-de-ordenamiento-territorial-pot-plan-parcial-el-silencio-administrativo-positivo-en-asuntos-ambientales-no-es-viable",
    [("Par. 6", "El proyecto de POT se somete a la CAR para concertar los asuntos exclusivamente ambientales; la autoridad dispone de 30 días."),
     ("C-431 de 2000", "La Corte retiró la aprobación presunta: no hay silencio positivo en la concertación ambiental del POT ni del plan parcial.")]),
]

QS = {}
def add(m, *qs):
    QS.setdefault(m, []).extend(qs)

# ===================== M10 · Derecho de petición y CPACA =====================
add('M10',
MQ('X10a01', 'Un ciudadano de Fusagasugá radica una petición pidiendo copia de los informes de seguimiento de una concesión. Transcurridos 12 días hábiles, la dependencia no ha respondido ni ha informado prórroga alguna, y el ciudadano llama a reclamar.',
   'Ante esta situación, el servidor público responsable debe tener claro que',
   ('se entiende aceptada la solicitud de documentos, por lo que no puede negarse y las copias deben entregarse dentro de los 3 días siguientes', 'Ley 1755, art. 14 num. 1.'),
   [('opera el silencio negativo y el ciudadano debe acudir al juez para obtener los documentos', 'Confunde reglas.'),
    ('la entidad puede responder hasta el día 30, porque se trata de una consulta técnica', 'Confunde modalidades.'),
    ('la entidad puede negar la entrega si justifica la demora en la carga laboral de la dependencia', 'Razón falsa.')],
   'Ley 1755 de 2015', 'art. 14 num. 1', 'L1755', b=3, f='quepasa', r='Documentos sin respuesta en 10 días: copias en 3.'),
MQ('X10a02', 'Una petición de interés particular para la reconsideración de un cobro quedó incompleta. La entidad requirió al peticionario dentro del término y, transcurrido un mes, este no aportó los documentos ni pidió prórroga.',
   'Para cerrar la actuación, el servidor público debe',
   ('decretar el desistimiento tácito mediante acto motivado, notificado personalmente, contra el cual solo procede reposición', 'Ley 1755, art. 17.'),
   [('archivar la petición de plano, sin acto administrativo, porque el ciudadano perdió interés', 'Omite el acto motivado.'),
    ('resolver de fondo negando la petición por falta de pruebas', 'Desconoce la figura del desistimiento.'),
    ('esperar 3 meses para que opere el silencio negativo y luego archivar', 'Inacción.')],
   'Ley 1755 de 2015', 'art. 17', 'L1755', b=3, f='quesigue', r='No completó en 1 mes: desistimiento motivado.'),
MQ('X10a03', 'Llega a la CAR una petición sobre el reconocimiento de una pensión de un exfuncionario de otra entidad del orden nacional, que nada tiene que ver con las funciones de la Corporación. El peticionario la radicó por escrito.',
   'Para dar el trámite que corresponde, el servidor público debe',
   ('remitirla a la autoridad competente dentro de los 5 días siguientes a la recepción, con copia al peticionario', 'Ley 1755, art. 21.'),
   [('devolverla al peticionario indicándole que la presente ante la entidad correcta', 'Prohibido: se remite.'),
    ('resolverla de fondo para no afectar el derecho fundamental del ciudadano', 'Extralimitación.'),
    ('archivarla porque la CAR no tiene competencia sobre asuntos pensionales', 'Inacción.')],
   'Ley 1755 de 2015', 'art. 21', 'L1755', b=2, f='quien', r='Sin competencia: remito en 5 días con copia.'),
MQ('X10a04', 'Una organización industrial pide a la CAR un concepto sobre cómo interpreta un artículo del decreto de vertimientos. Un mes después de recibir el concepto, la empresa exige que la CAR lo aplique como si fuera una orden obligatoria en un trámite de terceros.',
   'Para responder, el servidor público debe aclarar que',
   ('los conceptos emitidos en respuesta a consultas no son de obligatorio cumplimiento ni ejecución', 'Ley 1755, art. 28.'),
   [('el concepto es vinculante para la entidad y para terceros desde que se notifica', 'Razón falsa.'),
    ('el concepto solo es vinculante si fue emitido por el director general', 'Inventa una condición.'),
    ('el concepto obliga una vez transcurre el término de 30 días de la consulta', 'Confunde término con efecto.')],
   'Ley 1755 de 2015', 'art. 28', 'L1755', b=3, f='comprension', r='Concepto: no obligatorio.'),
MQ('X10a06', 'Al revisar un expediente de un tercero que pide un académico, el servidor público verifica que mezcla información pública con datos personales sensibles de un usuario y con secretos industriales del proceso productivo.',
   'Para atender la solicitud, el servidor público debe',
   ('entregar la información pública y reservar o anonimizar solo las partes clasificadas o reservadas, motivando la decisión', 'Ley 1712, art. 21 (divulgación parcial).'),
   [('negar la totalidad del expediente porque contiene información clasificada', 'Desconoce la divulgación parcial.'),
    ('entregar todo el expediente porque es un documento público', 'Desconoce las excepciones.'),
    ('pedir al académico que obtenga autorización de todos los terceros mencionados', 'Atajo.')],
   'Ley 1712 de 2014', 'art. 21', '', b=4, f='mejor', r='Divulgación parcial: entrego lo público, reservo lo demás.', v=False),
MQ('X10a07', 'Una entidad notifica electrónicamente una resolución a un usuario que autorizó este medio. El usuario abre el mensaje con el acto tres días después de enviado y, a los diez días de abierto, presenta reposición. El área jurídica duda si el recurso es oportuno.',
   'Para resolver, el servidor público debe considerar que la notificación electrónica',
   ('queda surtida en la fecha y hora en que el administrado accede al acto, hecho que certifica la entidad, por lo que el recurso es oportuno', 'Ley 1437, art. 56 (mod. Ley 2080).'),
   [('queda surtida en la fecha de envío del mensaje, por lo que el recurso es extemporáneo', 'Desconoce la modificación de la Ley 2080.'),
    ('queda surtida 5 días después del envío, como si fuera una notificación por aviso', 'Mezcla figuras.'),
    ('no produce efectos hasta que el usuario confirme por escrito que leyó el acto', 'Inventa un requisito.')],
   'Ley 1437 de 2011 (Ley 2080 de 2021)', 'art. 56', 'L1437', b=4, f='cuando', r='Electrónica: surtida al acceder al acto.'),
MQ('X10a08', 'Un texto llega a la ventanilla sin que se entienda qué pide el remitente; no contiene expresiones irrespetuosas, pero la redacción es ininteligible. El funcionario propone archivarlo sin más trámite.',
   'Para tramitarlo correctamente, el servidor público debe',
   ('requerir al peticionario para que la aclare dentro de los 10 días siguientes y, si no la corrige, archivarla', 'Ley 1755, art. 19: petición oscura.'),
   [('archivarla de plano porque no es posible identificar el objeto de la petición', 'Omite el requerimiento previo.'),
    ('responderla de fondo con la información general de la entidad', 'No resuelve.'),
    ('rechazarla por irrespetuosa, aunque no tenga expresiones ofensivas', 'Razón falsa.')],
   'Ley 1755 de 2015', 'art. 19', 'L1755', b=3, f='quesigue', r='Petición oscura: requerir aclaración en 10 días.'),
)

# ===================== M16 · Servicio al ciudadano =====================
add('M16',
MQ('X16a01', 'Un ciudadano radica una petición sin adjuntar documentos que la norma exige para resolver de fondo. El servidor que recibe advierte la carencia, pero el peticionario insiste en que se le reciba de todas formas.',
   'Ante esta situación, el servidor público debe',
   ('radicar la petición e indicar al peticionario los documentos que faltan, sin que ello sea causa de rechazo', 'Ley 1755, art. 15 y Decreto 1166, art. 2.2.3.12.3 num. 6: si insiste, se radica.'),
   [('negarse a radicarla hasta que traiga todos los documentos exigidos', 'Prohibido: no se rechaza la radicación.'),
    ('radicarla y archivarla de inmediato por estar incompleta', 'Omite el requerimiento.'),
    ('radicarla solo si el peticionario firma una renuncia a los términos legales', 'Inventa un requisito.')],
   'Ley 1755 de 2015; Decreto 1166 de 2016', 'arts. 15; 2.2.3.12.3', 'D1166', b=3, f='quesigue', r='Insiste: se radica y se le dice qué falta.'),
MQ('X16a02', 'Una persona de una comunidad vulnerable pide información sobre los permisos otorgados para un proyecto extractivo cercano a su territorio. El área jurídica propone negarla porque el solicitante no justificó un interés especial.',
   'Para responder, el servidor público debe aplicar el criterio según el cual',
   ('para acceder a información pública ambiental no se exige demostrar interés ni motivar la solicitud', 'Ley 99, art. 69 y 74; Acuerdo de Escazú, art. 5; Ley 1712.'),
   [('solo puede entregarse a quien demuestre interés directo en el proyecto', 'Razón falsa.'),
    ('debe pedirse autorización al titular del proyecto antes de entregarla', 'Silla equivocada.'),
    ('solo puede consultarse en la sede, sin entregar copias', 'Restricción no prevista.')],
   'Ley 99 de 1993; Ley 2273 de 2022', 'arts. 69 y 74; art. 5', 'ESCAZU', b=3, f='comprension', r='Información ambiental: sin justificar interés.'),
MQ('X16a03', 'Una CAR inicia la revisión de un proyecto vial que atravesará una zona de alta biodiversidad y, para «cumplir» con la participación, publica un aviso en su sede física y da tres días para recibir comentarios.',
   'Considerando los principios de participación en asuntos ambientales, usted debe advertir que',
   ('la participación debe ser temprana, informada y con plazos razonables y medios adecuados que permitan al público incidir en la decisión', 'Acuerdo de Escazú, art. 7.'),
   [('basta con publicar el aviso en la sede física, aunque el plazo sea breve', 'Formalismo.'),
    ('la participación solo es obligatoria en proyectos con licencia de la ANLA', 'Razón falsa.'),
    ('la participación se cumple con la audiencia de rendición de cuentas anual', 'Confunde instrumentos.')],
   'Ley 2273 de 2022 (Acuerdo de Escazú)', 'art. 7', 'ESCAZU', b=4, f='mejor', r='Participación: temprana, informada y con plazos razonables.', v=False),
)

# ===================== M14 · Comportamentales =====================
add('M14',
MQ('X14a01', 'Su coordinador le pide entregar mañana un informe técnico que requiere una visita de campo que aún no ha realizado. Le sugiere «armarlo con las fotos de la visita anterior al mismo predio» para cumplir el indicador del mes.',
   'Ante esta situación, la conducta que mejor refleja el compromiso con la organización y la integridad es',
   ('explicar al coordinador que el informe requiere la visita, proponer una fecha realista y dejar constancia de la situación', 'Decreto 815: compromiso con la organización, orientación a resultados con integridad.'),
   [('elaborar el informe con las fotos anteriores, porque lo pidió el superior', 'Falsea la información.'),
    ('negarse a hacer el informe sin proponer ninguna alternativa', 'No aporta solución.'),
    ('pedir a otro compañero que lo firme para no asumir la responsabilidad', 'Elude la responsabilidad.')],
   'Decreto 815 de 2018', 'art. 2.2.4.7', 'D815', b=4, f='mejor', r='Cumplir sí, falsear no.', k='comp'),
MQ('X14a02', 'Se implementa un nuevo aplicativo para registrar las visitas técnicas y varios compañeros se quejan de que es más lento que las planillas en Excel. Usted ya aprendió a usarlo.',
   'La actuación que mejor refleja la adaptación al cambio y el trabajo en equipo es',
   ('compartir con los compañeros lo aprendido y reportar al área de sistemas las fallas concretas para mejorar el aplicativo', 'Decreto 815: adaptación al cambio, trabajo en equipo, aprendizaje continuo.'),
   [('seguir usando el Excel hasta que el aplicativo funcione perfectamente', 'Resistencia al cambio.'),
    ('quejarse con el director para que suspendan la implementación', 'No aporta.'),
    ('usar el aplicativo solo para sus casos y no involucrarse con los demás', 'Individualismo.')],
   'Decreto 815 de 2018', 'art. 2.2.4.7', 'D815', b=3, f='mejor', r='Cambio: aprendo, comparto y reporto.', k='comp'),
MQ('X14a03', 'Un usuario muy conocido en el municipio le ofrece «agradecerle» con un mercado si le agiliza la visita de su concesión, que está en lista de espera detrás de otros cinco usuarios.',
   'La actuación más adecuada es',
   ('rechazar el ofrecimiento, mantener el orden de programación y explicarle con respeto los tiempos del trámite', 'Integridad, imparcialidad e igualdad (CPACA, art. 3).'),
   [('aceptar el mercado, porque es un detalle de bajo valor y no cambia la decisión técnica', 'Conflicto de interés.'),
    ('rechazar el mercado, pero adelantar la visita por tratarse de un usuario importante', 'Trato preferente.'),
    ('aceptar y donar el mercado a un hogar comunitario para no ofender al usuario', 'Sigue siendo una dádiva.')],
   'Ley 1437 de 2011; Decreto 815 de 2018', 'art. 3', 'D815', b=4, f='mejor', r='Dádiva: no; orden objetivo.', k='comp'),
MQ('X14a04', 'Usted lidera una visita conjunta con un técnico nuevo que comete un error de medición frente al usuario, quien lo aprovecha para desacreditar a la CAR.',
   'La actuación que mejor refleja el liderazgo y la orientación al ciudadano es',
   ('corregir la medición de inmediato con el técnico, explicar al usuario el procedimiento y retroalimentar al técnico en privado', 'Decreto 815: orientación al usuario, trabajo en equipo, desarrollo de otros.'),
   [('regañar al técnico frente al usuario para mostrar control de la visita', 'Afecta al equipo.'),
    ('suspender la visita y reprogramarla sin explicación', 'Afecta el servicio.'),
    ('ignorar el error para no alargar la diligencia', 'Compromete la calidad.')],
   'Decreto 815 de 2018', 'art. 2.2.4.8', 'D815', b=3, f='mejor', r='Corrijo en el acto, retroalimento en privado.', k='comp'),
)

# ===================== M12 · Datos =====================
add('M12',
MQ('X12a01', 'Usted consolida en Excel el seguimiento de 300 concesiones y necesita traer, desde otra hoja, el caudal concesionado de cada expediente usando el número de expediente como clave, sin que un error de orden afecte el resultado.',
   'La forma más adecuada de hacerlo es',
   ('usar una búsqueda exacta por clave, como BUSCARX o BUSCARV con coincidencia exacta', 'Buena práctica de Excel: coincidencia exacta por clave única.'),
   [('copiar y pegar los valores asumiendo que ambas hojas tienen el mismo orden', 'Riesgo de desalineación.'),
    ('usar BUSCARV con coincidencia aproximada, porque es más rápida', 'Devuelve valores errados si no hay orden.'),
    ('sumar los caudales de ambas hojas con SUMA y dividir entre dos', 'No tiene sentido.')],
   'Excel · funciones de búsqueda', '', '', b=2, f='mejor', r='Clave única + coincidencia exacta.'),
MQ('X12a02', 'En un tablero de Power BI de PQRSD, el indicador de oportunidad muestra valores diferentes al filtrar por regional y al ver el total, y el coordinador sospecha que la medida suma porcentajes.',
   'Para corregir el tablero, usted debe',
   ('definir la medida como cociente de sumas (respondidas en término entre vencidas) y no como suma o promedio de porcentajes', 'Buena práctica analítica: los porcentajes se recalculan, no se suman.'),
   [('promediar los porcentajes de las regionales para obtener el total', 'Sesgo por tamaño.'),
    ('sumar los porcentajes de cada regional', 'Resultado sin sentido.'),
    ('ocultar el total para evitar confusiones', 'Elude el problema.')],
   'Power BI · medidas DAX', '', '', b=3, f='mejor', r='Porcentaje total = suma ÷ suma.'),
)

# ===================== M17 · Planeación estratégica (nuevo) =====================
m17_micro = [
L('M17L1', 'Instrumentos de planificación de la CAR', '''
| Instrumento | Horizonte | Quién lo aprueba | Claves |
|---|---|---|---|
| **PGAR** | **Mínimo 10 años** | Consejo Directivo | Diagnóstico, visión regional, líneas estratégicas, seguimiento |
| **Plan de Acción Cuatrienal** | 4 años (periodo del director) | Consejo Directivo | Se presenta en **audiencia pública** y para aprobación **dentro de los 4 primeros meses** del periodo |
| **Presupuesto anual** | 1 año | Consejo Directivo | Concordante con el PAC |

- Componentes del PAC: **marco general, síntesis ambiental, acciones operativas, plan financiero, seguimiento y evaluación**.
- **Abril de cada año:** audiencia pública de seguimiento al PAC.
- Si cambia el director, el nuevo **continúa** el PAC y puede proponer ajustes justificados **en el mes siguiente**.
''', rec='PGAR ≥ 10 años · PAC en 4 meses con audiencia · seguimiento en abril.', fuentes=['PLANCAR']),
L('M17L2', 'Plan de desarrollo territorial y plan de acción institucional', '''
**Plan de desarrollo territorial (Ley 152 de 1994):**
1. Al CTP a más tardar **2 meses** después de la posesión.
2. El CTP emite concepto en **1 mes**; no es vinculante.
3. A la asamblea o concejo dentro de los **primeros 4 meses** del periodo.
4. Si no decide en **1 mes**, el mandatario lo adopta **por decreto**.

**Plan de acción institucional (Decreto 612 de 2018):** integra **12 planes** (PINAR, adquisiciones, vacantes, talento humano, capacitación, incentivos, SST, anticorrupción y atención al ciudadano, PETI, riesgos y seguridad de la información…) y se publica en la web **a más tardar el 31 de enero**.

**Indicadores (cadena de valor):** eficacia = metas logradas frente a programadas; eficiencia = recursos usados por producto; efectividad = cambio en el resultado o impacto buscado.
''', rec='2 meses al CTP · 1 mes de concepto · 4 meses al concejo · 31 de enero el plan de acción.', fuentes=['L152', 'D612']),
]
m17_mapa = T('Planeación', T('!CAR', 'PGAR ≥ 10 años', 'PAC: 4 meses + audiencia', 'Seguimiento en abril', 'Presupuesto concordante'),
             T('Territorial', 'CTP: 2 meses / 1 mes', 'Concejo: 4 meses', 'Sin decisión en 1 mes: decreto'),
             T('Institucional', '12 planes integrados', '31 de enero en la web'),
             T('Indicadores', 'Eficacia', 'Eficiencia', 'Efectividad'))
m17_audio = {'t': 'Planeación estratégica', 'txt': '''El PGAR mira lejos: mínimo diez años, y lo aprueba el Consejo Directivo. El Plan de Acción Cuatrienal concreta el compromiso del director: se presenta en audiencia pública y para aprobación del Consejo Directivo dentro de los primeros cuatro meses del periodo, y cada abril hay audiencia de seguimiento.
En los municipios y departamentos, el proyecto de plan de desarrollo va al Consejo Territorial de Planeación a más tardar a los dos meses de la posesión; el consejo tiene un mes para conceptuar, y su concepto no obliga. El plan va al concejo o a la asamblea dentro de los cuatro primeros meses; si no deciden en un mes, el mandatario lo adopta por decreto.
Y en cada entidad, el plan de acción integra doce planes institucionales y se publica a más tardar el treinta y uno de enero.'''}
m17_qs = [
MQ('X17a01', 'El director general de la CAR, recién posesionado para un nuevo periodo institucional, encarga a la oficina de planeación el Plan de Acción Cuatrienal. La oficina propone presentarlo al Consejo Directivo en el séptimo mes, para tener tiempo de hacer talleres con todas las regionales.',
   'Para ajustar el cronograma a la norma, usted debe advertir que',
   ('el Plan de Acción Cuatrienal debe presentarse en audiencia pública y para aprobación del Consejo Directivo dentro de los primeros 4 meses del periodo institucional', 'Decreto 1076, arts. 2.2.8.4.1.22 y 2.2.8.6.4.2 (Decreto 1540 de 2020).'),
   [('el plan puede presentarse en cualquier momento del primer año, siempre que se publique en la web', 'Plazo inventado.'),
    ('el plan lo aprueba el Ministerio de Ambiente, por lo que el plazo lo fija ese ministerio', 'Competencia ajena.'),
    ('el plan se presenta al finalizar el primer año, con base en la ejecución del presupuesto', 'Invierte la lógica.')],
   'Decreto 1076 de 2015 (Decreto 1540 de 2020)', 'arts. 2.2.8.4.1.22 y 2.2.8.6.4.2', 'PLANCAR', b=3, f='cuando', r='PAC: 4 primeros meses, con audiencia.'),
MQ('X17a02', 'La oficina de planeación de la CAR prepara la actualización del PGAR y un asesor propone que tenga un horizonte de cuatro años, «igual que el periodo del director», para facilitar su seguimiento.',
   'Para orientar la formulación, usted debe precisar que',
   ('el PGAR es el instrumento de largo plazo, con una vigencia mínima de 10 años, y se aprueba por el Consejo Directivo', 'Decreto 1076, art. 2.2.8.5.1.4 (Decreto 1200 de 2004).'),
   [('el PGAR y el Plan de Acción deben tener la misma vigencia para ser coherentes', 'Confunde instrumentos.'),
    ('el PGAR lo aprueba la asamblea corporativa con vigencia igual al periodo de los alcaldes', 'Razón falsa.'),
    ('el PGAR no tiene vigencia definida y se actualiza cuando lo pida el Ministerio', 'Razón falsa.')],
   'Decreto 1076 de 2015', 'art. 2.2.8.5.1.4', 'PLANCAR', b=3, f='comprension', r='PGAR: ≥ 10 años.'),
MQ('X17a03', 'Aprobado el Plan de Acción Cuatrienal, el director pregunta cómo debe rendir cuentas a la comunidad sobre su avance cada año y en qué mes debe hacerlo.',
   'Para responder, usted debe indicar que',
   ('debe convocar en abril de cada año una audiencia pública de seguimiento al Plan de Acción', 'Decreto 1076, sección de audiencias del PAC (2.2.8.6.4.x).'),
   [('basta con publicar el informe de gestión en la página web en diciembre', 'Incompleto.'),
    ('la rendición de cuentas se hace solo al terminar el cuatrienio', 'Desconoce el seguimiento anual.'),
    ('el seguimiento lo hace exclusivamente la Contraloría en su auditoría', 'Competencia ajena.')],
   'Decreto 1076 de 2015', 'art. 2.2.8.6.4.11', 'PLANCAR', b=3, f='cuando', r='Seguimiento PAC: audiencia en abril.'),
MQ('X17a04', 'A mitad del cuatrienio el Consejo Directivo designa un nuevo director general por el periodo restante. El nuevo director quiere desechar el Plan de Acción vigente y formular uno completamente nuevo con sus propias prioridades.',
   'Para orientarlo, usted debe explicar que',
   ('debe continuar con la ejecución del Plan vigente y, previa justificación, puede presentar ajustes al Consejo Directivo dentro del mes siguiente a su designación', 'Decreto 1076, art. 2.2.8.4.1.22 (Decreto 1540 de 2020).'),
   [('puede formular un plan nuevo en los 4 meses siguientes, como cualquier director entrante', 'Desconoce la regla de continuidad.'),
    ('debe ejecutar el plan sin ningún ajuste hasta el final del periodo', 'Desconoce la posibilidad de ajustes.'),
    ('debe someter el plan a una nueva audiencia pública antes de ejecutarlo', 'Inventa un trámite.')],
   'Decreto 1076 de 2015 (Decreto 1540 de 2020)', 'art. 2.2.8.4.1.22', 'PLANCAR', b=4, f='quesigue', r='Director por periodo restante: continúa; ajustes en 1 mes.'),
MQ('X17a05', 'Un alcalde posesionado el 1 de enero entrega el proyecto de plan de desarrollo al Consejo Territorial de Planeación el 15 de febrero. El consejo emite concepto el 20 de marzo con varias recomendaciones que el alcalde no comparte.',
   'Frente al concepto, usted debe tener en cuenta que',
   ('el concepto del Consejo Territorial de Planeación es consultivo y no vinculante, y el plan debe presentarse al concejo dentro de los primeros 4 meses del periodo', 'Ley 152, arts. 39 y 40.'),
   [('el alcalde debe acoger todas las recomendaciones porque el concepto es obligatorio', 'Razón falsa.'),
    ('el plan no puede presentarse al concejo hasta que el consejo apruebe una versión ajustada', 'Inventa un requisito.'),
    ('el concepto es extemporáneo y debe tenerse por no presentado', 'Cálculo errado del mes.')],
   'Ley 152 de 1994', 'arts. 39 y 40', 'L152', b=4, f='comprension', r='CTP: concepto no vinculante; concejo en 4 meses.'),
MQ('X17a06', 'El concejo de un municipio de la jurisdicción recibió el proyecto de plan de desarrollo dentro del término, pero dejó pasar más de un mes sin decidir por desacuerdos políticos. El alcalde pregunta a la CAR, como socia en la planificación, qué sigue.',
   'Para orientar al municipio, usted debe indicar que',
   ('si el concejo no decide dentro del mes siguiente, el alcalde puede adoptar el plan mediante decreto', 'Ley 152, art. 40.'),
   [('el municipio debe esperar a que el concejo decida, sin importar el tiempo', 'Inacción.'),
    ('el plan queda aprobado automáticamente sin necesidad de decreto', 'Omite el acto de adopción.'),
    ('el plan debe presentarse de nuevo al Consejo Territorial de Planeación', 'Inventa un trámite.')],
   'Ley 152 de 1994', 'art. 40', 'L152', b=3, f='quesigue', r='Concejo no decide en 1 mes: decreto.'),
MQ('X17a07', 'La oficina de planeación de una entidad pública consolida el plan de acción del próximo año. El jefe de talento humano pregunta si debe publicar aparte el plan de capacitación en marzo, como se hacía antes.',
   'Para responder, usted debe indicar que',
   ('los planes institucionales, entre ellos el de capacitación, se integran al plan de acción y se publican en la web a más tardar el 31 de enero', 'Decreto 612 de 2018 (Decreto 1083, art. 2.2.22.3.14).'),
   [('cada plan se publica por separado en la fecha que defina cada dependencia', 'Desconoce la integración.'),
    ('el plan de capacitación no se publica porque es un documento interno', 'Razón falsa.'),
    ('la integración solo aplica a las entidades del orden nacional, no a las CAR', 'Inventa una excepción.')],
   'Decreto 612 de 2018', 'art. 2.2.22.3.14', 'D612', b=3, f='cuando', r='12 planes en el plan de acción: 31 de enero.'),
MQ('X17a08', 'Al revisar los indicadores del Plan de Acción, usted encuentra que la meta «hectáreas restauradas» se cumplió al 100 %, pero el seguimiento muestra que la cobertura vegetal no ha mejorado porque el 60 % de los árboles sembrados murió.',
   'Para el informe de evaluación, usted debe concluir que',
   ('hubo eficacia en el producto, pero no efectividad en el resultado, por lo que se debe revisar la estrategia de restauración y su mantenimiento', 'Cadena de valor: producto ≠ resultado; eficacia ≠ efectividad.'),
   [('la meta se cumplió y no se requiere ningún ajuste', 'Confunde producto con resultado.'),
    ('el indicador es inválido y debe eliminarse del plan', 'Exagera.'),
    ('la eficiencia fue baja porque se gastó todo el presupuesto', 'Confunde conceptos.')],
   'Guías DNP de seguimiento (cadena de valor)', '', '', b=4, f='comprension', r='Eficacia en producto ≠ efectividad en resultado.', v=False),
]
m17_cards = [
C('Vigencia mínima del PGAR.', '10 años; lo aprueba el Consejo Directivo.', 'Decreto 1076, 2.2.8.5.1.4'),
C('Plazo para presentar el Plan de Acción Cuatrienal.', 'Primeros 4 meses del periodo, en audiencia pública y al Consejo Directivo.', 'Decreto 1540 de 2020'),
C('Audiencia de seguimiento al PAC.', 'En abril de cada año.', 'Decreto 1076'),
C('Nuevo director por el periodo restante.', 'Continúa el PAC; ajustes justificados en 1 mes.', 'Decreto 1540 de 2020'),
C('Plan de desarrollo al CTP.', 'A más tardar 2 meses después de la posesión; concepto en 1 mes, no vinculante.', 'Ley 152, art. 39'),
C('Concejo no decide el plan en 1 mes.', 'El alcalde lo adopta por decreto.', 'Ley 152, art. 40'),
C('Fecha de publicación del plan de acción integrado.', '31 de enero de cada año.', 'Decreto 612 de 2018'),
]
M17 = MOD('M17', '17', 'Planeación estratégica e institucional', 'PGAR, Plan de Acción Cuatrienal, plan de desarrollo territorial, plan de acción integrado e indicadores.', '#CFE8FF', 'mixto', ['T'],
          {'250015': [5, 10], '250013': [9]}, 'Oficial para la 250015 (conocimiento «Planes de Gestión Ambiental Regional y de Acción Institucional»); transversal para la 250013.', 2,
          m17_micro, m17_mapa, m17_audio, m17_qs, m17_cards)

# ===================== M18 · Instrumentos económicos y gestión ambiental (nuevo) =====================
m18_micro = [
L('M18L1', 'Instrumentos económicos del agua', '''
| Instrumento | Qué es | Claves |
|---|---|---|
| **Tasa retributiva** | Tributo por la **carga contaminante** vertida | DBO5 y SST; se cobra aunque se cumpla la norma; recaudo a descontaminación y monitoreo (Decreto 1553 de 2024) |
| **Tasa por utilización de aguas** | Cobro por el **volumen** de agua usado | Ley 99, art. 43 |
| **Tarifa de evaluación y seguimiento** | Recupera el costo del servicio | Ley 633, art. 96: topes 0,6 / 0,5 / 0,4 % |
| **Compensación biótica** | Acciones ecológicas por impactos no evitables | Equivalencia ecosistémica y adicionalidad (Resolución 256 de 2018) |

**La lógica:** el instrumento económico **no es una sanción** y no autoriza a incumplir.
''', rec='Tasa ≠ sanción · retributiva = carga · uso = volumen.', fuentes=['TASAS', 'L633', 'L99'], tipo='mixto'),
L('M18L2', 'Gestión ambiental institucional y sectorial', '''
- **Plan de acción institucional:** integra los planes de la entidad (Decreto 612 de 2018).
- **Cambio climático (Ley 1931 de 2018):** planes integrales de gestión del cambio climático territoriales y sectoriales, que se incorporan en los instrumentos de planificación.
- **Responsabilidad extendida del productor (envases y empaques):** los productores formulan e implementan planes de gestión ambiental de residuos de envases y empaques.
- **Sistemas de gestión ambiental (ISO 14001):** enfoque de ciclo de vida, aspectos ambientales en condiciones normales, anormales y de emergencia, y mejora continua.

> Verifica las normas sectoriales citadas en la biblioteca: varias están marcadas como pendientes de revisión.
''', rec='Ciclo de vida, condiciones anormales y emergencias; mejora continua.', fuentes=['D612'], v=False, tipo='inferido'),
]
m18_mapa = T('Instrumentos', T('!Económicos', 'Tasa retributiva: carga', 'Tasa por uso: volumen', 'Tarifa de evaluación: costo', 'Compensación: equivalencia'),
             T('Gestión', 'Plan de acción integrado', 'Cambio climático', 'REP envases', 'ISO 14001: ciclo de vida'))
m18_audio = {'t': 'Instrumentos económicos', 'txt': '''La tasa retributiva se cobra por la carga contaminante vertida, medida con la DBO5 y los sólidos suspendidos, aunque el usuario cumpla la norma. No es una sanción ni un permiso para contaminar: su recaudo financia la descontaminación y el monitoreo.
La tasa por utilización de aguas se cobra por el volumen usado. La tarifa de evaluación recupera el costo del servicio, con topes de cero coma seis, cero coma cinco y cero coma cuatro por ciento según el valor del proyecto.
Y la compensación biótica se hace con acciones ecológicas en ecosistemas equivalentes al afectado y con adicionalidad, no con pagos en dinero.'''}
m18_qs = [
MQ('X18a01', 'Durante la facturación anual de la tasa retributiva, un usuario presenta reclamo argumentando que no ha podido terminar sus obras de saneamiento por causas ajenas a su voluntad y pide la exención del cobro mientras termina la obra.',
   'Frente a esta solicitud, el servidor público que resuelve la reclamación debe tener en cuenta que',
   ('la tasa retributiva se causa por la carga contaminante efectivamente vertida, de modo que el retraso en las obras no exime del cobro', 'Tasa retributiva: cobro por carga vertida (Decreto 1076, Cap. 7, Título 9; Decreto 1553 de 2024).'),
   [('procede suspender indefinidamente el cobro hasta que el usuario termine las obras', 'Inventa una exención.'),
    ('procede la condonación total porque las causas externas eximen de responsabilidad', 'Confunde tasa con sanción.'),
    ('debe aplicarse el factor regional máximo para sancionar el retraso', 'Confunde el factor regional con una sanción.')],
   'Decreto 1076 de 2015 (Decreto 1553 de 2024)', 'Cap. 7, Título 9', 'TASAS', b=4, f='quepasa', r='Tasa retributiva: se paga por la carga vertida.', v=False),
MQ('X18a02', 'Un alcalde pide a la CAR destinar el recaudo de la tasa retributiva del municipio a pavimentar vías, porque «al fin y al cabo es plata de los usuarios del municipio».',
   'Para responder, usted debe explicar que',
   ('el recaudo de la tasa retributiva tiene destinación específica a proyectos de descontaminación hídrica y monitoreo de la calidad del agua', 'Destinación de la tasa retributiva (Minambiente).'),
   [('el recaudo es de libre destinación de la CAR y puede transferirse al municipio', 'Razón falsa.'),
    ('el recaudo puede usarse en vías si estas mejoran el acceso a la planta de tratamiento', 'Atajo.'),
    ('el recaudo pertenece al municipio porque los usuarios son sus habitantes', 'Razón falsa.')],
   'Decreto 1076 de 2015 (Decreto 1553 de 2024)', 'Cap. 7, Título 9', 'TASAS', b=3, f='comprension', r='Retributiva: destinación específica.'),
MQ('X18a03', 'Una entidad pública adopta un sistema de gestión ambiental basado en ISO 14001. El comité técnico analiza solo las emisiones y vertimientos del horario laboral ordinario, dejando por fuera mantenimientos, arranques y posibles emergencias.',
   'Teniendo en cuenta el enfoque del sistema, usted debe advertir que',
   ('los aspectos ambientales deben identificarse en condiciones normales, anormales y de emergencia, con perspectiva de ciclo de vida', 'ISO 14001:2015, numeral 6.1.2.'),
   [('basta con las condiciones normales, porque las emergencias se atienden con el plan de contingencia', 'Incompleto.'),
    ('el sistema solo cubre los aspectos que tengan permiso ambiental vigente', 'Razón falsa.'),
    ('el análisis se limita a los procesos certificados por la autoridad ambiental', 'Inventa una restricción.')],
   'ISO 14001:2015', 'num. 6.1.2', '', b=4, f='mejor', r='Aspectos: normal, anormal y emergencia.', v=False),
MQ('X18a04', 'Un municipio pide a la CAR apoyo para formular su componente de cambio climático. Varios municipios de la jurisdicción no han incorporado medidas de adaptación en sus planes de ordenamiento.',
   'Para articular la gestión climática, usted debe promover que',
   ('las medidas de los planes integrales de gestión del cambio climático territoriales se incorporen en los planes de desarrollo y de ordenamiento territorial', 'Ley 1931 de 2018.'),
   [('la gestión del cambio climático se limite a campañas de educación ambiental', 'Incompleto.'),
    ('la CAR formule y adopte directamente los POT con las medidas climáticas', 'Competencia ajena.'),
    ('se espere a que el Ministerio expida un plan nacional para cada municipio', 'Inacción.')],
   'Ley 1931 de 2018', '', '', b=3, f='mejor', r='Clima: incorporar en POT y planes de desarrollo.', v=False),
]
m18_cards = [
C('Tasa retributiva: parámetros de cobro.', 'DBO5 y SST.', 'Decreto 1076, Cap. 7'),
C('¿La tasa retributiva es una sanción?', 'No: se cobra por la carga aunque se cumpla la norma.', 'Decreto 1553 de 2024'),
C('Destino del recaudo de la tasa retributiva.', 'Descontaminación hídrica y monitoreo de calidad.', 'Minambiente'),
C('Compensación biótica: dos principios.', 'Equivalencia ecosistémica y adicionalidad.', 'Resolución 256 de 2018'),
]
M18 = MOD('M18', '18', 'Instrumentos económicos y gestión ambiental', 'Tasas, tarifas, compensaciones, cambio climático y sistemas de gestión ambiental.', '#E2F5D0', 'inferido', ['T'],
          {'250015': [3, 6], '250013': [8]}, 'Inferido de las funciones de control y seguimiento y de liquidación de cobros; los ejes de Misión Mérito lo incluyen.', 1,
          m18_micro, m18_mapa, m18_audio, m18_qs, m18_cards)

# ===================== M19 · Derecho y procedimiento administrativo (nuevo) =====================
m19_micro = [
L('M19L1', 'Principios y actos administrativos', '''
**Principios (CPACA, art. 3):** debido proceso, igualdad, imparcialidad, buena fe, moralidad, participación, responsabilidad, transparencia, publicidad, coordinación, **eficacia** (remover obstáculos formales), **economía** (mínimo de actuaciones y gastos) y **celeridad** (impulso oficioso, sin dilaciones).

- **Competencia:** solo decide quien tiene la competencia; la celeridad no habilita a decidir sin ella.
- **Actos generales:** se publican. **Actos particulares:** se notifican.
- **Acto que decide pruebas:** sin recurso (art. 40).
''', rec='Economía = mínimo de actuaciones; celeridad = sin dilaciones; eficacia = lo formal no tumba lo sustancial.', fuentes=['L1437S']),
L('M19L2', 'Sancionatorio general y revocación directa', '''
**Sancionatorio general (CPACA, arts. 47-52)** — solo si no hay norma especial (en lo ambiental manda la Ley 1333):

| Etapa | Término |
|---|---|
| Descargos | **15 días** desde la notificación de cargos |
| Pruebas | **≤ 30 días** (hasta **60** si hay 3 o más investigados o pruebas en el exterior) |
| Alegatos | **10 días** |
| Decisión | **30 días** tras los alegatos |
| Caducidad | **3 años** desde el hecho |
| Recursos | Se deciden en **1 año** o se entienden fallados a favor |

**Revocación directa (arts. 93-97):** causales (ilegalidad manifiesta, interés público, agravio injustificado); a solicitud de parte **no procede por ilegalidad si se usaron los recursos**; procede aun demandado el acto **si no se ha notificado el auto admisorio**; se resuelve en **2 meses**; **no revive términos**; un acto particular favorable no se revoca **sin consentimiento previo, expreso y escrito** del titular.
''', rec='15 · 30/60 · 10 · 30 · 3 años. Revocación: 2 meses, consentimiento, no revive términos.', fuentes=['L1437S']),
]
m19_mapa = T('Procedimiento administrativo', T('Principios', 'Eficacia', 'Economía', 'Celeridad', 'Debido proceso'),
             T('!Sancionatorio CPACA', 'Descargos 15 días', 'Pruebas 30 (60)', 'Alegatos 10', 'Decisión 30', 'Caducidad 3 años'),
             T('!Revocación', 'Tres causales', 'No si usó recursos (causal 1)', 'Hasta auto admisorio', '2 meses', 'Consentimiento del titular'))
m19_audio = {'t': 'Procedimiento administrativo', 'txt': '''Cuando no hay procedimiento especial, el sancionatorio general del CPACA va así: quince días para descargos, hasta treinta días de pruebas, sesenta si hay tres o más investigados o pruebas en el exterior, diez días de alegatos y treinta para decidir. La facultad caduca a los tres años del hecho. En lo ambiental no se usa esta regla: manda la Ley 1333, con su caducidad de veinte años.
La revocación directa procede por ilegalidad manifiesta, por interés público o por agravio injustificado. Si el interesado ya usó los recursos, no puede pedirla por ilegalidad. Puede revocarse aun demandado el acto, mientras no se haya notificado el auto admisorio; se resuelve en dos meses, no revive términos, y si el acto le reconoció un derecho a alguien, se necesita su consentimiento previo, expreso y escrito.'''}
m19_qs = [
MQ('X19a01', 'Un funcionario recibe múltiples peticiones similares sobre un mismo asunto y, para optimizar recursos, emite una respuesta consolidada de fondo para todas, omitiendo formalismos innecesarios que no aportan a la decisión.',
   'Con base en lo anterior, se puede afirmar que el proceder del servidor se funda principalmente en el principio de',
   ('economía, que ordena surtir los procedimientos con el mínimo de actuaciones y gastos', 'CPACA, art. 3 num. 12.'),
   [('buena fe, que presume que los ciudadanos actúan con lealtad frente al Estado', 'No explica la consolidación.'),
    ('celeridad, que obliga a actuar con prontitud y dentro de los términos', 'Relacionado, pero el núcleo es reducir actuaciones.'),
    ('imparcialidad, que exige objetividad sin preferencias injustificadas', 'No responde.')],
   'Ley 1437 de 2011', 'art. 3', 'L1437S', b=3, f='comprension', r='Mínimo de actuaciones = economía.'),
MQ('X19a02', 'Un servidor que recibe una solicitud de permiso decide expedir la resolución favorable «en aras de la celeridad», aunque la competencia funcional y territorial para decidir corresponde a otra dependencia.',
   'Frente a esta actuación, debe concluirse que',
   ('el acto está viciado por falta de competencia, porque la celeridad no habilita a decidir a quien la ley no le asignó la función', 'Competencia como presupuesto del acto (CPACA, art. 137: nulidad por falta de competencia).'),
   [('el acto es válido porque prevalece el principio de celeridad sobre las formas', 'Razón falsa.'),
    ('el acto es válido si el superior lo ratifica verbalmente después', 'Atajo.'),
    ('el acto es válido mientras el usuario no lo impugne', 'Confunde validez con impugnación.')],
   'Ley 1437 de 2011', 'arts. 3 y 137', 'L1437S', b=3, f='quepasa', r='Sin competencia, acto viciado.'),
MQ('X19a03', 'Una entidad de control urbano abre investigación sancionatoria contra un establecimiento por una infracción cometida y cesada hace tres años y dos meses. No existe norma especial sobre caducidad para esa materia.',
   'Considerando los límites temporales de la facultad sancionatoria general, usted debe concluir que',
   ('la facultad caducó, porque bajo el CPACA la autoridad tiene 3 años desde el hecho para imponer la sanción', 'CPACA, art. 52.'),
   [('la facultad está vigente porque la caducidad es de 20 años', 'Esa es la regla ambiental especial.'),
    ('la facultad caduca a los 5 años, que es el término general del Estado', 'Plazo inventado.'),
    ('la facultad no caduca mientras no se haya notificado el acto de apertura', 'Razón falsa.')],
   'Ley 1437 de 2011', 'art. 52', 'L1437S', b=4, f='contrastado', r='CPACA: 3 años; ambiental: 20 años.'),
MQ('X19a04', 'En un procedimiento sancionatorio general, el investigado reconoce expresamente la infracción antes de que se decreten las pruebas. Al tasar la multa, el funcionario debe considerar esa conducta.',
   'Para graduar la sanción, el servidor público debe tener en cuenta que',
   ('el reconocimiento o la aceptación expresa de la infracción antes del decreto de pruebas es un criterio de graduación que favorece al investigado', 'CPACA, art. 50.'),
   [('la confesión exime totalmente de la sanción', 'Exagera.'),
    ('la confesión es irrelevante porque la responsabilidad ya estaba probada', 'Desconoce el criterio legal.'),
    ('la confesión agrava la sanción porque demuestra conocimiento de la infracción', 'Razón falsa.')],
   'Ley 1437 de 2011', 'art. 50', 'L1437S', b=3, f='quepasa', r='Acepta antes de pruebas: atenúa.'),
MQ('X19a05', 'Notificado el pliego de cargos en un procedimiento sancionatorio general, el investigado pregunta de cuánto tiempo dispone para presentar descargos y pedir pruebas.',
   'Para responder, usted debe indicar que dispone de',
   ('15 días siguientes a la notificación de la formulación de cargos', 'CPACA, art. 47.'),
   [('10 días hábiles, como en el procedimiento sancionatorio ambiental', 'Esa es la regla de la Ley 1333.'),
    ('5 días, por tratarse de un trámite sancionatorio', 'Plazo inventado.'),
    ('30 días, igual que el periodo probatorio', 'Confunde etapas.')],
   'Ley 1437 de 2011', 'art. 47', 'L1437S', b=3, f='contrastado', r='Descargos CPACA: 15 días; Ley 1333: 10 hábiles.'),
MQ('X19a06', 'En un procedimiento sancionatorio general con cinco investigados, uno de ellos pide una prueba que debe practicarse en el exterior. El funcionario debe fijar el periodo probatorio.',
   'Para fijar el término, el servidor público debe tener en cuenta que',
   ('el periodo probatorio puede ser hasta de 60 días cuando sean 3 o más investigados o deban practicarse pruebas en el exterior', 'CPACA, art. 48.'),
   [('el periodo probatorio nunca supera 30 días', 'Desconoce la excepción.'),
    ('el periodo probatorio es libre en los casos complejos', 'Razón falsa.'),
    ('el periodo probatorio es de 90 días cuando hay pruebas en el exterior', 'Plazo inventado.')],
   'Ley 1437 de 2011', 'art. 48', 'L1437S', b=3, f='cuando', r='Pruebas: 30; hasta 60 si ≥ 3 investigados o exterior.'),
MQ('X19a07', 'Un ciudadano pide la revocación directa de un acto que le impuso una carga, alegando que es manifiestamente ilegal. En el expediente consta que contra ese acto interpuso los recursos de reposición y apelación, que le fueron negados.',
   'Para resolver la solicitud, el servidor público debe concluir que',
   ('la revocación a solicitud de parte es improcedente por la causal de ilegalidad manifiesta, porque el peticionario ya interpuso los recursos', 'CPACA, art. 94.'),
   [('la revocación procede porque la ilegalidad puede alegarse en cualquier tiempo', 'Desconoce la improcedencia.'),
    ('la revocación procede si la presenta dentro de los 4 meses siguientes', 'Mezcla con la caducidad del medio de control.'),
    ('la revocación procede si el ciudadano presenta nuevas pruebas de la ilegalidad', 'Inventa una excepción.')],
   'Ley 1437 de 2011', 'art. 94', 'L1437S', b=4, f='quepasa', r='Usó recursos: no hay revocación por ilegalidad a solicitud.'),
MQ('X19a08', 'La entidad advierte que un acto particular que reconoció un derecho a un usuario es contrario a la ley. El titular, consultado, se niega por escrito a consentir la revocación.',
   'Ante la negativa del titular, la entidad debe',
   ('demandar el acto ante la jurisdicción de lo contencioso administrativo, porque no puede revocarlo sin el consentimiento previo, expreso y escrito del titular', 'CPACA, art. 97.'),
   [('revocarlo de todas formas porque prima la legalidad sobre el derecho particular', 'Razón falsa.'),
    ('suspender sus efectos por acto administrativo mientras el titular reconsidera', 'Atajo.'),
    ('archivar el asunto porque la negativa del titular convalida el acto', 'Inacción.')],
   'Ley 1437 de 2011', 'art. 97', 'L1437S', b=4, f='quesigue', r='Sin consentimiento: se demanda, no se revoca.'),
MQ('X19a09', 'Un usuario pidió la revocación directa de un acto y, mientras tanto, presentó demanda contra el mismo acto. El juzgado ya notificó el auto admisorio de la demanda a la entidad.',
   'Frente a la solicitud de revocación pendiente, el servidor público debe tener en cuenta que',
   ('la revocación ya no puede cumplirse, porque solo procede mientras no se haya notificado el auto admisorio de la demanda', 'CPACA, art. 95.'),
   [('la revocación puede cumplirse hasta que el juez dicte sentencia', 'Razón falsa.'),
    ('la revocación debe decidirse en 15 días por tratarse de una petición', 'Confunde plazos.'),
    ('la revocación revive los términos para demandar si se niega', 'Desconoce el art. 96.')],
   'Ley 1437 de 2011', 'art. 95', 'L1437S', b=4, f='cuando', r='Auto admisorio notificado: ya no se revoca.'),
MQ('X19a10', 'Un servidor recibió hace siete semanas una solicitud de revocación directa. El peticionario llama a preguntar cuál es el plazo de la entidad y si la negativa le abre de nuevo el término para demandar.',
   'Para responder, usted debe indicar que',
   ('la solicitud debe resolverse dentro de los 2 meses siguientes a su presentación, y ni la petición ni la decisión reviven los términos para demandar', 'CPACA, arts. 95 y 96.'),
   [('la solicitud debe resolverse en 15 días y la negativa revive los términos', 'Dos errores.'),
    ('la solicitud no tiene plazo y la negativa revive los términos', 'Dos errores.'),
    ('la solicitud debe resolverse en 3 meses y la decisión revive los términos', 'Dos errores.')],
   'Ley 1437 de 2011', 'arts. 95 y 96', 'L1437S', b=3, f='cuando', r='Revocación: 2 meses; no revive términos.'),
MQ('X19a11', 'En un procedimiento administrativo, el investigado interpone reposición contra el auto que decretó pruebas, porque considera que faltaron testimonios. El funcionario debe pronunciarse sobre el recurso.',
   'Frente a este recurso, el servidor público debe',
   ('declararlo improcedente, porque contra el acto que decide la solicitud de pruebas no proceden recursos', 'CPACA, art. 40.'),
   [('resolverlo en dos meses con efecto suspensivo sobre el periodo probatorio', 'Razón falsa.'),
    ('tramitarlo como apelación ante el superior', 'Cambia el recurso, no la improcedencia.'),
    ('aceptarlo de plano para garantizar el derecho de defensa', 'Desconoce la norma.')],
   'Ley 1437 de 2011', 'art. 40', 'L1437S', b=3, f='quepasa', r='Auto de pruebas: sin recurso.'),
MQ('X19a12', 'Durante una auditoría, el jefe de control interno advierte graves irregularidades financieras que evidencian presuntos actos de corrupción en un contrato. Su rol se orienta a la evaluación del sistema de control.',
   'Frente a este hallazgo, el jefe de control interno debe',
   ('reportarlo a los organismos de control competentes, sin perjuicio de comunicarlo a la alta dirección', 'Ley 1474, art. 9: deber de reportar posibles actos de corrupción.'),
   [('iniciar directamente el proceso disciplinario contra los responsables', 'Competencia ajena.'),
    ('limitarse a dejar el hallazgo en el informe anual de control interno', 'Inacción.'),
    ('pedir al supervisor del contrato que corrija las irregularidades en silencio', 'Encubre.')],
   'Ley 1474 de 2011', 'art. 9', 'L1474', b=3, f='quien', r='Control interno: reporta a los órganos de control.', v=False),
]
m19_cards = [
C('Descargos en el sancionatorio CPACA.', '15 días desde la notificación de cargos.', 'CPACA, art. 47'),
C('Pruebas en el sancionatorio CPACA.', '≤ 30 días; hasta 60 si ≥ 3 investigados o pruebas en el exterior.', 'CPACA, art. 48'),
C('Caducidad sancionatoria general.', '3 años desde el hecho (ambiental: 20 años).', 'CPACA, art. 52'),
C('Recursos en el sancionatorio CPACA.', 'Se deciden en 1 año o se entienden fallados a favor.', 'CPACA, art. 52'),
C('Revocación: plazo para resolver.', '2 meses.', 'CPACA, art. 95'),
C('Revocación de acto particular favorable.', 'Requiere consentimiento previo, expreso y escrito; si no, se demanda.', 'CPACA, art. 97'),
C('¿La revocación revive términos?', 'No.', 'CPACA, art. 96'),
C('Principio de economía.', 'Mínimo de actuaciones y gastos.', 'CPACA, art. 3'),
]
M19 = MOD('M19', '19', 'Derecho y procedimiento administrativo', 'Principios, competencia, sancionatorio general del CPACA y revocación directa.', '#F2E3FF', 'mixto', ['T'],
          {'250013': [7], '250015': [11]}, 'Transversal: conocimiento «normatividad ambiental» y de PQRSD; los ejes de Misión Mérito lo evalúan como Derecho Administrativo.', 2,
          m19_micro, m19_mapa, m19_audio, m19_qs, m19_cards)

MODS = [M17, M18, M19]
