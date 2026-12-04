# -*- coding: utf-8 -*-
"""v1.9 (3 dic 2026) · Profundización jurídica pedida por el aspirante:
recursos y vía judicial con énfasis en la CAR, medidas preventivas, flagrancia, prueba válida,
plazos del sancionatorio, audiencia pública ambiental y tutela (módulo nuevo M22)."""
from _h import MQ, C, L, T, MOD, H, SAC, BOTH

FP = "https://www.funcionpublica.gov.co/eva/gestornormativo/"
def LB(id, norma, titulo, ent, url, arts, vig='', nota='', v=True):
    return {"id": id, "norma": norma, "titulo": titulo, "ent": ent, "url": url, "arts": [{"a": a, "r": r} for a, r in arts], "vig": vig, "nota": nota, "v": v}

# ===================== Normas nuevas =====================
LIB = [
 LB("D2591", "Decreto 2591 de 1991", "Acción de tutela (reglamenta el art. 86 de la Constitución)", "Procuraduría · Normograma",
    "https://apps.procuraduria.gov.co/guia/gd_1952/docs/d2591_91.htm",
    [("Art. 1", "Toda persona puede pedir la protección de sus derechos fundamentales; todos los días y horas son hábiles para interponerla."),
     ("Art. 6", "Improcedente si hay otro medio judicial (salvo transitoria ante perjuicio irremediable), para derechos colectivos, si el daño está consumado o contra actos generales, impersonales y abstractos."),
     ("Art. 7", "Medidas provisionales: el juez puede suspender el acto que amenaza el derecho."),
     ("Art. 8", "Como mecanismo transitorio, el afectado debe presentar la acción ordinaria en máximo 4 meses."),
     ("Art. 9", "No es necesario agotar la reposición u otros recursos administrativos para interponerla."),
     ("Art. 10", "La interpone el afectado por sí o por representante, un agente oficioso, el Defensor del Pueblo o los personeros."),
     ("Arts. 19 y 20", "Informe de la accionada en 1 a 3 días; si no lo rinde, los hechos se tienen por ciertos."),
     ("Art. 29", "Fallo dentro de los 10 días siguientes a la solicitud; el plazo para cumplir no puede exceder de 48 horas."),
     ("Arts. 31 y 32", "Impugnación en 3 días, sin perjuicio del cumplimiento; segunda instancia decide en 20 días; envío a la Corte para revisión eventual."),
     ("Art. 38", "Temeridad: presentar la misma tutela ante varios jueces sin motivo justificado."),
     ("Art. 52", "Desacato: arresto hasta de 6 meses y multa hasta de 20 SMMLV; la sanción se consulta con el superior.")]),
 LB("D333", "Decreto 333 de 2021 (Decreto 1069 de 2015, art. 2.2.3.1.2.1)", "Reglas de reparto de la acción de tutela", "Función Pública · Gestor Normativo",
    FP + "norma_pdf.php?i=161266",
    [("Num. 1", "Contra autoridades del orden departamental, distrital o municipal y contra particulares: jueces municipales."),
     ("Num. 2", "Contra autoridades, organismos o entidades del orden nacional (como las CAR): jueces del circuito o de igual categoría."),
     ("Considerandos", "Las reglas de reparto no definen la competencia; las únicas normas de competencia son el art. 86 de la Constitución y el art. 37 del Decreto 2591 (Auto 124 de 2009).")]),
 LB("L2080", "Ley 2080 de 2021 (reforma el CPACA)", "Competencias de jueces, tribunales y Consejo de Estado", "Función Pública · Gestor Normativo",
    FP + "norma.php?i=156590",
    [("Art. 27 (CPACA art. 151, num. 5)", "Tribunales administrativos, única instancia: recurso de insistencia cuando la autoridad es del orden nacional o departamental, o del Distrito Capital."),
     ("Art. 29 (CPACA art. 154, num. 1)", "Juzgados administrativos, única instancia: insistencia cuando la autoridad es del orden municipal o distrital."),
     ("Art. 30 (CPACA art. 155, num. 3)", "Juzgados administrativos, primera instancia: nulidad y restablecimiento contra actos de cualquier autoridad hasta 500 SMMLV."),
     ("Art. 28 (CPACA art. 152)", "Tribunales, primera instancia: nulidad y restablecimiento sin cuantía contra actos de autoridades nacionales o departamentales, y cuantías mayores; acciones populares y de cumplimiento contra autoridades del orden nacional."),
     ("Art. 86", "Las nuevas competencias se aplican a las demandas presentadas un año después de publicada la ley.")],
    nota="Las CAR son entidades del orden nacional (Corte Constitucional, C-593 de 1995; Consejo de Estado), por eso sus asuntos van al tribunal o al Consejo de Estado cuando la competencia depende del orden."),
 LB("D330", "Decreto 1076 de 2015, arts. 2.2.2.4.1.1 a 2.2.2.4.1.16 (Decreto 330 de 2007)", "Audiencias públicas ambientales", "Procuraduría · Normograma",
    "https://apps.procuraduria.gov.co/normograma/compilacion/docs/decreto_0330_2007.htm",
    [("2.2.2.4.1.2", "Se reciben opiniones e información que se tienen en cuenta al decidir; no se toman decisiones ni es un debate."),
     ("2.2.2.4.1.3", "Procede antes del acto que pone fin al trámite de otorgamiento o modificación, o durante la ejecución si hay violación manifiesta de las condiciones."),
     ("2.2.2.4.1.5", "La piden el Procurador o su delegado ambiental, el Defensor del Pueblo, el Ministro, los directores de autoridades ambientales, gobernadores, alcaldes, al menos 100 personas o 3 entidades sin ánimo de lucro; en el trámite, después de entregados los estudios y hasta antes de decidir."),
     ("2.2.2.4.1.6", "La autoridad decide si la convoca dentro de los 15 días hábiles siguientes."),
     ("2.2.2.4.1.7", "Acto motivado y edicto con al menos 30 días hábiles de anticipación a la decisión, fijado 10 días hábiles; los términos de la decisión se suspenden desde la fijación hasta la celebración."),
     ("2.2.2.4.1.8 a 10", "Estudios disponibles al menos 20 días calendario antes; reunión informativa al menos 10 días hábiles antes; inscripciones hasta 3 días hábiles antes."),
     ("2.2.2.4.1.14", "Acta dentro de los 5 días hábiles siguientes, firmada por quien presidió.")],
    nota="Ley 99 de 1993, art. 72: solicitantes y convocatoria por edicto con al menos 30 días de anticipación a la decisión."),
 LB("L489", "Ley 489 de 1998", "Organización de la administración pública", "Función Pública · Gestor Normativo",
    FP + "norma.php?i=186",
    [("Art. 8", "Los actos cumplidos en virtud de desconcentración administrativa solo admiten recurso de reposición."),
     ("Art. 9", "Delegación: el representante legal de una entidad descentralizada puede transferir funciones a empleados del nivel directivo o asesor.")],
    nota="Si una dirección regional de la CAR decide por delegación y no por desconcentración, revise el acto de delegación para saber qué recursos proceden."),
 LB("L393", "Ley 393 de 1997", "Acción de cumplimiento", "Función Pública · Gestor Normativo",
    FP + "norma.php?i=338",
    [("Art. 4", "Cualquier persona puede ejercerla frente a normas con fuerza material de ley o actos administrativos."),
     ("Art. 8", "Requisito de renuencia: reclamar antes el cumplimiento; procede si la autoridad se ratifica en el incumplimiento o no contesta en 10 días.")]),
]

