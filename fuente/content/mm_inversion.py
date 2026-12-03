# -*- coding: utf-8 -*-
"""M20 · Inversión forzosa de no menos del 1 % y casos extra de seguimiento de licencias (M06).
Fuente de estudio: curso MADS/ANLA de licenciamiento ambiental (2020, módulos 2, 3 y 5, carpeta de Drive del aspirante),
contrastado con el texto vigente del Decreto 1076 de 2015 (Decretos 2099 de 2016 y 075 de 2017)."""
from _h import MQ, C, L, T, MOD, H, SAC, BOTH

FP = "https://www.funcionpublica.gov.co/eva/gestornormativo/"
def LB(id, norma, titulo, ent, url, arts, vig='', nota='', v=True):
    return {"id": id, "norma": norma, "titulo": titulo, "ent": ent, "url": url, "arts": [{"a": a, "r": r} for a, r in arts], "vig": vig, "nota": nota, "v": v}

LIB = [
 LB("D1076INV", "Decreto 1076 de 2015, arts. 2.2.9.3.1.1 a 2.2.9.3.1.17 (Decreto 2099 de 2016, mod. Decretos 075 y 1120 de 2017)",
    "Inversión forzosa de no menos del 1 % (Ley 99 de 1993, art. 43, par. 1)", "Función Pública · Gestor Normativo (Decreto 2099 de 2016)",
    FP + "norma_pdf.php?i=78858",
    [("Ley 99, art. 43, par. 1 (mod. Ley 1450, art. 216)", "Todo proyecto que requiera licencia ambiental y use agua tomada directamente de fuentes naturales destina no menos del 1 % del total de la inversión a la recuperación, preservación, conservación y vigilancia de la cuenca que alimenta la fuente."),
     ("2.2.9.3.1.3", "Aplica cuando se cumplen todas: a) agua tomada directamente de fuente natural superficial o subterránea; b) el proyecto requiere licencia; c) usa agua en cualquier etapa; d) para consumo humano, recreación, riego u otra actividad. Par. 1 (Decreto 075 de 2017): también en la modificación de licencia que aumente el uso de agua o incluya o cambie fuentes; la base son las inversiones adicionales. Par. 2: no aplica si el agua se toma de la red de un prestador del servicio, si se usan aguas residuales tratadas o reutilizadas, o si se captan aguas lluvias."),
     ("2.2.9.3.1.4", "Ámbito geográfico, en orden: la subzona hidrográfica del proyecto; luego la zona hidrográfica, con sustento técnico. Se puede invertir en áreas del SINAP compatibles con su categoría; los proyectos lineales pueden repartir la inversión entre las subzonas o zonas que atraviesan."),
     ("2.2.9.3.1.5", "Las líneas generales de inversión y el ámbito geográfico se presentan con el EIA y se aprueban en el acto que otorga la licencia. Par.: en proyectos de la ANLA, el solicitante radica copia ante las autoridades regionales con jurisdicción, que emiten concepto técnico."),
     ("2.2.9.3.1.6 y 2.2.9.3.1.7", "Se liquida sobre la inversión total del proyecto licenciado (capital invertido en las etapas previas a la producción: activos fijos y costos de desarrollo, art. 2.2.9.3.1.2 lit. e). La liquidación va en pesos, discriminada contablemente y certificada por contador público o revisor fiscal, según corresponda."),
     ("2.2.9.3.1.8", "El plan con la destinación específica se presenta dentro de los 6 meses siguientes a terminar la construcción y el montaje; la autoridad lo aprueba en 30 días hábiles. Par. 1: nuevas inversiones en producción que aumenten el uso del agua o incluyan fuentes exigen adiciones al plan. Par. 2 (Decreto 075 de 2017): durante la construcción se pueden presentar planes parciales, según lo invertido, dentro de las líneas y el ámbito aprobados."),
     ("2.2.9.3.1.9", "Con POMCA: a) restauración, rehabilitación y recuperación (incluye uso sostenible; prioridad a áreas degradadas por ilícitos); b) interceptores y tratamiento de aguas residuales domésticas en municipios de categorías 4, 5 y 6, con titularidad y operación a cargo del ente territorial; c) instrumentación y monitoreo hidrometeorológico con la tecnología del IDEAM, con financiación de la operación asegurada. Complementarias: compra de predios o mejoras en áreas estratégicas y del SINAP. Sin POMCA: su formulación o adopción hasta el porcentaje que fije el Ministerio, si la autoridad asegura la financiación total; el resto a las acciones del numeral 1. Par. 2: lo del PMA no cuenta. Par. 3: titularidad de predios. Par. 4: estudios y diseños hasta 10 % del valor de la actividad."),
     ("2.2.9.3.1.10", "Mecanismos: pago por servicios ambientales, acuerdos de conservación, bancos de hábitat e iniciativas de conservación."),
     ("2.2.9.3.1.12 y 2.2.9.3.1.13", "Se puede agrupar el 1 % con compensaciones y formar alianzas, si cada obligación cumple sus requisitos, se mide por separado y se reporta de forma independiente."),
     ("2.2.9.3.1.16", "El titular puede pedir la modificación del plan en cualquier momento; la autoridad la aprueba en los plazos del art. 2.2.9.3.1.8, sin modificar la licencia.")],
    nota="El curso MADS/ANLA de 2020 refiere el porcentaje para el POMCA al 10 % de la Resolución 974 de 2007; confirme si hay una resolución posterior."),
 LB("L1955_321", "Ley 1955 de 2019, art. 321", "Actualización del valor de la inversión de no menos del 1 % (proyectos de competencia de la ANLA)", "Función Pública · Gestor Normativo (Ley 1955 de 2019)",
    FP + "norma_pdf.php?i=93970",
    [("Base", "Para los proyectos de la ANLA unificó la base en cuatro rubros de las etapas previas a la producción: adquisición de terrenos e inmuebles, obras civiles, adquisición y alquiler de maquinaria y equipo usados en las obras civiles, y constitución de servidumbres."),
     ("Actualización", "VBL = VIRa × (IPC actual / IPC inicial), con el IPC de diciembre reportado por el DANE; la base actualizada es la suma por años. Corte al 31 de diciembre y reporte a más tardar el 31 de marzo del año siguiente."),
     ("Par. 3", "El certificado lo expide el revisor fiscal o el contador, según corresponda, o el representante legal en documento equivalente; se presume veraz por buena fe.")],
    nota="Verifique la vigencia del artículo después de la Ley 2294 de 2023 y si su regla de actualización se extiende a licencias de las CAR.", v=False),
]

