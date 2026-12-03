# -*- coding: utf-8 -*-
"""M21 · MIPG y casos de repaso pedidos por el aspirante (3 dic 2026):
recursos (reposición, apelación, queja), insistencia, información clasificada y reservada, petición repetida,
Power BI y Excel, cloro, criterios de calidad por uso, vertimientos de ARD e isótopos."""
from _h import MQ, C, L, T, MOD, H, SAC, BOTH

FP = "https://www.funcionpublica.gov.co/eva/gestornormativo/"
def LB(id, norma, titulo, ent, url, arts, vig='', nota='', v=True):
    return {"id": id, "norma": norma, "titulo": titulo, "ent": ent, "url": url, "arts": [{"a": a, "r": r} for a, r in arts], "vig": vig, "nota": nota, "v": v}

LIB = [
 LB("D1499", "Decreto 1499 de 2017 (Decreto 1083 de 2015, Título 22 de la Parte 2 del Libro 2)", "Sistema de Gestión y Modelo Integrado de Planeación y Gestión (MIPG)", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/decreto_1499_2017.htm",
    [("Ley 1753 de 2015, art. 133", "Integró en un solo Sistema de Gestión los sistemas de Desarrollo Administrativo y de Gestión de la Calidad, articulado con el Sistema de Control Interno."),
     ("2.2.22.2.1", "Políticas de gestión y desempeño: 1 Planeación institucional; 2 Gestión presupuestal y eficiencia del gasto; 3 Talento humano; 4 Integridad; 5 Transparencia, acceso a la información y lucha contra la corrupción; 6 Fortalecimiento organizacional y simplificación de procesos; 7 Servicio al ciudadano; 8 Participación ciudadana en la gestión pública; 9 Racionalización de trámites; 10 Gestión documental; 11 Gobierno digital; 12 Seguridad digital; 13 Defensa jurídica; 14 Gestión del conocimiento y la innovación; 15 Control interno; 16 Seguimiento y evaluación del desempeño institucional; 17 Mejora normativa; 18 Gestión de la información estadística; 19 Compras y contratación pública (Decreto 742 de 2021)."),
     ("2.2.22.3.2", "MIPG es un marco de referencia para dirigir, planear, ejecutar, hacer seguimiento, evaluar y controlar la gestión de las entidades."),
     ("2.2.22.3.4", "Lo adoptan las entidades de la Rama Ejecutiva nacional y territorial. Las de régimen especial (Ley 489, art. 40, entre ellas las CAR) aplican la política de control interno de la Ley 87 de 1993 y las demás políticas en lo que les permitan sus normas."),
     ("2.2.22.3.8", "Comité Institucional de Gestión y Desempeño: orienta la implementación; aprueba y revisa las acciones al menos cada tres meses."),
     ("2.2.22.3.10", "Medición con el FURAG; Función Pública define la metodología y mide el desempeño con un índice."),
     ("2.2.23.1 y 2.2.23.2", "El control interno es transversal; se implementa con el MECI, actualizado mediante el Manual Operativo del MIPG.")],
    nota="Las siete dimensiones y las líneas de defensa están en el Manual Operativo del MIPG (Función Pública). Confirme si después de 2021 se agregó alguna política."),
 LB("L1712", "Ley 1712 de 2014", "Transparencia y acceso a la información pública", "Función Pública · Gestor Normativo",
    FP + "norma.php?i=56882",
    [("Art. 18", "Información clasificada: su divulgación puede dañar derechos de personas naturales o jurídicas (intimidad, vida, salud, seguridad; secretos comerciales, industriales y profesionales). Sin límite de tiempo, salvo consentimiento del titular."),
     ("Art. 19", "Información reservada: su divulgación puede dañar intereses públicos (defensa, seguridad pública, relaciones internacionales, investigación de delitos, debido proceso, administración de justicia, derechos de la infancia, estabilidad macroeconómica, salud pública). Par.: también las opiniones que hacen parte del proceso deliberativo de los servidores públicos."),
     ("Art. 21", "Divulgación parcial: si solo una parte está protegida, se entrega una versión pública que reserva únicamente lo indispensable."),
     ("Art. 22", "La reserva por daño a intereses públicos no puede extenderse por más de 15 años."),
     ("Art. 28", "La carga de la prueba de la excepción es de la entidad.")]),
 LB("R2115", "Resolución 2115 de 2007 (MinProtección y MAVDT)", "Calidad del agua para consumo humano: valores máximos aceptables e IRCA", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/resolucion_minproteccion_2115_2007.htm",
    [("Arts. 2-4", "Color aparente 15 UPC · turbiedad 2 UNT · conductividad hasta 1000 µS/cm · pH 6,5 a 9,0."),
     ("Art. 9", "Cloro residual libre entre 0,3 y 2,0 mg/L en cualquier punto de la red."),
     ("Art. 11", "Coliformes totales y E. coli: 0 UFC/100 cm³ por filtración por membrana."),
     ("Arts. 13 y 15", "IRCA: 0-5 sin riesgo; 5,1-14 bajo; 14,1-35 medio; 35,1-80 alto; 80,1-100 inviable sanitariamente. Si se supera una sustancia del art. 5 u 8, el IRCA es 100.")]),
 LB("R565", "Resolución 0565 de 2026 (Minambiente)", "Criterios de calidad del agua por uso (reemplazará los criterios transitorios del Decreto 1076)", "Diario Oficial 53.497 (texto publicado por terceros)",
    "https://acmineria.com.co/wp-content/uploads/2026/05/Resolucion-565-de-2026.pdf",
    [("Art. 15", "Rige un año después de su publicación (21 de mayo de 2026), es decir, hacia el 21 de mayo de 2027."),
     ("Art. 8", "Uso industrial: no se establecen criterios de calidad."),
     ("Art. 14", "Los PORH ya adoptados o en elaboración no están obligados a ajustar sus objetivos; sí los que se revisen al vencer su periodo.")],
    nota="Mientras entra a regir, siguen los criterios transitorios de los arts. 2.2.3.3.9.2 a 2.2.3.3.9.13 del Decreto 1076. Confirme el texto en el Diario Oficial.", v=False),
]