# Artículos que se agregan a normas ya existentes
EXTRA_ARTS = {
 'L1333': [
   ("Art. 13", "Conocido el hecho, de oficio o a petición, la autoridad lo comprueba y, si hace falta, impone la medida preventiva por acto administrativo motivado. Puede comisionar su ejecución a otras autoridades o a la fuerza pública."),
   ("Art. 14", "Flagrancia: el agente sorprendido causando daños o violando normas ambientales sin permiso de la autoridad."),
   ("Art. 18", "En flagrancia o confesión se procede a formular cargos sin indagación preliminar."),
   ("Art. 34", "Los costos de la medida preventiva (transporte, almacenamiento, seguros) son del infractor; sin pagarlos no se devuelven los bienes ni se reabre la obra."),
   ("Art. 35", "La medida se levanta de oficio o a petición cuando desaparecen las causas que la motivaron."),
   ("Art. 38", "Decomiso preventivo: productos, elementos, medios e implementos usados en la infracción. Aprehensión preventiva: especímenes de fauna, flora y recursos hidrobiológicos."),
   ("Art. 39", "Suspensión de obra o actividad: cuando pueda haber daño o peligro, o se inició sin permiso o incumpliendo sus términos."),
   ("Art. 26, par.", "Contra el acto que niega pruebas procede reposición; la práctica puede comisionarse."),
   ("Art. 10, par. (L. 2387 art. 18)", "Iniciado el procedimiento, máximo 5 años, prorrogables hasta por otro tanto por resolución motivada; vencido, se pierde la competencia."),
 ],
 'L1755': [
   ("Art. 26", "Insistencia: por escrito y sustentada, en la notificación o dentro de los 10 días siguientes, ante la autoridad que negó; esta remite al Tribunal Administrativo (autoridades nacionales, departamentales o del Distrito Capital) o al juez administrativo (distritales y municipales), que decide en única instancia en 10 días."),
   ("Art. 27", "La reserva no es oponible a autoridades judiciales, legislativas ni administrativas que pidan la información para sus funciones."),
 ],
 'L1437': [
   ("Arts. 93 a 95", "Revocatoria directa por la misma autoridad o su superior; a petición, no procede si caducó el medio de control ni por la causal 1 si se usaron los recursos; se resuelve en 2 meses y sin recurso."),
   ("Art. 90", "Si el particular no cumple una obligación no dineraria impuesta por acto en firme, multas sucesivas de 1 a 500 SMMLV."),
   ("Art. 164", "Nulidad y restablecimiento del derecho: 4 meses desde la notificación, comunicación o publicación del acto."),
 ],
}

# ===================== Lecciones que se reemplazan =====================
REPL = {
'M07L1': L('M07L1', 'Medidas preventivas: tipos y clasificación', '''
Las medidas preventivas buscan **prevenir, impedir o evitar la continuación** de un hecho, actividad o situación que atente contra el ambiente, los recursos naturales, el paisaje **o la salud humana** (Ley 1333, arts. 4 y 12).

**Régimen (art. 32):** ejecución **inmediata**, carácter **preventivo y transitorio**, efectos inmediatos, **sin recurso** y **sin perjuicio** de las sanciones: no son sanción. El acto sí puede demandarse ante el juez.

| Tipo (art. 36, mod. L. 2387) | Recae sobre | Ejemplo |
|---|---|---|
| **Decomiso preventivo** | Medios e implementos de la infracción (art. 38) | Motobomba, motosierra, retroexcavadora |
| **Aprehensión preventiva** | Especímenes de fauna, flora o hidrobiológicos (art. 38) | Madera, aves, peces |
| **Suspensión** | Obra, proyecto o actividad con daño o peligro, o sin permiso, o que incumple (art. 39) | Ocupación de cauce sin permiso |
| **Estudios y evaluaciones** | Medir el daño y cómo corregirlo o compensarlo | Caracterización, estudio hidrogeológico |

**Cómo se clasifican:**
1. **Por el contenido:** los cuatro tipos (la lista **no es taxativa**; la amonestación pasó a ser sanción).
2. **Por quién la impone:** la **autoridad titular** (la CAR) o **a prevención** (ANLA, entidades territoriales, Armada, Ejército, Fuerza Aérea, Policía), que **trasladan en 5 días hábiles** y no sancionan.
3. **Por la forma:** en **flagrancia** (acta en sitio) o **de oficio o a petición** (acto motivado, art. 13).
4. **Por la oportunidad:** antes del procedimiento, en el **seguimiento** de un permiso o **durante** el sancionatorio.
''', rec='Cosas: decomiso. Seres vivos: aprehensión. Actividad: suspensión. Daño por medir: estudios.',
   trampa='La madera transportada se aprehende; la motosierra se decomisa. Y contra la medida no hay reposición, aunque sí demanda judicial.', fuentes=['L1333', 'GPGN']),
'M08L2': L('M08L2', 'Cargos, descargos, pruebas, alegatos y decisión', '''
| Etapa | Regla | Término |
|---|---|---|
| **Formulación de cargos** (art. 24, mod. L. 2387 art. 16) | Motivada: conductas, normas violadas, riesgo o afectación, agravantes, sanciones posibles y advertencia de la **presunción de culpa**; se notifica | **Sin recurso** |
| **Descargos** (art. 25) | Por escrito, con pruebas o solicitud de pruebas; gastos a cargo de quien las pide | **10 días hábiles** desde la notificación |
| **Pruebas** (art. 26) | Conducentes, pertinentes y necesarias; también de oficio; contra la negativa, **reposición** | **30 días**, prorrogables **una vez hasta 60** con concepto técnico, solo para practicar lo decretado |
| **Alegatos** (L. 2387, art. 8) | Solo si hubo período probatorio | **10 días** (CPACA, art. 48) |
| **Decisión** (art. 27, mod. L. 2387 art. 9) | Declara responsabilidad e impone sanción y medidas de corrección y compensación, o **exonera** | **80 días** desde el vencimiento de descargos o alegatos; si se excede, **informar a la Procuraduría** |

**Duración máxima:** iniciado el procedimiento, **5 años**, prorrogables **hasta por otro tanto** por resolución motivada cuando la complejidad lo exija (art. 10, par.). Vencido el término sin decisión, **se pierde la competencia**.

**Caducidad de la acción:** **20 años** desde el hecho u omisión; si es continuado, desde el día siguiente a aquel en que cesó.
''', rec='Cargos sin recurso → 10 hábiles de descargos → 30 (+60) de pruebas → 10 de alegatos → 80 para decidir.',
   trampa='Caducidad (20 años para iniciar) no es lo mismo que la duración máxima (5 + 5 años para terminar lo iniciado).', fuentes=['L1333', 'GPGN']),
}