# ===================== M20 · Inversión forzosa de no menos del 1 % =====================
m20_micro = [
L('M20L1', '¿Quién debe el 1 % y quién no?', '''
**La regla (Ley 99 de 1993, art. 43, par. 1):** todo proyecto que requiera **licencia ambiental** y use **agua tomada directamente de fuentes naturales** destina **no menos del 1 % del total de la inversión** a la recuperación, preservación, conservación y vigilancia de la cuenca que alimenta la fuente.

**Las cuatro condiciones, todas a la vez (art. 2.2.9.3.1.3):**
1. Toma el agua **directamente** de una fuente natural, superficial o subterránea (río, quebrada, pozo, aljibe, nacedero, embalse, lago).
2. El proyecto **requiere licencia ambiental**.
3. Usa el agua en **cualquier etapa** (construcción u operación).
4. La usa para consumo humano, recreación, riego **o cualquier otra actividad**.

| Situación | ¿Genera 1 %? |
|---|---|
| Agua de la red del acueducto municipal (prestador del servicio) | **No** |
| Aguas residuales tratadas o reutilizadas | **No** |
| Aguas lluvias captadas | **No** |
| Pozo propio, bocatoma en quebrada o carrotanque llenado en un río por el titular | **Sí** |
| Modificación de la licencia que aumenta el uso de agua o agrega fuentes | **Sí**, sobre las **inversiones adicionales** (par. 1, Decreto 075 de 2017) |

**La lógica:** el 1 % no es un pago por el agua (eso es la **tasa por uso**) ni una medida de manejo (eso es el **PMA**). Es una inversión obligatoria en la cuenca de la que el proyecto se sirve. Por eso pagar tasa por uso o cumplir el PMA **no** exime del 1 %.

**Conexión con el cargo:** la CAR exige el 1 % en las licencias que otorga, y emite concepto sobre las líneas de inversión de los proyectos de la ANLA en su jurisdicción.
''', rec='Licencia + agua directa de fuente natural + cualquier etapa + cualquier uso = 1 %.', trampa='Confundir el 1 % con la tasa por uso de agua o con las medidas del PMA.', fuentes=['D1076INV']),
L('M20L2', 'Cuándo se presenta y quién aprueba', '''
| Momento | Qué pasa | Norma |
|---|---|---|
| Con el **EIA** | El solicitante propone las **líneas generales** de inversión y el **ámbito geográfico** | 2.2.9.3.1.5 |
| Al **otorgar la licencia** | La autoridad aprueba líneas y ámbito **en el mismo acto** | 2.2.9.3.1.5 |
| Proyecto de la **ANLA** | Copia a las CAR con jurisdicción, que emiten **concepto técnico** | 2.2.9.3.1.5, par. |
| Durante la construcción | Puede presentar **planes parciales** según lo invertido | 2.2.9.3.1.8, par. 2 |
| **6 meses** después de terminar construcción y montaje | Presenta el **plan** con la destinación específica y la liquidación | 2.2.9.3.1.8 |
| Recibido el plan | La autoridad lo aprueba en **30 días hábiles** | 2.2.9.3.1.8 |
| En cualquier momento | El titular puede pedir **modificar el plan**, sin modificar la licencia | 2.2.9.3.1.16 |

**Qué revisa la CAR en el plan:** liquidación certificada; ámbito (subzona primero); línea de destinación compatible con el POMCA; cronograma con plazos; presupuesto detallado; **indicadores** de seguimiento; autorizaciones de propietarios si se trabaja en predios privados; permisos menores que se necesiten; información en el modelo de datos geográficos (geodatabase).

**Si no cumple:** el plan aprobado se verifica en el seguimiento (va en el concepto técnico, capítulo «otros planes y programas»). El incumplimiento se trata como el de cualquier obligación de la licencia: requerimiento y, si procede, **sancionatorio (Ley 1333 de 2009)**.
''', rec='EIA → licencia (líneas y ámbito) → 6 meses tras el montaje (plan) → 30 días hábiles (aprobación).', trampa='Creer que la CAR aprueba el plan del 1 % de un proyecto licenciado por la ANLA: la CAR solo conceptúa.', fuentes=['D1076INV', 'D1076L']),
L('M20L3', 'La base: cuánto es el 1 %', '''
**Base (arts. 2.2.9.3.1.6 y 2.2.9.3.1.2 lit. e):** la **inversión total** del proyecto licenciado, es decir, el capital invertido **en las etapas previas a la producción** (activos fijos y costos de desarrollo). No son los ingresos de la operación ni el valor del agua.

**Presentación (art. 2.2.9.3.1.7):** en **pesos**, **discriminada contablemente** y **certificada por contador público o revisor fiscal**, según corresponda.

**Modificación de licencia:** la base son solo las **inversiones adicionales** de la modificación.

**Proyectos de la ANLA (Ley 1955 de 2019, art. 321):** la base se unificó en cuatro rubros: terrenos e inmuebles, obras civiles, maquinaria y equipo de las obras civiles, y servidumbres. Verifique la vigencia de este artículo y si su regla se aplica a licencias de una CAR.

### Ejemplo con cifras supuestas
Un proyecto invirtió $6.000 millones antes de entrar en operación.
- 1 % mínimo: **$60 millones**. Es un piso: «no menos del 1 %».
- Si en 2021 quedaron $20 millones sin ejecutar y el IPC pasó de 100 a 118 (valores inventados para el ejemplo), el valor actualizado es 20 × 118/100 = **$23,6 millones**.

**La lógica de actualizar:** no es una multa ni un interés. Es el mismo valor llevado a pesos de hoy con el IPC del DANE, para que la obligación no pierda poder adquisitivo.
''', rec='Base = inversión antes de producir · certificada por contador o revisor fiscal · solo lo adicional en las modificaciones.', trampa='Liquidar solo sobre las obras hidráulicas o sobre los ingresos de operación.', fuentes=['D1076INV', 'L1955_321']),
L('M20L4', 'Dónde y en qué se invierte', '''
**Ámbito geográfico (art. 2.2.9.3.1.4), en orden:**
1. La **subzona hidrográfica** donde se desarrolla el proyecto.
2. La **zona hidrográfica**, solo con **sustento técnico** de la priorización.

Se puede invertir en áreas del **SINAP** si es compatible con su categoría de manejo. Un proyecto **lineal** puede repartir la inversión entre las subzonas o zonas que atraviesa.

**Líneas de destinación (art. 2.2.9.3.1.9):**

| Escenario | Destinos |
|---|---|
| **Con POMCA** | a) Restauración, rehabilitación y recuperación, incluido uso sostenible; prioridad a áreas degradadas por minería ilícita, cultivos ilícitos o tala ilegal. b) Interceptores y tratamiento de aguas residuales domésticas en municipios de **categorías 4, 5 y 6**, con titularidad del ente territorial y operación y mantenimiento garantizados. c) Estaciones hidrometeorológicas o radares con la tecnología del **IDEAM**, con la operación financiada. |
| **Acciones complementarias** | Compra de **predios** o mejoras en áreas estratégicas o del SINAP. |
| **Sin POMCA** | Formulación o adopción del POMCA **hasta el porcentaje que fije el Ministerio**, si la autoridad asegura con otras fuentes la financiación total. El resto, a las acciones de la fila «con POMCA». |

**Reglas finas:**
- Lo que ya es medida del **PMA** no cuenta como 1 % (par. 2).
- **Predios:** pueden quedar a nombre de autoridades ambientales, Parques Nacionales, municipios o departamentos, territorios colectivos o resguardos (par. 3). Nunca a nombre del titular del proyecto.
- **Estudios y diseños:** hasta el **10 %** del valor de la actividad (par. 4).
- **Mecanismos (art. 2.2.9.3.1.10):** pago por servicios ambientales, acuerdos de conservación, bancos de hábitat.
- **Agrupar con compensaciones o hacer alianzas (arts. 2.2.9.3.1.12 y 13):** se permite si cada obligación cumple sus requisitos, se mide aparte y se **reporta por separado**.
''', rec='Subzona primero · con POMCA: restaurar, PTAR 4-5-6, estaciones IDEAM · sin POMCA: formularlo hasta el tope del Ministerio · nada del PMA.', trampa='Aceptar que el titular se quede con los predios o que cuente como 1 % una medida del PMA.', fuentes=['D1076INV']),
]
m20_mapa = T('Inversión forzosa de no menos del 1 %',
             T('!¿Aplica?', 'Licencia ambiental', 'Agua directa de fuente natural', 'Cualquier etapa y uso', 'No: acueducto, reúso, lluvia'),
             T('Trámite', 'Líneas y ámbito con el EIA', 'Aprobación en la licencia', 'Plan: 6 meses tras el montaje', 'CAR aprueba en 30 días hábiles', 'ANLA: la CAR conceptúa'),
             T('Base', 'Inversión antes de producir', 'Contador o revisor fiscal', 'Modificación: solo lo adicional', 'Actualización con IPC'),
             T('!Destino', 'Subzona, luego zona', 'Con POMCA: a, b, c', 'Predios: complementarias', 'Sin POMCA: formularlo', 'Nada del PMA'))
m20_audio = {'t': 'Inversión forzosa del 1 %', 'txt': '''El uno por ciento no es una tasa ni una medida de manejo. Es una inversión obligatoria en la cuenca que alimenta la fuente de la que se sirve un proyecto licenciado. Para que exista deben cumplirse cuatro condiciones a la vez: que el proyecto requiera licencia ambiental, que tome el agua directamente de una fuente natural, superficial o subterránea, que la use en cualquier etapa y para cualquier actividad. Si el agua viene del acueducto municipal, si son aguas residuales tratadas o reutilizadas, o si son aguas lluvias, no hay uno por ciento.
Las líneas generales de inversión y el ámbito geográfico se proponen con el estudio de impacto ambiental y se aprueban en la misma resolución que otorga la licencia. Cuando la licencia es de la ANLA, la CAR recibe copia y emite concepto técnico, pero no aprueba. El plan con la destinación específica se presenta dentro de los seis meses siguientes a terminar la construcción y el montaje, y la autoridad tiene treinta días hábiles para aprobarlo. Durante la construcción se pueden presentar planes parciales.
La base es la inversión total del proyecto en las etapas previas a la producción, liquidada en pesos y certificada por contador o revisor fiscal. Si la licencia se modifica para usar más agua o nuevas fuentes, el uno por ciento se calcula solo sobre la inversión adicional.
Primero se invierte en la subzona hidrográfica del proyecto y, con sustento técnico, en la zona hidrográfica. Si hay POMCA, el dinero va a restauración, a plantas de tratamiento de aguas residuales domésticas en municipios de categorías cuatro, cinco y seis que asuman la obra, o a estaciones hidrometeorológicas con la tecnología del IDEAM. También se pueden comprar predios estratégicos, que nunca quedan a nombre de la empresa. Si no hay POMCA, una parte se destina a formularlo. Y algo que confunde mucho: lo que ya es obligación del plan de manejo ambiental no cuenta como uno por ciento.'''}

