# -*- coding: utf-8 -*-
"""Metadatos, OPEC, biblioteca normativa y tabla de términos."""

FUN_250015 = [
 "Preparar y realizar actividades para el estudio, evaluación y trámite de solicitudes de licencia ambiental, permisos, autorizaciones, concesiones y procedimientos sancionatorios relacionados con el uso, vertimiento o conservación del recurso hídrico, la ocupación del cauce y demás recursos naturales asociados.",
 "Realizar el control y seguimiento ambiental a las actividades de uso, vertimiento o conservación del recurso hídrico y sus cauces y áreas forestales protectoras.",
 "Participar en la ejecución y control de planes, programas, proyectos y procesos sobre el recurso hídrico que se desarrollen o coordinen desde el nivel central.",
 "Brindar asistencia técnica sobre uso, vertimiento o conservación del recurso hídrico a municipios, comunidades y asociaciones de municipios de la jurisdicción.",
 "Elaborar, presentar y sustentar estudios, proyecciones, análisis e informes a la dirección regional sobre el diagnóstico y los programas del recurso hídrico.",
 "Realizar la evaluación, control y seguimiento de proyectos de infraestructura pública en relación con el uso, vertimiento o conservación del recurso hídrico.",
 "Levantar y suscribir el acta para la imposición de la medida preventiva en flagrancia (art. 15 de la Ley 1333 de 2009 y normas que la modifiquen).",
 "Participar en la elaboración o modificación de los planes de ordenamiento y uso del suelo y hacer seguimiento en lo asociado al recurso hídrico.",
 "Apoyar el diseño, ejecución y seguimiento de planes y proyectos de atención y prevención de desastres por inundaciones.",
 "Participar en la elaboración, consolidación y sustentación de los informes que requiera la dirección regional para otras dependencias, entidades o autoridades.",
 "Realizar visitas técnicas de verificación del uso, aprovechamiento o afectación de los recursos naturales en respuesta a peticiones y elaborar los informes."]
FUN_250013 = [
 "Atender y absolver consultas técnicas y orientar a los usuarios en temas ambientales por los medios habilitados.",
 "Realizar visitas técnicas para atender peticiones sobre uso, aprovechamiento o afectación de recursos naturales y presentar los informes.",
 "Suscribir el acta requerida para la imposición de la medida preventiva en flagrancia (art. 15 de la Ley 1333 de 2009).",
 "Reportar las gestiones en los aplicativos SAE, SIDCAR, SAC y demás sistemas de información.",
 "Participar en jornadas o eventos de la dependencia o de Servicio al Ciudadano.",
 "Analizar y consolidar la atención de las quejas ambientales para proponer acciones que disminuyan infracciones e impactos.",
 "Responder las peticiones y requerimientos asignados, consultando con otras áreas cuando sea necesario.",
 "Realizar la liquidación para el cobro del servicio de evaluación en el marco de peticiones en cumplimiento de un deber legal.",
 "Aplicar el sistema de gestión de la Corporación."]

META = {
 "version": "2.7 · 12 dic 2026",
 "opecs": [
  {"id": "250015", "nombre": "Profesional Especializado 2028-13 · Recurso hídrico (Direcciones Regionales)",
   "vacantes": 11, "sedes": ["Sabana Centro (Zipaquirá): 6", "Sumapaz (Fusagasugá): 3", "Gualivá (Villeta): 1", "Magdalena Centro (Vianí): 1"],
   "proposito": "Gestionar y verificar las actividades técnicas relacionadas con el seguimiento ambiental de las actividades de uso, vertimiento o conservación del recurso hídrico y los recursos naturales asociados, de acuerdo con los procesos y procedimientos establecidos.",
   "funciones": [{"n": i+1, "t": t} for i, t in enumerate(FUN_250015)],
   "conocimientos": ["Organización, procesos y procedimientos aprobados de la Corporación", "Elaboración de informes técnicos y normativos", "Sistemas de información ambiental, geográfico y corporativos", "Planes de Gestión Ambiental Regional y de Acción Institucional", "Manejo ambiental del recurso hídrico", "Planes de ordenamiento territorial de los municipios de la jurisdicción", "Normatividad ambiental", "Gestión y conservación del recurso hídrico"],
   "fuente": "Fuente: OPEC 250015 en SIMO (captura del proyecto) y ficha DREG043 del anexo de modificación del manual de funciones de la CAR (Resolución DGEN 20257000425 de 2025). Requisito: título profesional en los NBC listados (incluye Ingeniería Civil y afines), especialización relacionada y 10 meses de experiencia profesional relacionada."},
  {"id": "250013", "nombre": "Profesional Especializado 2028-13 · SAC técnica (Direcciones Regionales)",
   "vacantes": 2, "sedes": ["Bogotá-La Calera: 1", "Gualivá (Villeta): 1"],
   "proposito": "Gestionar técnicamente la atención de solicitudes y peticiones de los usuarios en el área del Sistema de Atención al Ciudadano (SAC) de la Dirección Regional, con estrategias de seguimiento, evaluación y control para la mejora continua.",
   "funciones": [{"n": i+1, "t": t} for i, t in enumerate(FUN_250013)],
   "conocimientos": ["Normatividad ambiental", "Sistemas de información ambiental", "Evaluación y control ambiental", "Normatividad de atención y trámite de PQRSD"],
   "fuente": "Fuente: hoja de OPEC de la CNSC del proyecto (DATOS CAR CONCURSO.xlsx, OPEC 250013) para funciones, sedes y vacantes; los conocimientos básicos se tomaron del contexto maestro del proyecto (ficha DREG044), porque el PDF de esa ficha no está en el proyecto."}
 ],
 "prueba": "| Prueba | Carácter | Peso | Mínimo |\n|---|---|---|---|\n| Competencias funcionales | Eliminatoria | 60 % | 65,00 |\n| Competencias comportamentales | Clasificatoria | 20 % | — |\n| Valoración de antecedentes | Clasificatoria | 20 % | — |\n\nEstos valores son los del **artículo 16 del Acuerdo CNSC 188 de 2026** (proceso CAR de la CRA, misma convocatoria y misma plantilla para todas las corporaciones). **Confírmalos en el Acuerdo propio de la CAR Cundinamarca** y en su Anexo técnico.\n\n> Meta de entrenamiento: 80 o más en funcionales (el mínimo para seguir es 65).\n\nEl formato de las preguntas (número de opciones, casos con varias preguntas, tiempo) lo fija la guía de orientación al aspirante, que suele publicarse con la citación. Esta app entrena con casos de 3 opciones (A, B, C), el formato de juicio situacional que viene usando la CNSC.",
 "ejesNota": "A la fecha de esta versión no encontré publicada la lista de **ejes temáticos** de la CNSC para la prueba de la CAR Cundinamarca. Por eso la app distingue dos tipos de módulos:\n\n- **Oficial**: el tema aparece de forma literal en la OPEC o en la ficha del manual de funciones (funciones esenciales, conocimientos básicos, competencias comportamentales).\n- **Inferido**: el tema no aparece literal, pero lo exige una función (por ejemplo, muestreo y ensayos para «control y seguimiento de vertimientos», o Power BI y bases de datos para «elaborar estudios, proyecciones, análisis e informes»).\n\nCuando la CNSC publique los ejes, compáralos con esta tabla."
}