# ===================== Lecciones nuevas en módulos existentes =====================
MICRO = {
'M07': [
L('M07LJ1', '¿Hay flagrancia? Cómo se configura', '''
La Ley 1333 no define la flagrancia. El art. 14 habla del **agente sorprendido** causando daños o violando normas ambientales **sin permiso**. Por analogía, la Guía PGN usa el **art. 301 del Código de Procedimiento Penal**: hay flagrancia si la persona es

- **sorprendida** en el acto;
- **individualizada** y **encontrada inmediatamente después** (persecución, señalamiento, video);
- hallada con **objetos, instrumentos o huellas** de que **acaba** de cometer la infracción;
- hallada en el **vehículo** usado para huir.

| | En flagrancia | Sin flagrancia |
|---|---|---|
| Se encuentra | El agente actuando o recién actuó | Huellas o daños, sin agente |
| Medida | **Acta en sitio** (art. 15) | **Acto motivado** (art. 13) con acta de visita e informe técnico |
| Indagación preliminar | No procede | Procede si hay dudas (hasta 6 meses) |
| Descuento por confesión | No aplica | 30 % o 15 % |

**Sin agente presente:** si la CAR llega y solo encuentra los medios y las evidencias, puede dejarlos en **custodia de la Policía** e imponer la medida por **acto motivado** (Guía PGN).
''', rec='Sorprendido o recién hecho: acta. Solo huellas: acto motivado.',
  trampa='Lo que se encontró días después, sin el agente, no es flagrancia aunque el daño sea evidente.', fuentes=['L1333', 'GPGN']),
L('M07LJ2', 'El acto de la medida: contenido, cumplimiento y levantamiento', '''
**Antes de imponerla** (Guía PGN): verificar los hechos; elegir una medida **idónea y proporcional** al riesgo o la afectación; confirmar la **competencia** de quien actúa; actuar con **oportunidad**.

**Contenido del acto:** antecedentes; destinatario; circunstancias de tiempo, modo y lugar; hecho que atenta contra el ambiente; medida; fundamentos legales y de competencia. En la parte resolutiva: la medida; que es inmediata, preventiva y transitoria; que **incumplirla agrava** la responsabilidad (art. 7, num. 10); notificaciones; y que **no tiene recursos**.

**Si no se cumple:** multas sucesivas de **1 a 500 SMMLV** (CPACA, art. 90) y comisión a otras autoridades o a la fuerza pública (art. 13, par. 1).

**Costos:** son del infractor; sin pagarlos no se devuelven los bienes ni se reabre la obra (art. 34).

**Levantamiento:** cuando **desaparecen las causas** (art. 35). Si no hubo mérito para iniciar tras la flagrancia, se levanta. Si llega la decisión final sin haberse levantado, esta **debe pronunciarse** sobre la medida (art. 36, par. 2).
''', rec='Idónea, proporcional, motivada y con seguimiento: se levanta cuando desaparece la causa.',
  trampa='Una medida no puede quedar vigente indefinidamente: si no se levantó antes, la decisión final se pronuncia sobre ella.', fuentes=['L1333', 'GPGN', 'L1437']),
],
'M08': [
L('M08LJ1', 'La prueba válida', '''
**Carga:** la CAR debe tener probado el **componente objetivo** (hecho, norma violada o daño, autor) **antes de los cargos**. El investigado desvirtúa la **presunción de culpa o dolo** (art. 5, par.).

| Atributo | Pregunta |
|---|---|
| **Conducencia** | ¿El medio es idóneo para probar el hecho? |
| **Pertinencia** | ¿Tiene relación con lo investigado? |
| **Utilidad** | ¿El hecho no está ya probado? |
| **Licitud** | ¿Se obtuvo con respeto del debido proceso? (Const., art. 29) |

**Medios:** los del Código General del Proceso (arts. 164 y ss.): documentos, testimonios, dictamen, inspección, indicios, informes y otros útiles.

**En lo técnico:** muestras con **cadena de custodia** y laboratorio **acreditado por el IDEAM**; equipos calibrados; actas con fecha, hora y coordenadas; fotografías relacionadas con el acta; informe técnico con método y concepto.

**Trámite:** se piden con los descargos; la CAR decreta o niega **motivando cada una**; contra la negativa, **reposición**. La prórroga hasta 60 días sirve para **practicar**, no para decretar pruebas nuevas.
''', rec='¿Sirve el medio? ¿Tiene que ver? ¿Hace falta? ¿Es legal?',
  trampa='Una muestra sin cadena de custodia o de laboratorio no acreditado pierde valor probatorio, aunque el resultado sea alarmante.', fuentes=['L1333', 'GPGN', 'LAB']),
L('M08LJ2', 'Recursos, silencio y revocatoria en el sancionatorio', '''
**Admiten recurso** (Guía PGN): la **cesación** (art. 23), el **auto que niega pruebas** (art. 26, par.) y la **decisión de responsabilidad** (art. 30). **No admiten:** el auto de inicio, la formulación de cargos ni la medida preventiva.

**En la CAR el recurso es la reposición:** por su naturaleza, la CAR no tiene superior ante quien apelar; lo mismo ocurre con la ANLA.

**Cómo:** por escrito, dentro de los **10 días** siguientes a la notificación, con los motivos, las pruebas que se quieran hacer valer y el nombre y la dirección del recurrente; si falta algo de esto o es extemporáneo, se **rechaza** (CPACA, arts. 76 a 78).

**Silencio:**
- Reposición contra cesación o pruebas: **2 meses**, negativo (CPACA, art. 86).
- Reposición contra la **sanción**: **1 año**; si no se decide, **silencio positivo** y **pérdida de competencia** (CPACA, art. 52).

**Revocatoria directa:** la misma autoridad, de oficio o a petición, por oposición a la Constitución o la ley, interés público o agravio injustificado; se resuelve en **2 meses** y sin recurso (CPACA, arts. 93 a 95).
''', rec='Cesación, negativa de pruebas y sanción: reposición en 10 días. Sanción sin resolver en 1 año: gana el recurrente.',
  trampa='Contra el pliego de cargos no hay recurso desde la Ley 2387.', fuentes=['L1333', 'GPGN', 'L1437']),
],
'M06': [
L('M06LJ1', 'Audiencia pública ambiental', '''
**Objeto:** dar a conocer la solicitud o el proyecto, sus impactos y medidas, y **recibir** opiniones e información. **No decide ni es debate** (Decreto 1076, arts. 2.2.2.4.1.1 y 2).

**La piden:** el Procurador o el Delegado ambiental, el Defensor del Pueblo, el Ministro, los directores de autoridades ambientales, gobernadores, alcaldes, **al menos 100 personas** o **3 entidades sin ánimo de lucro** (Ley 99, art. 72). **La convoca** la autoridad del trámite (la CAR) por **acto motivado y edicto**.

**Cuándo:** en el trámite, **después de entregados los estudios y antes de decidir**; o en la **ejecución**, si hay violación manifiesta de las condiciones.

| Paso | Plazo |
|---|---|
| Decidir si se convoca | 15 días hábiles |
| Edicto | Al menos 30 días hábiles antes de decidir; fijado 10 días hábiles |
| Estudios disponibles | Al menos 20 días calendario antes |
| Reunión informativa | Al menos 10 días hábiles antes |
| Inscripciones | Hasta 3 días hábiles antes |
| Acta | 5 días hábiles después |

Los **términos se suspenden** desde la fijación del edicto; en la licencia, hasta el acta. Los costos los paga el interesado en el proyecto. En proyectos lineales, hasta dos audiencias.
''', rec='Piden 100 personas o 3 ESAL; la CAR convoca; edicto 30 días antes; acta en 5.',
  trampa='La audiencia no es una votación: la CAR decide después, teniendo en cuenta lo recibido.', fuentes=['D330', 'L99']),
],
'M10': [
L('M10LJ1', '¿Ante la CAR o ante el juez?', '''
**Vía administrativa (decide la CAR):** reposición ante quien decidió; apelación ante el superior; queja si se niega la apelación; revocatoria directa. **La reposición nunca va ante un juez.**

**En la CAR:** contra el **director general**, solo reposición (CPACA, art. 74). En el **sancionatorio**, reposición (Guía PGN). Actos por **desconcentración**, solo reposición (Ley 489, art. 8).

**Vía judicial (decide un juez):** la CAR es del **orden nacional**, por eso:

| Acción | Conoce |
|---|---|
| Insistencia por reserva | **Tribunal Administrativo** del lugar de los documentos, única instancia |
| Tutela | **Jueces del circuito** (reparto, Decreto 333 de 2021) |
| Nulidad de un acto general | **Consejo de Estado** |
| Nulidad y restablecimiento | Juez administrativo hasta 500 SMMLV; tribunal si supera |
| Acción popular o de cumplimiento | **Tribunal Administrativo**, primera instancia |

**Juez administrativo** solo conoce la insistencia si quien negó es una autoridad **municipal o distrital** (no el Distrito Capital).
''', rec='Recurso: ante la CAR. Acción: ante el juez. CAR nacional: tribunal.',
  trampa='La insistencia contra la CAR no va al juez administrativo: va al tribunal, por ser entidad del orden nacional.', fuentes=['L1437', 'L1755', 'L2080', 'L489']),
],
}