m20_qs = [
MQ('X20a01', 'La Dirección Regional Sabana Centro evalúa la solicitud de licencia ambiental de un proyecto de extracción de materiales de construcción de su competencia. El EIA prevé lavar el material con agua de un pozo profundo que se perforará en el predio. En la reunión de información adicional, el abogado de la empresa afirma que su cliente no debe la inversión forzosa porque ya pagará la tasa por uso del agua.',
   'Frente a lo planteado por el abogado, el profesional especializado debe advertir que',
   ('la empresa sí debe destinar no menos del 1 %, porque requiere licencia y toma agua directamente de una fuente natural subterránea para una de sus actividades', 'Decreto 1076, art. 2.2.9.3.1.3: se cumplen las cuatro condiciones. La tasa por uso es otro instrumento y no exime.'),
   [('la tasa por uso reemplaza la inversión forzosa, porque ambas buscan proteger la misma fuente hídrica', 'Razón legal falsa: son obligaciones distintas, con fuentes legales distintas.'),
    ('la inversión del 1 % solo se causa cuando el proyecto capta aguas superficiales de un río o una quebrada', 'Norma inventada: el artículo incluye expresamente las aguas subterráneas.'),
    ('esa obligación solo existe en los proyectos licenciados por la ANLA, no en los de competencia de la CAR', 'Competencia mal entendida: aplica a todo proyecto que requiera licencia, la otorgue quien la otorgue.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.3', 'D1076INV', b=3, f='quien', r='Licencia + agua directa de fuente natural = 1 %, aunque pague tasa por uso.', opec=H),
MQ('X20a02', 'Una empresa con licencia ambiental de la CAR para una planta de asfalto en Tocancipá decidió no perforar el pozo previsto. Ahora compra toda el agua al acueducto municipal, que la entrega por la red domiciliaria del prestador del servicio. En el último informe de cumplimiento pide que se declare que no tiene obligación de inversión forzosa.',
   'Al revisar la solicitud, el profesional debe concluir que',
   ('mientras el proyecto solo use agua de la red del prestador del servicio, no está sujeto a la inversión de no menos del 1 %', 'Art. 2.2.9.3.1.3, par. 2: se excluye el agua tomada de la red domiciliaria de un prestador.'),
   [('la obligación se mantiene, porque el agua del acueducto también proviene en origen de una fuente natural', 'Razón legal falsa: el decreto exige que el titular tome el agua directamente de la fuente.'),
    ('la obligación se reduce a la mitad, porque el proyecto ya no capta directamente pero sí consume agua de la cuenca', 'Norma inventada: no existe un 1 % parcial por consumo indirecto.'),
    ('la exención solo procede si el titular demuestra que el consumo mensual es inferior a un umbral fijado por la CAR', 'Requisito inventado.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.3, par. 2', 'D1076INV', b=3, f='contrastado', r='Agua del acueducto: no hay 1 %.', opec=H),
MQ('X20a03', 'En la evaluación de un EIA, el solicitante explica que humedecerá las vías con aguas lluvias almacenadas y con agua residual doméstica tratada en su planta, y que el campamento tomará agua de una quebrada mediante una bocatoma durante los 18 meses de construcción.',
   'Sobre la inversión forzosa, el profesional debe señalar en el concepto que',
   ('el proyecto está sujeto al 1 %, porque usa agua tomada directamente de la quebrada en la etapa de construcción, aunque el resto del agua sea lluvia o reúso', 'Art. 2.2.9.3.1.3: basta el uso de agua de fuente natural en cualquier etapa; la lluvia y el reúso, por sí solos, no generan la obligación.'),
   [('el proyecto no está sujeto, porque la mayor parte del agua proviene de lluvias y de aguas residuales tratadas', 'Atajo: el decreto no compara volúmenes; una sola fuente natural basta.'),
    ('el proyecto solo estará sujeto cuando entre en operación, porque el uso durante la construcción es temporal', 'Razón legal falsa: la norma dice «cualquiera de las etapas de su ejecución».'),
    ('el proyecto está sujeto incluso por las aguas lluvias, porque toda agua que se almacena se considera tomada de la cuenca', 'Desconoce la exclusión expresa del parágrafo 2.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.3', 'D1076INV', b=4, f='contrastado', r='Cualquier etapa con agua de fuente natural genera el 1 %.', opec=H),
MQ('X20a04', 'Usted proyecta el concepto técnico de evaluación de una licencia ambiental de competencia de la CAR. El EIA incluye un capítulo con las líneas generales de la inversión forzosa y el ámbito geográfico propuesto. Un compañero le dice que ese capítulo se debe dejar para después, porque el 1 % se aprueba una vez el proyecto esté construido.',
   'Frente a ese comentario, usted le responde que su compañero',
   ('no tiene razón, porque las líneas generales y el ámbito geográfico se evalúan con el EIA y se aprueban en la misma resolución que otorga la licencia', 'Art. 2.2.9.3.1.5. Lo que se presenta después de la construcción es el plan con la destinación específica (art. 2.2.9.3.1.8).'),
   [('tiene razón, porque toda la inversión forzosa se evalúa en un trámite independiente que empieza después de la construcción', 'Confunde las líneas generales con el plan específico.'),
    ('tiene razón, porque el 1 % no hace parte del EIA y se exige únicamente en la etapa de seguimiento', 'Razón falsa: las líneas generales hacen parte de la solicitud.'),
    ('no tiene razón, porque el plan del 1 % con su presupuesto detallado debe aprobarse antes de radicar el EIA', 'Invierte el orden: primero líneas generales, luego plan específico.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.5', 'D1076INV', b=3, f='cuando', r='Líneas y ámbito: con el EIA y en la licencia.', opec=H),
MQ('X20a05', 'La ANLA evalúa la licencia de una central hidroeléctrica en la jurisdicción de la Dirección Regional Gualivá. El solicitante radicó en la CAR copia del EIA, incluido el capítulo de líneas generales de inversión del 1 % y su ámbito geográfico. El director regional le asigna el expediente.',
   'Frente a ese capítulo, la actuación que le corresponde a la CAR es',
   ('emitir concepto técnico sobre la pertinencia de las líneas generales y del ámbito geográfico propuestos para la inversión', 'Art. 2.2.9.3.1.5, par.: las autoridades regionales conceptúan; la aprobación es de la ANLA.'),
   [('aprobar el plan de inversión forzosa, porque los recursos se ejecutarán en cuencas de su jurisdicción', 'Competencia ajena: aprueba la autoridad que otorga la licencia.'),
    ('archivar la copia, porque la licencia es de la ANLA y la CAR no interviene en su trámite', 'Inacción: la norma pide su concepto técnico.'),
    ('exigir que el 1 % se gire a la CAR para que esta lo ejecute en los proyectos de su Plan de Acción', 'Silla equivocada y razón falsa: el titular ejecuta la inversión; no es una transferencia a la CAR.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.5, par.', 'D1076INV', b=4, f='quien', r='Proyecto ANLA: la CAR conceptúa, no aprueba.', opec=H),
MQ('X20a06', 'Un proyecto licenciado por la CAR terminó las actividades de construcción y montaje el 15 de marzo. El 2 de abril el titular pregunta en la Dirección Regional hasta cuándo puede radicar el plan de inversión forzosa con la destinación específica de los recursos.',
   'Para responder, usted debe indicar que el plan debe presentarse',
   ('dentro de los seis meses siguientes a la terminación de la construcción y el montaje', 'Art. 2.2.9.3.1.8.'),
   [('antes de iniciar la construcción, junto con el primer informe de cumplimiento ambiental', 'Confunde el momento: antes de construir solo hay líneas generales.'),
    ('dentro de los 30 días hábiles siguientes, que es el plazo de la autoridad para aprobarlo', 'Confunde el plazo de la autoridad con el del titular.'),
    ('cuando el proyecto complete su primer año de operación y pueda medir el consumo real de agua', 'Plazo inventado.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.8', 'D1076INV', b=3, f='cuando', r='Plan del 1 %: 6 meses tras el montaje.', opec=H),
MQ('X20a07', 'El 5 de junio llega a la Dirección Regional, completo, el plan de inversión forzosa de un proyecto licenciado por la CAR. El coordinador lo pone en la cola de los informes de cumplimiento, que se revisan en tres meses, y le pide a usted una opinión sobre el plazo.',
   'Usted debe advertir que la autoridad ambiental debe aprobar el plan en',
   ('treinta días hábiles', 'Art. 2.2.9.3.1.8, con remisión a la Ley 1437 de 2011.'),
   [('tres meses, como el pronunciamiento sobre los informes de cumplimiento ambiental', 'Confunde el plazo del ICA con el del plan.'),
    ('quince días hábiles, como cualquier derecho de petición de interés particular', 'Regla general de petición; hay plazo especial.'),
    ('dos meses, contados desde la visita de verificación de los predios propuestos', 'Plazo inventado.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.8', 'D1076INV', b=3, f='cuando', r='Aprobar el plan del 1 %: 30 días hábiles.', opec=H),
MQ('X20a08', 'Una vía departamental licenciada por la CAR lleva dos años de construcción, con varios frentes terminados. El titular quiere empezar a cumplir el 1 % con lo ya invertido y radica un plan parcial dentro de las líneas y el ámbito aprobados en la licencia. Un compañero propone devolverlo hasta que termine toda la obra.',
   'Frente a la propuesta del compañero, lo que procede es',
   ('tramitar el plan parcial, porque durante la construcción el titular puede presentar planes parciales según el monto invertido, dentro de las líneas y el ámbito aprobados', 'Art. 2.2.9.3.1.8, par. 2 (Decreto 075 de 2017).'),
   [('devolverlo, porque el plan solo puede presentarse cuando terminan la construcción y el montaje', 'Desconoce la figura de los planes parciales.'),
    ('tramitarlo solo si el titular modifica primero la licencia para dividir la obligación en etapas', 'Requisito inventado.'),
    ('tramitarlo aunque proponga invertir en otra zona hidrográfica, porque es un plan apenas parcial', 'Los planes parciales también respetan el ámbito aprobado.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.8, par. 2', 'D1076INV', b=4, f='quesigue', r='Durante la construcción: planes parciales.', opec=H),
MQ('X20a09', 'Un proyecto licenciado por la CAR, que ya cumplió su 1 % sobre una inversión inicial de $9.000 millones, pide modificar la licencia para captar agua de una segunda quebrada. La modificación implica inversiones adicionales por $1.500 millones en bocatoma, conducción y tanques.',
   'Sobre la inversión forzosa asociada a esta modificación, debe concluirse que',
   ('se causa de nuevo y se liquida sobre las inversiones adicionales asociadas a la modificación', 'Art. 2.2.9.3.1.3, par. 1 (Decreto 075 de 2017): incluir nuevas fuentes genera el 1 % sobre lo adicional.'),
   [('se liquida otra vez sobre la inversión total del proyecto, sumando la inicial y la adicional', 'Doble cobro: la base es solo lo adicional.'),
    ('no se causa, porque el titular ya cumplió el 1 % del proyecto y la obligación se agota con el primer plan', 'Razón falsa: las nuevas fuentes generan obligación.'),
    ('se liquida sobre el valor del caudal adicional concesionado, multiplicado por la tarifa de la tasa por uso', 'Confunde la base del 1 % con la tasa por uso.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.3, par. 1', 'D1076INV', b=4, f='quepasa', r='Modificación con más agua o nueva fuente: 1 % sobre lo adicional.', opec=H),
MQ('X20a10', 'Al revisar un plan de inversión forzosa, usted encuentra que la liquidación es una tabla en Excel sin firma, con un valor total del proyecto sin desglose. El titular explica que su contador está de vacaciones y pide que se apruebe con base en la buena fe.',
   'Ante esta situación, el profesional debe',
   ('requerir que la liquidación se presente en pesos, discriminada contablemente y certificada por contador público o revisor fiscal', 'Art. 2.2.9.3.1.7.'),
   [('aprobarla, porque el principio de buena fe permite tener por cierto lo que el particular declara sin soporte', 'La buena fe no suprime un requisito expreso de la norma.'),
    ('exigir un avalúo del IGAC o de una lonja sobre el valor total de las obras del proyecto', 'Confunde con el soporte de la compra de predios.'),
    ('elaborar la liquidación de oficio con los valores del EIA y notificarla al titular como definitiva', 'Extralimitación: la carga de liquidar y certificar es del titular.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.7', 'D1076INV', b=3, f='quesigue', r='Liquidación: pesos, desglose y firma de contador o revisor fiscal.', opec=H),
MQ('X20a11', 'Una empresa de lácteos licenciada por la CAR liquidó el 1 % solo sobre el costo de la bocatoma y la tubería de conducción. Argumenta que son las únicas obras que usan agua y que el resto de la planta no tiene relación con la fuente.',
   'Al evaluar la liquidación, el profesional debe concluir que',
   ('la base es la inversión total del proyecto en las etapas previas a la producción, no solo las obras hidráulicas', 'Arts. 2.2.9.3.1.2 lit. e y 2.2.9.3.1.6.'),
   [('la liquidación es correcta, porque el 1 % compensa solo las obras que intervienen directamente la fuente', 'Atajo y silla equivocada.'),
    ('la base deben ser los ingresos por ventas del primer año de operación de la planta', 'Confunde inversión con ingresos.'),
    ('la base debe ser el valor comercial del caudal concesionado durante la vida útil del proyecto', 'Concepto inventado.')],
   'Decreto 1076 de 2015', 'arts. 2.2.9.3.1.2 y 2.2.9.3.1.6', 'D1076INV', b=4, f='quepasa', r='Base: toda la inversión antes de producir.', opec=H),
MQ('X20a12', 'En su plan de inversión forzosa, el titular de una licencia propone contar como 1 % la reforestación de 4 hectáreas de la ronda de la quebrada intervenida. Al revisar el expediente, usted encuentra que esa reforestación ya está en la ficha de manejo de cobertura vegetal del plan de manejo ambiental aprobado.',
   'Frente a esta propuesta, el profesional debe',
   ('rechazar que esa actividad se cuente como inversión forzosa, porque las medidas del plan de manejo ambiental no hacen parte del 1 %', 'Art. 2.2.9.3.1.9, par. 2: lo que previene, mitiga, corrige o compensa impactos del PMA no cuenta.'),
   [('aceptarla, porque la reforestación de rondas beneficia la cuenca y coincide con la línea de restauración', 'Silla equivocada: sería pagar dos obligaciones con una sola acción.'),
    ('aceptarla, siempre que la reforestación se haga en la misma subzona hidrográfica del proyecto', 'El ámbito no subsana la doble contabilidad.'),
    ('aceptarla por la mitad de su valor, para no castigar al titular por una acción ambiental positiva', 'Regla inventada.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.9, par. 2', 'D1076INV', b=4, f='mejor', r='Lo del PMA no es 1 %.', opec=H),
MQ('X20a13', 'Un titular tiene dos obligaciones en la misma subzona: el 1 % de su licencia y una compensación por aprovechamiento forestal. Propone ejecutarlas en un solo corredor biológico, con un único informe anual que muestre el avance total del corredor.',
   'Para responder la propuesta, el profesional debe tener en cuenta que',
   ('pueden agruparse, siempre que cada obligación cumpla sus requisitos, se mida por separado y se reporte de forma independiente', 'Art. 2.2.9.3.1.12.'),
   [('no pueden agruparse, porque cada obligación debe ejecutarse en un área distinta de la subzona', 'Prohibición inventada.'),
    ('pueden agruparse y basta un único informe consolidado, porque el beneficio ambiental es uno solo', 'Atajo: el reporte debe ser independiente.'),
    ('pueden agruparse y el valor de la compensación forestal se descuenta del monto del 1 %', 'Razón falsa: son obligaciones distintas.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.12', 'D1076INV', b=4, f='mejor', r='Agrupar sí, medir y reportar por separado.', opec=H),
MQ('X20a14', 'El titular de una licencia en la subzona del río Bogotá propone ejecutar todo su 1 % en una zona hidrográfica distinta, donde la empresa tiene predios propios. No presenta ningún análisis técnico que justifique esa priorización.',
   'Frente a esta propuesta, el profesional debe',
   ('requerir el ajuste, porque la inversión va primero a la subzona del proyecto y la zona hidrográfica solo procede con sustento técnico', 'Art. 2.2.9.3.1.4 y su par. 1.'),
   [('aceptarla, porque el titular puede escoger libremente la cuenca donde invierte su 1 %', 'Desconoce el orden de prioridad.'),
    ('aceptarla, porque invertir en predios propios garantiza el mantenimiento de las obras', 'Silla equivocada.'),
    ('remitirla a la alcaldía municipal para que decida en qué cuenca se invierten los recursos', 'Competencia ajena.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.4', 'D1076INV', b=3, f='quien', r='Subzona primero; zona con sustento técnico.', opec=H),
MQ('X20a15', 'La subzona hidrográfica de un proyecto no tiene POMCA adoptado. El titular propone destinar el 100 % de su inversión forzosa a contratar la formulación del POMCA, sin que la CAR haya asegurado otras fuentes para completar su financiación.',
   'Frente a esta propuesta, el profesional debe tener en cuenta que',
   ('la formulación puede financiarse solo hasta el porcentaje que fije el Ministerio, si la CAR asegura con otras fuentes el total, y el resto va a las demás acciones', 'Art. 2.2.9.3.1.9 num. 3.'),
   [('la propuesta es viable, porque sin POMCA la única destinación posible es formularlo en su totalidad', 'Ignora el tope y la condición de financiación.'),
    ('la propuesta no es viable, porque el 1 % nunca puede financiar instrumentos de planificación', 'Prohibición inventada.'),
    ('el titular debe esperar a que la CAR adopte el POMCA para presentar cualquier plan de inversión', 'Inacción.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.9, num. 3', 'D1076INV', b=4, f='mejor', r='Sin POMCA: formularlo hasta el tope del Ministerio.', opec=H),
MQ('X20a16', 'Un titular propone destinar su 1 % a construir la planta de tratamiento de aguas residuales domésticas de un municipio de categoría 6 de la cuenca. En la propuesta, la empresa conservaría la propiedad de la planta y el municipio no ha garantizado recursos para operarla ni mantenerla.',
   'Para que esa línea sea aprobable, se requiere que',
   ('la titularidad de las obras sea del ente territorial y que este garantice los recursos de operación y mantenimiento', 'Art. 2.2.9.3.1.9 num. 1 lit. b.'),
   [('la empresa opere la planta durante toda la vida útil del proyecto, para asegurar su funcionamiento', 'Silla equivocada: la norma exige titularidad del ente territorial.'),
    ('el municipio sea de categoría especial, 1 o 2, porque solo allí se justifica una planta de tratamiento', 'Invierte la regla: aplica a categorías 4, 5 y 6.'),
    ('la CAR asuma la propiedad de la planta y su operación con recursos de la tasa retributiva', 'Competencia ajena y financiación inventada.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.9, num. 1, lit. b', 'D1076INV', b=3, f='quien', r='PTAR con 1 %: municipio 4-5-6, titular y operador el municipio.', opec=H),
MQ('X20a17', 'Para su 1 %, un titular propone instalar dos estaciones hidrometeorológicas en la cuenca alta. Escogió equipos por precio, sin consultar al IDEAM, y no dice quién pagará la operación cuando termine el proyecto.',
   'Antes de aprobar esta línea, el profesional debe exigir',
   ('el acuerdo con el IDEAM sobre la tecnología y la ubicación, y la garantía de financiación de la operación de las estaciones', 'Art. 2.2.9.3.1.9 num. 1 lit. c y par. 1.'),
   [('solo la ficha técnica de los equipos, porque la operación posterior es asunto del titular', 'Incompleto.'),
    ('que las estaciones se instalen dentro del predio del proyecto para facilitar su vigilancia', 'Requisito inventado.'),
    ('que la CAR asuma la operación de las estaciones con cargo a su presupuesto de funcionamiento', 'Competencia ajena.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.9, num. 1, lit. c', 'D1076INV', b=3, f='quesigue', r='Estaciones: tecnología del IDEAM y operación financiada.', opec=H),
MQ('X20a18', 'Como acción complementaria de su 1 %, una empresa compra un predio de 30 hectáreas en una zona de recarga que abastece el acueducto veredal. En el plan propone que el predio quede a nombre de la empresa, que se compromete a cuidarlo.',
   'Frente a la titularidad del predio, el profesional debe indicar que',
   ('puede quedar a nombre de una autoridad ambiental, de Parques Nacionales, de un ente territorial, de un territorio colectivo o de un resguardo, destinado a proteger la cuenca', 'Art. 2.2.9.3.1.9, par. 3.'),
   [('puede quedar a nombre de la empresa si firma un compromiso de conservación con la CAR', 'Silla equivocada.'),
    ('debe quedar siempre a nombre de la CAR, sin excepción, porque es la autoridad de la cuenca', 'Restringe la lista de la norma.'),
    ('puede quedar a nombre de la junta del acueducto veredal, porque es la directa beneficiaria del agua', 'No está entre los titulares previstos.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.9, par. 3', 'D1076INV', b=3, f='quien', r='Predios del 1 %: nunca del titular del proyecto.', opec=H),
MQ('X20a19', 'En el presupuesto de una línea de restauración por $400 millones, el titular imputa $100 millones a estudios y diseños. Usted debe pronunciarse sobre ese rubro.',
   'Sobre ese rubro, el profesional debe advertir que',
   ('los estudios y diseños pueden financiarse con el 1 % hasta el 10 % del valor de la actividad, es decir, hasta $40 millones', 'Art. 2.2.9.3.1.9, par. 4.'),
   [('el rubro es aceptable porque los estudios pueden llegar al 25 % del valor de la actividad', 'Porcentaje inventado.'),
    ('los estudios y diseños no pueden pagarse con recursos de la inversión forzosa', 'Prohibición inventada.'),
    ('el rubro es aceptable si los estudios los contrata una universidad pública', 'Requisito inventado.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.9, par. 4', 'D1076INV', b=3, f='cuando', r='Estudios y diseños: hasta 10 %.', opec=H),
MQ('X20a20', 'En una visita de seguimiento, usted verifica que el titular no ha ejecutado las actividades del plan de inversión forzosa aprobado, cuyo cronograma venció hace un año. El ingeniero de la empresa dice que en cambio construyó un parque ecológico para la comunidad y pide que se tenga por cumplido.',
   'En el concepto técnico de seguimiento, el profesional debe',
   ('dejar constancia del incumplimiento, requerir la ejecución del plan aprobado y recomendar evaluar la apertura del procedimiento sancionatorio', 'Seguimiento del 1 % (art. 2.2.2.3.9.1) y Ley 1333 de 2009; lo no aprobado no sustituye el plan.'),
   [('tener por cumplido el plan, porque el parque genera un beneficio ambiental equivalente para la comunidad', 'Silla equivocada.'),
    ('modificar de oficio el plan para incluir el parque y dar por cerrada la obligación', 'Extralimitación: la modificación la pide el titular y se aprueba.'),
    ('imponer directamente en el concepto técnico una multa proporcional al valor no ejecutado', 'El concepto técnico no impone sanciones.')],
   'Decreto 1076 de 2015 y Ley 1333 de 2009', 'arts. 2.2.2.3.9.1 y 2.2.9.3.1.16', 'D1076INV', b=4, f='quepasa', r='No ejecutar el plan: requerimiento y posible sancionatorio.', opec=H),
MQ('X20a21', 'Un titular con plan de inversión aprobado para restauración pasiva quiere cambiar una parte de esa línea por un esquema de pago por servicios ambientales con propietarios de la misma subzona. Pregunta si debe tramitar una modificación de la licencia ambiental.',
   'Para orientar al titular, usted debe indicar que',
   ('puede pedir la modificación del plan en cualquier momento, con aprobación de la autoridad en los plazos del plan, sin modificar la licencia', 'Art. 2.2.9.3.1.16.'),
   [('debe tramitar una modificación de la licencia, porque el plan de inversión hace parte de ella', 'Trámite equivocado.'),
    ('el plan aprobado no puede modificarse, porque crea una situación jurídica consolidada', 'Razón falsa.'),
    ('basta con comunicar el cambio en el siguiente informe de cumplimiento ambiental', 'Atajo: requiere aprobación.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.16', 'D1076INV', b=3, f='quesigue', r='Cambiar el plan: se pide y se aprueba, sin tocar la licencia.', opec=H),
MQ('X20a22', 'Para ejecutar su 1 % en una zona de recarga, un titular propone pagar a los propietarios de los predios por conservar el bosque y dejar regenerar los potreros, mediante acuerdos de cinco años con metas verificables. Un funcionario opina que eso es «regalar plata a particulares».',
   'Frente a esa opinión, el profesional debe señalar que',
   ('el pago por servicios ambientales es un mecanismo admitido para implementar la inversión, siempre que cumpla los objetivos de la línea aprobada', 'Art. 2.2.9.3.1.10 y Decreto 870 de 2017.'),
   [('el funcionario tiene razón, porque los recursos del 1 % solo pueden invertirse en predios públicos', 'Restricción inventada.'),
    ('el pago es válido solo si los propietarios donan después los predios a la CAR', 'Requisito inventado.'),
    ('el pago es válido solo si lo administra el municipio con sus propios recursos de inversión', 'Competencia ajena.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.10', 'D1076INV', b=3, f='mejor', r='PSA, acuerdos de conservación y bancos de hábitat sirven para el 1 %.', opec=H),
MQ('X20a23', 'Un gasoducto licenciado atraviesa tres subzonas hidrográficas de la jurisdicción y toma agua de fuentes naturales en dos de ellas. El titular propone repartir su 1 % entre las tres subzonas, priorizando las áreas de mayor importancia para la regulación hídrica.',
   'Frente a la propuesta, el profesional debe tener en cuenta que',
   ('un proyecto lineal puede ejecutar la inversión en una o varias de las subzonas o zonas que atraviesa, buscando maximizar los beneficios', 'Art. 2.2.9.3.1.4, par. 3.'),
   [('la inversión debe dividirse en partes iguales entre las tres subzonas, sin importar sus condiciones', 'Regla inventada.'),
    ('la inversión debe ir solo a las dos subzonas donde capta agua, en proporción exacta al caudal', 'Restringe sin base.'),
    ('los proyectos lineales no tienen ámbito geográfico y pueden invertir en cualquier lugar del país', 'Exagera la excepción.')],
   'Decreto 1076 de 2015', 'art. 2.2.9.3.1.4, par. 3', 'D1076INV', b=3, f='mejor', r='Proyecto lineal: una o varias subzonas que atraviesa.', opec=H),
MQ('X20a24', 'Un titular dejó sin ejecutar $30 millones de su inversión forzosa desde hace tres años y ahora quiere invertir exactamente esa cifra. Usted revisa el informe de actualización de la base.',
   'Al revisar el informe, el profesional debe tener en cuenta que el valor no ejecutado',
   ('se actualiza a pesos de hoy con el IPC del DANE, multiplicándolo por la relación entre el IPC actual y el IPC inicial', 'Ley 1955 de 2019, art. 321 (fórmula VBL = VIRa × IPC actual / IPC inicial). Verifique su aplicación a licencias de la CAR.'),
   [('se mantiene en su valor nominal, porque actualizarlo sería imponer una sanción no prevista en la ley', 'Razón falsa: actualizar no es sancionar.'),
    ('se incrementa con la tasa de interés moratorio de la DIAN, porque es una obligación vencida', 'Índice equivocado.'),
    ('se duplica, porque la ejecución tardía de una obligación ambiental tiene recargo del 100 %', 'Recargo inventado.')],
   'Ley 1955 de 2019', 'art. 321', 'L1955_321', b=3, f='quepasa', r='Lo no ejecutado se actualiza con el IPC.', opec=H, v=False),
]
m20_cards = [
C('Las cuatro condiciones del 1 %.', 'Licencia · agua directa de fuente natural · cualquier etapa · cualquier uso.', 'Decreto 1076, art. 2.2.9.3.1.3'),
C('Proyecto que compra agua al acueducto municipal.', 'No genera 1 %.', 'Art. 2.2.9.3.1.3, par. 2'),
C('¿Aguas lluvias o residuales tratadas generan 1 %?', 'No.', 'Art. 2.2.9.3.1.3, par. 2'),
C('¿La tasa por uso exime del 1 %?', 'No: son obligaciones distintas.', 'Ley 99, art. 43'),
C('¿Cuándo se aprueban líneas generales y ámbito?', 'En el acto que otorga la licencia (se presentan con el EIA).', 'Art. 2.2.9.3.1.5'),
C('Licencia de la ANLA con 1 % en la jurisdicción de la CAR.', 'La CAR emite concepto técnico; aprueba la ANLA.', 'Art. 2.2.9.3.1.5, par.'),
C('Plazo para presentar el plan del 1 %.', '6 meses tras terminar construcción y montaje.', 'Art. 2.2.9.3.1.8'),
C('Plazo de la autoridad para aprobar el plan.', '30 días hábiles.', 'Art. 2.2.9.3.1.8'),
C('Modificación de licencia por nueva fuente: base del 1 %.', 'Solo las inversiones adicionales.', 'Art. 2.2.9.3.1.3, par. 1'),
C('Quién certifica la liquidación.', 'Contador público o revisor fiscal, según corresponda.', 'Art. 2.2.9.3.1.7'),
C('Orden del ámbito geográfico.', 'Subzona hidrográfica; luego zona, con sustento técnico.', 'Art. 2.2.9.3.1.4'),
C('PTAR con recursos del 1 %.', 'Municipios 4, 5 y 6; titular y operador el ente territorial.', 'Art. 2.2.9.3.1.9'),
C('¿Una medida del PMA cuenta como 1 %?', 'No.', 'Art. 2.2.9.3.1.9, par. 2'),
C('Estudios y diseños con el 1 %.', 'Hasta 10 % del valor de la actividad.', 'Art. 2.2.9.3.1.9, par. 4'),
C('Predio comprado con el 1 %: ¿a nombre de quién?', 'Autoridad ambiental, PNN, ente territorial, territorio colectivo o resguardo; nunca el titular.', 'Art. 2.2.9.3.1.9, par. 3'),
C('Cambiar el plan aprobado.', 'Se pide en cualquier momento y se aprueba; no se modifica la licencia.', 'Art. 2.2.9.3.1.16'),
]
M20 = MOD('M20', '20', 'Inversión forzosa de no menos del 1 %', 'Quién la debe, cuándo se presenta, cómo se liquida y en qué se invierte.', '#D6F0FF', 'inferido', ['250015', '250013'],
          {'250015': [1, 2, 3], '250013': [1]}, 'Inferido de las funciones de evaluación, control y seguimiento de licencias y de la ejecución de programas del recurso hídrico (OPEC 250015, funciones 1 a 3). Material base: curso MADS/ANLA de licenciamiento ambiental, módulo 5.', 2,
          m20_micro, m20_mapa, m20_audio, m20_qs, m20_cards)

MODS = [M20]

# ===================== M06 · casos extra de evaluación y seguimiento (curso MADS/ANLA, módulos 2 y 3) =====================
QS = {'M06': [
MQ('X06b01', 'Un proyecto de explotación de arcillas en Nemocón tiene licencia ambiental otorgada por la CAR. En una reunión, un representante de la empresa sostiene que el seguimiento de su licencia debe hacerlo la ANLA, porque es la autoridad nacional en licencias.',
   'Frente a esa afirmación, el profesional debe aclarar que',
   ('el control y seguimiento corresponde a la autoridad que otorgó la licencia, en este caso la CAR', 'Decreto 1076, art. 2.2.2.3.9.1, y Ley 99 de 1993: quien otorga, hace seguimiento.'),
   [('el seguimiento de toda licencia ambiental pasa a la ANLA una vez el proyecto entra en operación', 'Competencia inventada.'),
    ('el seguimiento lo hace la alcaldía, porque el proyecto está en su jurisdicción municipal', 'Competencia ajena.'),
    ('la empresa puede elegir la autoridad que le hará seguimiento mediante una solicitud motivada', 'Razón falsa.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.9.1', 'D1076L', b=2, f='quien', r='Quien otorga la licencia hace el seguimiento.', opec=BOTH),
MQ('X06b02', 'Usted revisa el informe de cumplimiento ambiental (ICA) de un proyecto licenciado por la CAR. El informe declara cumplidas todas las fichas del plan de manejo, con fotografías de buena calidad, pero una queja reciente de la comunidad habla de sedimentos en la quebrada aguas abajo de la obra.',
   'Para verificar el cumplimiento, lo más adecuado es',
   ('contrastar el ICA con una visita de seguimiento que incluya la inspección del sitio de la queja y la entrevista con los quejosos', 'El seguimiento combina la revisión del ICA y la visita, que confirma la veracidad de lo reportado (art. 2.2.2.3.9.1; Manual de Seguimiento Ambiental de Proyectos).'),
   [('dar por cumplidas las obligaciones, porque el ICA es una declaración del titular que se presume veraz', 'Atajo: el ICA no reemplaza la verificación.'),
    ('archivar la queja, porque el ICA posterior a ella demuestra que el titular cumple el plan de manejo', 'Inacción.'),
    ('abrir de inmediato un procedimiento sancionatorio con base únicamente en la queja recibida', 'Salta la verificación.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.9.1', 'D1076L', b=4, f='quesigue', r='ICA + visita: el informe no se cree sin verificar.', opec=H),
MQ('X06b03', 'Durante el seguimiento a una licencia de la CAR, usted encuentra que la operación de una trituradora está generando un impacto en el caudal de un nacedero que no se identificó en el estudio de impacto ambiental. El titular cumple todas las fichas del plan de manejo aprobado.',
   'Frente a este impacto no previsto, lo que procede es',
   ('que la CAR imponga, mediante acto motivado, medidas ambientales adicionales para prevenir, mitigar o corregir el impacto', 'Art. 2.2.2.3.9.1: el seguimiento permite imponer medidas adicionales por impactos no previstos.'),
   [('nada, porque el titular cumple el plan de manejo aprobado y no puede exigírsele más', 'Inacción.'),
    ('esperar a que el titular solicite voluntariamente la modificación de la licencia', 'Inacción con apariencia de trámite.'),
    ('revocar la licencia, porque el estudio de impacto ambiental quedó desactualizado', 'Desproporcionado y sin base.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.9.1', 'D1076L', b=4, f='quepasa', r='Impacto no previsto: medidas adicionales vía seguimiento.', opec=H),
MQ('X06b04', 'En la visita de seguimiento, usted comprueba que el titular de una licencia de la CAR construyó una piscina de sedimentación fuera del área licenciada y que no entregó dos ICA. Su coordinador le pide redactar el concepto técnico.',
   'En el concepto técnico, el profesional debe',
   ('describir el estado del proyecto y los incumplimientos, formular los requerimientos y recomendar evaluar la apertura de la investigación ambiental', 'El concepto técnico de seguimiento recoge estado, cumplimiento, requerimientos y recomendaciones jurídicas; la decisión se adopta por acto administrativo.'),
   [('imponer la multa correspondiente y ordenar la demolición de la piscina de sedimentación', 'El concepto técnico no decide ni sanciona.'),
    ('limitarse a describir lo visto, sin recomendaciones, para no prejuzgar al titular', 'Incompleto: el concepto debe recomendar.'),
    ('dar plazo verbal al titular para corregir y omitir los hallazgos si los subsana', 'Encubre.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.9.1', 'D1076L', b=4, f='quesigue', r='El concepto técnico describe, requiere y recomienda; no sanciona.', opec=H),
MQ('X06b05', 'Al evaluar un EIA, usted advierte que el solicitante delimitó el área de influencia solo con los linderos del predio. Sin embargo, la modelación hidrológica del mismo estudio muestra que el aporte de sedimentos se sentiría 2 km aguas abajo, en la bocatoma de un acueducto veredal.',
   'Frente a esta delimitación, el profesional debe',
   ('requerir que el área de influencia incluya hasta donde se manifiestan los impactos significativos, aunque supere el predio', 'Decreto 1076, art. 2.2.2.3.1.1: el área de influencia es donde se manifiestan los impactos significativos, no el predio.'),
   [('aceptarla, porque el área de influencia coincide siempre con el área que el titular puede intervenir', 'Confunde área de intervención con área de influencia.'),
    ('aceptarla, siempre que el titular se comprometa a informar a la junta del acueducto', 'Atajo.'),
    ('ampliarla de oficio a todo el municipio, para garantizar la mayor protección posible', 'Extralimitación sin criterio técnico.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.1.1', 'D1076L', b=3, f='mejor', r='Área de influencia = hasta donde llegan los impactos significativos.', opec=H),
MQ('X06b06', 'La CAR otorgó una licencia ambiental y notificó la resolución el 3 de mayo. Una asociación de usuarios del acueducto, reconocida en el trámite como tercero interviniente, radica recurso de reposición el día hábil número ocho después de la notificación.',
   'Frente a este recurso, la CAR debe',
   ('tramitarlo, porque los terceros intervinientes reconocidos pueden recurrir y el recurso se presentó dentro de los 10 días hábiles', 'CPACA, arts. 74 y 76; Ley 99, art. 69 (intervención de terceros).'),
   [('rechazarlo, porque solo el solicitante de la licencia puede interponer recursos contra ella', 'Desconoce la intervención de terceros.'),
    ('rechazarlo por extemporáneo, porque el plazo para recurrir la licencia es de 5 días hábiles', 'Plazo inventado.'),
    ('tramitarlo como derecho de petición, porque un tercero no puede interponer recursos', 'Trámite equivocado.')],
   'Ley 1437 de 2011', 'arts. 74 y 76', 'L1437', b=3, f='cuando', r='Reposición: 10 días hábiles; también el tercero reconocido.', opec=BOTH),
MQ('X06b07', 'La ANLA evalúa el EIA de un proyecto vial que atraviesa la jurisdicción de la Dirección Regional Sumapaz y le pide a la CAR concepto sobre los permisos de uso de agua y ocupación de cauces. El oficio llegó hace diez días hábiles y el expediente está en espera porque la profesional encargada está en campo.',
   'Sobre el término para responder a la ANLA, usted debe tener en cuenta que',
   ('la CAR debe remitir su concepto dentro de los 20 días hábiles siguientes a la solicitud', 'Decreto 1076, art. 2.2.2.3.6.3: los conceptos de otras autoridades se allegan en 20 días hábiles.'),
   [('la CAR no tiene plazo, porque se trata de una colaboración voluntaria entre autoridades', 'Desconoce el término reglamentario.'),
    ('la CAR tiene 15 días hábiles, como en cualquier petición entre autoridades', 'Confunde con la regla general de peticiones.'),
    ('la CAR tiene 3 meses, como el pronunciamiento sobre los informes de cumplimiento', 'Plazo de otro trámite.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.6.3', 'D1076L', b=3, f='cuando', r='Concepto de otra autoridad para un EIA: 20 días hábiles.', opec=H),
MQ('X06b08', 'En una modificación de licencia, el solicitante entregó el complemento del estudio de impacto ambiental. Un evaluador nuevo exige que presente un EIA completo, como si se tratara de una licencia nueva.',
   'Frente a esta exigencia, usted debe advertir que',
   ('en la modificación se presenta el complemento del EIA con la descripción de la modificación y el ajuste del plan de manejo, no un EIA nuevo', 'Decreto 1076, art. 2.2.2.3.7.2.'),
   [('el evaluador tiene razón, porque toda modificación equivale a una licencia nueva', 'Razón falsa.'),
    ('el solicitante no debe presentar ningún estudio, porque la modificación se resuelve con la visita', 'Atajo.'),
    ('el evaluador tiene razón solo cuando la modificación implica usar un recurso natural adicional', 'Distinción inventada.')],
   'Decreto 1076 de 2015', 'art. 2.2.2.3.7.2', 'D1076L', b=3, f='quesigue', r='Modificación: complemento del EIA y ajuste del PMA.', opec=H),
]}

# ===================== Ensayos para la pestaña «Leer» =====================
ENS = [
{'id': 'E15', 'g': 'control', 't': 'Inversión forzosa del 1 %: cinco casos resueltos', 'mods': ['M20'], 'min': 10, 'md': '''
El 1 % es uno de esos temas que parecen contables y en realidad son de criterio. Las preguntas del examen rara vez piden la cifra; piden decidir si la obligación existe, quién la aprueba, sobre qué base se calcula y si una actividad propuesta cuenta o no. Este ensayo recorre cinco casos con el método V-N-C-D, desde la silla del profesional de la CAR.

## Primero, la idea completa en un párrafo

Todo proyecto que requiera licencia ambiental y tome agua directamente de una fuente natural debe invertir no menos del 1 % de su inversión total en recuperar, preservar, conservar y vigilar la cuenca que alimenta esa fuente (Ley 99 de 1993, art. 43, par. 1; Decreto 1076 de 2015, arts. 2.2.9.3.1.1 y siguientes). No es una tasa, porque no paga el agua; no es una medida de manejo, porque no corrige un impacto concreto. Es una inversión obligatoria en la cuenca, que ejecuta el propio titular y que la autoridad aprueba y vigila.

## Caso 1. «Ya pagamos tasa por uso»

**Hechos.** Una empresa de agregados pide licencia a la CAR. Lavará el material con agua de un pozo propio. Su abogado dice que no debe el 1 % porque pagará tasa por uso.

- **Verbo:** «debe advertir que…», un juicio sobre si existe la obligación.
- **Norma:** art. 2.2.9.3.1.3. Las cuatro condiciones van juntas: licencia, agua tomada directamente de fuente natural (superficial **o subterránea**), uso en cualquier etapa, para cualquier actividad.
- **Condiciones:** requiere licencia; el pozo es fuente subterránea; lava material, que es «cualquier otra actividad».
- **Decisión:** sí debe el 1 %. La tasa por uso es otro instrumento y no lo reemplaza.

**Contraste.** Si la misma empresa comprara toda el agua al acueducto municipal, por la red del prestador, no habría 1 % (par. 2). Tampoco lo generan las aguas lluvias ni las aguas residuales tratadas o reutilizadas. Pero basta una sola fuente natural, aunque sea solo para el campamento durante la construcción, para que la obligación exista.

## Caso 2. El proyecto es de la ANLA, pero la cuenca es nuestra

**Hechos.** La ANLA evalúa una hidroeléctrica en la jurisdicción de la Dirección Regional Gualivá. El solicitante radica en la CAR copia del EIA con las líneas generales del 1 % y el ámbito geográfico.

- **Norma:** art. 2.2.9.3.1.5 y su parágrafo.
- **Decisión:** la CAR **emite concepto técnico** sobre si las líneas y el ámbito son pertinentes. No aprueba nada: aprueba la ANLA, en la misma resolución que otorga la licencia. Tampoco recibe el dinero: el titular ejecuta su inversión.

**La trampa.** Dos distractores típicos: «aprobar el plan» (competencia ajena) y «archivar la copia porque la licencia no es nuestra» (inacción). La respuesta correcta está en medio: conceptuar.

## Caso 3. La línea de tiempo

Un proyecto licenciado por la CAR termina la construcción y el montaje el 15 de marzo.

| Paso | Cuándo |
|---|---|
| Líneas generales y ámbito | Con el EIA; se aprueban en la licencia |
| Planes parciales (opcional) | Durante la construcción, según lo invertido |
| Plan con la destinación específica | A más tardar el 15 de septiembre (6 meses) |
| Aprobación de la CAR | 30 días hábiles desde que lo recibe completo |
| Cambios al plan | Cuando el titular los pida; no exigen modificar la licencia |

Si el proyecto luego modifica su licencia para captar de una segunda quebrada, el 1 % vuelve a causarse, pero **solo sobre las inversiones adicionales** de esa modificación (par. 1 del art. 2.2.9.3.1.3).

## Caso 4. La base y una cuenta sencilla

**Hechos.** Una planta de lácteos liquidó el 1 % solo sobre la bocatoma y la tubería, «porque son las obras que usan agua».

- **Norma:** arts. 2.2.9.3.1.2 (lit. e), 2.2.9.3.1.6 y 2.2.9.3.1.7.
- **Decisión:** la base es la **inversión total** del proyecto en las etapas previas a la producción, no solo las obras hidráulicas. La liquidación se presenta en pesos, discriminada contablemente y certificada por contador público o revisor fiscal.

**Ejemplo con cifras supuestas.** Inversión antes de operar: $6.000 millones. El 1 % mínimo es $60 millones. Si $20 millones quedaron sin ejecutar y el IPC pasó de 100 a 118 (valores inventados para el ejemplo), el valor actualizado es 20 × 118 / 100 = $23,6 millones. Actualizar no es sancionar: es expresar el mismo valor en pesos de hoy. La fórmula está en el art. 321 de la Ley 1955 de 2019, escrito para los proyectos de la ANLA; verifique su vigencia y alcance antes de aplicarla a una licencia de la CAR.

## Caso 5. ¿Esto cuenta como 1 %?

El titular presenta su plan con cuatro propuestas. Así se revisa cada una:

1. **Reforestar la ronda que ya está en la ficha de cobertura vegetal del PMA.** No cuenta. Lo que ya es medida del plan de manejo no hace parte del 1 % (art. 2.2.9.3.1.9, par. 2). Aceptarlo sería pagar dos obligaciones con una sola acción.
2. **Construir la PTAR de un municipio de categoría 6, pero quedándose la empresa con la planta.** No así. La línea exige municipios de categorías 4, 5 o 6, **titularidad del ente territorial** y garantía de operación y mantenimiento.
3. **Comprar un predio de recarga y dejarlo a nombre de la empresa.** No. El predio puede quedar a nombre de una autoridad ambiental, de Parques Nacionales, de un ente territorial, de un territorio colectivo o de un resguardo (par. 3).
4. **Un esquema de pago por servicios ambientales con propietarios de la subzona, con metas verificables.** Sí. Es un mecanismo expreso de implementación (art. 2.2.9.3.1.10).

Además se revisa el **dónde**: primero la subzona hidrográfica del proyecto; la zona hidrográfica solo con sustento técnico. Si la subzona no tiene POMCA, una parte puede financiar su formulación, hasta el porcentaje que fije el Ministerio y siempre que la CAR asegure el resto con otras fuentes. Los estudios y diseños no pueden pasar del 10 % del valor de la actividad.

## Y si no cumple

En el seguimiento, el plan del 1 % se verifica como cualquier otra obligación de la licencia. Si el cronograma venció sin ejecución, el concepto técnico deja constancia del incumplimiento, requiere la ejecución y recomienda evaluar la apertura del sancionatorio de la Ley 1333 de 2009. Que la empresa haya hecho «otra obra buena» no sustituye lo aprobado: para cambiar el plan, debe pedirlo y obtener aprobación.

> Para recordarlo: **licencia + agua directa = 1 %** · la CAR **aprueba** lo suyo y **conceptúa** lo de la ANLA · **6 meses** y **30 días hábiles** · base **antes de producir** · **nada del PMA** · predios **nunca** del titular.

*Base de estudio: curso de licenciamiento ambiental del Ministerio de Ambiente y la ANLA (2020), módulo 5, contrastado con el texto del Decreto 1076 de 2015 modificado por los Decretos 2099 de 2016 y 075 de 2017.*
'''},
{'id': 'E16', 'g': 'control', 't': 'Del EIA al concepto técnico de seguimiento', 'mods': ['M06', 'M20'], 'min': 6, 'md': '''
Una licencia ambiental tiene dos vidas: la evaluación, que decide si el proyecto es viable, y el seguimiento, que verifica durante años que cumpla lo prometido. El profesional de recurso hídrico de la CAR participa en las dos.

## La evaluación, en una línea de tiempo

Con la solicitud completa se expide el auto de inicio. En los 20 días hábiles siguientes se revisa el EIA y se hace la visita. Si falta información, se cita una sola reunión de información adicional y el solicitante tiene un mes, prorrogable, para entregarla; si no lo hace, se archiva. Los conceptos de otras autoridades se allegan en 20 días hábiles. Con la información completa, la autoridad tiene hasta 30 días hábiles para declarar reunida la información y decidir (Decreto 1076, art. 2.2.2.3.6.3). Contra la resolución procede reposición en los 10 días hábiles siguientes a la notificación, también para los terceros intervinientes reconocidos.

Dos ideas que el examen explota:

- **Área de influencia** no es el predio: es el área donde se manifiestan los impactos significativos sobre cada medio (art. 2.2.2.3.1.1). Si la modelación muestra sedimentos 2 km aguas abajo, el área llega hasta allá.
- **Modificar no es empezar de cero:** en la modificación se presenta el complemento del EIA y el ajuste del plan de manejo (art. 2.2.2.3.7.2), no un estudio nuevo.

## El seguimiento, paso a paso

1. **Quién.** Quien otorgó la licencia hace el seguimiento. Si la otorgó la CAR, lo hace la CAR (art. 2.2.2.3.9.1).
2. **Con qué.** El acto de licencia y sus modificaciones, el plan de manejo, los permisos que lleva implícitos y los informes de cumplimiento ambiental (ICA), que el titular presenta con la periodicidad que fija la licencia.
3. **Cómo.** Revisión documental del ICA y visita. La visita confirma que lo reportado es cierto: inspección con fotografías, revisión de soportes y entrevistas con trabajadores, comunidad, autoridades locales y quejosos.
4. **Qué se busca.** Cumplimiento del plan de manejo y de los permisos; cumplimiento de los actos administrativos; tendencias de calidad del medio; efectividad de las medidas; impactos no previstos. También el plan del 1 % y las compensaciones.
5. **Resultado.** Un concepto técnico que describe el estado del proyecto, califica el cumplimiento, formula requerimientos nuevos o reiterados y, si hay incumplimientos, recomienda evaluar la apertura de una investigación. El concepto no sanciona: se acoge mediante un acto administrativo.

## Caso para practicar

Durante la visita a una cantera licenciada por la CAR, usted encuentra que una trituradora está secando un nacedero, impacto que el EIA no previó, aunque el titular cumple todas las fichas del plan de manejo. ¿Qué procede? Imponer, mediante acto motivado, medidas adicionales para prevenir, mitigar o corregir ese impacto. Es una facultad del seguimiento (art. 2.2.2.3.9.1). Esperar a que la empresa pida una modificación sería inacción, y revocar la licencia sería desproporcionado.

> Para recordarlo: **quien otorga, sigue** · **ICA + visita** · el concepto **describe, requiere y recomienda**; el acto **decide**.

*Base de estudio: curso de licenciamiento ambiental del Ministerio de Ambiente y la ANLA (2020), módulos 2 y 3. Algunas herramientas del curso (verificación preliminar del ICA, seguimiento documental espacial, reuniones de oralidad) son propias de la ANLA; confirme cuáles adopta la CAR en sus procedimientos internos.*
'''},
]

# ===================== Balance de longitud (la correcta no debe ser siempre la más larga) =====================
SHORT = {
 'X20a03': 'el proyecto está sujeto al 1 %, por el agua que toma de la quebrada durante la construcción',
 'X20a04': 'no tiene razón: líneas generales y ámbito se evalúan con el EIA y se aprueban en la licencia',
 'X20a08': 'tramitarlo, porque en la construcción caben planes parciales dentro de lo ya aprobado',
 'X20a10': 'requerir la liquidación en pesos, con desglose contable y certificada por contador o revisor fiscal',
 'X20a11': 'la base es la inversión total previa a la producción, no solo las obras hidráulicas',
 'X20a13': 'pueden agruparse si cada obligación cumple sus requisitos y se mide y reporta por separado',
 'X20a14': 'requerir el ajuste: primero va la subzona del proyecto, y la zona solo con sustento técnico',
 'X20a15': 'la formulación solo cabe hasta el tope del Ministerio, con el resto financiado por la CAR',
 'X20a17': 'el acuerdo con el IDEAM sobre equipos y ubicación, y quién financiará la operación',
 'X20a18': 'puede quedar a nombre de una autoridad ambiental, PNN, un ente territorial o un resguardo',
 'X20a20': 'dejar constancia del incumplimiento, requerir el plan y recomendar evaluar el sancionatorio',
 'X20a21': 'puede pedir que se modifique el plan, que se aprueba sin modificar la licencia',
 'X20a22': 'el pago por servicios ambientales es un mecanismo admitido para ejecutar el 1 %',
 'X06b02': 'contrastar el ICA con una visita que incluya el sitio de la queja y a los quejosos',
 'X06b04': 'describir estado e incumplimientos, formular requerimientos y recomendar evaluar la investigación',
 'X06b06': 'tramitarlo, porque el tercero reconocido puede recurrir y lo hizo dentro de los 10 días hábiles',
 'X06b08': 'en la modificación se presenta el complemento del EIA y el ajuste del PMA, no un EIA nuevo',
}
LONG = {
 'X20a02': {1: 'la obligación se mantiene, porque el agua que distribuye el acueducto también proviene en origen de una fuente natural de la cuenca'},
 'X20a16': {2: 'el municipio sea de categoría especial, 1 o 2, porque solo en esos municipios se justifica técnicamente una planta de tratamiento'},
 'X20a19': {1: 'el rubro es aceptable, porque los estudios y diseños pueden llegar hasta el 25 % del valor total de la actividad propuesta'},
 'X20a24': {1: 'se mantiene en su valor nominal, porque actualizarlo equivaldría a imponer al titular una sanción que no está prevista en la ley'},
 'X06b01': {1: 'el seguimiento de toda licencia ambiental pasa a la ANLA cuando el proyecto entra en operación, sin importar quién la otorgó'},
 'X06b03': {2: 'esperar a que el titular solicite voluntariamente la modificación de la licencia, porque solo él conoce las condiciones de la operación'},
 'X06b05': {1: 'aceptarla, porque el área de influencia coincide siempre con el área que el titular está autorizado a intervenir dentro de sus predios'},
 'X06b07': {2: 'la CAR tiene 15 días hábiles para responder, como en cualquier petición entre autoridades, contados desde que reciba el expediente'},
}
for _q in m20_qs + QS['M06']:
    if _q['id'] in SHORT: _q['o'][0]['t'] = SHORT[_q['id']]
    for _i, _t in LONG.get(_q['id'], {}).items(): _q['o'][_i]['t'] = _t