# ===================== M21 · MIPG =====================
m21_micro = [
L('M21L1', 'Qué es MIPG y a quién obliga', '''
**Origen:** la Ley 1753 de 2015 (art. 133) unió en un solo **Sistema de Gestión** los sistemas de Desarrollo Administrativo y de Gestión de la Calidad, articulado con el **Sistema de Control Interno**. El **Decreto 1499 de 2017** lo reglamentó en el Decreto 1083 de 2015 y actualizó el **Modelo Integrado de Planeación y Gestión (MIPG)**.

**Qué es:** un **marco de referencia** para dirigir, planear, ejecutar, hacer seguimiento, evaluar y controlar la gestión de las entidades, con el fin de generar resultados que atiendan las necesidades de los ciudadanos, con integridad y calidad (art. 2.2.22.3.2). **No es una certificación** ni una norma ISO.

**¿Aplica a la CAR?** Las CAR son entidades de **régimen especial** (Ley 489, art. 40). Por eso, según el art. 2.2.22.3.4:
- aplican la política de **control interno** de la Ley 87 de 1993;
- aplican las **demás políticas** en lo que les permitan sus propias normas.

En la práctica, la CAR implementa MIPG, tiene sus comités y reporta en el **FURAG**.

| Instancia | Qué hace |
|---|---|
| **Comité Institucional de Gestión y Desempeño** | Orienta la implementación; aprueba y revisa las acciones **al menos cada tres meses** (art. 2.2.22.3.8) |
| **Comité Institucional de Coordinación de Control Interno** | Máxima instancia de control interno; evalúa el sistema |
| **FURAG** | Formulario con el que Función Pública mide el desempeño; el resultado es el **Índice de Desempeño Institucional** (art. 2.2.22.3.10) |
''', rec='MIPG = marco de referencia, no certificación. CAR: control interno siempre; lo demás en lo aplicable. Comité: revisa cada 3 meses. Medición: FURAG.', trampa='Decir que la CAR está exenta por su autonomía o que MIPG es una certificación de calidad.', fuentes=['D1499']),
L('M21L2', 'Las 7 dimensiones y las 19 políticas', '''
El **Manual Operativo** organiza MIPG en **siete dimensiones**. Las políticas de gestión y desempeño (art. 2.2.22.2.1) se ubican en ellas:

| Dimensión | Políticas que la desarrollan (ejemplos) |
|---|---|
| **1. Talento humano** | Gestión estratégica del talento humano · **Integridad** (código de integridad) |
| **2. Direccionamiento estratégico y planeación** | Planeación institucional · Gestión presupuestal y eficiencia del gasto · Compras y contratación pública |
| **3. Gestión con valores para resultados** | Fortalecimiento organizacional · Gobierno digital · Seguridad digital · Defensa jurídica · Mejora normativa · **Servicio al ciudadano** · **Racionalización de trámites** · **Participación ciudadana** |
| **4. Evaluación de resultados** | Seguimiento y evaluación del desempeño institucional |
| **5. Información y comunicación** | **Gestión documental** · **Transparencia y acceso a la información** · Gestión de la información estadística |
| **6. Gestión del conocimiento y la innovación** | Gestión del conocimiento y la innovación |
| **7. Control interno** | Control interno (MECI) |

**Las 19 políticas:**
1. Planeación institucional
2. Gestión presupuestal y eficiencia del gasto público
3. Talento humano
4. Integridad
5. Transparencia, acceso a la información y lucha contra la corrupción
6. Fortalecimiento organizacional y simplificación de procesos
7. Servicio al ciudadano
8. Participación ciudadana en la gestión pública
9. Racionalización de trámites
10. Gestión documental
11. Gobierno digital
12. Seguridad digital
13. Defensa jurídica
14. Gestión del conocimiento y la innovación
15. Control interno
16. Seguimiento y evaluación del desempeño institucional
17. Mejora normativa
18. Gestión de la información estadística
19. Compras y contratación pública (Decreto 742 de 2021)

**Cómo se pregunta:** te describen una tarea de la CAR y debes decir a qué política o dimensión pertenece. Por ejemplo:
- **Tablas de retención documental:** gestión documental.
- **Quitar un requisito a la concesión:** racionalización de trámites.
- **Código de integridad:** talento humano.
''', rec='7 dimensiones; 19 políticas. Integridad va en Talento humano. Documental y transparencia, en Información y comunicación.', trampa='Confundir gestión documental con gobierno digital, o racionalización de trámites con servicio al ciudadano.', fuentes=['D1499'], tipo='mixto'),
L('M21L3', 'Control interno y líneas de defensa', '''
**Control interno** es transversal y se implementa con el **MECI**, actualizado por el Manual Operativo del MIPG (arts. 2.2.23.1 y 2.2.23.2). Su lógica son las **líneas de defensa**:

| Línea | Quién | Qué hace |
|---|---|---|
| **Estratégica** | Alta dirección y Comité Institucional de Coordinación de Control Interno | Define el marco: política de riesgos, apetito de riesgo |
| **Primera** | Líderes de proceso y sus equipos (por ejemplo, el profesional que evalúa concesiones) | Diseña y ejecuta los **controles** del día a día; identifica sus riesgos |
| **Segunda** | Planeación, coordinadores de sistemas de gestión, supervisores | **Monitorea** riesgos y controles; asesora a la primera línea |
| **Tercera** | Oficina de Control Interno | **Evaluación independiente**: auditoría y aseguramiento |

**Riesgos:** el mapa de riesgos incluye los de **gestión**, los de **corrupción** y los de **seguridad digital** (Guía de administración del riesgo de Función Pública). Los de corrupción hacen parte del **Plan Anticorrupción y de Atención al Ciudadano** (Ley 1474, art. 73), que se integra al plan de acción (Decreto 612 de 2018).

**Ejemplo CAR:** riesgo de corrupción «agilizar una concesión a cambio de una dádiva». El control de la primera línea es el **reparto por orden de radicación con trazabilidad**. La segunda línea monitorea los tiempos. La tercera audita una muestra de expedientes.

> La Oficina de Control Interno **no diseña ni ejecuta** los controles de los procesos: si lo hiciera, perdería la independencia para evaluarlos.
''', rec='1.ª línea ejecuta controles; 2.ª monitorea; 3.ª (OCI) evalúa independientemente.', trampa='Pedirle a la Oficina de Control Interno que diseñe o firme los controles de un proceso.', fuentes=['D1499', 'L1474'], tipo='mixto'),
]
m21_mapa = T('MIPG', T('!Base', 'Ley 1753, art. 133', 'Decreto 1499 de 2017', 'Decreto 1083, Título 22'), T('Estructura', '7 dimensiones', '19 políticas', 'Manual Operativo'), T('Instancias', 'Comité de Gestión y Desempeño (cada 3 meses)', 'Comité de Control Interno', 'FURAG e Índice de Desempeño'), T('!Control interno', 'MECI', 'Líneas de defensa', 'Mapa de riesgos'))
m21_audio = {'t': 'MIPG en cinco minutos', 'txt': '''El Modelo Integrado de Planeación y Gestión es un marco de referencia para dirigir, planear, ejecutar, hacer seguimiento, evaluar y controlar la gestión de una entidad pública. No es una certificación: es la forma ordenada en que el Estado quiere que se gestione. Nació cuando la Ley 1753 de 2015 unió en un solo sistema de gestión los antiguos sistemas de desarrollo administrativo y de calidad, y lo articuló con el control interno; el Decreto 1499 de 2017 lo reglamentó.
Se organiza en siete dimensiones: talento humano; direccionamiento estratégico y planeación; gestión con valores para resultados; evaluación de resultados; información y comunicación; gestión del conocimiento y la innovación; y control interno. Dentro de ellas operan diecinueve políticas, desde planeación institucional hasta compras y contratación pública, la última que se agregó, en 2021.
Las corporaciones autónomas regionales tienen régimen especial: aplican siempre la política de control interno y las demás en lo que les permitan sus normas. En la práctica implementan el modelo y reportan en el FURAG, con el que Función Pública calcula el índice de desempeño institucional. El comité institucional de gestión y desempeño revisa las acciones al menos cada tres meses.
El control interno funciona con líneas de defensa: la primera son los líderes de proceso, que ejecutan los controles; la segunda, planeación y los coordinadores, que monitorean; la tercera, la oficina de control interno, que evalúa de forma independiente.'''}