# ===================== Fichas nuevas en módulos existentes =====================
CARDS = {
'M07': [
 C('Motosierra hallada en una tala ilegal.', 'Decomiso preventivo (medio de la infracción).', 'Ley 1333, art. 38'),
 C('Madera transportada sin salvoconducto.', 'Aprehensión preventiva (espécimen de flora).', 'Ley 1333, art. 38'),
 C('Ocupación de cauce sin permiso.', 'Suspensión de la obra o actividad.', 'Ley 1333, art. 39'),
 C('La Policía decomisa madera en un retén.', 'Medida a prevención: traslado a la CAR en 5 días hábiles.', 'Ley 1333, art. 2, par.'),
 C('Llego y solo encuentro la captación, sin nadie.', 'No es flagrancia: acto motivado con acta de visita e informe técnico.', 'Ley 1333, art. 13 · Guía PGN'),
 C('El infractor se niega a firmar el acta.', 'Firma un testigo; si no hay, el funcionario con constancia.', 'Ley 1333, art. 15'),
 C('No cumplen la suspensión impuesta.', 'Agravante y multas sucesivas de 1 a 500 SMMLV.', 'Ley 1333, art. 7 · CPACA, art. 90'),
 C('¿Cuándo se levanta la medida?', 'Cuando desaparecen las causas; si no, en la decisión final.', 'Ley 1333, arts. 35 y 36'),
],
'M08': [
 C('Los tres atributos de la prueba.', 'Conducencia, pertinencia y utilidad.', 'Guía PGN'),
 C('Prueba obtenida violando el debido proceso.', 'Es nula de pleno derecho.', 'Constitución, art. 29'),
 C('La CAR niega una prueba pedida en descargos.', 'Acto motivado; procede reposición.', 'Ley 1333, art. 26, par.'),
 C('Prórroga del período probatorio.', 'Una vez, hasta 60 días, con concepto técnico; solo para practicar.', 'Ley 1333, art. 26'),
 C('Actos con recurso en el sancionatorio.', 'Cesación, negativa de pruebas y decisión de responsabilidad.', 'Guía PGN'),
 C('Reposición contra la sanción sin decidir en 1 año.', 'Silencio positivo y pérdida de competencia.', 'CPACA, art. 52'),
 C('Procedimiento iniciado hace 5 años.', 'Pierde competencia, salvo prórroga motivada hasta por otro tanto.', 'Ley 1333, art. 10, par.'),
],
'M06': [
 C('¿Quién convoca la audiencia pública ambiental?', 'La autoridad del trámite, por acto motivado y edicto.', 'Decreto 1076, art. 2.2.2.4.1.7'),
 C('Plazo para decidir si se convoca la audiencia.', '15 días hábiles.', 'Decreto 1076, art. 2.2.2.4.1.6'),
 C('Inscripción para intervenir en la audiencia.', 'Hasta 3 días hábiles antes.', 'Decreto 1076, art. 2.2.2.4.1.10'),
 C('Audiencia durante la ejecución de un proyecto.', 'Procede si hay violación manifiesta de las condiciones.', 'Decreto 1076, art. 2.2.2.4.1.3'),
],
'M10': [
 C('Insistencia contra la CAR.', 'Tribunal Administrativo, única instancia (CAR = orden nacional).', 'CPACA, art. 151, num. 5'),
 C('Insistencia contra una alcaldía municipal.', 'Juez administrativo, única instancia.', 'CPACA, art. 154, num. 1'),
 C('Plazo del tribunal para decidir la insistencia.', '10 días.', 'Ley 1755, art. 26'),
 C('Reposición: ¿ante quién?', 'Ante el mismo funcionario que decidió, nunca ante un juez.', 'CPACA, art. 74'),
],
}