def L(id, norma, titulo, ent, url, arts, vig='', nota='', v=True):
    return {"id": id, "norma": norma, "titulo": titulo, "ent": ent, "url": url, "arts": [{"a": a, "r": r} for a, r in arts], "vig": vig, "nota": nota, "v": v}

CAN = "https://cancilleria.gov.co/sites/default/files/Normograma/docs/"
LIB = [
 L("L1333", "Ley 1333 de 2009 (modificada por la Ley 2387 de 2024)", "Procedimiento sancionatorio ambiental", "ANLA · Eureka (texto y notas de vigencia)",
   "https://www.anla.gov.co/wanla/eureka/normativa/leyes/ley-1333-de-2009-procedimiento-sancionatorio-ambiental",
   [("Art. 1 (mod. art. 2 L. 2387)", "El Estado es titular de la potestad sancionatoria; se presume la culpa o el dolo del infractor, que puede desvirtuarla."),
    ("Art. 2, par.", "La autoridad que impone una medida preventiva a prevención traslada las actuaciones a la autoridad competente dentro de los 5 días hábiles siguientes."),
    ("Art. 10 y par. (L. 2387 art. 18)", "Caducidad de la acción: 20 años desde el hecho; si es continuado, desde el día siguiente a que cesó. Iniciado el procedimiento, no puede durar más de 5 años, prorrogables por resolución motivada."),
    ("Art. 15", "Flagrancia: acta en el sitio firmada por el presunto infractor (si se niega, un testigo; si no hay, solo el funcionario con constancia); legalización por acto administrativo en un término no mayor a 3 días."),
    ("Art. 17", "Indagación preliminar: máximo 6 meses; verifica la conducta, si es infracción y si hay eximente; termina en archivo o auto de apertura. No procede en flagrancia."),
    ("Art. 9 y 23", "Cesación: muerte o liquidación (art. 9A), hecho no constitutivo de infracción, conducta no imputable, actividad legalmente amparada."),
    ("Art. 24", "Formulación de cargos motivada (riesgo o afectación y agravantes); no admite recurso."),
    ("Art. 25", "Descargos: 10 días hábiles desde la notificación del pliego."),
    ("Art. 26", "Pruebas: 30 días, prorrogables una sola vez hasta 60 con concepto técnico que lo justifique."),
    ("Art. 27 (mod. art. 9 L. 2387)", "Decisión de responsabilidad dentro de los 80 días siguientes al vencimiento de descargos o alegatos; si se excede, se informa a la Procuraduría."),
    ("Art. 32", "Las medidas preventivas son de ejecución inmediata, preventivas y transitorias, surten efectos inmediatos y contra ellas no procede recurso alguno."),
    ("Art. 36 (mod. art. 19 L. 2387)", "Medidas preventivas: decomiso preventivo, aprehensión preventiva de especímenes, suspensión de obra, proyecto o actividad, y realización de estudios y evaluaciones del daño."),
    ("Art. 40 (mod. art. 17 L. 2387)", "Sanciones: amonestación escrita, multas hasta 100.000 SMMLV, cierre, revocatoria o caducidad de licencias y permisos, demolición, decomiso definitivo, restitución de especímenes."),
    ("Art. 49 (mod. art. 21 L. 2387)", "Servicio comunitario y cursos obligatorios: reemplazan la multa solo si la capacidad socioeconómica es insuficiente; pueden ser complementarios."),
    ("Art. 57", "RUIA, a cargo del Ministerio de Ambiente: infractor, sanción, ejecutoria y cumplimiento.")],
   vig="Ley 2387 de 2024 (Diario Oficial 52.828 del 25 de julio de 2024) modificó, entre otros, los arts. 1, 2, 3, 5, 6, 7, 9, 20, 24, 27, 36, 37, 40, 42 y 49, y adicionó los arts. 3A, 9A, 18A y 52A."),
 L("L2387", "Ley 2387 de 2024", "Modifica el procedimiento sancionatorio ambiental", "Función Pública · Gestor Normativo",
   "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=246696",
   [("Art. 4 (art. 3A L. 1333)", "Definiciones: daño ambiental, medidas de compensación y de corrección."),
    ("Art. 10 (art. 18A L. 1333)", "Suspensión y terminación anticipada por corrección o compensación: a petición del investigado, desde el inicio y antes del fallo; evaluación en 1 mes; propuesta con garantía en 5 días hábiles; suspensión hasta 2 años, prorrogable 1 año; no corre la caducidad."),
    ("Art. 11", "Confesión: reducción del 30 % de la multa si es antes del inicio y del 15 % si es antes de los cargos; no aplica en flagrancia."),
    ("Art. 18", "Parágrafo al art. 10: duración máxima de 5 años del procedimiento iniciado."),
    ("Art. 23", "Articulación interinstitucional: desde la indagación preliminar se puede pedir acompañamiento obligatorio de otras entidades.")]),
 L("GPGN", "Guía del Procedimiento Administrativo Ambiental Sancionatorio (PGN, 2024)", "Procuraduría Delegada para Asuntos Ambientales, Minero Energéticos y Agrarios, con UNODC", "Procuraduría General de la Nación (documento del proyecto)", "",
   [("Cap. IV", "Medidas preventivas: presupuestos, contenido del acto, tipos y flagrancia (acta, legalización en 3 días, evaluación de mérito en 10 días)."),
    ("Cap. V", "Etapas: indagación preliminar (6 meses), inicio, cesación, cargos, descargos (10 días hábiles), pruebas (30 + 60), alegatos (10 días, art. 48 CPACA), decisión (80 días)."),
    ("Cap. V, 5.5", "Tasación de multas: Multa = B + [(α × i) × (1 + A) + Ca] × Cs (metodología del Ministerio)."),
    ("Cap. VI", "Notificaciones: citación en 5 días; publicación de la citación por 5 días si no se conoce el destinatario."),
    ("Cap. VII", "RUIA: reporte de sanciones en firme dentro de los 5 últimos días de cada mes; quejas sobre el reporte en 15 días hábiles.")],
   nota="Documento oficial cargado en el proyecto «Concursos de Mérito». Es la base de los módulos 7 y 8."),
 L("D1076C", "Decreto 1076 de 2015 · concesiones de aguas", "Uso por ministerio de la ley, concesiones, prelación, prórroga y traspaso (Libro 2, Parte 2, Título 3, Cap. 2, secciones 6 a 8)", "Cancillería · Normograma (compilación del DUR)",
   CAN+"decreto_1076_2015_pr026.htm",
   [("2.2.3.2.6.1", "Uso por ministerio de la ley: todos pueden usar las aguas de uso público que discurren por cauces naturales para beber, bañarse, abrevar animales, lavar ropa y fines similares, con las restricciones del art. 86 del Decreto-ley 2811 de 1974."),
    ("2.2.3.2.7.1", "Toda persona natural o jurídica, pública o privada, requiere concesión para aprovechar las aguas: abastecimiento doméstico con derivación, riego, industria, minería, generación, acuicultura, recreación, entre otros."),
    ("2.2.3.2.7.4", "Término: no mayor de 10 años; hasta 50 años para servicios públicos u obras de interés público o social."),
    ("2.2.3.2.7.5 y 2.2.3.2.8.4", "Las concesiones pueden prorrogarse, salvo razones de conveniencia pública; la prórroga se pide durante el último año del periodo."),
    ("2.2.3.2.7.6", "Prelación: a) consumo humano colectivo o comunitario; b) necesidades domésticas individuales; c) usos agropecuarios comunitarios; d) agropecuarios individuales; e) generación hidroeléctrica; f) industriales; g) mineros; h) recreativos comunitarios; i) recreativos individuales."),
    ("2.2.3.2.7.7", "La autoridad puede variar el orden de prelación según las necesidades económico-sociales de la región."),
    ("2.2.3.2.8.6", "Inalterabilidad: las condiciones de la concesión no se modifican sin autorización previa."),
    ("2.2.3.2.8.7 y 8.8", "El traspaso requiere autorización previa; quien adquiere el predio beneficiario pide el traspaso dentro de los 60 días.")]),
 L("D1076P", "Decreto 1076 de 2015 · procedimiento de concesión", "Sección 9: solicitud, visita ocular, aviso, oposición, decisión y obras", "Cancillería · Normograma",
   CAN+"decreto_1076_2015_pr027.htm",
   [("2.2.3.2.9.1 y 9.2", "Solicitud con fuente, uso, predios, término y caudal en litros por segundo; anexos de legitimación y del predio."),
    ("2.2.3.2.9.3", "Se ordena visita ocular a costa del interesado."),
    ("2.2.3.2.9.4 (corr. Decreto 703 de 2018)", "Aviso al menos 10 días antes de la visita, en lugar público de la autoridad y en la alcaldía o inspección, con lugar, fecha y objeto."),
    ("2.2.3.2.9.5", "En la visita se verifican, entre otros, aforos, usos y poblaciones que pueden afectarse y la restitución de sobrantes."),
    ("2.2.3.2.9.7", "Oposición antes o durante la visita; pruebas en término que no excederá de 30 días; se decide en la misma resolución."),
    ("2.2.3.2.9.8", "Decisión dentro de los 15 días siguientes a la visita o al vencimiento del término probatorio."),
    ("2.2.3.2.9.10", "La resolución se publica en el boletín (art. 71 de la Ley 99 de 1993)."),
    ("2.2.3.2.9.11", "No se puede usar la concesión hasta construir y obtener aprobación de las obras hidráulicas ordenadas.")]),
 L("D1076O", "Decreto 1076 de 2015 · ocupación de cauces", "Sección 12: ocupación de playas, cauces y lechos", "Cancillería · Normograma",
   CAN+"decreto_1076_2015_pr028.htm",
   [("2.2.3.2.12.1", "La construcción de obras que ocupen el cauce de una corriente o depósito de agua requiere autorización en las condiciones que fije la autoridad ambiental. El Ministerio de Transporte no la requiere para dragados de navegabilidad, pero debe coordinar."),
    ("Sección 12", "La ocupación transitoria de playas para pesca de subsistencia no requiere permiso."),
    ("Decreto-ley 2811 de 1974, art. 102", "Quien pretenda construir obras que ocupen el cauce de una corriente o depósito de agua debe solicitar autorización.")],
   nota="Concepto de Minambiente sobre «permiso» y «autorización» de ocupación de cauce (2024): https://www.minambiente.gov.co/wp-content/uploads/2024/09/concep_241126_047058-%E2%80%93-USO-ADECUADO-DE-LAS-EXPRESIONES-PERMISO-DE-OCUPACION-DE-CAUCE-Y-AUTORIZACION-DE-OCUPACION-DE-CAUCE.pdf"),
 L("D1076R", "Decreto 1076 de 2015, art. 2.2.1.1.18.2 (Decreto 1449 de 1977, art. 3)", "Áreas forestales protectoras y rondas", "CRA · Gestor normativo (Decreto 1449 de 1977 compilado)",
   "https://normas.cra.gov.co/gestor/docs/decreto_1449_1977.htm",
   [("2.2.1.1.18.2 lit. a", "Nacimientos de agua: por lo menos 100 metros a la redonda, medidos desde su periferia."),
    ("2.2.1.1.18.2 lit. b", "Faja no inferior a 30 metros de ancho, paralela a las líneas de mareas máximas, a cada lado de los cauces de ríos, quebradas y arroyos, permanentes o no, y alrededor de lagos o depósitos de agua."),
    ("2.2.1.1.18.2 lit. c", "Terrenos con pendientes superiores al 100 % (45°)."),
    ("Ley 1450 de 2011, art. 206 y Decreto 2245 de 2017", "La ronda hídrica comprende la faja paralela hasta 30 m (art. 83 lit. d del Decreto-ley 2811) y un área de protección o conservación aferente; las autoridades ambientales la acotan.")],
   nota="Concepto Minambiente 2025 sobre ronda hídrica y área forestal protectora: https://www.minambiente.gov.co/wp-content/uploads/2025/08/concep_250220_004521-REGLAMENTACION-USOS-DEL-SUELO-RONDA-HIDRICA-Y-AREA-FORESTAL-PROTECTORA.pdf"),
 L("D1076V", "Decreto 1076 de 2015 · vertimientos", "Libro 2, Parte 2, Título 3, Capítulo 3 (antes Decreto 3930 de 2010)", "Cancillería · Normograma (PDF)",
   "https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/decreto_1076_2015_pr034.pdf",
   [("2.2.3.3.4.3", "Prohibiciones de vertimiento (entre ellas, en cabeceras de fuentes de agua y aguas arriba de bocatomas de agua potable en el tramo que fije la autoridad)."),
    ("2.2.3.3.5.1 y Ley 1955 de 2019, art. 13", "Solo requiere permiso de vertimiento la descarga de aguas residuales a aguas superficiales, marinas o al suelo."),
    ("2.2.3.3.5.2", "Requisitos de la solicitud; entre ellos, caracterización del vertimiento (num. 16), plan de gestión del riesgo para el manejo del vertimiento (num. 20) y constancia de pago del servicio de evaluación (num. 21)."),
    ("2.2.3.3.5.5", "Procedimiento: 10 días hábiles para verificar la documentación; si falta, el usuario tiene 10 días hábiles para completarla; 30 días hábiles para estudiar y visitar; 8 días hábiles para el informe técnico; auto de trámite; resolución en máximo 20 días hábiles."),
    ("2.2.3.3.5.7", "El permiso se otorga por un término no mayor a 10 años."),
    ("2.2.3.3.5.8", "Contenido del permiso: norma de vertimiento que se debe cumplir, condiciones técnicas, término y condiciones de renovación, área del polígono de vertimiento (num. 15, Decreto 50 de 2018), entre otros."),
    ("2.2.3.3.5.10", "La renovación se solicita dentro del primer trimestre del último año de vigencia; sin cambios en la actividad, se supedita a verificar el cumplimiento de la norma mediante caracterización.")]),
 L("R631", "Resolución 631 de 2015 (Minambiente)", "Parámetros y valores límite máximos permisibles en vertimientos puntuales a aguas superficiales y alcantarillado", "Cancillería · Normograma",
   "https://cancilleria.gov.co/normograma/compilacion/docs/resolucion_minambienteds_0631_2015.htm",
   [("Art. 1", "Fija parámetros y valores límite para vertimientos puntuales a cuerpos de agua superficiales y a alcantarillado público, y parámetros de análisis y reporte. No aplica a vertimientos a aguas marinas ni al suelo."),
    ("Arts. 8 a 16", "Tablas de parámetros por tipo de agua residual (doméstica y no doméstica) y por sector productivo: los límites dependen de la actividad, por eso se consulta la tabla del sector."),
    ("Parámetros típicos", "pH, temperatura, DQO, DBO5, sólidos suspendidos totales, sólidos sedimentables, grasas y aceites, nutrientes (nitrógeno y fósforo) y otros según el sector.")]),
 L("LAB", "Decreto 1076 de 2015, art. 2.2.8.9.1.5 (Decreto 1600 de 1994)", "Laboratorios acreditados por el IDEAM", "Compilación del DUR", "",
   [("2.2.8.9.1.5", "Los laboratorios que produzcan información cuantitativa física, química o biótica para estudios o análisis ambientales que pidan las autoridades ambientales deben estar acreditados por el IDEAM.")],
   nota="Dato normativo conocido; el enlace al artículo no se abrió en esta sesión.", v=False),
 L("EPA", "40 CFR Part 136, Tabla II (EPA de EE. UU.)", "Recipientes, preservación y tiempos máximos de almacenamiento de muestras de agua", "Extracto oficial publicado por el Departamento de Energía y Protección Ambiental de Connecticut",
   "https://portal.ct.gov/-/media/deep/water_regulating_and_discharges/industrial_wastewater/requiredcontainerspreservationtechniquesandholdingtimespdf.pdf",
   [("DBO", "Refrigerar (≤ 6 °C); máximo 48 horas."),
    ("DQO", "Refrigerar y acidificar con H2SO4 a pH < 2; máximo 28 días."),
    ("Grasas y aceites", "Vidrio; refrigerar y acidificar con HCl o H2SO4 a pH < 2; máximo 28 días."),
    ("Sólidos suspendidos totales", "Refrigerar; máximo 7 días."),
    ("Sólidos sedimentables", "Refrigerar; máximo 48 horas."),
    ("Coliformes", "Refrigerar (< 10 °C) con tiosulfato de sodio si hay cloro; 8 horas (6 h en versiones anteriores de la tabla)."),
    ("Metales (excepto mercurio)", "Acidificar con HNO3 a pH < 2; hasta 6 meses."),
    ("pH, oxígeno disuelto (sonda), cloro residual", "Analizar inmediatamente (en campo)."),
    ("Oxígeno disuelto (Winkler)", "Fijar en el sitio y guardar a oscuras; 8 horas."),
    ("Nitrógeno amoniacal", "Refrigerar y acidificar con H2SO4 a pH < 2; 28 días.")],
   nota="Es la referencia técnica internacional que siguen los métodos estándar. En Colombia, el laboratorio acreditado por el IDEAM aplica el protocolo de su método acreditado: ante diferencia, manda el método del laboratorio."),
 L("L1755", "Ley 1755 de 2015", "Derecho fundamental de petición (sustituye el Título II del CPACA)", "Función Pública · Gestor Normativo",
   "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=65334",
   [("Art. 14", "15 días como regla general; 10 días para documentos e información (si no responde, no puede negarlos y entrega copias en 3 días); 30 días para consultas. Si no puede cumplir, informa antes del vencimiento, explica y fija un plazo que no exceda el doble del inicial."),
    ("Art. 17", "Petición incompleta: se requiere dentro de los 10 días siguientes a la radicación; el peticionario tiene 1 mes para completarla, prorrogable por un término igual si lo pide antes de vencer. Desistimiento tácito por acto motivado, notificado personalmente, con solo reposición."),
    ("Art. 21", "Si la autoridad no es competente, informa de inmediato si es verbal, o remite dentro de los 5 días siguientes con copia al peticionario."),
    ("Art. 30", "Peticiones entre autoridades: 10 días.")]),
 L("L1437", "Ley 1437 de 2011 (CPACA)", "Procedimiento administrativo: notificación, recursos, silencio", "Secretaría del Senado",
   "http://www.secretariasenado.gov.co/senado/basedoc/ley_1437_2011.html",
   [("Arts. 67 a 69", "Notificación personal; citación dentro de 5 días si no hay medio más eficaz; aviso si a los 5 días no fue posible la personal."),
    ("Art. 74 a 76", "Reposición, apelación y queja; se interponen en la diligencia de notificación o dentro de los 10 días siguientes."),
    ("Art. 52", "En sancionatorios, los recursos se deciden en un año; si no, se entienden resueltos a favor del recurrente (silencio positivo) y hay pérdida de competencia."),
    ("Arts. 83 y 86", "Silencio negativo: peticiones 3 meses; recursos 2 meses.")]),
 L("L99", "Ley 99 de 1993", "Crea el Ministerio y organiza el SINA; naturaleza y funciones de las CAR", "Función Pública · Gestor Normativo",
   "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=297",
   [("Art. 4, par.", "Jerarquía del SINA: Ministerio, CAR, departamentos y distritos o municipios."),
    ("Art. 23", "Las CAR son entes corporativos públicos con autonomía administrativa y financiera, patrimonio propio y personería jurídica."),
    ("Art. 31", "Funciones: máxima autoridad ambiental en su jurisdicción (num. 2); otorgar concesiones, permisos y licencias (num. 9); evaluación, control y seguimiento de usos del agua, suelo y aire, incluidos vertimientos (num. 12); imponer a prevención medidas y sanciones (num. 17); directrices de manejo de cuencas (num. 18)."),
    ("Art. 33", "Jurisdicción de la CAR: Bogotá y Cundinamarca, salvo municipios de CORPOGUAVIO y CORPORINOQUIA, más Chiquinquirá, Saboyá, San Miguel de Sema, Caldas, Buenavista y Ráquira (Boyacá)."),
    ("Art. 43", "Tasa por utilización de aguas."),
    ("Art. 63", "Armonía regional, gradación normativa y rigor subsidiario (más rigurosa sí, más flexible no)."),
    ("Art. 66", "Grandes centros urbanos (≥ 1.000.000 de habitantes urbanos) ejercen funciones de CAR en su perímetro urbano."),
    ("Arts. 69 a 71", "Cualquier persona puede intervenir sin demostrar interés; el acto de inicio y las decisiones se publican en el boletín."),
    ("Art. 74", "Derecho a obtener información ambiental: la petición se responde en 10 días hábiles.")]),
 L("L633", "Ley 633 de 2000, art. 96 (modifica el art. 28 de la Ley 344 de 1996)", "Tarifa de los servicios de evaluación y seguimiento ambiental", "Minambiente · concepto jurídico que transcribe el artículo",
   "https://www.minambiente.gov.co/wp-content/uploads/2024/09/Concep_220819_006500.pdf",
   [("Art. 96", "La tarifa incluye honorarios, viáticos y gastos de viaje, análisis y estudios, más un porcentaje de gastos de administración."),
    ("Art. 96, topes", "Proyectos de hasta 2.115 SMMLV: tarifa máxima 0,6 %; entre 2.115 y 8.458 SMMLV: 0,5 %; más de 8.458 SMMLV: 0,4 % del valor del proyecto."),
    ("Resolución 1280 de 2010", "Escala tarifaria y tabla única para proyectos de menos de 2.115 SMMLV.")]),
 L("D1076L", "Decreto 1076 de 2015 · licencia ambiental", "Libro 2, Parte 2, Título 2, Capítulo 3 (antes Decreto 2041 de 2014)", "Cancillería · Normograma (PDF)",
   "https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/decreto_1076_2015_pr018.pdf",
   [("2.2.2.3.6.1", "DAA: pronunciamiento sobre su exigibilidad en 15 días hábiles; evaluación y visita en 15 días hábiles; información adicional por una vez; el interesado tiene 1 mes, prorrogable; decisión en 10 días hábiles."),
    ("2.2.2.3.6.3", "EIA: acto de inicio inmediato; visita en 20 días hábiles si se requiere; reunión de información adicional en 10 días hábiles; el solicitante tiene 1 mes, prorrogable; conceptos de otras entidades (se piden en 10 días y llegan en 20); decisión en 30 días hábiles; recursos del CPACA."),
    ("2.2.2.3.6.3, par. 3", "Si se convoca audiencia pública ambiental, los términos se suspenden hasta la expedición del acta."),
    ("2.2.2.3.7.1", "Casos de modificación de la licencia, entre ellos impactos adicionales, uso de recursos no contemplados o mayor intensidad de uso."),
    ("2.2.2.3.9.1", "Control y seguimiento: primera visita a más tardar 2 meses después del inicio de la construcción; pronunciamiento sobre los ICA en máximo 3 meses.")]),
 L("D1076PL", "Decreto 1076 de 2015 · planificación del recurso hídrico", "POMCA (antes Decreto 1640 de 2012) y PUEAA (Decreto 1090 de 2018)", "Minambiente · concepto jurídico sobre POMCA",
   "https://www.minambiente.gov.co/wp-content/uploads/2024/09/concep_241009_039966-–-PLANES-DE-ORDENACION-Y-MANEJO-DE-CUENCAS-COMO-DETERMINANTES-AMBIENTALES-PARA-DEFINICION-DE-PLANES-DE-ORDENAMIENTO-TERRITORIAL.pdf",
   [("2.2.3.1.5.6", "El POMCA es norma de superior jerarquía y determinante ambiental para elaborar y adoptar los planes de ordenamiento territorial (Ley 388 de 1997, art. 10)."),
    ("Ley 373 de 1997, arts. 1 y 2", "Todo plan ambiental regional y municipal incorpora un programa de uso eficiente y ahorro del agua, que es quinquenal."),
    ("2.2.3.2.1.1.3 (Decreto 1090 de 2018)", "Quien solicita concesión de aguas, o licencia que la lleve implícita, presenta el PUEAA; existe PUEAA simplificado para caudales bajos (Resolución 1257 de 2018).")]),
 L("TASAS", "Decreto 1076 de 2015 · tasas por agua", "Tasa por utilización de aguas (Cap. 6, Título 9) y tasa retributiva por vertimientos (Cap. 7, sustituido por el Decreto 1553 de 2024)", "Minambiente",
   "https://www.minambiente.gov.co/negocios-verdes/tasa-retributiva-por-vertimientos-puntuales/",
   [("Tasa retributiva", "Tributo ambiental que se cobra por la carga contaminante vertida al recurso hídrico, a todos los usuarios con vertimientos puntuales directos o indirectos; parámetros de cobro DBO5 y SST; el monto depende de la tarifa mínima, el factor regional y la carga."),
    ("Destinación", "El recaudo de la tasa retributiva se destina a proyectos de descontaminación hídrica y monitoreo de la calidad del agua."),
    ("Decreto 1553 de 2024", "Sustituyó el Capítulo 7 del Título 9 de la Parte 2 del Libro 2 del Decreto 1076 (tasa retributiva)."),
    ("Ley 99 de 1993, art. 43", "Tasa por utilización de aguas, que cobran las autoridades ambientales.")]),
 L("L1523", "Ley 1523 de 2012", "Política y Sistema Nacional de Gestión del Riesgo de Desastres", "Función Pública · Gestor Normativo",
   "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=47141",
   [("Art. 2", "La gestión del riesgo es responsabilidad de todas las autoridades y de los habitantes del territorio."),
    ("Art. 31", "Las CAR apoyan a las entidades territoriales en estudios de conocimiento y reducción del riesgo y los integran a la planificación ambiental y al ordenamiento; su papel es complementario y subsidiario respecto de alcaldías y gobernaciones.")],
   vig="La Ley 2474 de 2025 modificó, entre otros, los artículos 1, 2 y 3 de la Ley 1523."),
 L("D815", "Decreto 815 de 2018 (Decreto 1083 de 2015, arts. 2.2.4.7 y 2.2.4.8)", "Competencias comportamentales comunes y por nivel jerárquico", "Función Pública · Gestor Normativo",
   "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=86304",
   [("2.2.4.7", "Comunes: aprendizaje continuo, orientación a resultados, orientación al usuario y al ciudadano, compromiso con la organización, trabajo en equipo, adaptación al cambio."),
    ("2.2.4.8 (profesional)", "Aporte técnico-profesional, comunicación efectiva, gestión de procedimientos, instrumentación de decisiones; con personal a cargo: dirección y desarrollo de personal, toma de decisiones.")]),
 L("ACU188", "Acuerdo CNSC 188 de 2026 (CRA), art. 16", "Pruebas, carácter y ponderación en el proceso de selección de las CAR", "Corporación Autónoma Regional del Atlántico",
   "https://www.crautonoma.gov.co/documentos/ACUERDO%20No188%20DE%202026.pdf",
   [("Art. 16, tabla 7", "Funcionales eliminatoria 60 % (mínimo 65); comportamentales 20 %; antecedentes 20 %."),
    ("Art. 19, par. 1", "La valoración de antecedentes no se aplica a empleos que no exigen experiencia.")],
   nota="Usado como referencia de la misma convocatoria; confirma con el Acuerdo de la CAR Cundinamarca."),
 L("D2811", "Decreto Ley 2811 de 1974 (Código Nacional de Recursos Naturales Renovables)", "Dominio, modos de uso, concesiones, cauces, obras hidráulicas y calidad de las aguas", "Procuraduría · Normograma",
   "https://apps.procuraduria.gov.co/normograma/compilacion/docs/decreto_2811_1974.htm",
   [("Art. 55", "Permisos: hasta diez años, prorrogables sin superar ese máximo; sin derecho de retención por mejoras. Par. (Ley 1753 de 2015): concesiones para generación eléctrica de 20 a 50 años; prórroga en los dos últimos años."),
    ("Arts. 56 y 58", "Permiso de estudio: hasta dos años, con prioridad y exclusividad; mientras esté vigente no se concede otro de la misma naturaleza ni el uso del recurso a terceros."),
    ("Art. 62", "Causales generales de caducidad: cesión sin autorización, uso diferente, incumplimiento de condiciones, incumplimiento grave o reiterado de normas de preservación (salvo fuerza mayor avisada en 15 días), no usar la concesión durante dos años, agotamiento del recurso, mora o suspensión de un servicio público por más de tres meses."),
    ("Arts. 80 y 83", "Las aguas son de dominio público, inalienables e imprescriptibles; son bienes del Estado los cauces y una faja paralela de hasta 30 m, salvo derechos adquiridos."),
    ("Arts. 92 a 97", "Condiciones de la concesión, modificables por resolución motivada; una concesión no impide reglamentar después la distribución de la corriente; variar condiciones o traspasar exige autorización previa; para usar la concesión se requiere registro y obras hidráulicas aprobadas."),
    ("Arts. 99 a 102", "Permiso para extraer materiales de arrastre de los cauces; autorización previa para explotaciones mineras en cauces; suspensión por peligro grave; obras que ocupen cauces."),
    ("Arts. 120 a 122 y 133", "Planos de captación aprobados antes de usar las obras; aparatos para medir el caudal; obras en buen estado; obligaciones de los usuarios, entre ellas permitir la inspección y suministrar datos."),
    ("Arts. 134 a 145", "Calidad del agua, control de vertimientos, prohibición de descargar sin tratamiento por encima de lo admisible y tratamiento de aguas servidas que no van al alcantarillado."),
    ("Art. 156", "Los posibles afectados por la distribución de aguas tienen derecho a conocer los estudios y a participar en las diligencias.")]),
 L("D1076F", "Decreto 1076 de 2015 · aprovechamiento forestal y árboles aislados", "Clases de aprovechamiento, trámite, árboles aislados y flora no maderable (Libro 2, Parte 2, Título 1, Cap. 1)", "Procuraduría · Normograma",
   "https://apps.procuraduria.gov.co/normograma/compilacion/docs/decreto_1076_2015.htm",
   [("2.2.1.1.3.1", "Clases: únicos, persistentes y domésticos; los domésticos no se comercializan."),
    ("2.2.1.1.6.2", "Doméstico: hasta 20 m³ anuales, sin comercializar."),
    ("2.2.1.1.7.7 a 2.2.1.1.7.11", "Doméstico por comunicación escrita tras visita y concepto técnico; resolución motivada; seguimiento al menos semestral; abandono tras 90 días calendario de suspensión; publicidad según los arts. 70 y 71 de la Ley 99."),
    ("2.2.1.1.9.1 a 2.2.1.1.9.4", "Árboles aislados: trámite prioritario de los caídos o enfermos; solicitud del propietario o del tenedor autorizado; tala de emergencia en zona urbana de inmediato, previa visita; obra pública o privada con concepto técnico y reposición.")]),
 L("L87", "Ley 87 de 1993", "Control interno en las entidades del Estado", "Procuraduría · Normograma",
   "https://apps.procuraduria.gov.co/normograma/compilacion/docs/ley_0087_1993.htm",
   [("Art. 9", "La oficina de control interno mide y evalúa la eficiencia, eficacia y economía de los demás controles, y asesora a la dirección."),
    ("Art. 12", "Funciones de los jefes de control interno: evaluar el sistema, verificar los controles, informar a los directivos y recomendar correctivos."),
    ("Art. 13", "Comité de coordinación del sistema de control interno.")]),
 L("IRCA", "Resolución 2115 de 2007 (MinProtección y MAVDT)", "Calidad del agua para consumo humano e IRCA", "Pendiente de enlace oficial", "",
   [("IRCA", "Índice de riesgo de la calidad del agua para consumo humano: 0-5 sin riesgo; 5,1-14 bajo; 14,1-35 medio; 35,1-80 alto; 80,1-100 inviable sanitariamente.")],
   nota="Dato no contrastado en esta sesión: verifica la tabla en el texto oficial antes de usarlo en un informe.", v=False),
]