m21_qs = [
MQ('X21a01', 'En una reunión de la Dirección Regional, un contratista afirma que el MIPG es una certificación de calidad que la CAR obtiene cuando un ente externo audita sus procesos, como una norma ISO, y que por eso solo le interesa a la oficina de planeación.',
   'Frente a esa afirmación, el profesional debe aclarar que el MIPG',
   ('es un marco de referencia para dirigir, planear, ejecutar, evaluar y controlar la gestión de toda la entidad', 'Decreto 1083, art. 2.2.22.3.2 (Decreto 1499 de 2017).'),
   [('es una certificación voluntaria que otorga Función Pública a las entidades que aprueban su auditoría anual', 'Confunde el modelo con una certificación.'),
    ('es un sistema exclusivo de la oficina de planeación para formular el plan de acción cuatrienal de la corporación', 'Reduce el modelo a una dependencia.'),
    ('es la norma técnica de calidad que reemplazó a la ISO 9001 en las entidades públicas desde la Ley 872 de 2003', 'Mezcla normas: la Ley 872 creó el sistema de calidad que luego se integró.')],
   'Decreto 1083 de 2015', 'art. 2.2.22.3.2', 'D1499', b=2, f='comprension', r='MIPG: marco de referencia, no certificación.', opec=BOTH),
MQ('X21a02', 'Un abogado de la CAR sostiene que, por la autonomía constitucional de las corporaciones, la entidad no está sujeta a ninguna parte del Decreto 1499 de 2017 y que implementar el MIPG es una decisión voluntaria del director general.',
   'Frente a esa posición, debe tenerse en cuenta que la CAR',
   ('como entidad de régimen especial, aplica la política de control interno de la Ley 87 y las demás políticas en lo que le sean aplicables', 'Decreto 1083, art. 2.2.22.3.4; Ley 489, art. 40.'),
   [('está exenta de todo el modelo, porque su autonomía impide que el Gobierno le imponga sistemas de gestión', 'Exagera la autonomía.'),
    ('debe aplicar el modelo exactamente igual que un ministerio, sin ninguna diferencia por su naturaleza jurídica', 'Desconoce el régimen especial.'),
    ('solo aplica el modelo si su Consejo Directivo lo adopta mediante acuerdo para cada una de las políticas', 'Requisito inventado.')],
   'Decreto 1083 de 2015', 'art. 2.2.22.3.4', 'D1499', b=4, f='quien', r='CAR: control interno siempre; lo demás en lo aplicable.', opec=BOTH),
MQ('X21a03', 'El secretario general de la CAR propone reunir el Comité Institucional de Gestión y Desempeño una sola vez al año, en diciembre, para revisar de una vez todas las acciones del MIPG y ahorrar tiempo de los directivos.',
   'Frente a la propuesta, usted debe advertir que el comité',
   ('debe aprobar y revisar las acciones y estrategias del modelo al menos cada tres meses', 'Decreto 1083, art. 2.2.22.3.8.'),
   [('puede reunirse una vez al año, porque la periodicidad la define libremente cada entidad en su reglamento', 'Desconoce la periodicidad mínima.'),
    ('debe reunirse cada mes, porque así lo exige el FURAG para validar el reporte de cada política', 'Periodicidad inventada.'),
    ('no necesita reunirse, porque la Oficina de Control Interno revisa las acciones en su auditoría anual', 'Confunde instancias.')],
   'Decreto 1083 de 2015', 'art. 2.2.22.3.8', 'D1499', b=3, f='cuando', r='Comité de Gestión y Desempeño: revisión cada 3 meses.', opec=BOTH),
MQ('X21a04', 'Un ciudadano pregunta en el SAC cómo puede saber si la CAR ha mejorado en la implementación del MIPG frente a otras corporaciones. El funcionario no sabe dónde se mide ese avance.',
   'Para orientarlo, el servidor debe explicar que el avance se mide',
   ('con el FURAG, a partir del cual Función Pública calcula el índice de desempeño institucional de cada entidad', 'Decreto 1083, art. 2.2.22.3.10.'),
   [('con la auditoría financiera de la Contraloría, que califica de uno a cinco la gestión de cada corporación', 'Otro instrumento con otro objeto.'),
    ('con la encuesta de satisfacción del SAC, que es el único indicador oficial del desempeño de la entidad', 'Reduce la medición.'),
    ('con el informe de gestión que el director presenta al Consejo Directivo, sin comparación con otras entidades', 'No es la medición del modelo.')],
   'Decreto 1083 de 2015', 'art. 2.2.22.3.10', 'D1499', b=2, f='quien', r='Medición del MIPG: FURAG e índice de desempeño.', opec=SAC),
MQ('X21a05', 'La Dirección Regional Sumapaz actualiza sus tablas de retención documental, organiza los expedientes de concesiones según la serie y prepara la transferencia al archivo central. Su jefe le pide indicar a qué política del MIPG corresponde esta tarea en el informe de gestión.',
   'Esta tarea corresponde a la política de',
   ('gestión documental, dentro de la dimensión de información y comunicación', 'Decreto 1083, art. 2.2.22.2.1, num. 10; Manual Operativo del MIPG.'),
   [('gobierno digital, porque los expedientes deberán digitalizarse en algún momento del proceso', 'Confunde soporte con gestión del archivo.'),
    ('transparencia y acceso a la información, porque los expedientes son información pública de la entidad', 'Relacionada, pero no es la política de la tarea.'),
    ('racionalización de trámites, porque organizar el archivo agiliza la atención de las solicitudes', 'Confunde efecto con política.')],
   'Decreto 1083 de 2015', 'art. 2.2.22.2.1', 'D1499', b=2, f='quien', r='TRD y transferencias = gestión documental.', opec=BOTH),
MQ('X21a06', 'Al revisar el trámite de concesión de aguas, usted propone dejar de exigir al usuario el certificado de existencia y representación legal, porque la CAR puede consultarlo directamente en línea, y reducir de dos a una las visitas previas cuando el caudal es pequeño.',
   'Su propuesta se enmarca en la política de',
   ('racionalización de trámites, porque simplifica requisitos y pasos para el usuario', 'Decreto 1083, art. 2.2.22.2.1, num. 9; Decreto Ley 19 de 2012.'),
   [('servicio al ciudadano, porque mejora la experiencia del usuario en la ventanilla de atención presencial', 'Relacionada, pero la tarea es simplificar el trámite.'),
    ('mejora normativa, porque cambiar los requisitos del trámite exige modificar el Decreto 1076 de 2015', 'La propuesta no cambia la norma.'),
    ('gestión presupuestal, porque reducir las visitas disminuye el gasto de transporte de la corporación', 'Efecto secundario.')],
   'Decreto 1083 de 2015', 'art. 2.2.22.2.1', 'D1499', b=3, f='quien', r='Quitar requisitos o pasos = racionalización de trámites.', opec=BOTH),
MQ('X21a07', 'La CAR lanza una campaña para apropiar su código de integridad entre servidores y contratistas, con talleres sobre conflictos de interés en las visitas de control. Usted debe ubicar la acción en el MIPG.',
   'Esta acción pertenece a la dimensión de',
   ('talento humano, a través de la política de integridad', 'Manual Operativo del MIPG; Decreto 1083, art. 2.2.22.2.1, num. 4.'),
   [('control interno, porque los conflictos de interés son un riesgo que evalúa la Oficina de Control Interno', 'Relacionada, pero la política de integridad está en talento humano.'),
    ('información y comunicación, porque la campaña se difunde por los canales internos de la entidad', 'Confunde el medio con el objeto.'),
    ('gestión con valores para resultados, porque las visitas de control son parte de la operación misional', 'No es la dimensión de la política de integridad.')],
   'Manual Operativo del MIPG', '', 'D1499', b=3, f='quien', r='Integridad = dimensión de talento humano.', opec=BOTH),
MQ('X21a08', 'El jefe de la oficina de planeación de la CAR revisa cada trimestre los indicadores de riesgo del proceso de concesiones, alerta a los líderes cuando un control no funciona y los asesora para ajustarlo.',
   'En el esquema de líneas de defensa, esa oficina actúa como',
   ('segunda línea, porque monitorea los riesgos y controles y asesora a los responsables', 'Manual Operativo del MIPG, dimensión 7.'),
   [('primera línea, porque los indicadores de riesgo son parte de la operación diaria del proceso de concesiones', 'La primera línea ejecuta los controles.'),
    ('tercera línea, porque cualquier revisión periódica de riesgos es una auditoría interna de la entidad', 'La tercera es la Oficina de Control Interno.'),
    ('línea estratégica, porque planeación define por sí sola la política de administración del riesgo de la CAR', 'La define la alta dirección.')],
   'Manual Operativo del MIPG', '', 'D1499', b=3, f='quien', r='Planeación que monitorea = 2.ª línea.', opec=BOTH),
MQ('X21a09', 'El líder del proceso de permisos le pide a la jefe de la Oficina de Control Interno que redacte y firme los controles del nuevo procedimiento de vertimientos, «para que queden bien hechos desde el principio».',
   'Ante esta solicitud, lo adecuado es que',
   ('el líder del proceso diseñe y ejecute los controles, y la Oficina de Control Interno los evalúe después con independencia', 'Líneas de defensa del MIPG: la OCI es la tercera línea.'),
   [('la Oficina de Control Interno los diseñe, porque es la dependencia que más conoce el sistema de control', 'Afecta su independencia.'),
    ('la Oficina de Control Interno los firme como coautora, para garantizar que pasen la siguiente auditoría', 'Conflicto de interés.'),
    ('el procedimiento se apruebe sin controles hasta que la Oficina de Control Interno haga su primera auditoría', 'Inacción.')],
   'Manual Operativo del MIPG', '', 'D1499', b=4, f='quien', r='La OCI evalúa; no diseña los controles del proceso.', opec=BOTH),
MQ('X21a10', 'En un taller de riesgos, los profesionales de concesiones identifican que un usuario podría ofrecer dinero para que su solicitud se evalúe antes que las radicadas previamente. El facilitador pregunta dónde debe quedar ese riesgo.',
   'Ese riesgo debe identificarse',
   ('como riesgo de corrupción en el mapa del Plan Anticorrupción y de Atención al Ciudadano, con sus controles', 'Ley 1474, art. 73; Decreto 612 de 2018 (integración al plan de acción).'),
   [('solo como riesgo de gestión del proceso, porque el retraso en la evaluación afecta los indicadores de oportunidad', 'Lo minimiza.'),
    ('únicamente en la denuncia penal que se presente si el ofrecimiento llega a ocurrir efectivamente', 'Reactivo: el riesgo se gestiona antes.'),
    ('en el mapa de riesgos de seguridad digital, porque las solicitudes se radican en una plataforma electrónica', 'Categoría equivocada.')],
   'Ley 1474 de 2011', 'art. 73', 'L1474', b=3, f='mejor', r='Dádiva por agilizar = riesgo de corrupción en el PAAC.', opec=BOTH),
MQ('X21a11', 'El único modelador hidrológico de la Dirección Regional se pensiona en tres meses. Sus modelos de oferta hídrica, usados para otorgar concesiones, están solo en su computador y no hay manuales.',
   'Para enfrentar esta situación, la acción más adecuada es',
   ('documentar y transferir ese conocimiento con manuales, repositorios y acompañamiento a otros profesionales antes de su retiro', 'Política de gestión del conocimiento y la innovación (dimensión 6 del MIPG).'),
   [('pedirle que deje una copia de los archivos en una memoria USB guardada en la oficina del director regional', 'Atajo.'),
    ('contratar a una firma externa, cuando sea necesario, para volver a construir los modelos desde cero', 'Inacción.'),
    ('suspender el otorgamiento de concesiones hasta que llegue un reemplazo con la misma experiencia', 'Afecta el servicio.')],
   'Manual Operativo del MIPG', '', 'D1499', b=3, f='mejor', r='Conocimiento que se va: documentar y transferir.', opec=H),
MQ('X21a12', 'Para coordinar una visita, un técnico de la CAR comparte por un grupo de WhatsApp personal un archivo con nombres, cédulas, teléfonos y direcciones de 300 usuarios de concesiones de la regional.',
   'Frente a esta práctica, el profesional debe señalar que',
   ('expone datos personales y debe usarse un canal institucional con control de acceso, según las políticas de seguridad digital y de protección de datos', 'Decreto 1083, art. 2.2.22.2.1, num. 12; Ley 1581 de 2012.'),
   [('es válida si el grupo de WhatsApp solo tiene funcionarios y contratistas de la misma dirección regional', 'Sigue sin control institucional.'),
    ('es válida porque los datos de los usuarios de concesiones son información pública según la Ley 1712', 'Confunde información pública con datos personales.'),
    ('es un asunto del área de sistemas, que debe bloquear WhatsApp en todos los teléfonos de la entidad', 'Desplaza la responsabilidad.')],
   'Ley 1581 de 2012', '', 'D1499', b=3, f='mejor', r='Datos personales: canales institucionales, no chats personales.', opec=BOTH),
MQ('X21a13', 'Un ciudadano llama al SAC molesto porque no encuentra en la página web de la CAR el plan de acción vigente ni el directorio de servidores, y le dicen que debe presentar un derecho de petición para obtenerlos.',
   'Frente a esta situación, lo que corresponde es',
   ('reconocer que esa información debe estar publicada de forma proactiva y gestionar su publicación, además de entregársela', 'Ley 1712, arts. 9 a 11 (transparencia activa); política de transparencia del MIPG.'),
   [('exigirle el derecho de petición, porque toda información pública se entrega solo cuando alguien la solicita', 'Desconoce la transparencia activa.'),
    ('remitirlo a la Procuraduría, que es la entidad encargada de publicar la información de las corporaciones', 'Competencia ajena.'),
    ('decirle que el plan de acción es reservado hasta que lo apruebe la Contraloría al cierre de la vigencia', 'Reserva inventada.')],
   'Ley 1712 de 2014', 'arts. 9 a 11', 'L1712', b=3, f='mejor', r='Plan de acción y directorio: publicación proactiva.', opec=SAC),
]
m21_cards = [
C('¿Qué es el MIPG?', 'Un marco de referencia para dirigir, planear, ejecutar, evaluar y controlar la gestión.', 'Decreto 1083, art. 2.2.22.3.2'),
C('Norma que creó el Sistema de Gestión.', 'Ley 1753 de 2015, art. 133; reglamentado por el Decreto 1499 de 2017.', 'Decreto 1499 de 2017'),
C('¿Cómo aplica el MIPG a la CAR?', 'Control interno siempre; las demás políticas en lo aplicable (régimen especial).', 'Decreto 1083, art. 2.2.22.3.4'),
C('¿Cuántas dimensiones y políticas tiene el MIPG?', '7 dimensiones; 19 políticas.', 'Manual Operativo; art. 2.2.22.2.1'),
C('Última política agregada.', 'Compras y contratación pública (Decreto 742 de 2021).', 'Decreto 742 de 2021'),
C('Periodicidad del Comité de Gestión y Desempeño.', 'Revisa las acciones al menos cada 3 meses.', 'Decreto 1083, art. 2.2.22.3.8'),
C('¿Con qué se mide el MIPG?', 'FURAG → Índice de Desempeño Institucional.', 'Decreto 1083, art. 2.2.22.3.10'),
C('Integridad, ¿en qué dimensión?', 'Talento humano.', 'Manual Operativo del MIPG'),
C('Gestión documental y transparencia, ¿en qué dimensión?', 'Información y comunicación.', 'Manual Operativo del MIPG'),
C('Tercera línea de defensa.', 'Oficina de Control Interno: evaluación independiente.', 'Manual Operativo del MIPG'),
C('Primera línea de defensa.', 'Líderes de proceso: diseñan y ejecutan los controles.', 'Manual Operativo del MIPG'),
C('Riesgo de soborno en un trámite.', 'Riesgo de corrupción en el mapa del PAAC.', 'Ley 1474, art. 73'),
]
M21 = MOD('M21', '21', 'MIPG: Modelo Integrado de Planeación y Gestión', 'Dimensiones, políticas, comités, FURAG, control interno y líneas de defensa.', '#E3F2D9', 'mixto', ['T'],
          {'250015': [5], '250013': [9]}, 'Transversal: conocimiento de gestión pública evaluado en las pruebas generales de la CNSC; el aspirante pidió incluirlo (3 dic 2026).', 2,
          m21_micro, m21_mapa, m21_audio, m21_qs, m21_cards)