# ===================== Casos estilo examen =====================
QS = {
'M07': [
MQ('X07j01', 'En una visita de control en el río Bogotá, a la altura de Chía, el profesional de la CAR encuentra una retroexcavadora extrayendo material del cauce. El operador está en la máquina, no exhibe ningún permiso y dice que trabaja para el dueño del predio, quien vive en Bogotá. Es la segunda visita del mes al sector.',
   'Ante esta situación, el profesional debe',
   ('levantar en el sitio el acta de medida preventiva en flagrancia y remitirla para que se legalice en máximo tres días', 'Hay agente sorprendido, actividad en curso y sin permiso: Ley 1333, arts. 14 y 15.'),
   [('abrir indagación preliminar para establecer quién es el verdadero responsable de la extracción', 'En flagrancia no procede indagación preliminar.'),
    ('citar al dueño del predio a la oficina regional antes de suspender la extracción, para no vulnerar su defensa', 'Inacción: la medida es inmediata y no requiere audiencia previa.'),
    ('pedir al operador que se retire y programar una visita técnica para la semana siguiente con un abogado', 'Inacción que permite que el daño continúe.')],
   'Ley 1333 de 2009', 'arts. 14 y 15', 'L1333', b=3, f='quesigue', r='Agente sorprendido + sin permiso = acta en sitio; legalizo en 3 días.'),
MQ('X07j02', 'Un vecino de Sesquilé informa a la CAR que hay una motobomba captando agua de una quebrada. Cuando el profesional llega, dos días después, encuentra la motobomba funcionando y la manguera hacia un predio, pero no hay nadie en el lugar. El vecino asegura que el propietario es un ganadero de la zona.',
   'En este caso, la actuación adecuada es',
   ('documentar la visita y que la CAR imponga la medida por acto motivado, porque no hubo agente sorprendido', 'Sin agente no hay flagrancia: art. 13 de la Ley 1333 y Guía PGN.'),
   [('levantar el acta de flagrancia y hacerla firmar por el vecino como testigo del presunto infractor', 'Falta el agente sorprendido; el testigo no la convierte en flagrancia.'),
    ('dejar la motobomba funcionando hasta que el propietario sea identificado plenamente por la Policía', 'Inacción frente al riesgo.'),
    ('formular cargos de inmediato al ganadero señalado, porque la evidencia física hace innecesario el inicio', 'Salta el inicio y no hay identificación probada.')],
   'Ley 1333 de 2009', 'art. 13', 'L1333', b=4, f='mejor', r='Solo huellas, sin agente: acto motivado, no acta de flagrancia.'),
MQ('X07j03', 'En un retén en la vía Pacho–Zipaquirá, la Policía detiene un camión con 20 m³ de madera sin salvoconducto. En la cabina hay dos motosierras. La Policía llama a la CAR para saber qué medida corresponde sobre cada elemento.',
   'La CAR debe indicar que corresponde',
   ('la aprehensión preventiva de la madera y el decomiso preventivo de las motosierras', 'La madera es espécimen de flora; las motosierras son medios: Ley 1333, art. 38.'),
   [('el decomiso definitivo de la madera y de las motosierras, porque no hay salvoconducto', 'El decomiso definitivo es sanción, no medida preventiva.'),
    ('el decomiso preventivo de la madera y la aprehensión de las motosierras usadas en la tala', 'Invierte los conceptos.'),
    ('la suspensión de la actividad de transporte y la devolución de la madera al conductor', 'No protege el recurso.')],
   'Ley 1333 de 2009', 'art. 38', 'L1333', b=3, f='quien', r='Seres vivos o sus partes: aprehensión. Medios: decomiso.'),
MQ('X07j04', 'La CAR suspendió por acto motivado una ocupación de cauce en Tocancipá. El constructor presenta un recurso de reposición contra la suspensión y, al mismo tiempo, anuncia que demostrará que ya retiró el relleno.',
   'Frente a lo presentado, la CAR debe',
   ('rechazar el recurso por improcedente y verificar si desaparecieron las causas para levantar la medida', 'Ley 1333, arts. 32 y 35.'),
   [('tramitar la reposición, porque toda decisión definitiva de la CAR admite ese recurso', 'Contra las medidas preventivas no hay recurso.'),
    ('remitir el recurso al Tribunal Administrativo, que es el competente para revisar medidas preventivas', 'Confunde recurso y demanda.'),
    ('mantener la suspensión hasta el fallo del sancionatorio, aunque el relleno se haya retirado', 'La medida es transitoria.')],
   'Ley 1333 de 2009', 'arts. 32 y 35', 'L1333', b=4, f='quepasa', r='Medida sin recurso; se levanta cuando desaparece la causa.'),
MQ('X07j05', 'Un mes después de que la CAR suspendió un vertimiento de una curtiembre en Villapinzón, una visita confirma que la empresa sigue descargando. El jefe pregunta qué consecuencias jurídicas tiene este incumplimiento.',
   'El profesional le explica que el incumplimiento',
   ('agrava la responsabilidad en el sancionatorio y permite imponer multas sucesivas mientras persista', 'Ley 1333, art. 7, num. 10, y CPACA, art. 90.'),
   [('obliga a reemplazar la suspensión por la sanción de cierre definitivo sin necesidad de procedimiento', 'No hay sanción sin procedimiento.'),
    ('no tiene efectos, porque la medida preventiva es transitoria y no constituye una sanción', 'Ignora el agravante.'),
    ('debe trasladarse a la Fiscalía, que es la única que puede hacer cumplir una medida preventiva', 'La CAR ejecuta sus actos.')],
   'Ley 1333 de 2009', 'art. 7, num. 10', 'L1333', b=4, f='quepasa', r='Incumplir la medida: agravante + multas sucesivas.'),
],
'M08': [
MQ('X08j01', 'En un sancionatorio por vertimiento, el investigado pide en descargos tres pruebas: un aforo del caudal vertido, ocho testimonios de vecinos sobre su «buena reputación» y una nueva caracterización igual a la que ya obra en el expediente, tomada por laboratorio acreditado.',
   'Al decidir sobre las pruebas, la CAR debe',
   ('decretar el aforo y negar de forma motivada los testimonios y la caracterización repetida', 'Conducencia, pertinencia y utilidad: Ley 1333, art. 26; Guía PGN.'),
   [('decretar todas las pruebas, porque negar cualquiera viola el derecho de defensa', 'Solo se decretan las conducentes, pertinentes y necesarias.'),
    ('negar todas las pruebas, porque la caracterización del expediente ya probó la infracción', 'El aforo es conducente y pertinente.'),
    ('decretar los testimonios y negar el aforo, porque este ya debió hacerse antes de los cargos', 'Invierte el análisis.')],
   'Ley 1333 de 2009', 'art. 26', 'L1333', b=5, f='mejor', r='Cada prueba: ¿sirve el medio, tiene que ver, hace falta?'),
MQ('X08j02', 'La CAR sanciona a una porcícola con base en una muestra de agua tomada por un contratista. En el expediente no hay cadena de custodia y el laboratorio que la analizó no tiene acreditación del IDEAM para ese parámetro. La porcícola alega estas fallas en su recurso.',
   'Sobre el valor de esa muestra, debe concluirse que',
   ('pierde valor probatorio por falta de cadena de custodia y de laboratorio acreditado', 'Decreto 1076, art. 2.2.8.9.1.5; Constitución, art. 29.'),
   [('conserva pleno valor, porque el resultado muestra una contaminación evidente', 'El resultado no suple la falta de garantías.'),
    ('conserva su valor si el contratista declara bajo juramento cómo la tomó', 'Un testimonio no reemplaza la cadena de custodia.'),
    ('solo pierde valor si la porcícola demuestra que el resultado real era distinto', 'Invierte la carga de la prueba técnica.')],
   'Decreto 1076 de 2015', 'art. 2.2.8.9.1.5', 'LAB', b=4, f='quepasa', r='Muestra válida: cadena de custodia + laboratorio acreditado.'),
MQ('X08j03', 'El período probatorio de un sancionatorio vence en dos días y el laboratorio aún no entrega los resultados de la caracterización decretada. Además, el profesional cree conveniente ordenar un estudio hidrogeológico que no se había pedido.',
   'Lo procedente es',
   ('prorrogar el período hasta 60 días con concepto técnico, solo para obtener los resultados ya decretados', 'Ley 1333, art. 26; Guía PGN.'),
   [('prorrogar el período y decretar también el estudio hidrogeológico, aprovechando la ampliación', 'La prórroga no sirve para pruebas nuevas.'),
    ('decidir sin los resultados, porque el término probatorio es improrrogable', 'Sí admite una prórroga.'),
    ('suspender el procedimiento hasta que lleguen los resultados, sin término máximo', 'No existe esa suspensión.')],
   'Ley 1333 de 2009', 'art. 26', 'L1333', b=3, f='cuando', r='30 días + una prórroga hasta 60 para practicar lo decretado.'),
MQ('X08j04', 'El director de una regional de la CAR firmó la resolución que declaró responsable a un usuario e impuso una multa. El usuario quiere apelar ante el director general y, si no le va bien, ante el Ministerio de Ambiente.',
   'El profesional le orienta que contra esa resolución procede',
   ('la reposición, dentro de los 10 días siguientes a la notificación', 'Guía PGN: en la CAR el recurso del sancionatorio es la reposición; CPACA, art. 76.'),
   [('la apelación ante el director general y, en segunda instancia, ante el Ministerio', 'El Ministerio no es superior jerárquico de la CAR.'),
    ('la apelación directamente ante el Ministerio de Ambiente como cabeza del SINA', 'No hay apelación ante el Ministerio.'),
    ('la reposición ante el Tribunal Administrativo de Cundinamarca', 'La reposición no se presenta ante un juez.')],
   'Ley 1437 de 2011', 'art. 76', 'GPGN', b=3, f='quien', r='Sancionatorio en la CAR: reposición en 10 días.'),
MQ('X08j05', 'Un usuario interpuso a tiempo la reposición contra una multa impuesta por la CAR. Han pasado trece meses y la CAR no ha resuelto. El usuario pregunta cuál es su situación.',
   'Se le debe responder que',
   ('el recurso se entiende resuelto a su favor y la CAR perdió competencia para decidirlo', 'Silencio positivo del art. 52 del CPACA; Guía PGN.'),
   [('opera el silencio negativo y queda habilitado para demandar ante el juez', 'En la sanción, el silencio es positivo.'),
    ('la CAR conserva la competencia mientras no hayan pasado cinco años desde el inicio', 'Confunde términos.'),
    ('debe presentar un nuevo recurso de reposición para interrumpir la caducidad', 'No hay tal figura.')],
   'Ley 1437 de 2011', 'art. 52', 'L1437', b=3, f='quepasa', r='Recurso contra la sanción sin decidir en 1 año: silencio positivo.'),
],
'M06': [
MQ('X06j01', 'La CAR tramita la licencia ambiental de una mina de arcilla en Nemocón. El alcalde y 60 vecinos piden por escrito una audiencia pública ambiental, después de que la empresa entregó el estudio de impacto ambiental. La CAR aún no ha decidido.',
   'Frente a la solicitud, la CAR debe',
   ('decidir en 15 días hábiles si la convoca, porque el alcalde está facultado para pedirla', 'Decreto 1076, arts. 2.2.2.4.1.5 y 6.'),
   [('negarla, porque los vecinos no suman las 100 personas que exige la ley', 'Basta la solicitud del alcalde.'),
    ('remitirla a la ANLA, que es la única que convoca audiencias públicas en minería', 'La convoca la autoridad del trámite.'),
    ('negarla, porque ya se entregó el estudio y la audiencia solo cabe antes de radicarlo', 'Es al revés: procede después de entregados los estudios.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.4.1.5', 'D330', b=3, f='quien', r='El alcalde puede pedirla; la CAR decide en 15 días hábiles.'),
MQ('X06j02', 'La CAR convocó una audiencia pública ambiental para el 20 de marzo. Una asociación de acueductos veredales quiere intervenir y llega a inscribirse el 18 de marzo, con su escrito.',
   'Frente a la inscripción, debe tenerse en cuenta que',
   ('ya venció: las inscripciones van hasta 3 días hábiles antes de la audiencia', 'Decreto 1076, art. 2.2.2.4.1.10.'),
   [('es oportuna, porque se puede inscribir hasta el día anterior a la audiencia', 'El plazo es de 3 días hábiles antes.'),
    ('es oportuna, porque en la audiencia se puede inscribir cualquier persona a la entrada', 'Solo hablan los inscritos o los facultados.'),
    ('es innecesaria, porque toda organización comunitaria interviene sin inscribirse', 'Las organizaciones deben inscribirse.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.4.1.10', 'D330', b=3, f='cuando', r='Inscripción hasta 3 días hábiles antes.'),
MQ('X06j03', 'Durante la audiencia pública ambiental de una concesión de aguas en Ubaté, varios asistentes exigen que la CAR anuncie allí mismo si otorgará o no la concesión, y proponen votar.',
   'Quien preside la audiencia debe explicar que',
   ('la audiencia no decide: recibe opiniones que la CAR tendrá en cuenta al resolver', 'Decreto 1076, art. 2.2.2.4.1.2.'),
   [('se puede votar, siempre que participe la mayoría de los inscritos', 'No es un espacio de decisión.'),
    ('la CAR debe anunciar la decisión antes de cerrar el acta, en los 5 días siguientes', 'El acta no contiene la decisión del trámite.'),
    ('la decisión la toma el alcalde, que es quien representa a la comunidad', 'La autoridad es la CAR.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.4.1.2', 'D330', b=2, f='mejor', r='La audiencia informa y escucha; no decide ni debate.'),
],
'M10': [
MQ('X10j01', 'La CAR Cundinamarca negó la entrega de un estudio por reserva legal. El peticionario presentó insistencia a tiempo ante la CAR. El expediente físico está en la sede central, en Bogotá. El profesional pregunta a quién debe remitirse la insistencia.',
   'La insistencia debe remitirse',
   ('al Tribunal Administrativo de Cundinamarca, porque la CAR es del orden nacional', 'CPACA, art. 151, num. 5; Ley 1755, art. 26.'),
   [('al juez administrativo de Bogotá, porque la CAR tiene jurisdicción regional', 'El juez conoce solo autoridades municipales o distritales.'),
    ('al Consejo de Estado, porque la CAR es del orden nacional', 'El Consejo de Estado no decide en primera vía la insistencia.'),
    ('a la Procuraduría Delegada, para que conceptúe sobre la reserva', 'No es autoridad judicial.')],
   'Ley 1437 de 2011', 'art. 151, num. 5', 'L2080', b=4, f='quien', r='CAR = orden nacional → tribunal donde están los documentos.'),
MQ('X10j02', 'Un usuario notificado de una resolución de la CAR que le negó un permiso de vertimiento dice que presentará «recurso de reposición ante el Tribunal Administrativo» porque no confía en la entidad.',
   'El profesional le orienta que la reposición',
   ('se presenta ante el mismo funcionario que firmó la decisión, dentro de los 10 días siguientes', 'CPACA, arts. 74 y 76.'),
   [('se presenta ante el Tribunal Administrativo, que es imparcial frente a la CAR', 'El tribunal no tramita recursos administrativos.'),
    ('debe presentarse ante el juez administrativo del lugar del vertimiento', 'Mismo error.'),
    ('se presenta ante el Ministerio de Ambiente, superior de la CAR en el SINA', 'No es su superior.')],
   'Ley 1437 de 2011', 'art. 74', 'L1437', b=2, f='quien', r='Reposición: ante quien decidió, nunca ante un juez.'),
MQ('X10j03', 'Una alcaldía municipal de Cundinamarca negó por reserva un informe y el ciudadano insistió. El mismo ciudadano también insistió frente a una negativa de la CAR sobre otro documento. Ambos documentos están en Facatativá.',
   'Respecto de quién decide cada insistencia, es correcto afirmar que',
   ('la de la alcaldía la decide el juez administrativo y la de la CAR, el tribunal administrativo', 'CPACA, arts. 151, num. 5, y 154, num. 1.'),
   [('ambas las decide el juez administrativo de Facatativá, por el lugar de los documentos', 'El orden de la autoridad cambia el despacho.'),
    ('ambas las decide el tribunal administrativo, por tratarse de información pública', 'La alcaldía es municipal.'),
    ('la de la CAR la decide el juez y la de la alcaldía, el tribunal', 'Invierte la regla.')],
   'Ley 1437 de 2011', 'arts. 151 y 154', 'L2080', b=4, f='quien', r='Municipal: juez. Nacional (CAR): tribunal.'),
],
}

# ===================== M22 · Tutela y acciones judiciales =====================
m22_micro = [
L('M22L1', 'Tutela: quién, contra quién y cuándo', '''
**Protege derechos fundamentales** frente a acciones u omisiones de autoridades y, en ciertos casos, de particulares (Constitución, art. 86; Decreto 2591 de 1991).

**Quién (art. 10):** cualquier persona, natural o jurídica, por sí o por representante, **sin abogado**; un **agente oficioso** si el titular no puede defenderse; el **Defensor del Pueblo** y los **personeros**.

**Cuándo:**
- En cualquier momento: todos los días y horas son hábiles (art. 1).
- **Sin caducidad**, pero con **inmediatez**: plazo razonable.
- **Subsidiaria:** improcedente si hay otro medio judicial eficaz, salvo **transitoria** ante perjuicio irremediable; en ese caso, la acción ordinaria se presenta en **4 meses** (arts. 6 y 8).
- **No exige** agotar la reposición (art. 9).
- **Improcedente** contra actos **generales**, para derechos **colectivos** (acción popular) o si el daño está **consumado** (art. 6).

**En la CAR:** la tutela más común es por **derecho de petición** sin respuesta o con respuesta incompleta. Procede directamente, porque no hay otro medio judicial para obtener la respuesta.
''', rec='Cualquiera, sin abogado, en cualquier momento; subsidiaria e inmediata.',
  trampa='No hay que agotar la reposición para interponer la tutela.', fuentes=['D2591']),
L('M22L2', 'Tutela: ante quién y plazos', '''
**Ante quién:** jueces del lugar donde ocurre la vulneración o se producen sus efectos (art. 37). **Reparto (Decreto 333 de 2021):** entidades del **orden nacional**, **jueces del circuito**; departamentales, distritales, municipales y particulares, **jueces municipales**. **La CAR es nacional: jueces del circuito.** El reparto no es regla de competencia (Auto 124 de 2009).

| Paso | Plazo |
|---|---|
| Informe de la accionada | 1 a 3 días (si no, se presumen ciertos los hechos) |
| Fallo | 10 días desde la presentación |
| Cumplimiento | Máximo 48 horas |
| Impugnación | 3 días; no suspende el cumplimiento |
| Segunda instancia | 20 días |
| Revisión de la Corte | Eventual |

**Desacato (art. 52):** arresto hasta **6 meses** y multa hasta **20 SMMLV**; se consulta con el superior, que decide en **3 días**; el incidente se resuelve en máximo **10 días** (C-367 de 2014).

**Temeridad (art. 38):** la misma tutela ante varios jueces sin motivo justificado.
''', rec='Informe 1-3 · fallo 10 · cumplir 48 h · impugnar 3 · segunda 20.',
  trampa='Impugnar el fallo no suspende su cumplimiento.', fuentes=['D2591', 'D333']),
L('M22L3', 'Cuando la CAR es la accionada', '''
1. **Revisar el plazo del informe** y avisar a la oficina jurídica el mismo día.
2. **Reconstruir los hechos con el expediente:** radicados, fechas, respuestas, notificaciones, actas de visita.
3. **Si la causa es una petición sin respuesta:** responder **de fondo** y **notificar**. Si la respuesta es completa y llegó al peticionario, el juez puede declarar **hecho superado**; una respuesta evasiva no lo configura.
4. **Si el fallo ordena actuar** (una visita, una respuesta, una medida): cumplir **dentro del plazo** y dejar prueba, aunque la CAR impugne.
5. **Si hay incumplimiento:** el juez requiere al **superior** y puede abrir **desacato** contra el funcionario responsable.

**Otras acciones contra la CAR:**
- **Acción popular** (derechos colectivos, como el ambiente sano): antes, **reclamación** a la CAR; si en **15 días** no actúa, se demanda (CPACA, art. 144). Conoce el **tribunal administrativo**.
- **Acción de cumplimiento** (que se cumpla una ley o un acto): antes, constituir la **renuencia** con un reclamo y **10 días** sin respuesta o con negativa (Ley 393, art. 8). Conoce el **tribunal administrativo**.
''', rec='Responder de fondo y notificar; cumplir en el plazo aunque se impugne.',
  trampa='Para derechos colectivos (un río contaminado que afecta a todo un barrio) la vía es la acción popular, no la tutela, salvo perjuicio irremediable.', fuentes=['D2591', 'L393', 'L1437']),
L('M22L4', 'Medios de control frente a los actos de la CAR', '''
| Medio de control | Contra qué | Quién conoce (CAR = orden nacional) | Plazo |
|---|---|---|---|
| **Nulidad simple** | Actos **generales** (un acuerdo del Consejo Directivo, una resolución general) | **Consejo de Estado** | Cualquier tiempo |
| **Nulidad y restablecimiento** | Actos **particulares** (una sanción, un permiso negado) | Juez administrativo hasta **500 SMMLV**; tribunal si supera o si no tiene cuantía | **4 meses** desde la notificación |
| **Insistencia** | Negativa por reserva de información | **Tribunal Administrativo**, única instancia | 10 días tras la negativa, ante la CAR |

**Relación con los recursos:** para demandar la nulidad y restablecimiento hay que haber interpuesto los recursos **obligatorios** (la apelación cuando procede); la reposición es opcional (CPACA, arts. 76 y 161).

**Medidas preventivas:** aunque no tienen recurso, se pueden demandar ante el juez.
''', rec='Acto general: Consejo de Estado. Acto particular: juez o tribunal según cuantía, 4 meses.',
  trampa='La CAR no es municipal: su nulidad simple no va al juez administrativo, sino al Consejo de Estado.', fuentes=['L2080', 'L1437']),
]
m22_mapa = T('Acciones judiciales frente a la CAR',
   T('Tutela', T('!Derechos fundamentales'), T('Jueces del circuito (reparto)'), T('Informe 1-3 días · fallo 10'), T('Cumplir 48 h · impugnar 3'), T('Desacato: 6 meses y 20 SMMLV')),
   T('Insistencia', T('!Tribunal Administrativo'), T('10 días para insistir'), T('10 días para decidir')),
   T('Derechos colectivos', T('Acción popular: reclamo y 15 días'), T('Cumplimiento: renuencia y 10 días')),
   T('Medios de control', T('!Nulidad simple: Consejo de Estado'), T('Nulidad y restablecimiento: 4 meses'), T('Hasta 500 SMMLV: juez')))
m22_audio = {'t': 'Tutela y acciones judiciales', 'txt': '''Primero, una regla que ordena todo: los recursos se presentan ante la Corporación; las acciones, ante un juez. La reposición nunca va ante un juez.
Segundo, la Corporación Autónoma Regional es una entidad del orden nacional. Por eso, la insistencia por información reservada va al Tribunal Administrativo, la tutela se reparte a los jueces del circuito y la nulidad de sus actos generales la conoce el Consejo de Estado.
La tutela la puede presentar cualquier persona, sin abogado, en cualquier momento, pero debe ser oportuna. No hay que agotar la reposición. El juez pide un informe que se rinde en uno a tres días; si no llega, los hechos se tienen por ciertos. El fallo sale en diez días, se cumple en máximo cuarenta y ocho horas, se impugna en tres días y la segunda instancia decide en veinte.
Si la tutela es por una petición sin respuesta, la Corporación responde de fondo y notifica: así puede haber hecho superado. Y si el fallo ordena algo, se cumple aunque se impugne.'''}
m22_cards = [
 C('¿Quién puede interponer una tutela?', 'Cualquier persona, sin abogado; agente oficioso; Defensor; personeros.', 'Decreto 2591, art. 10'),
 C('Tutela contra la CAR: ¿a qué juez se reparte?', 'Jueces del circuito (entidad del orden nacional).', 'Decreto 333 de 2021'),
 C('Plazo del juez para fallar la tutela.', '10 días desde la presentación.', 'Decreto 2591, art. 29'),
 C('Plazo para cumplir el fallo de tutela.', 'El que fije el juez, máximo 48 horas.', 'Decreto 2591, art. 29'),
 C('Plazo para impugnar el fallo de tutela.', '3 días; no suspende el cumplimiento.', 'Decreto 2591, art. 31'),
 C('La CAR no rinde el informe en tutela.', 'Los hechos se tienen por ciertos.', 'Decreto 2591, art. 20'),
 C('Sanción por desacato.', 'Arresto hasta 6 meses y multa hasta 20 SMMLV.', 'Decreto 2591, art. 52'),
 C('Tutela transitoria: ¿plazo para la acción ordinaria?', '4 meses.', 'Decreto 2591, art. 8'),
 C('Río contaminado que afecta a todo un barrio.', 'Acción popular (derecho colectivo), no tutela.', 'Decreto 2591, art. 6'),
 C('Acción popular contra la CAR: requisito previo.', 'Reclamación; si en 15 días no actúa, demanda.', 'CPACA, art. 144'),
 C('Acción de cumplimiento: requisito previo.', 'Renuencia: reclamo y 10 días.', 'Ley 393, art. 8'),
 C('Nulidad simple de un acuerdo de la CAR.', 'Consejo de Estado.', 'CPACA, art. 149'),
 C('Nulidad y restablecimiento contra una multa de 300 SMMLV.', 'Juez administrativo; 4 meses.', 'CPACA, arts. 155 y 164'),
]
m22_qs = [
MQ('X22a01', 'Un ciudadano de Guaduas radicó una queja ambiental en la CAR hace 40 días hábiles y no ha recibido respuesta. Un abogado le dice que antes de acudir al juez debe presentar un recurso de reposición contra el silencio de la entidad.',
   'Frente a esa orientación, es correcto afirmar que',
   ('puede interponer tutela de inmediato, porque no tiene que agotar recursos administrativos', 'Decreto 2591, art. 9; la petición no tiene otro medio judicial.'),
   [('debe esperar tres meses para que se configure el silencio negativo y luego demandar la nulidad', 'La tutela protege la petición de forma directa.'),
    ('debe presentar la reposición, porque la tutela exige agotar la vía administrativa', 'El art. 9 lo excluye.'),
    ('debe interponer acción de cumplimiento, que es la vía para exigir respuestas', 'La vía es la tutela.')],
   'Decreto 2591 de 1991', 'art. 9', 'D2591', b=3, f='quesigue', r='Petición sin respuesta: tutela directa, sin agotar recursos.'),
MQ('X22a02', 'Un ciudadano presenta una tutela contra la CAR ante un juez promiscuo municipal de La Calera, por la falta de respuesta a una petición sobre un vertimiento en ese municipio.',
   'Según las reglas de reparto, la tutela debía repartirse',
   ('a los jueces del circuito, porque la CAR es una entidad del orden nacional', 'Decreto 333 de 2021, num. 2.'),
   [('a los jueces municipales, porque el vertimiento ocurre en un municipio', 'La regla atiende el orden de la entidad.'),
    ('al Tribunal Administrativo de Cundinamarca, por ser contra una autoridad ambiental', 'La tutela no se reparte por materia.'),
    ('al Consejo de Estado, porque la CAR es del orden nacional', 'Confunde con los medios de control.')],
   'Decreto 333 de 2021', 'num. 2', 'D333', b=3, f='quien', r='Tutela contra la CAR: jueces del circuito.'),
MQ('X22a03', 'Un juez admite una tutela contra la CAR por una petición sin respuesta y le da dos días para rendir informe. El profesional encargado revisa el expediente y ve que la petición era clara y que la respuesta nunca se proyectó.',
   'La actuación más adecuada del profesional es',
   ('responder la petición de fondo, notificarla y rendir el informe con la prueba de la notificación', 'Así puede declararse el hecho superado.'),
   [('rendir el informe pidiendo que se declare improcedente la tutela, porque el término de respuesta ya venció', 'El vencimiento es la vulneración.'),
    ('esperar el fallo para responder lo que el juez ordene, y así no actuar sin orden judicial', 'Inacción.'),
    ('enviar al peticionario un oficio que diga que su solicitud está en trámite', 'No es respuesta de fondo.')],
   'Decreto 2591 de 1991', 'arts. 19 y 26', 'D2591', b=4, f='mejor', r='Responder de fondo y notificar durante la tutela: hecho superado.'),
MQ('X22a04', 'La CAR perdió en primera instancia una tutela que le ordenó practicar una visita en 48 horas. La oficina jurídica decidió impugnar el fallo porque considera que la tutela era improcedente.',
   'Mientras se resuelve la impugnación, la CAR debe',
   ('cumplir la orden dentro de las 48 horas, porque la impugnación no suspende el fallo', 'Decreto 2591, art. 31.'),
   [('esperar la decisión de segunda instancia, porque la impugnación suspende el fallo', 'No lo suspende.'),
    ('cumplir solo si el juez de segunda instancia confirma el fallo en 20 días', 'El cumplimiento es inmediato.'),
    ('pedir al juez que amplíe el plazo a 10 días mientras se decide la impugnación', 'El plazo no puede pasar de 48 horas.')],
   'Decreto 2591 de 1991', 'art. 31', 'D2591', b=3, f='quepasa', r='Impugnar no suspende: se cumple.'),
MQ('X22a05', 'Un juez requirió a la CAR un informe en tres días dentro de una tutela por un supuesto bloqueo de una servidumbre de acueducto. La CAR no envió nada.',
   'La consecuencia de esa omisión es que',
   ('el juez puede tener por ciertos los hechos y resolver de plano', 'Decreto 2591, art. 20.'),
   [('el juez debe declarar improcedente la tutela por falta de pruebas', 'Es al revés.'),
    ('el juez debe ampliar el plazo, porque la CAR tiene derecho a defenderse', 'Los plazos son perentorios.'),
    ('el trámite se suspende hasta que la CAR rinda el informe', 'No hay suspensión.')],
   'Decreto 2591 de 1991', 'art. 20', 'D2591', b=3, f='quepasa', r='Sin informe: presunción de veracidad.'),
MQ('X22a06', 'Los habitantes de un barrio de Soacha presentan una tutela para que la CAR descontamine el río que pasa junto a sus casas y controle a las industrias que vierten en él. No alegan ningún daño inminente a la salud o la vida de alguien en particular.',
   'Sobre la vía escogida, debe concluirse que',
   ('la acción popular es la adecuada para un derecho colectivo, previa reclamación a la CAR', 'Decreto 2591, art. 6; CPACA, art. 144.'),
   [('la tutela es la adecuada, porque el ambiente sano es un derecho fundamental en todos los casos', 'Es colectivo; la tutela es excepcional.'),
    ('procede la insistencia ante el tribunal, porque se trata de información ambiental', 'No es un asunto de reserva.'),
    ('procede la acción de cumplimiento, sin requisito previo', 'Exige renuencia.')],
   'Decreto 2591 de 1991', 'art. 6', 'D2591', b=4, f='mejor', r='Derecho colectivo: acción popular, no tutela.'),
MQ('X22a07', 'Un usuario sancionado por la CAR con una multa de 300 SMMLV no presentó tutela. Quiere demandar la resolución, que le notificaron hace tres meses y medio, y pregunta ante quién y hasta cuándo.',
   'Se le debe orientar que puede demandar',
   ('la nulidad y restablecimiento ante el juez administrativo, dentro de los cuatro meses', 'CPACA, arts. 155, num. 3, y 164.'),
   [('la nulidad simple ante el Consejo de Estado, en cualquier tiempo, para recuperar la multa', 'La nulidad simple no restablece derechos.'),
    ('la nulidad y restablecimiento ante el Consejo de Estado, porque la CAR es del orden nacional', 'Por cuantía, conoce el juez.'),
    ('la tutela, porque es la vía más rápida contra una sanción', 'Hay otro medio judicial.')],
   'Ley 1437 de 2011', 'arts. 155 y 164', 'L2080', b=4, f='quien', r='Sanción de hasta 500 SMMLV: juez administrativo, 4 meses.'),
MQ('X22a08', 'Un fallo de tutela ordenó a la CAR responder una petición en 48 horas. Pasaron cinco días y no se ha respondido. El peticionario pide al juez que haga cumplir el fallo.',
   'El juez puede',
   ('requerir al superior del responsable y abrir incidente de desacato, con arresto y multa', 'Decreto 2591, arts. 27 y 52.'),
   [('declarar la nulidad de lo actuado y ordenar presentar una nueva tutela', 'No procede.'),
    ('remitir el asunto a la Procuraduría, porque el juez no puede sancionar', 'El juez sanciona por desacato.'),
    ('esperar a la revisión de la Corte Constitucional antes de exigir el cumplimiento', 'El cumplimiento es inmediato.')],
   'Decreto 2591 de 1991', 'arts. 27 y 52', 'D2591', b=3, f='quepasa', r='Incumplir tutela: superior requerido + desacato.'),
]

M22 = MOD('M22', '22', 'Tutela y acciones judiciales frente a la CAR', 'Tutela, insistencia, acción popular, de cumplimiento y medios de control, con plazos y competencias.', '#FCE4EC', 'mixto', ['T'],
          {'250015': [10, 11], '250013': [7, 1]}, 'Transversal: derecho de petición y defensa judicial de la entidad; el aspirante pidió profundizar tutela, recursos y competencias (3 dic 2026).', 2,
          m22_micro, m22_mapa, m22_audio, m22_qs, m22_cards)
MODS = [M22]

# ===================== Lecturas de caso resuelto =====================
ENS = [
{'id': 'E18', 'g': 'control', 't': 'Caso resuelto: de la flagrancia a la sanción', 'mods': ['M07', 'M08'], 'min': 6, 'md': '''
**Situación.** Un martes a las 10:00, en una visita de control en Cogua, la profesional de la CAR encuentra a un operador con una motobomba captando agua de la quebrada para regar un cultivo de flores. No hay concesión. El operador dice que el dueño es su patrón y se niega a firmar.

## 1. ¿Hay flagrancia?
Sí. Hay **agente sorprendido**, la captación **está ocurriendo** y no hay **permiso** (Ley 1333, art. 14). La profesional levanta el **acta en el sitio**: motivos, autoridad y funcionaria, lugar, fecha y hora, actividad y medida: **decomiso preventivo de la motobomba** (es el medio de la infracción) y **suspensión** de la captación. Como el operador no firma, firma un **testigo**; si no hubiera, bastaría su firma con constancia (art. 15).

## 2. Los primeros diez días
- **Viernes (día 3):** la CAR expide el acto que **legaliza** la medida y fija sus condiciones.
- **Dentro de los 10 días siguientes:** decide que **hay mérito** e inicia el procedimiento. Como hubo flagrancia, **no abre indagación preliminar**.
- El auto de inicio se **notifica** al propietario y se **comunica** a la Procuraduría.

## 3. Cargos y pruebas
El pliego de cargos describe la captación sin concesión, cita las normas violadas, el riesgo para la quebrada y advierte la **presunción de culpa**. No tiene recurso. El propietario presenta **descargos en 10 días hábiles** y pide: un **aforo** de la quebrada, tres testimonios sobre su «buena reputación» y un concepto de un ingeniero sobre el consumo de las flores.
La CAR decreta el aforo y el concepto (conducentes y pertinentes) y **niega motivadamente** los testimonios (no prueban nada sobre la captación). El propietario repone contra la negativa y pierde. Las pruebas se practican en **30 días**.

## 4. Alegatos, decisión y recurso
Hubo pruebas, así que se corre traslado para **alegatos por 10 días**. La CAR decide en **80 días**: declara la responsabilidad, impone multa (sin descuento por confesión, porque hubo flagrancia) y ordena tramitar la concesión. El propietario presenta **reposición** en 10 días; la CAR debe resolverla en **un año** o perderá la competencia.

## 5. Lo que se cae si se hace mal
- Si la legalización sale el día 6, la medida queda viciada.
- Si se hubiera llamado flagrancia a una visita sin nadie presente, la medida debió ir por **acto motivado**.
- Si la motobomba se hubiera «aprehendido», el acto confunde las figuras: la **aprehensión** es para especímenes.
'''},
{'id': 'E19', 'g': 'ciudadano', 't': 'Caso resuelto: la tutela que llega a la CAR', 'mods': ['M22', 'M10'], 'min': 5, 'md': '''
**Situación.** Una señora de Tabio radicó una queja por un vertimiento sobre su aljibe. Pasaron 30 días hábiles sin respuesta. Presenta tutela, sin abogado, ante un juez municipal. La oficina de reparto la envía a los **jueces del circuito**, porque la CAR es una entidad del **orden nacional** (Decreto 333 de 2021).

## 1. Llega el auto admisorio
El juez da a la CAR **dos días** para rendir informe (art. 19). Si no lo rinde, los hechos se tendrán por ciertos (art. 20). El profesional avisa a la oficina jurídica y revisa el expediente: la queja era clara, se programó una visita que nunca se hizo y no hubo respuesta.

## 2. Qué hace la CAR
- Hace la **visita** al día siguiente, elabora el informe técnico y **responde de fondo** la queja: qué se encontró, qué medida se tomó y qué sigue.
- **Notifica** la respuesta a la señora.
- Rinde el informe al juez con la prueba de la respuesta y de la notificación.

## 3. El fallo
El juez falla dentro de los **10 días** siguientes a la presentación. Como la respuesta es completa y llegó a la señora, declara la **carencia actual de objeto por hecho superado**. Si la CAR solo hubiera enviado un oficio diciendo «su solicitud está en trámite», habría perdido y el juez le habría ordenado responder en **máximo 48 horas**.

## 4. Si la CAR hubiera perdido
- Tendría que **cumplir en el plazo**, aunque impugnara en los **3 días** siguientes.
- Si no cumple, el juez requiere al **superior** y abre **desacato**: hasta 6 meses de arresto y 20 SMMLV de multa.

## 5. Lo que no era
- No era una **acción popular**: el aljibe afecta a una persona y se pedía la respuesta a su petición.
- No hacía falta **agotar la reposición** antes de la tutela (art. 9).
- No era una **insistencia**: nadie negó información por reserva.
'''},
]

# ===================== Balance de longitud =====================
_all = m22_qs + [q for l in QS.values() for q in l]
SHORT = {
 'X07j01': 'levantar el acta de flagrancia en el sitio y legalizar la medida en máximo tres días',
 'X07j02': 'documentar la visita y que la CAR imponga la medida por acto motivado, sin acta de flagrancia',
 'X07j04': 'rechazar el recurso por improcedente y verificar si cesaron las causas para levantar la medida',
 'X08j03': 'prorrogar hasta 60 días, con concepto técnico, solo para practicar lo ya decretado',
 'X10j01': 'al Tribunal Administrativo de Cundinamarca, pues la CAR es del orden nacional',
 'X10j02': 'se presenta ante quien firmó la decisión, dentro de los 10 días siguientes',
 'X06j01': 'decidir en 15 días hábiles si la convoca, porque el alcalde puede pedirla',
}
for _q in _all:
    if _q['id'] in SHORT: _q['o'][0]['t'] = SHORT[_q['id']]