TERMINOS = """### Sancionatorio ambiental (Ley 1333 de 2009, con la Ley 2387 de 2024)
| Actuación | Término | Fuente |
|---|---|---|
| Traslado de la medida impuesta a prevención (alcaldía, Policía) | 5 días hábiles | Art. 2, par. |
| Legalización del acta de flagrancia | Máximo 3 días | Art. 15 |
| Evaluar mérito para iniciar tras la flagrancia | Máximo 10 días | Art. 16 · Guía PGN |
| Indagación preliminar | Máximo 6 meses | Art. 17 |
| Descargos | 10 días hábiles | Art. 25 |
| Pruebas | 30 días, prorrogables una vez hasta 60 | Art. 26 |
| Alegatos de conclusión | 10 días | CPACA art. 48 · Guía PGN |
| Decisión de responsabilidad | 80 días | Art. 27 (L. 2387 art. 9) |
| Duración máxima del procedimiento iniciado | 5 años, prorrogables hasta por otro tanto; si vence, pierde competencia | Art. 10 par. (L. 2387 art. 18) |
| Reposición contra cesación o negativa de pruebas | 10 días; se decide en 2 meses (silencio negativo) | CPACA arts. 76 y 86 |
| Multas por no cumplir una medida preventiva | Sucesivas, de 1 a 500 SMMLV | CPACA art. 90 |
| Caducidad de la acción | 20 años desde el hecho (o desde que cesó si es continuado) | Art. 10 |
| Recurso contra la sanción | 10 días; se decide en 1 año o hay silencio positivo | CPACA arts. 76 y 52 |
| Suspensión por corrección o compensación | Evaluar en 1 mes; garantía en 5 días hábiles; hasta 2 años + 1 | Art. 18A |
| Confesión | −30 % antes del inicio; −15 % antes de cargos; no en flagrancia | L. 2387 art. 11 |
| Reporte al RUIA | Últimos 5 días de cada mes | Guía PGN |

### Derecho de petición (Ley 1755 de 2015)
| Tipo | Término |
|---|---|
| Regla general | 15 días |
| Documentos e información | 10 días (si no responde: entrega en 3 días) |
| Consultas | 30 días |
| Entre autoridades | 10 días |
| Requerir completar | Dentro de 10 días; el peticionario tiene 1 mes (+1 si lo pide) |
| Remitir por falta de competencia | 5 días, con copia al peticionario |
| Prórroga | Avisar antes de vencer; máximo el doble del término |
| Información ambiental (Ley 99 art. 74) | 10 días hábiles |

### Notificación, recursos y silencio (Ley 1437 de 2011)
| Actuación | Término | Fuente |
|---|---|---|
| Citación para notificación personal | 5 días siguientes a la expedición | Art. 68 |
| Aviso (si no comparece) | Tras 5 días del envío de la citación; surtida al finalizar el día siguiente a la entrega | Art. 69 |
| Reposición y apelación | En la diligencia o 10 días siguientes | Art. 76 |
| Queja (rechazo de la apelación) | 5 días | Art. 74 |
| Traslado de pruebas aportadas con el recurso | 5 días | Art. 79 |
| Pruebas en el recurso | Máximo 30 días | Art. 79 |
| Silencio negativo de la petición | 3 meses | Art. 83 |
| Silencio negativo del recurso | 2 meses | Art. 86 |
| Recurso contra acto presunto | En cualquier tiempo (si no se acudió al juez) | Art. 76 |

### Servicio al ciudadano y participación
| Actuación | Término | Fuente |
|---|---|---|
| Atención personal al público | Mínimo 40 horas a la semana | Ley 1437, art. 7 |
| Carta de trato digno | Actualización anual | Ley 1437, art. 7 num. 5 |
| Informe de control interno sobre quejas y reclamos | Semestral | Ley 1474, art. 76 |
| Información ambiental | 10 días hábiles | Ley 99, art. 74 |
| Información ambiental según Escazú (máximo regional) | 30 días hábiles (+10 excepcional) | Ley 2273, Acuerdo art. 5 |
| Edicto de audiencia pública ambiental | Al menos 30 días hábiles antes de la decisión; fijado 10 días hábiles | Decreto 1076, art. 2.2.2.4.1.7 |

### Insistencia, tutela y acciones frente a la CAR
| Actuación | Término | Fuente |
|---|---|---|
| Presentar la insistencia (ante la CAR) | En la notificación o 10 días siguientes | Ley 1755, art. 26 |
| Tribunal Administrativo decide la insistencia (CAR = orden nacional) | 10 días, única instancia | Ley 1755, art. 26 · CPACA art. 151 num. 5 |
| Tutela: informe de la accionada | 1 a 3 días | Decreto 2591, art. 19 |
| Tutela: fallo | 10 días desde la presentación | Decreto 2591, art. 29 |
| Tutela: cumplimiento | Máximo 48 horas | Decreto 2591, arts. 27 y 29 |
| Tutela: impugnación | 3 días; no suspende el cumplimiento | Decreto 2591, art. 31 |
| Tutela: segunda instancia | 20 días | Decreto 2591, art. 32 |
| Tutela transitoria: acción ordinaria | 4 meses | Decreto 2591, art. 8 |
| Desacato | Se resuelve en máximo 10 días; consulta en 3 | Decreto 2591, art. 52 · C-367 de 2014 |
| Acción popular: reclamación previa | 15 días | CPACA, art. 144 |
| Acción de cumplimiento: renuencia | 10 días | Ley 393, art. 8 |
| Nulidad y restablecimiento | 4 meses | CPACA, art. 164 |
| Revocatoria directa | Se resuelve en 2 meses, sin recurso | CPACA, art. 95 |

### Audiencia pública ambiental (Decreto 1076, arts. 2.2.2.4.1.1 y ss.)
| Paso | Término |
|---|---|
| Decidir si se convoca | 15 días hábiles |
| Edicto | Al menos 30 días hábiles antes de la decisión; fijado 10 días hábiles |
| Estudios disponibles | Al menos 20 días calendario antes |
| Reunión informativa | Al menos 10 días hábiles antes |
| Inscripción de intervinientes | Hasta 3 días hábiles antes |
| Acta | 5 días hábiles después |

### Permiso de vertimientos (Decreto 1076, art. 2.2.3.3.5.5)
| Paso | Término |
|---|---|
| Verificar documentación | 10 días hábiles |
| Usuario completa | 10 días hábiles |
| Estudio y visitas (desde el auto de inicio) | 30 días hábiles |
| Informe técnico (desde la visita) | 8 días hábiles |
| Resolución (desde el auto de trámite) | 20 días hábiles |
| Vigencia del permiso | Hasta 10 años |
| Renovación | Primer trimestre del último año de vigencia |

### Concesión de aguas (Decreto 1076, secciones 7 a 9)
| Paso | Término |
|---|---|
| Aviso de la visita ocular | Al menos 10 días antes |
| Pruebas por oposición | Hasta 30 días |
| Decisión | 15 días tras la visita o las pruebas |
| Vigencia | Hasta 10 años (hasta 50 en servicios públicos u obras de interés público o social) |
| Prórroga | Se pide en el último año |
| Traspaso por venta del predio | 60 días |

### Licencia ambiental (Decreto 1076, arts. 2.2.2.3.6.1 y 6.3)
| Paso | Término |
|---|---|
| DAA: ¿se exige? | 15 días hábiles |
| EIA: visita | 20 días hábiles tras el acto de inicio |
| Reunión de información adicional | 10 días hábiles |
| Respuesta del solicitante | 1 mes, prorrogable |
| Conceptos de otras entidades | Se piden en 10 días; llegan en 20 |
| Decisión | 30 días hábiles |
| Primera visita de seguimiento | Máximo 2 meses tras iniciar construcción |
| Pronunciamiento sobre ICA | Máximo 3 meses |

### Muestras de agua (referencia técnica EPA 40 CFR 136, Tabla II)
| Ensayo | Preservación | Tiempo máximo |
|---|---|---|
| pH, OD con sonda, cloro residual | En campo | Inmediato |
| Coliformes | < 10 °C, tiosulfato si hay cloro | 8 h |
| DBO5 | ≤ 6 °C | 48 h |
| Sólidos sedimentables | ≤ 6 °C | 48 h |
| SST | ≤ 6 °C | 7 días |
| DQO, nitrógeno amoniacal | ≤ 6 °C y H2SO4 a pH < 2 | 28 días |
| Grasas y aceites | Vidrio, ≤ 6 °C y ácido a pH < 2 | 28 días |
| Metales | HNO3 a pH < 2 | 6 meses |
"""

ORDEN = {
 "250015": ["M02","M03","M04","M05","M07","M08","M06","M20","M09","M17","M13","M11","M01","M21","M12","M10","M19","M22","M23","M16","M18","M14","M15"],
 "250013": ["M10","M16","M19","M22","M23","M07","M08","M01","M17","M06","M20","M02","M03","M04","M11","M12","M09","M18","M21","M05","M13","M14","M15"],
 "ambas":  ["M07","M08","M02","M03","M10","M16","M19","M22","M23","M04","M06","M20","M17","M05","M09","M01","M18","M21","M11","M12","M13","M14","M15"],
}