MODS = [M21]

# ===================== Casos de repaso en módulos existentes =====================
QS = {
'M19': [
MQ('X19c01', 'Un subdirector de la CAR rechazó por extemporáneo el recurso de apelación que un usuario presentó contra una decisión de su dependencia. El usuario considera que lo presentó a tiempo y pregunta qué puede hacer.',
   'Para controvertir ese rechazo, el usuario puede',
   ('interponer recurso de queja ante el superior de quien rechazó la apelación, dentro de los cinco días siguientes a la notificación', 'CPACA, art. 74, num. 3.'),
   [('interponer un nuevo recurso de apelación ante el mismo subdirector, dentro de los diez días siguientes', 'Repite el recurso rechazado.'),
    ('presentar un recurso de reposición contra el rechazo, ante el Consejo Directivo de la corporación', 'Recurso y autoridad equivocados.'),
    ('acudir directamente al recurso de insistencia ante el tribunal administrativo de Cundinamarca', 'La insistencia es para reserva de información.')],
   'Ley 1437 de 2011', 'art. 74, num. 3', 'L1437', b=3, f='quien', r='Rechazan la apelación → queja, ante el superior, en 5 días.', opec=BOTH),
MQ('X19c02', 'El director general de la CAR firmó la resolución que negó un permiso de vertimiento. El abogado del solicitante quiere apelarla ante el Ministerio de Ambiente o ante el Consejo Directivo.',
   'Frente a esa decisión, procede únicamente',
   ('el recurso de reposición, porque no hay apelación contra las decisiones del representante legal de una entidad descentralizada', 'CPACA, art. 74.'),
   [('el recurso de apelación ante el Ministerio de Ambiente, como cabeza del Sistema Nacional Ambiental', 'No hay superior jerárquico para apelar.'),
    ('el recurso de apelación ante el Consejo Directivo, que es el máximo órgano de dirección de la CAR', 'El Consejo no resuelve recursos de esta clase.'),
    ('el recurso de queja ante la Procuraduría Delegada para Asuntos Ambientales y Agrarios', 'Recurso y autoridad equivocados.')],
   'Ley 1437 de 2011', 'art. 74', 'L1437', b=4, f='quien', r='Decisión del director general: solo reposición.', opec=BOTH),
MQ('X19c03', 'Una resolución de una dirección regional que impuso una obligación a un usuario se notificó personalmente el 2 de mayo. El usuario radica su recurso de reposición el día hábil número doce.',
   'Frente a ese recurso, la CAR debe',
   ('rechazarlo por extemporáneo, porque los recursos se interponen dentro de los diez días hábiles siguientes a la notificación', 'CPACA, arts. 76 y 78.'),
   [('tramitarlo, porque el término para la reposición es de quince días hábiles, como el de las peticiones', 'Confunde términos.'),
    ('tramitarlo como apelación, porque el plazo para apelar es mayor que el de la reposición', 'Ambos tienen el mismo término.'),
    ('tramitarlo, porque la extemporaneidad solo se declara si la contraparte la alega expresamente', 'Razón falsa.')],
   'Ley 1437 de 2011', 'art. 76', 'L1437', b=3, f='cuando', r='Reposición y apelación: 10 días hábiles.', opec=BOTH),
],
'M10': [
MQ('X10c01', 'La CAR negó, invocando reserva legal con su fundamento, la entrega de un documento solicitado por un ciudadano. Siete días hábiles después de la notificación, el ciudadano radica un escrito sustentado en el que insiste en obtenerlo.',
   'Ante este escrito, la CAR debe',
   ('enviar la documentación al tribunal o juez administrativo competente, dentro de los diez días siguientes, para que decida en única instancia', 'Ley 1755, art. 26.'),
   [('resolverlo ella misma como recurso de reposición, porque la insistencia se dirige contra su propia decisión', 'Desconoce el trámite judicial.'),
    ('rechazarlo, porque la insistencia solo procede en la misma diligencia de notificación', 'Desconoce el término de 10 días.'),
    ('remitirlo a la Procuraduría para que decida si la información está sujeta o no a reserva', 'Autoridad equivocada.')],
   'Ley 1755 de 2015', 'art. 26', 'L1755', b=3, f='quesigue', r='Insistencia: 10 días para presentarla; el juez o tribunal decide.', opec=BOTH),
MQ('X10c02', 'Un periodista pide la base de datos de concesiones de aguas de la regional, con titular, fuente, caudal, uso, número de cédula, teléfono y dirección de residencia de cada usuario persona natural.',
   'Para responder, lo adecuado es',
   ('entregar la información de las concesiones en versión pública, omitiendo cédulas, teléfonos y direcciones con la motivación de la clasificación', 'Ley 1712, arts. 18 y 21; Ley 1581 de 2012.'),
   [('negar toda la base, porque al contener datos personales queda completamente reservada', 'Desconoce la divulgación parcial.'),
    ('entregar la base completa, porque los datos de quienes usan recursos públicos son totalmente públicos', 'Desconoce la información clasificada.'),
    ('pedirle al periodista que obtenga autorización escrita de cada uno de los usuarios antes de responder', 'Traslada la carga.')],
   'Ley 1712 de 2014', 'arts. 18 y 21', 'L1712', b=4, f='mejor', r='Datos personales: versión pública, no negar todo.', opec=BOTH),
MQ('X10c03', 'En 2026 un ciudadano pide un informe que la CAR declaró reservado en 2009 por razones de seguridad pública. El funcionario propone negarlo con la misma motivación de entonces.',
   'Antes de responder, el funcionario debe tener en cuenta que',
   ('la reserva por daño a intereses públicos no puede extenderse más de quince años, por lo que debe verificar si ya venció', 'Ley 1712, art. 22.'),
   [('la reserva declarada en su momento se mantiene indefinidamente mientras no se revoque de forma expresa', 'Desconoce el límite temporal.'),
    ('la reserva vence a los cinco años, por lo que debe entregarlo sin más análisis', 'Plazo inventado.'),
    ('la reserva solo puede levantarla el juez administrativo mediante el recurso de insistencia', 'Confunde trámites.')],
   'Ley 1712 de 2014', 'art. 22', 'L1712', b=3, f='cuando', r='Reserva por interés público: máximo 15 años.', opec=BOTH),
MQ('X10c04', 'Una empresa competidora pide copia completa del expediente del permiso de vertimiento de una curtiembre, incluido el anexo que describe la formulación química de su proceso de curtido, marcado por la curtiembre como secreto industrial.',
   'Para responder, la CAR debe',
   ('entregar el expediente y negar de forma motivada solo el anexo protegido por secreto industrial', 'Ley 1755, art. 24; Ley 1712, arts. 18 y 21.'),
   [('negar todo el expediente, porque al contener un secreto industrial queda reservado en su integridad', 'Desconoce la divulgación parcial.'),
    ('entregar también el anexo, porque toda información ambiental es pública sin excepción', 'Desconoce la excepción.'),
    ('negar el expediente hasta que el permiso termine su vigencia y se archive el trámite', 'Reserva inventada.')],
   'Ley 1755 de 2015', 'art. 24', 'L1755', b=4, f='mejor', r='Secreto industrial: se reserva solo esa parte.', opec=BOTH),
MQ('X10c05', 'Un usuario pide copia del borrador del concepto técnico que el equipo está discutiendo sobre su solicitud de concesión, antes de que se expida la resolución, para «adelantarse» a lo que se va a decidir.',
   'Frente a esa solicitud, la CAR puede',
   ('negar motivadamente el borrador mientras hace parte del proceso deliberativo de los servidores, y entregar el concepto una vez se adopte la decisión', 'Ley 1712, art. 19, par.'),
   [('entregar el borrador de inmediato, porque cualquier documento de un expediente es público desde que se crea', 'Desconoce la excepción del proceso deliberativo.'),
    ('negar para siempre el concepto técnico, porque los documentos internos nunca son públicos', 'Exagera la excepción.'),
    ('suspender el trámite de la concesión hasta que el usuario retire su solicitud de información', 'Represalia improcedente.')],
   'Ley 1712 de 2014', 'art. 19, par.', 'L1712', b=4, f='mejor', r='Borradores en deliberación: reserva temporal; la decisión es pública.', opec=BOTH),
MQ('X10c06', 'El 3 de marzo un ciudadano radicó una petición de interés particular sobre el estado de una queja por tala. El 12 de marzo, sin haber recibido respuesta y antes de vencer el término, radica otra petición igual y pregunta además cómo va su trámite.',
   'Frente a la segunda petición, el servidor debe',
   ('acumularla al trámite de la primera, informar el estado y responder de fondo ambas dentro del término que vence primero', 'Ley 1755, arts. 14 y 19; CPACA, art. 36. No es reiterativa porque la primera no se ha resuelto.'),
   [('archivarla como reiterativa, porque el ciudadano ya había presentado una petición con el mismo objeto', 'El art. 19 aplica a peticiones ya resueltas.'),
    ('responder solo la segunda y archivar la primera, porque la nueva reemplaza a la anterior', 'Deja sin trámite la primera.'),
    ('esperar a que venza el término de la segunda para responder ambas en una sola comunicación', 'Deja vencer la primera.')],
   'Ley 1755 de 2015', 'arts. 14 y 19', 'L1755', b=4, f='quesigue', r='Repetida antes de responder: se acumula y se responde a tiempo.', opec=SAC),
MQ('X10c07', 'En abril la CAR respondió de fondo una petición sobre los requisitos de una concesión. En junio el mismo ciudadano radica una petición idéntica, sin aportar ningún hecho ni documento nuevo.',
   'Frente a esta nueva petición, la CAR puede',
   ('remitirse a la respuesta anterior, informándolo al peticionario dentro del término', 'Ley 1755, art. 19.'),
   [('archivarla sin responder, porque las peticiones reiterativas no generan la obligación de contestar', 'Debe comunicarse la remisión.'),
    ('tramitarla como si fuera nueva, con visita y concepto técnico, para no vulnerar el derecho de petición', 'Desgaste innecesario: la ley permite remitirse.'),
    ('rechazarla por abuso del derecho e imponer una sanción al peticionario', 'Sanción inventada.')],
   'Ley 1755 de 2015', 'art. 19', 'L1755', b=3, f='contrastado', r='Reiterativa ya resuelta: se remite a la respuesta anterior.', opec=SAC),
],
'M12': [
MQ('X12c01', 'En un tablero de Power BI de concesiones, la tabla Usuarios tiene varias filas con el mismo NIT porque cada sede de una empresa quedó como fila aparte. Al relacionarla con la tabla Concesiones por NIT, Power BI propone una relación de varios a varios y los totales por usuario salen duplicados.',
   'Para corregir el modelo, lo más adecuado es',
   ('depurar la tabla Usuarios para que el NIT sea único y relacionarla uno a varios con Concesiones', 'Modelo en estrella: dimensión con clave única y relación 1:* hacia la tabla de hechos.'),
   [('aceptar la relación de varios a varios y dividir los totales entre el número de sedes de cada usuario', 'Parche que oculta el error del modelo.'),
    ('activar el filtro cruzado en ambas direcciones para que los totales se calculen correctamente', 'No corrige la clave duplicada y crea ambigüedad.'),
    ('unir las dos tablas en una sola tabla plana con todas las columnas de usuarios y concesiones', 'Pierde las ventajas del modelo en estrella.')],
   'Power BI · modelado', '', '', b=4, f='mejor', r='Dimensión con clave única → relación uno a varios.', opec=BOTH),
MQ('X12c02', 'Usted necesita una tarjeta que muestre cuántas PQRSD están vencidas, que responda a los filtros de regional y mes. La tabla PQRSD tiene la columna Estado con los valores «En término», «Respondida» y «Vencida».',
   'La medida DAX más adecuada es',
   ('Vencidas = CALCULATE(COUNTROWS(PQRSD), PQRSD[Estado] = "Vencida")', 'CALCULATE cambia el contexto de filtro; la medida responde a los filtros del informe.'),
   [('una columna calculada Vencidas = IF(PQRSD[Estado] = "Vencida", 1, 0) mostrada sin agregación', 'Una columna sin agregar no da el total filtrado.'),
    ('Vencidas = COUNTROWS(PQRSD), con un filtro manual en el visual que se cambia cada vez que se consulte', 'Funciona, pero depende de filtros manuales.'),
    ('Vencidas = SUM(PQRSD[Estado]), porque la suma de la columna cuenta los registros con texto', 'No se suma texto.')],
   'Power BI · DAX', '', '', b=4, f='mejor', r='Contar con condición = CALCULATE + COUNTROWS.', opec=BOTH),
MQ('X12c03', 'Al crear una medida de caudal acumulado en el año con TOTALYTD, los resultados salen en blanco. El modelo usa la columna de fecha de la tabla Concesiones, que solo tiene las fechas en las que hubo resoluciones.',
   'Para que la medida funcione, lo adecuado es',
   ('crear una tabla calendario continua, marcarla como tabla de fechas y relacionarla con la fecha de Concesiones', 'Las funciones de inteligencia de tiempo requieren una tabla de fechas completa.'),
   [('reemplazar TOTALYTD por SUM, porque las funciones de tiempo no funcionan con datos ambientales', 'Pierde el acumulado.'),
    ('rellenar manualmente en Excel las fechas faltantes con caudales en cero antes de cargarlas', 'Altera los datos de origen.'),
    ('cambiar el tipo de dato de la fecha a texto para que Power BI la reconozca como categoría', 'Empeora el modelo.')],
   'Power BI · DAX', '', '', b=4, f='quesigue', r='Inteligencia de tiempo → tabla calendario marcada.', opec=BOTH),
MQ('X12c04', 'En una hoja de Excel de control de PQRSD, la columna B tiene la fecha de radicación y el rango Festivos lista los festivos del año. Usted debe calcular en la columna C la fecha de vencimiento de peticiones de interés particular.',
   'La fórmula más adecuada para la celda C2 es',
   ('=DIA.LAB(B2; 15; Festivos)', 'DIA.LAB suma días hábiles excluyendo fines de semana y festivos (Ley 1755, art. 14: 15 días hábiles).'),
   [('=B2+15, porque el término se cuenta en días calendario desde la radicación', 'Cuenta días calendario.'),
    ('=DIAS.LAB(B2; 15; Festivos), porque calcula cuántos días hábiles faltan para el vencimiento', 'DIAS.LAB cuenta días entre dos fechas; no devuelve una fecha.'),
    ('=FECHA.MES(B2; 0,5), porque quince días equivalen a medio mes de calendario', 'Error de concepto y de función.')],
   'Excel', '', '', b=3, f='mejor', r='Vencimiento en hábiles: DIA.LAB(fecha; días; festivos).', opec=BOTH),
MQ('X12c05', 'En Excel tiene una tabla de concesiones con las columnas Municipio, Uso y Caudal_Ls. Debe obtener el caudal total otorgado para uso doméstico en Guatavita.',
   'La fórmula más adecuada es',
   ('=SUMAR.SI.CONJUNTO(Caudal_Ls; Municipio; "Guatavita"; Uso; "Doméstico")', 'Suma con varios criterios.'),
   [('=SUMAR.SI(Caudal_Ls; "Guatavita"; "Doméstico"), porque SUMAR.SI admite dos criterios seguidos', 'SUMAR.SI tiene un solo criterio y otro orden de argumentos.'),
    ('=CONTAR.SI.CONJUNTO(Municipio; "Guatavita"; Uso; "Doméstico"), que devuelve el caudal total', 'Cuenta filas, no suma caudales.'),
    ('=BUSCARX("Guatavita"; Municipio; Caudal_Ls), que suma todos los caudales del municipio', 'Devuelve una sola coincidencia.')],
   'Excel', '', '', b=2, f='mejor', r='Sumar con varios criterios: SUMAR.SI.CONJUNTO.', opec=BOTH),
MQ('X12c06', 'Cada mes usted recibe de las regionales un Excel de visitas con columnas en distinto orden, fechas como texto y filas repetidas. Debe alimentar el tablero de Power BI sin corregir los archivos a mano cada vez.',
   'La solución más adecuada es',
   ('crear en Power Query los pasos de limpieza (tipos, columnas, quitar duplicados) y aplicarlos al combinar los archivos de la carpeta', 'Power Query registra las transformaciones y las repite en cada actualización.'),
   [('corregir cada archivo a mano en Excel antes de cargarlo, para tener control total de los datos', 'Repetitivo y propenso a errores.'),
    ('cargar los archivos tal como llegan y corregir los errores con filtros en cada visual del tablero', 'Los errores quedan en el modelo.'),
    ('pedir a las regionales que dejen de enviar archivos y escriban los datos directamente en el tablero', 'Power BI no es una herramienta de captura.')],
   'Power BI · Power Query', '', '', b=3, f='mejor', r='Limpieza repetible: Power Query.', opec=BOTH),
],
'M05': [
MQ('X05c01', 'En la vigilancia de un acueducto veredal, el técnico mide en la red cloro total de 1,8 mg/L y cloro residual libre de 0,1 mg/L. El fontanero sostiene que el agua cumple porque el cloro total está dentro del rango de 0,3 a 2,0 mg/L.',
   'Frente al resultado, debe concluirse que',
   ('no cumple, porque la norma exige el cloro residual libre entre 0,3 y 2,0 mg/L y el combinado no cuenta', 'Resolución 2115 de 2007, art. 9.'),
   [('cumple, porque la norma se refiere al cloro total, que incluye el libre y el combinado', 'La norma fija el cloro residual libre.'),
    ('cumple, porque basta que alguna de las dos formas de cloro esté dentro del rango de la norma', 'Regla inventada.'),
    ('no se puede concluir nada hasta repetir la medición del cloro total en un laboratorio acreditado', 'El cloro se mide en campo.')],
   'Resolución 2115 de 2007', 'art. 9', 'R2115', b=3, f='comprension', r='Lo que se regula es el cloro residual LIBRE: 0,3-2,0 mg/L.', opec=H),
MQ('X05c02', 'En una muestra de agua de un acueducto rural, todos los parámetros básicos están dentro de la norma, pero el arsénico sale en 0,02 mg/L. El técnico calcula el IRCA solo con los parámetros básicos y obtiene 0 %.',
   'Frente a este resultado, el IRCA de la muestra debe ser',
   ('100 %, porque una sustancia del artículo 5 supera su valor máximo de 0,01 mg/L', 'Resolución 2115 de 2007, arts. 5 y 13.'),
   [('0 %, porque el arsénico no tiene puntaje de riesgo asignado en la tabla de características básicas', 'Ignora la regla del 100 %.'),
    ('25 %, que es el puntaje que se asigna a cualquier parámetro químico que no cumple la norma', 'Puntaje inventado.'),
    ('15 %, porque el arsénico se califica igual que la turbiedad y el cloro residual libre', 'Confunde puntajes.')],
   'Resolución 2115 de 2007', 'arts. 5 y 13', 'R2115', b=4, f='quepasa', r='Supera una sustancia del art. 5 → IRCA 100.', opec=H),
MQ('X05c03', 'En diciembre de 2026 usted participa en la formulación de un Plan de Ordenamiento del Recurso Hídrico. Un compañero propone fijar los objetivos de calidad aplicando ya los criterios de la Resolución 0565 de 2026, publicada en mayo de ese año.',
   'Sobre esa propuesta, debe tenerse en cuenta que la Resolución 0565 de 2026',
   ('rige un año después de su publicación; mientras tanto siguen los criterios transitorios del Decreto 1076', 'Resolución 0565 de 2026, art. 15; Decreto 1076, art. 2.2.3.3.9.1.'),
   [('rige desde su publicación y derogó de inmediato los criterios transitorios del Decreto 1076', 'Ignora el plazo de entrada en vigencia.'),
    ('solo aplica a los vertimientos, por lo que no sirve para fijar objetivos de calidad', 'Confunde criterios de calidad con límites de vertimiento.'),
    ('no aplica a las CAR, porque solo regula los usos del agua de competencia de la ANLA', 'Su art. 1 la dirige a las autoridades ambientales.')],
   'Resolución 0565 de 2026', 'art. 15', 'R565', b=4, f='cuando', r='Res. 0565 de 2026: rige hacia mayo de 2027.', opec=H, v=False),
MQ('X05c04', 'Una vivienda campestre de Sopó vierte a una quebrada sus aguas residuales domésticas, tratadas en un sistema séptico. La caracterización muestra pH 7,2, DQO 150 mg/L, DBO5 110 mg/L y SST 80 mg/L.',
   'Frente a la Resolución 631 de 2015, el vertimiento',
   ('no cumple, porque la DBO5 supera el límite de 90 mg/L para ARD de soluciones individuales', 'Resolución 631 de 2015, art. 8: DQO 200, DBO5 90, SST 100 mg/L.'),
   [('cumple, porque la DQO está por debajo de 200 mg/L, que es el parámetro que determina el cumplimiento', 'Cada parámetro se evalúa por separado.'),
    ('cumple, porque las viviendas unifamiliares solo deben analizar y reportar sus parámetros, sin límites', 'Sí tienen límites.'),
    ('no cumple, porque los SST superan el límite de 50 mg/L que aplica a todas las aguas domésticas', 'Límite inventado.')],
   'Resolución 631 de 2015', 'art. 8', 'R631', b=3, f='quepasa', r='ARD vivienda: DQO 200 · DBO5 90 · SST 100 mg/L.', opec=H),
MQ('X05c05', 'La misma vivienda decide dejar de verter a la quebrada y llevar el efluente de su sistema séptico a un campo de infiltración en el suelo. El propietario pregunta qué norma de límites debe cumplir ahora.',
   'Para responder, usted debe indicar que',
   ('la Resolución 631 de 2015 no aplica a vertimientos al suelo; para ARD tratadas al suelo rige la Resolución 699 de 2021', 'Resolución 631, art. 1, par.; Resolución 699 de 2021.'),
   [('sigue rigiendo la Resolución 631 de 2015, porque regula todo vertimiento de aguas residuales', 'Su ámbito excluye el suelo.'),
    ('no debe cumplir ningún límite, porque los vertimientos al suelo no requieren control ambiental', 'Falso.'),
    ('debe cumplir la Resolución 2115 de 2007, porque el agua infiltrada llega a los acuíferos', 'Esa norma es para agua potable.')],
   'Resolución 631 de 2015', 'art. 1, par.', 'R631', b=3, f='contrastado', r='Al suelo: Res. 699 de 2021, no la 631.', opec=H),
],
'M13': [
MQ('X13c01', 'La CAR necesita saber si un manantial que abastece un acueducto se alimenta del río cercano o de la recarga de lluvia en el páramo, porque una solicitud de concesión podría afectarlo.',
   'Una técnica adecuada para responder esa pregunta es',
   ('comparar los isótopos estables (oxígeno 18 y deuterio) del manantial con los del río y la lluvia a distintas alturas', 'Hidrología isotópica (OIEA); el IDEAM mantiene una red de isótopos en lluvia.'),
   [('medir el cloro residual libre del manantial, porque el agua del río siempre llega con cloro', 'Parámetro sin relación.'),
    ('analizar coliformes del manantial, porque su presencia prueba que el agua viene del río', 'Indica contaminación, no origen.'),
    ('medir la turbiedad en invierno y verano, porque es igual en todas las aguas subterráneas', 'No identifica el origen.')],
   'Hidrología isotópica', '', '', b=4, f='mejor', r='¿De dónde viene el agua? δ18O y δ2H.', opec=H),
MQ('X13c02', 'Para un estudio isotópico de oxígeno 18 y deuterio, un técnico llena los frascos hasta la mitad, les agrega ácido como a las muestras de metales y los deja destapados al sol mientras termina el aforo.',
   'Frente a ese procedimiento, lo correcto es',
   ('llenar los frascos hasta el tope sin burbujas, sin preservante, cerrarlos herméticamente y protegerlos del calor', 'La evaporación cambia la composición isotópica; los isótopos estables del agua no se preservan con ácido.'),
   [('mantener la acidificación, porque toda muestra de agua debe preservarse con ácido nítrico', 'La preservación depende del análisis.'),
    ('dejar aire en el frasco para que la muestra no se presurice durante el transporte', 'El aire favorece el intercambio y la evaporación.'),
    ('refrigerar las muestras con hielo seco y agregar tiosulfato como a las microbiológicas', 'Preservación de otro análisis.')],
   'Hidrología isotópica', '', '', b=3, f='quesigue', r='Isótopos estables: frasco lleno, sin aire, sin preservante.', opec=H),
MQ('X13c03', 'En un estudio de un acuífero, las muestras de un pozo no tienen tritio detectable, mientras las de un aljibe cercano sí lo tienen. El jefe le pide interpretar el resultado.',
   'La interpretación más adecuada es que',
   ('el aljibe recibe recarga reciente y el agua del pozo es más antigua, porque el tritio decae con el tiempo', 'El tritio es radiactivo (vida media de unos 12 años) y marca agua de recarga reciente.'),
   [('el pozo está contaminado con aguas residuales, porque estas eliminan el tritio del agua', 'Relación inventada.'),
    ('ambos captan la misma agua, porque el tritio solo indica la temperatura de la muestra', 'Concepto equivocado.'),
    ('el aljibe es más antiguo, porque el tritio se acumula en el agua con el paso de los siglos', 'Invierte el concepto.')],
   'Hidrología isotópica', '', '', b=4, f='comprension', r='Con tritio = recarga reciente; sin tritio = agua más vieja.', opec=H),
],
}

# ===================== Balance de longitud =====================
SHORT = {
 'X21a02': 'aplica la política de control interno y las demás políticas en lo que le sean aplicables',
 'X21a04': 'con el FURAG, del que sale el índice de desempeño institucional',
 'X21a09': 'el líder diseñe y ejecute los controles, y la Oficina de Control Interno los evalúe',
 'X21a11': 'documentar y transferir ese conocimiento antes del retiro',
 'X21a12': 'expone datos personales; debe usarse un canal institucional con control de acceso',
 'X21a13': 'publicar esa información de forma proactiva, además de entregársela',
 'X19c02': 'el recurso de reposición, porque no hay apelación contra el representante legal',
 'X19c03': 'rechazarlo por extemporáneo: el plazo es de diez días hábiles',
 'X10c01': 'enviar la documentación al juez o tribunal administrativo para que decida',
 'X10c02': 'entregar una versión pública, omitiendo cédulas, teléfonos y direcciones',
 'X10c05': 'negar el borrador mientras se delibera y entregar el concepto ya decidido',
 'X10c06': 'acumularla a la primera, informar el estado y responder ambas a tiempo',
 'X12c06': 'definir la limpieza en Power Query y aplicarla al combinar los archivos',
 'X05c01': 'no cumple: la norma fija el cloro residual libre, y está en 0,1 mg/L',
 'X05c03': 'rige un año después de publicada; mientras, siguen los criterios transitorios',
 'X05c05': 'la Resolución 631 no aplica al suelo; rige la Resolución 699 de 2021',
 'X13c01': 'comparar los isótopos estables del manantial, el río y la lluvia',
 'X13c02': 'frascos llenos sin burbujas, sin preservante, bien cerrados y lejos del calor',
 'X13c03': 'el aljibe recibe recarga reciente y el agua del pozo es más antigua',
}
for _q in m21_qs + [q for l in QS.values() for q in l]:
    if _q['id'] in SHORT: _q['o'][0]['t'] = SHORT[_q['id']]

# Distractores acortados para que la correcta no sea siempre la más corta
CUT = {'X21a02': {1: 'está exenta de todo el modelo'}, 'X21a03': {1: 'puede reunirse una vez al año'}, 'X21a04': {1: 'con la auditoría financiera de la Contraloría'}, 'X21a05': {2: 'transparencia y acceso a la información'}, 'X21a06': {1: 'servicio al ciudadano'}, 'X21a07': {2: 'información y comunicación'}, 'X21a09': {1: 'la Oficina de Control Interno los diseñe'}, 'X21a12': {3: 'es un asunto del área de sistemas'}, 'X21a13': {1: 'exigirle el derecho de petición'}, 'X19c02': {1: 'el recurso de apelación ante el Ministerio de Ambiente'}, 'X19c03': {2: 'tramitarlo como apelación'}, 'X10c01': {1: 'resolverlo ella misma como recurso de reposición'}, 'X10c02': {2: 'entregar la base completa'}, 'X10c05': {1: 'entregar el borrador de inmediato'}, 'X10c06': {1: 'archivarla como reiterativa'}, 'X12c02': {3: 'Vencidas = SUM(PQRSD[Estado])'}, 'X12c05': {1: '=SUMAR.SI(Caudal_Ls; "Guatavita"; "Doméstico")'}, 'X12c06': {1: 'corregir cada archivo a mano en Excel antes de cargarlo'}, 'X05c01': {1: 'cumple, porque la norma se refiere al cloro total'}, 'X05c04': {1: 'cumple, porque la DQO está por debajo de 200 mg/L'}, 'X05c05': {1: 'sigue rigiendo la Resolución 631 de 2015'}, 'X13c01': {1: 'medir el cloro residual libre del manantial'}, 'X13c02': {1: 'mantener la acidificación'}, 'X13c03': {1: 'el pozo está contaminado con aguas residuales'}}
for _q in m21_qs + [q for l in QS.values() for q in l]:
    for _i, _t in CUT.get(_q['id'], {}).items(): _q['o'][_i]['t'] = _t
