# -*- coding: utf-8 -*-
"""v2.0 (6 dic 2026) · M23 «Preguntas y respuestas del sector ambiente».
Pedido del aspirante: un módulo de pregunta abierta + respuesta, organizado por los ejes del sector ambiente
(recurso hídrico; biótico y suelo; aire y residuos), como las publicaciones de repaso que circulan para el
concurso de las CAR. Todo el texto es propio: se toma solo la idea del formato, no el contenido de terceros.
Lo que no se pudo verificar en fuente oficial queda con v=False («verificar»)."""
from _h import MQ, C, L, T, MOD, H, SAC, BOTH

EJES = [
 ('hidrico', 'Recurso hídrico', '#E3F2FD', [('concesiones', 'Concesiones'), ('vertimientos', 'Vertimientos'), ('tasas', 'Tasas ambientales'), ('cuencas', 'Cuencas')]),
 ('biotico', 'Recurso biótico y suelo', '#E8F5E9', [('fauna', 'Fauna'), ('flora', 'Flora'), ('bosques', 'Bosques'), ('paramos', 'Páramos')]),
 ('aire', 'Recurso aire y residuos', '#FFF3E0', [('emisiones', 'Emisiones'), ('calidad', 'Calidad del aire'), ('ruido', 'Ruido'), ('residuos', 'Residuos')]),
]
_EJE_DE = {s: e for e, _, _, subs in EJES for s, _ in subs}

def P(id, s, q, a, n, r='', v=True):
    return {'id': id, 'e': _EJE_DE[s], 's': s, 'q': q, 'a': a.strip(), 'n': n, 'r': r, 'v': v}

PYR = [
# ===================== RECURSO HÍDRICO · Concesiones =====================
P('P001', 'concesiones', '¿Qué es una concesión de aguas y cuándo no se necesita?', '''
Es el **acto administrativo** con el que la autoridad ambiental autoriza a una persona a usar **aguas de uso público** para un fin determinado (doméstico, agrícola, pecuario, industrial, minero, recreativo). **Salvo disposiciones especiales, solo se puede usar el agua en virtud de concesión** (Código de Recursos Naturales, art. 88).

**No la necesita** el **uso por ministerio de la ley**: beber, bañarse, abrevar animales, lavar ropa y usos domésticos similares, siempre que se haga **sin establecer derivaciones, sin maquinaria y sin causar daño** a la fuente o a terceros.

En la CAR, quien capta con motobomba o manguera para un cultivo o un negocio **ya no está** en el uso por ministerio de la ley: necesita concesión.''',
  'Decreto-Ley 2811 de 1974, arts. 86 y 88; Decreto 1076 de 2015, art. 2.2.3.2.6.1', 'Sin derivación ni máquina: ministerio de la ley. Con motobomba o para producir: concesión.'),
P('P002', 'concesiones', '¿En qué orden de prioridad se otorgan las concesiones de agua?', '''
El Decreto 1076 fija este **orden de prioridad** cuando hay que repartir el agua:

1. **Consumo humano colectivo o comunitario**, urbano o rural (acueductos).
2. **Necesidades domésticas individuales.**
3. **Usos agropecuarios comunitarios**, incluidas acuicultura y pesca.
4. Usos agropecuarios individuales.
5. Generación de energía hidroeléctrica.
6. Usos industriales o manufactureros.
7. Usos mineros.
8. Usos recreativos comunitarios.
9. Usos recreativos individuales.

La autoridad puede **variar el orden** según las necesidades de la región, el plan de ordenamiento del recurso o el POMCA, pero **el consumo humano siempre va primero**.''',
  'Decreto 1076 de 2015, arts. 2.2.3.2.7.6 y 2.2.3.2.7.7', 'Primero la gente (acueducto), luego la casa, luego el campo comunitario.'),
P('P003', 'concesiones', '¿Por cuánto tiempo se otorga una concesión de aguas y cuándo se pide la prórroga?', '''
- **Término general:** **no mayor de 10 años**.
- **Excepción:** las destinadas a **servicios públicos** o a **obras de interés público o social** pueden otorgarse **hasta por 50 años**.
- El término concreto lo fija la resolución, según la naturaleza y la duración de la actividad.
- **Prórroga:** se pide **durante el último año** de vigencia, salvo razones de conveniencia pública. Si la concesión vence sin prórroga, seguir captando es **uso sin concesión**.''',
  'Decreto 1076 de 2015, arts. 2.2.3.2.7.3 a 2.2.3.2.7.5', 'Regla: 10 años. Servicios públicos u obras de interés social: hasta 50.'),
P('P004', 'concesiones', '¿Qué es el PUEAA y quién debe presentarlo?', '''
El **Programa para el Uso Eficiente y Ahorro del Agua (PUEAA)** es el conjunto de proyectos y acciones para **reducir pérdidas, reusar y ahorrar agua**. Lo exige la **Ley 373 de 1997**.

- Lo presenta **quien solicita una concesión** de aguas; hace parte del trámite y su cumplimiento se revisa en el **seguimiento**.
- Existe una versión **simplificada** para usuarios pequeños.
- Debe tener metas, indicadores, cronograma y presupuesto (reducción de pérdidas, medición, reúso, cosecha de agua lluvia, educación).''',
  'Ley 373 de 1997; Decreto 1076 de 2015, art. 2.2.3.2.1.1.1 y ss. (Decreto 1090 de 2018); Resolución 1257 de 2018', 'Concesión nueva → PUEAA con metas y cronograma.'),
P('P005', 'concesiones', '¿Qué pasa si alguien capta agua sin concesión? ¿Pagar la tasa lo legaliza?', '''
Captar sin concesión es una **infracción ambiental**: la CAR puede imponer **medida preventiva** (suspensión de la captación, decomiso de la motobomba) y abrir **procedimiento sancionatorio** (Ley 1333).

La autoridad puede **cobrar la tasa por utilización de aguas** sobre el volumen captado aunque no exista concesión, pero **el cobro no legaliza la captación** ni reemplaza el permiso: el usuario debe tramitar la concesión o suspender el uso.''',
  'Decreto-Ley 2811 de 1974, art. 88; Ley 1333 de 2009; Decreto 1076 de 2015, Título 9, Cap. 6', 'Pagar la tasa no es tener concesión.', v=False),
P('P006', 'concesiones', '¿Qué diferencia hay entre la concesión de aguas superficiales y la de aguas subterráneas?', '''
- **Superficiales:** se solicita la concesión directamente; la CAR hace **visita**, publica **avisos** para que terceros se opongan y decide.
- **Subterráneas:** primero se necesita **permiso de exploración** (perforar el pozo y hacer pruebas de bombeo); con los resultados se pide la **concesión** para aprovechar el agua.
- En ambos casos la concesión fija **caudal, uso, término y obligaciones** (obras de captación y medición, PUEAA).''',
  'Decreto 1076 de 2015, arts. 2.2.3.2.9.1 y ss. y 2.2.3.2.16.4 y ss.', 'Pozo: primero explorar, después concesionar.'),

# ===================== Vertimientos =====================
P('P007', 'vertimientos', '¿Quién necesita permiso de vertimiento?', '''
Toda persona natural o jurídica cuya actividad o servicio **genere vertimientos a las aguas superficiales, marinas o al suelo** debe solicitar y tramitar el **permiso de vertimiento** ante la autoridad ambiental competente.

**Vertimientos al alcantarillado:** el **prestador del servicio** debe exigir a sus usuarios el cumplimiento de la norma de vertimiento al alcantarillado. Si además se requiere permiso de la autoridad ambiental para quien vierte al alcantarillado ha sido objeto de **conceptos encontrados**: verifique la posición vigente del Ministerio y de la CAR antes de responder un caso.''',
  'Decreto 1076 de 2015, arts. 2.2.3.3.5.1 y 2.2.3.3.4.17-18', 'Agua superficial, marina o suelo: permiso. Alcantarillado: el prestador controla (tema discutido).', v=False),
P('P008', 'vertimientos', '¿Cuánto dura el permiso de vertimiento y cuándo se renueva?', '''
- Se otorga por un término **no mayor a 10 años**.
- La **renovación** se solicita **dentro del primer trimestre del último año** de vigencia.
- Si se otorgó con **caracterización presuntiva**, la resolución fija el plazo para **validarla** con una caracterización real.
- Cualquier cambio en las características del vertimiento exige **modificación** del permiso.''',
  'Decreto 1076 de 2015, arts. 2.2.3.3.5.7 a 2.2.3.3.5.10', '10 años máximo; renovar en el primer trimestre del último año.'),
P('P009', 'vertimientos', '¿Qué documentos técnicos acompañan la solicitud de permiso de vertimiento?', '''
Además del formulario y los datos del predio y del vertimiento:

- **Evaluación ambiental del vertimiento:** para actividades industriales, comerciales o de servicios. Predice el **impacto** sobre el cuerpo receptor (modelación), describe el tratamiento y el manejo de lodos y residuos.
- **Plan de Gestión del Riesgo para el Manejo de Vertimientos (PGRMV):** para quienes tienen **sistema de tratamiento**; prevé qué hacer si el sistema falla (Resolución 1514 de 2012, términos de referencia).
- **Caracterización** actual o presuntiva y diseño del sistema de tratamiento.
- **Concepto de uso del suelo** del municipio.''',
  'Decreto 1076 de 2015, arts. 2.2.3.3.5.2 a 2.2.3.3.5.4', 'Evaluación (impacto) + PGRMV (si falla el tratamiento).'),
P('P010', 'vertimientos', '¿Qué regula la Resolución 631 de 2015 y qué la Resolución 699 de 2021?', '''
| Norma | Qué regula |
|---|---|
| **Resolución 631 de 2015** | Valores límite de los **vertimientos puntuales a aguas superficiales y al alcantarillado público**, por actividad productiva (ARnD) y para aguas residuales domésticas (ARD) |
| **Resolución 699 de 2021** | Vertimientos de **aguas residuales domésticas tratadas al suelo** |

Un vertimiento **al suelo** no se evalúa con la 631: se evalúa con la **699**.''',
  'Resolución 631 de 2015, art. 1; Resolución 699 de 2021', 'Agua o alcantarillado: 631. Suelo (ARD tratada): 699.'),
P('P011', 'vertimientos', '¿Qué es el PSMV y quién lo presenta?', '''
El **Plan de Saneamiento y Manejo de Vertimientos (PSMV)** es el conjunto de programas, proyectos y actividades, con **cronograma e inversiones**, para el **saneamiento y tratamiento** de los vertimientos del alcantarillado municipal, incluida la recolección, el transporte y el tratamiento.

- Lo presentan los **prestadores del servicio de alcantarillado** (empresas municipales).
- Lo **aprueba y hace seguimiento** la autoridad ambiental (la CAR).
- Debe articularse con los **objetivos y las metas de calidad y uso** que la autoridad ambiental defina para la corriente, tramo o cuerpo de agua.
- En la tasa retributiva (Decreto 1553 de 2024), el **avance del PSMV** cuenta en la variable económica que solo se aplica a los prestadores de alcantarillado.''',
  'Resolución 1433 de 2004, arts. 1, 2 y 4; Decreto 1076 de 2015, art. 2.2.9.7.3.3 (Decreto 1553 de 2024)', 'PSMV = plan del municipio para dejar de contaminar el río.'),
P('P012', 'vertimientos', '¿En qué sitios está prohibido verter?', '''
El Decreto 1076 prohíbe, entre otros, los vertimientos:

- en las **cabeceras** de las fuentes de agua;
- en sectores **aguas arriba de bocatomas** de agua potable, en la extensión que fije la autoridad;
- en cuerpos de agua **declarados protegidos** por la autoridad;
- en **calles, calzadas y canales** o en sistemas de alcantarillado **de aguas lluvias** cuando existe alcantarillado sanitario.

Verifique el texto vigente: el Decreto 050 de 2018 modificó varias reglas de vertimientos.''',
  'Decreto 1076 de 2015, art. 2.2.3.3.4.3', 'Ni cabeceras, ni arriba de bocatomas, ni zonas protegidas, ni calles.', v=False),

# ===================== Tasas ambientales =====================
P('P013', 'tasas', '¿Qué es la tasa por utilización de aguas (TUA) y en qué se invierte?', '''
Es un **tributo ambiental** (Ley 99, art. 43) que cobra la autoridad ambiental a quienes **captan agua** de fuentes naturales. Busca que el usuario **valore y reduzca su consumo**.

**Cómo se calcula:**
- **Valor a pagar:** VP = TUA × V × Fop (tarifa × volumen captado × factor de costo de oportunidad).
- **Tarifa:** TUA = TM × FR (tarifa mínima nacional × factor regional).
- El **factor regional** tiene tope de **7** para aguas superficiales y **12** para subterráneas hasta el 31 de diciembre de 2026. Desde el **1 de enero de 2027** rige el **Decreto 0700 de 2026**, que sube los topes a **14** y **24** y añade un coeficiente de uso.

**Destino:** **protección y recuperación del recurso hídrico**, de acuerdo con el POMCA de la cuenca.''',
  'Ley 99 de 1993, art. 43 (mod. Ley 1450 de 2011, art. 216); Decreto 1076, Título 9, Cap. 6 (Decreto 1155 de 2017; desde 2027, Decreto 0700 de 2026, arts. 2.2.9.6.1.8 y 2.2.9.6.1.11)', 'TUA = TM × FR; paga quien capta; se invierte en el agua.'),
P('P014', 'tasas', '¿Qué es la tasa retributiva por vertimientos?', '''
Es un **tributo ambiental** (Ley 99, art. 42) que se cobra por la **carga contaminante** que se vierte al recurso hídrico.

- **Quién paga:** todos los usuarios que hagan **vertimientos puntuales directos o indirectos** al recurso hídrico, con o sin permiso.
- **Parámetros de cobro:** principalmente **DBO5** y **SST** (sólidos suspendidos totales).
- **Para qué:** incentivar la reducción de la carga; el recaudo se destina a **proyectos de descontaminación** y **monitoreo** de la calidad del agua.
- **Reglamento vigente:** el Capítulo 7 del Título 9 del Decreto 1076 fue **sustituido por el Decreto 1553 de 2024**.''',
  'Ley 99 de 1993, art. 42; Decreto 1076, Título 9, Cap. 7 (Decreto 1553 de 2024)', 'Retributiva = por lo que se ensucia (DBO5 y SST).'),
P('P015', 'tasas', 'Si un usuario paga la tasa retributiva, ¿ya puede verter por encima de la norma?', '''
**No.** La tasa es un **instrumento económico**; la norma de vertimiento (Resolución 631) y el permiso son **instrumentos de comando y control**. Son obligaciones distintas:

- Pagar la tasa **no autoriza** a contaminar ni a superar los límites.
- Tener permiso y cumplir la norma **no exime** de pagar la tasa: se paga por la carga que, aun dentro de la norma, llega al agua.
- Superar los límites puede dar lugar a **medidas preventivas** y **sanción** (Ley 1333), además del cobro.''',
  'Ley 99 de 1993, art. 42; Resolución 631 de 2015; Ley 1333 de 2009', 'La tasa se paga siempre; la norma se cumple siempre.'),
P('P016', 'tasas', '¿Qué es el factor regional de la tasa por utilización de aguas?', '''
Es un **coeficiente sin unidades** que ajusta la tarifa mínima nacional a las condiciones de cada cuenca o acuífero. La autoridad ambiental lo calcula **cada año**.

Sus componentes incluyen:
- el **coeficiente de inversión (Ck):** fracción de los costos del **POMCA** que no alcanza a cubrir la tarifa mínima (si no hay POMCA, vale 0);
- el **coeficiente de condiciones socioeconómicas (Cs)** del municipio donde está el usuario;
- la condición de **escasez** del agua.

**Topes:** 7 para aguas superficiales y 12 para subterráneas.

**Desde el 1 de enero de 2027 (Decreto 0700 de 2026, art. 2.2.9.6.1.11)** el factor regional se arma con cuatro coeficientes:
- **inversión:** costos de protección, recuperación y monitoreo del agua según los instrumentos de planificación (vale 0 si no los hay);
- **presión hídrica por uso:** el índice de uso del agua en aguas superficiales y el índice de escasez en subterráneas;
- **condiciones socioeconómicas:** categoría del municipio, NBI y tipo de usuario;
- **uso:** un valor menor para los usos que lista el decreto y 1 para los demás.

**Topes nuevos:** 14 para aguas superficiales y 24 para subterráneas.''',
  'Decreto 1076 de 2015, arts. 2.2.9.6.1.9 y 2.2.9.6.1.10 (Decreto 1155 de 2017); desde 2027, art. 2.2.9.6.1.11 (Decreto 0700 de 2026)', 'Más presión sobre el agua y más inversión pendiente = tarifa más alta (hasta 7 o 12; desde 2027, 14 o 24).'),
P('P017', 'tasas', '¿Qué otras rentas ambientales financian a la CAR?', '''
- **Porcentaje o sobretasa ambiental del impuesto predial** (Ley 99, art. 44): los municipios transfieren a la CAR un porcentaje del recaudo predial, entre **15 % y 25,9 %**, o una sobretasa de **1,5 a 2,5 por mil** sobre el avalúo.
- **Transferencias del sector eléctrico** (Ley 99, art. 45): un porcentaje de las ventas de energía de las generadoras.
- **Tasa compensatoria por aprovechamiento forestal maderable** (Decreto 1390 de 2018).
- **Tasa compensatoria por caza de fauna silvestre** (Decreto 1272 de 2016).
- **Tasa por utilización de aguas** y **tasa retributiva**.
- Cobro por **servicios de evaluación y seguimiento** de licencias y permisos.''',
  'Ley 99 de 1993, arts. 42 a 46; Ley 633 de 2000, art. 96', 'Predial, sector eléctrico, tasas y cobro de evaluación y seguimiento.', v=False),
P('P018', 'tasas', 'Un usuario no está de acuerdo con la factura de la tasa. ¿Qué puede hacer?', '''
1. Presentar un **reclamo o solicitud de aclaración** ante la autoridad ambiental que facturó.
2. Contra el **acto que resuelve** el reclamo procede el **recurso de reposición**.

Mientras tanto, la factura sigue siendo exigible en lo no discutido. Si no paga, la autoridad puede cobrar por **jurisdicción coactiva**.''',
  'Decreto 1076 de 2015, arts. 2.2.9.6.1.16 y 2.2.9.6.1.17', 'Primero reclamo; contra la respuesta, reposición.'),

# ===================== Cuencas =====================
P('P019', 'cuencas', '¿Qué es un POMCA y por qué pesa tanto en el ordenamiento territorial?', '''
El **Plan de Ordenación y Manejo de Cuenca Hidrográfica (POMCA)** planifica el **uso coordinado del suelo, las aguas, la flora y la fauna** y el manejo de la cuenca, para conservar su estructura físico-biótica y su oferta de agua.

- Lo formula la **CAR** (o una **comisión conjunta** si la cuenca es compartida).
- Es **norma de superior jerarquía** y **determinante ambiental** de los planes de ordenamiento territorial: el POT debe acogerlo.
- Incluye **zonificación ambiental** y el componente de **gestión del riesgo**.''',
  'Decreto 1076 de 2015, arts. 2.2.3.1.5.1 y ss. (Decreto 1640 de 2012); Ley 388 de 1997, art. 10', 'POMCA manda sobre el POT.'),
P('P020', 'cuencas', '¿Cuáles son las fases del POMCA?', '''
1. **Aprestamiento:** equipo, actores, información, plan de trabajo.
2. **Diagnóstico:** estado actual de la cuenca, conflictos de uso, riesgos.
3. **Prospectiva y zonificación ambiental:** escenarios futuros y zonas de uso y manejo.
4. **Formulación:** objetivos, programas, proyectos, metas e inversiones.
5. **Ejecución:** la CAR coordina la ejecución en el horizonte del plan.
6. **Seguimiento y evaluación:** **anual**. Con base en él, o si cambia el escenario, el plan puede **ajustarse** total o parcialmente.''',
  'Decreto 1076 de 2015, arts. 2.2.3.1.6.1 y ss.; Guía técnica de POMCA (Minambiente, 2014)', 'Aprestar, diagnosticar, proyectar, formular, ejecutar, seguir.'),
P('P021', 'cuencas', '¿Qué es el consejo de cuenca?', '''
Es la **instancia consultiva y representativa** de los actores que viven y desarrollan actividades en la cuenca: comunidades, organizaciones, gremios, juntas de acción comunal, universidades, entidades territoriales y comunidades étnicas.

- Opera en las **cuencas objeto de POMCA**; en microcuencas y acuíferos con plan de manejo, la participación se da en **mesas de trabajo**.
- **Aporta** información, recomendaciones y control social, pero **no decide**: la decisión es de la autoridad ambiental.''',
  'Decreto 1076 de 2015, arts. 2.2.3.1.3.2 y 2.2.3.1.9.1 y ss.', 'Consejo de cuenca: opina y vigila; la CAR decide.'),
P('P022', 'cuencas', '¿Qué pasa cuando una cuenca es compartida por dos o más CAR?', '''
Se conforma una **comisión conjunta** entre las autoridades ambientales con jurisdicción en la cuenca. La comisión **declara** la cuenca en ordenación, **aprueba** el POMCA y coordina su ejecución.

Ejemplo: una cuenca entre la CAR Cundinamarca y CORPOBOYACÁ o CORPOGUAVIO no la ordena una sola de ellas.''',
  'Ley 99 de 1993, art. 33, par. 3; Decreto 1076 de 2015, arts. 2.2.3.1.5.x', 'Cuenca compartida = comisión conjunta.'),
P('P023', 'cuencas', '¿Cómo se organiza la planificación del agua en Colombia, de lo grande a lo pequeño?', '''
| Escala | Instrumento |
|---|---|
| **Áreas hidrográficas o macrocuencas** (Caribe, Magdalena-Cauca, Orinoco, Amazonas, Pacífico) | Planes estratégicos de macrocuenca |
| **Zonas hidrográficas** | Programa nacional de monitoreo del recurso hídrico |
| **Subzonas hidrográficas** o de nivel siguiente | **POMCA** |
| **Microcuencas** | Planes de manejo ambiental de microcuencas |
| **Acuíferos** | Planes de manejo ambiental de acuíferos |

Las unidades corresponden a la **zonificación hidrográfica del IDEAM**.''',
  'Decreto 1076 de 2015, art. 2.2.3.1.1.3 y ss. (Decreto 1640 de 2012)', 'Macrocuenca → zona → subzona (POMCA) → microcuenca → acuífero.'),
P('P024', 'cuencas', '¿Qué es la ronda hídrica y quién la acota?', '''
La **ronda hídrica** es la franja que comprende el **cauce permanente** y una **faja paralela** a la línea de mareas máximas o al cauce, **de hasta 30 metros** de ancho, más el área de protección o conservación aferente.

- La **acotan las autoridades ambientales** (la CAR) siguiendo la guía técnica del Ministerio.
- Su función es proteger la **dinámica del cauce**, los **ecosistemas** y prevenir **inundaciones**.
- Lo acotado es **determinante ambiental** para el POT.''',
  'Decreto-Ley 2811 de 1974, art. 83, lit. d; Ley 1450 de 2011, art. 206; Decreto 1076, arts. 2.2.3.2.3A.1 y ss. (Decreto 2245 de 2017)', 'Hasta 30 m paralelos al cauce; los acota la CAR.'),

# ===================== RECURSO BIÓTICO Y SUELO · Fauna =====================
P('P025', 'fauna', '¿Qué es una especie sombrilla y por qué le sirve a la CAR?', '''
Es una especie que **necesita territorios muy grandes y bien conservados** para sobrevivir, como el **oso andino**, el **jaguar** o la **danta de montaña**. Si se protege el área que ella requiere, **quedan protegidas a la vez muchas otras especies** que comparten ese hábitat.

Para la CAR es un **criterio de priorización**: ayuda a decidir dónde declarar áreas protegidas, dónde mantener **corredores de conectividad** y dónde invertir en restauración, en lugar de hacer planes aislados especie por especie.''',
  'Concepto de biología de la conservación (sin norma específica)', 'Cuida el territorio del grande y proteges a los pequeños.'),
P('P026', 'fauna', '¿En qué se diferencian las especies sombrilla, clave, bandera, indicadora y endémica?', '''
| Tipo | Qué la define | Ejemplo |
|---|---|---|
| **Sombrilla** | Requiere áreas grandes; protegerla protege a muchas otras | Oso andino |
| **Clave** | Su papel ecológico sostiene el ecosistema; si desaparece, este cambia mucho | Murciélagos polinizadores o dispersores de semillas |
| **Bandera** | Carismática; moviliza apoyo social y recursos | Cóndor andino |
| **Indicadora** | Su presencia o ausencia revela la calidad del ambiente | Macroinvertebrados acuáticos sensibles a la contaminación |
| **Endémica** | Solo existe en una región determinada | Especies propias de un páramo |

Una misma especie puede cumplir varios papeles a la vez.''',
  'Concepto de biología de la conservación (sin norma específica)', 'Sombrilla = área; clave = función; bandera = imagen; indicadora = calidad.'),
P('P027', 'fauna', '¿Qué hace la CAR con la fauna silvestre decomisada o entregada voluntariamente?', '''
1. La recibe en un **Centro de Atención y Valoración (CAV)** o de atención, valoración y rehabilitación.
2. Hace **valoración** veterinaria y biológica y, cuando es posible, **rehabilitación**.
3. Decide la **disposición final**, priorizando la **liberación** en su hábitat natural si el animal es apto; si no, la ubicación en zoológicos, centros de rescate u otras alternativas autorizadas.

Cada decisión debe quedar soportada técnicamente. La entrega voluntaria se documenta y no implica por sí misma sanción, pero la **tenencia ilegal** sí puede generarla.''',
  'Ley 1333 de 2009, art. 52 (verificar texto tras la Ley 2387 de 2024)', 'Recibir, valorar, rehabilitar y, si se puede, liberar.', v=False),
P('P028', 'fauna', '¿Se puede tener un animal silvestre como mascota?', '''
**No**, salvo que provenga de un **zoocriadero legalmente autorizado** y cuente con los documentos que amparen su procedencia. La extracción, tenencia, comercio o transporte de fauna silvestre sin autorización es:

- **infracción ambiental** (medida preventiva de **aprehensión** y procedimiento sancionatorio), y
- puede ser **delito** de **ilícito aprovechamiento de los recursos naturales renovables** (Código Penal, art. 328).

Además, los animales son **seres sintientes** (Ley 1774 de 2016).''',
  'Ley 1333 de 2009; Código Penal, art. 328; Ley 1774 de 2016', 'Silvestre sin papeles = aprehensión y posible delito.'),
P('P029', 'fauna', '¿Qué es la Resolución 0126 de 2024?', '''
Es el **listado oficial de especies silvestres amenazadas** de la diversidad biológica colombiana, **continental y marino-costera**. Reemplazó la Resolución 1912 de 2017.

- Usa las **categorías de la Lista Roja de la UICN**: **En Peligro Crítico (CR)**, **En Peligro (EN)** y **Vulnerable (VU)**.
- Incluye **más de 2.100 especies** de flora, fauna, hongos y líquenes.
- Sirve para **priorizar** conservación y es referencia obligada al evaluar licencias, permisos de aprovechamiento y compensaciones.''',
  'Resolución 0126 de 2024 (Minambiente)', 'Amenazadas = CR, EN y VU (Res. 0126 de 2024).'),
P('P030', 'fauna', '¿Qué documento ampara el transporte de especímenes de fauna o flora silvestre?', '''
El **Salvoconducto Único Nacional en Línea (SUNL)**, que expide la autoridad ambiental a través de la **Ventanilla Integral de Trámites Ambientales en Línea (VITAL)**.

- Ampara la **movilización**, **renovación** o **removilización** de especímenes y productos de la diversidad biológica.
- Tiene **vigencia y ruta** definidas.
- Movilizar sin salvoconducto, con uno vencido o por una ruta distinta da lugar a **decomiso o aprehensión preventiva**.''',
  'Resolución 1909 de 2017 (mod. Resolución 081 de 2018)', 'Sin SUNL vigente no se mueve ni un tronco ni un animal.'),

# ===================== Flora =====================
P('P031', 'flora', '¿Cuáles son las clases de aprovechamiento forestal?', '''
| Clase | Qué es | Obligación |
|---|---|---|
| **Único** | Se hace **una sola vez**, en áreas donde los estudios muestran mejor aptitud para otro uso, o por utilidad pública | Puede exigir **dejar limpio el terreno**, no renovar el bosque |
| **Persistente** | Se hace con criterios de **sostenibilidad** | **Conservar el rendimiento** normal del bosque con técnicas silvícolas |
| **Doméstico** | Para **necesidades vitales domésticas** | **No se puede comercializar** el producto |''',
  'Decreto-Ley 2811 de 1974, arts. 212 a 215; Decreto 1076 de 2015, art. 2.2.1.1.3.1', 'Único: una vez. Persistente: sostenible. Doméstico: sin vender.'),
P('P032', 'flora', '¿Quién autoriza la tala de árboles aislados?', '''
La **autoridad ambiental competente**: en su jurisdicción, la **CAR**, salvo en el **perímetro urbano** de los municipios o distritos con **un millón de habitantes o más**, donde actúa la autoridad ambiental urbana (Ley 99, art. 66; en Bogotá, la Secretaría Distrital de Ambiente).

- Se requiere **autorización** previa visita técnica, que verifica especie, estado sanitario, riesgo y alternativas.
- Puede imponerse una **compensación** (siembra).
- En emergencias (árbol que amenaza caer), la autoridad puede autorizar la tala de forma prioritaria.''',
  'Decreto 1076 de 2015, arts. 2.2.1.1.9.1 a 2.2.1.1.9.6; Ley 99 de 1993, art. 66', 'Árbol aislado: autorización de la CAR, visita y compensación.'),
P('P033', 'flora', '¿Qué es una especie en veda y qué pasa si un proyecto la afecta?', '''
Una **veda** es la **prohibición** de aprovechar determinadas especies por estar amenazadas o ser estratégicas. Ejemplo clásico: la **veda nacional** de **musgos, líquenes, hepáticas, orquídeas y bromelias** (epífitas), de la Resolución 0213 de 1977.

Desde el **Decreto Ley 2106 de 2019 (art. 125)**, los proyectos que tienen licencia, permiso o autorización ambiental **no tramitan un levantamiento de veda aparte**: las **medidas de manejo** de esas especies se incluyen en el instrumento ambiental.''',
  'Resolución 0213 de 1977 (Inderena); Decreto Ley 2106 de 2019, art. 125', 'Veda: se maneja dentro de la licencia o el permiso.', v=False),
P('P034', 'flora', '¿Qué es el Libro de Operaciones Forestales en Línea?', '''
Es el registro digital, establecido por la **Resolución 1971 de 2019**, donde las **empresas forestales de transformación y comercialización** (aserríos, depósitos, carpinterías industriales) reportan las **entradas y salidas** de productos forestales.

Permite a la CAR **cruzar** lo que entra con lo que se vende y detectar madera de origen ilegal.''',
  'Resolución 1971 de 2019 (Minambiente); Decreto 1076, arts. 2.2.1.1.11.1 y ss.', 'Aserrío = libro forestal en línea.'),
P('P035', 'flora', '¿Las plantaciones forestales comerciales necesitan permiso de la CAR para aprovecharse?', '''
- **Plantaciones comerciales (productoras):** se **registran ante el ICA**; su aprovechamiento y movilización se rigen por esas reglas, no por el permiso de aprovechamiento de bosque natural.
- **Plantaciones protectoras-productoras y protectoras:** se registran ante la **autoridad ambiental**.
- El **bosque natural** sí requiere **permiso o autorización** de aprovechamiento de la CAR.''',
  'Decreto 1076 de 2015, arts. 2.2.1.1.12.1 y ss. (Decreto 1532 de 2019)', 'Plantación comercial: ICA. Bosque natural: CAR.', v=False),
P('P036', 'flora', '¿Qué es la tasa compensatoria por aprovechamiento forestal maderable?', '''
Es un tributo que cobra la autoridad ambiental a quien **aprovecha madera de bosque natural**, para compensar el uso del recurso. Lo reglamenta el **Decreto 1390 de 2018**.

Se suma a las obligaciones del permiso (plan de aprovechamiento, compensación, SUNL). Pagarla **no autoriza** aprovechar sin permiso.''',
  'Decreto 1390 de 2018 (Decreto 1076, Título 9, Cap. 9)', 'Madera de bosque natural = tasa compensatoria + permiso.', v=False),

# ===================== Bosques =====================
P('P037', 'bosques', '¿Qué son las reservas forestales de la Ley 2 de 1959?', '''
Son **siete reservas forestales nacionales** creadas para la economía forestal y la protección de suelos, aguas y vida silvestre:

1. Pacífico
2. Central
3. Río Magdalena
4. Sierra Nevada de Santa Marta
5. Serranía de los Motilones
6. El Cocuy
7. Amazonía

Para desarrollar en ellas actividades que impliquen remover bosque o cambiar el uso del suelo (minería, vías, proyectos) se requiere **sustracción**, que decide el **Ministerio de Ambiente**, no la CAR.''',
  'Ley 2 de 1959; Decreto 1076 de 2015; Resolución 110 de 2022 (sustracción)', '7 reservas; sustrae el Ministerio.'),
P('P038', 'bosques', '¿Qué categorías de áreas protegidas existen y cuáles puede declarar la CAR?', '''
**Públicas del SINAP:**
- Sistema de **Parques Nacionales Naturales** (los declara el Ministerio y los administra Parques Nacionales).
- **Reservas forestales protectoras** (nacionales o regionales).
- **Parques naturales regionales.**
- **Distritos de manejo integrado.**
- **Distritos de conservación de suelos.**
- **Áreas de recreación.**

**Privada:** **Reservas naturales de la sociedad civil** (las registra Parques Nacionales).

La **CAR declara las de carácter regional**: reservas forestales protectoras regionales, parques naturales regionales, distritos de manejo integrado, distritos de conservación de suelos y áreas de recreación.''',
  'Decreto 1076 de 2015, arts. 2.2.2.1.2.1 y ss. (Decreto 2372 de 2010)', 'La CAR declara lo regional; lo nacional, el Ministerio.'),
P('P039', 'bosques', '¿La deforestación es delito en Colombia?', '''
**Sí.** La **Ley 2111 de 2021** incorporó al Código Penal el delito de **deforestación** (art. 330A) y el de **promoción y financiación de la deforestación** (art. 330B), entre otros delitos ambientales.

Una misma tala ilegal puede dar lugar, **a la vez**, a:
- **medida preventiva y sanción administrativa** de la CAR (Ley 1333), y
- **proceso penal**: la CAR debe **denunciar** ante la Fiscalía cuando los hechos pueden constituir delito.''',
  'Ley 2111 de 2021; Código Penal, arts. 330A y 330B; Ley 1333 de 2009', 'Tala ilegal: sanción de la CAR + denuncia penal.'),
P('P040', 'bosques', '¿Qué es la compensación por pérdida de biodiversidad?', '''
Son las **acciones** que debe ejecutar quien causa **impactos residuales** sobre ecosistemas naturales (los que no se pudieron evitar, corregir ni mitigar), para que la pérdida se compense con **ganancias equivalentes** de biodiversidad: **preservación**, **restauración** o **uso sostenible** en áreas ecológicamente equivalentes.

Sigue la **jerarquía de la mitigación**: primero **evitar**, luego **minimizar**, luego **corregir** y, al final, **compensar**.''',
  'Manual de compensaciones del componente biótico (Resolución 256 de 2018)', 'Evitar, minimizar, corregir y, solo al final, compensar.', v=False),
P('P041', 'bosques', '¿Quién monitorea la deforestación en Colombia?', '''
El **IDEAM**, mediante el **Sistema de Monitoreo de Bosques y Carbono (SMByC)**, que produce:

- las **cifras oficiales anuales** de superficie deforestada, y
- **alertas tempranas de deforestación** periódicas, que identifican los núcleos activos.

La CAR usa esas alertas para **priorizar** visitas de control y operativos.''',
  'IDEAM · Sistema de Monitoreo de Bosques y Carbono', 'Cifras y alertas: IDEAM (SMByC).', v=False),
P('P042', 'bosques', 'Un predio tiene bosque natural y el propietario quiere convertirlo en potrero. ¿Qué debe saber?', '''
- Remover bosque natural requiere **permiso de aprovechamiento forestal** de la CAR, que solo procede si el uso del suelo lo permite y no se trata de un área protegida, una ronda o una zona de reserva.
- Si el predio está en **reserva forestal de Ley 2**, se requiere además **sustracción** del Ministerio.
- Si está en **páramo delimitado**, la ampliación de la frontera agropecuaria está **prohibida**.
- Talar sin permiso: **medida preventiva**, **sanción** y posible **delito de deforestación**.''',
  'Decreto 1076 de 2015, art. 2.2.1.1.3.1 y ss.; Ley 2 de 1959; Ley 1930 de 2018; Ley 2111 de 2021', 'Bosque a potrero: permiso, revisar reserva y páramo; sin permiso, sanción y delito.'),

# ===================== Páramos =====================
P('P043', 'paramos', '¿Qué es un páramo y quién lo delimita?', '''
Es un **ecosistema de alta montaña** ubicado entre el **límite superior del bosque andino** y, si existe, el **límite inferior de los glaciares**. Predominan **pajonales, frailejones, matorrales, prados y chuscales**.

- Lo **delimita el Ministerio de Ambiente**, a escala **1:25.000** o la disponible.
- Parte del **área de referencia del Instituto Humboldt** y de los estudios de las autoridades ambientales regionales.
- Si se aparta de esa área de referencia, debe justificarlo con un **criterio científico que dé mayor protección**.''',
  'Ley 1930 de 2018, arts. 3 y 4', 'Delimita el Ministerio, a 1:25.000, sobre el área de referencia del Humboldt.'),
P('P044', 'paramos', '¿Qué actividades están prohibidas en los páramos?', '''
La Ley 1930 prohíbe, entre otras:

- **minería** (exploración y explotación);
- **hidrocarburos** (exploración y explotación) y **refinerías**;
- **expansión urbana y suburbana**;
- **nuevas vías**;
- **maquinaria pesada** en actividades agropecuarias;
- **disposición, manejo y quema de residuos** sólidos o peligrosos;
- **especies invasoras** y organismos genéticamente modificados;
- **quemas** y **talas** (salvo las necesarias para la conservación, autorizadas);
- **degradación de la cobertura vegetal nativa**;
- los demás usos **incompatibles** con la conservación y el plan de manejo.''',
  'Ley 1930 de 2018, art. 5', 'Ni minas, ni petróleo, ni vías nuevas, ni ciudad, ni quemas.'),
P('P045', 'paramos', '¿Qué pasa con los campesinos y mineros que ya estaban en el páramo?', '''
- **Actividades agropecuarias de bajo impacto:** pueden **continuar** con **buenas prácticas** ambientales y siguiendo los lineamientos de los ministerios de Agricultura y Ambiente.
- **Actividades agropecuarias de alto impacto:** entran en programas de **sustitución y reconversión**, **gradual**, con tiempo y medios para adaptarse.
- **Pequeños mineros tradicionales** que operaban antes del **16 de junio de 2011** dentro del páramo delimitado: programas de sustitución y reconversión.

Los diseñan los ministerios de Agricultura y de Minas con las entidades territoriales y las CAR, bajo la dirección del Ministerio de Ambiente.''',
  'Ley 1930 de 2018, art. 10', 'Bajo impacto sigue; alto impacto se reconvierte, de forma gradual.'),
P('P046', 'paramos', 'Una vez delimitado el páramo, ¿qué debe hacer la CAR y en qué plazo?', '''
- **Elaborar, adoptar e implementar el plan de manejo ambiental** del páramo de su jurisdicción.
- **Plazo:** **no más de 4 años** desde la delimitación.
- **Horizonte de implementación:** **mínimo 10 años**.
- **Actualización:** cada **5 años**.
- Con **participación** de las comunidades y siguiendo los lineamientos del Ministerio.''',
  'Ley 1930 de 2018, art. 6', 'Delimitado → plan de manejo en 4 años, para 10, actualizado cada 5.'),
P('P047', 'paramos', '¿Qué régimen aplica si un páramo se traslapa con un área protegida?', '''
Se aplica el **régimen ambiental más estricto** de los dos. Por ejemplo, si una parte del páramo está dentro de un parque natural regional, rigen las prohibiciones de la Ley 1930 **y** las restricciones del plan de manejo del parque, en lo que sea más protector.''',
  'Ley 1930 de 2018, art. 5, par. 1', 'Traslape: gana la regla más estricta.'),
P('P048', 'paramos', '¿Por qué los páramos son tan importantes para el agua?', '''
- **Regulan** el ciclo hidrológico: el suelo y la vegetación (frailejones, musgos, turberas) **retienen** el agua de lluvia y niebla y la **liberan lentamente**, manteniendo caudales en época seca.
- Son **nacimientos** de ríos que abastecen acueductos; en Cundinamarca, buena parte del agua de la sabana y de Bogotá depende de páramos como Chingaza, Sumapaz y Guerrero.
- La **Ley 99** ordena que **páramos, subpáramos, nacimientos de agua y zonas de recarga de acuíferos** sean objeto de **protección especial**.''',
  'Ley 99 de 1993, art. 1, num. 4; Ley 1930 de 2018, art. 1', 'Páramo = esponja que regula el agua.'),

# ===================== RECURSO AIRE Y RESIDUOS · Emisiones =====================
P('P049', 'emisiones', '¿Qué es el permiso de emisiones atmosféricas y cuánto dura?', '''
Es el permiso que otorga la autoridad ambiental para que una **fuente fija** emita contaminantes al aire **dentro de los límites** de la norma.

- **Vigencia:** **no mayor de 5 años**.
- Se puede exigir **póliza** de cumplimiento.
- Se puede **ceder**, pero la cesión solo tiene efectos cuando se **comunica** a la autoridad.
- La resolución fija las fuentes, los puntos de emisión, las obligaciones y el plan de contingencia.''',
  'Decreto 1076 de 2015, arts. 2.2.5.1.7.1 a 2.2.5.1.7.10', 'Emisiones: máximo 5 años (vertimientos: 10).'),
P('P050', 'emisiones', '¿Qué actividades requieren permiso de emisiones atmosféricas?', '''
Entre otras (art. 2.2.5.1.7.2):

- descargas de humos, gases, vapores, polvos o partículas por **ductos o chimeneas** de establecimientos industriales, comerciales o de servicio;
- **emisiones fugitivas o dispersas** de la **minería a cielo abierto**;
- **quemas abiertas controladas** en zonas rurales;
- **incineración de residuos**;
- operación de **calderas** o **incineradores**;
- **plantas termoeléctricas**;
- las industrias y actividades que señale el Ministerio, con los **umbrales** de producción o consumo de combustible de la **Resolución 619 de 1997**.''',
  'Decreto 1076 de 2015, art. 2.2.5.1.7.2; Resolución 619 de 1997', 'Chimenea, minería a cielo abierto, calderas, incineradores, termoeléctricas.'),
P('P051', 'emisiones', '¿Qué normas fijan los límites de emisión de las fuentes fijas y cómo se miden?', '''
- **Resolución 909 de 2008:** estándares de emisión admisibles para **fuentes fijas** por actividad industrial.
- **Protocolo para el control y vigilancia de la contaminación atmosférica generada por fuentes fijas** (Resolución 760 de 2010, ajustado por la Resolución 2153 de 2010): métodos de muestreo, frecuencia de mediciones y altura de chimeneas.
- Las mediciones las hacen **laboratorios acreditados** y se reportan a la autoridad ambiental.''',
  'Resolución 909 de 2008; Resoluciones 760 y 2153 de 2010', 'Límites: Res. 909. Cómo medir: el Protocolo.', v=False),
P('P052', 'emisiones', '¿Qué son los olores ofensivos y cómo se controlan?', '''
Son olores generados por sustancias o actividades que causan **molestia** a la comunidad (rellenos, porcícolas, plantas de rendering, curtiembres).

- La **Resolución 1541 de 2013** fija los **niveles permisibles** de calidad del aire o de inmisión para sustancias de olores ofensivos y el procedimiento de evaluación.
- Ante quejas, la autoridad ambiental puede exigir un **Plan de Reducción del Impacto por Olores Ofensivos (PRIO)**.''',
  'Resolución 1541 de 2013 (Minambiente)', 'Olor que molesta: Res. 1541 y PRIO.', v=False),
P('P053', 'emisiones', '¿Qué norma regula las emisiones de los vehículos?', '''
La **Resolución 762 de 2022** fija los **límites máximos permisibles de emisión** de contaminantes para **fuentes móviles** (vehículos con motor a gasolina, diésel y gas) y derogó, en lo pertinente, la Resolución 910 de 2008.

El control se hace en la **revisión técnico-mecánica y de emisiones** (centros de diagnóstico automotor) y en operativos en vía con las autoridades de tránsito y ambientales.''',
  'Resolución 762 de 2022 (Minambiente)', 'Carros: Res. 762 de 2022.'),
P('P054', 'emisiones', '¿Se pueden hacer quemas abiertas?', '''
La regla general es la **prohibición** de las **quemas abiertas**, en particular la **quema de residuos sólidos** y de llantas, baterías y otros materiales contaminantes.

Las **quemas abiertas controladas** en zonas rurales para actividades agrícolas o de manejo solo proceden en los casos y con las condiciones que fija la reglamentación y, cuando aplica, con **permiso**. En **páramos**, las quemas están **prohibidas**.''',
  'Decreto 1076 de 2015, arts. 2.2.5.1.3.12 a 2.2.5.1.3.14; Ley 1930 de 2018, art. 5', 'Quemar basura: prohibido. Quema agrícola: solo controlada y regulada.', v=False),

# ===================== Calidad del aire =====================
P('P055', 'calidad', '¿Qué establece la Resolución 2254 de 2017?', '''
Es la **norma de calidad del aire ambiente**: fija los **niveles máximos permisibles** de los contaminantes criterio (rigen desde el 1 de enero de 2018):

| Contaminante | Anual | 24 horas |
|---|---|---|
| **PM10** | 50 µg/m³ | 75 µg/m³ |
| **PM2,5** | 25 µg/m³ | 37 µg/m³ |

Los valores de 24 horas (75 y 37) rigen **desde el 1 de julio de 2018**. También fija límites para SO₂, NO₂, O₃ y CO, y para contaminantes tóxicos como el benceno.

Derogó las Resoluciones 601 de 2006 y 610 de 2010.''',
  'Resolución 2254 de 2017 (Minambiente), arts. 2 y 3', 'PM10: 50 anual y 75 diario. PM2,5: 25 anual y 37 diario.'),
P('P056', 'calidad', '¿Qué metas fija la norma de calidad del aire para 2030?', '''
Desde el **1 de enero de 2030** los niveles serán más exigentes:

| Contaminante | Nivel máximo 2030 | Tiempo |
|---|---|---|
| PM10 | 30 µg/m³ | Anual |
| PM2,5 | 15 µg/m³ | Anual |
| SO₂ | 20 µg/m³ | 24 horas |
| NO₂ | 40 µg/m³ | Anual |''',
  'Resolución 2254 de 2017, art. 3', '2030: PM10 30 y PM2,5 15 (anuales).'),
P('P057', 'calidad', '¿Qué son los niveles de prevención, alerta y emergencia?', '''
Son **umbrales de concentración** que, al superarse, permiten a la autoridad ambiental **declarar** un estado excepcional y activar medidas (restricciones, información a la población, coordinación con salud).

Ejemplo, promedio de 24 horas:

| Contaminante | Prevención | Alerta | Emergencia |
|---|---|---|---|
| PM10 | 155-254 | 255-354 | ≥ 355 |
| PM2,5 | 38-55 | 56-150 | ≥ 151 |

Valores en µg/m³.''',
  'Resolución 2254 de 2017, art. 10 y Tabla 4', 'PM2,5 diario de 38 en adelante: prevención.'),
P('P058', 'calidad', '¿Qué es el índice de calidad del aire (ICA)?', '''
Es un **indicador** que traduce las concentraciones medidas a una **escala de colores** fácil de comunicar al público:

| Color | Estado |
|---|---|
| Verde | Buena |
| Amarillo | Aceptable |
| Naranja | Dañina para grupos sensibles |
| Rojo | Dañina para la salud |
| Púrpura | Muy dañina |
| Marrón | Peligrosa |

Las autoridades ambientales lo calculan y publican con base en sus estaciones de monitoreo.''',
  'Resolución 2254 de 2017', 'Verde, amarillo, naranja, rojo, púrpura, marrón.', v=False),
P('P059', 'calidad', '¿Quién mide la calidad del aire y a dónde se reporta?', '''
- Las **autoridades ambientales** operan los **Sistemas de Vigilancia de la Calidad del Aire (SVCA)**, con estaciones de monitoreo.
- Los resultados se reportan al **Subsistema de Información sobre Calidad del Aire (SISAIRE)**, que administra el IDEAM.
- Cuando se superan los niveles máximos, la autoridad ambiental **informa a las autoridades de salud** y a los demás organismos responsables de la gestión del riesgo.''',
  'Resolución 2254 de 2017', 'SVCA mide; SISAIRE consolida; salud se entera.'),
P('P060', 'calidad', '¿Qué diferencia hay entre una norma de emisión y una norma de calidad del aire?', '''
| | Norma de **emisión** | Norma de **calidad del aire** (inmisión) |
|---|---|---|
| Qué mide | Lo que sale de **una fuente** (chimenea, vehículo) | Lo que **respira la población** en el ambiente |
| Dónde | En el ducto o el tubo de escape | En estaciones de monitoreo |
| Ejemplo | Resolución 909 de 2008; Resolución 762 de 2022 | Resolución 2254 de 2017 |

Una empresa puede cumplir su norma de emisión y, aun así, la zona superar la norma de calidad por la suma de muchas fuentes.''',
  'Resoluciones 909 de 2008, 762 de 2022 y 2254 de 2017', 'Emisión = la fuente; calidad = el aire que se respira.'),

# ===================== Ruido =====================
P('P061', 'ruido', '¿Qué norma regula el ruido y qué horarios usa?', '''
La **Resolución 627 de 2006** fija la **norma nacional de emisión de ruido y ruido ambiental**.

| Horario | Desde | Hasta |
|---|---|---|
| **Diurno** | 7:01 | 21:00 |
| **Nocturno** | 21:01 | 7:00 |

Los niveles se expresan en **decibeles ponderados A, dB(A)**.''',
  'Resolución 627 de 2006, arts. 2 y 3', 'Día: 7:01 a 21:00. Noche: 21:01 a 7:00.'),
P('P062', 'ruido', '¿Cuáles son algunos estándares máximos de emisión de ruido?', '''
| Sector | Ejemplo de uso | Día dB(A) | Noche dB(A) |
|---|---|---|---|
| **A. Tranquilidad y silencio** | Hospitales, bibliotecas, guarderías, sanatorios, hogares geriátricos | 55 | 50 |
| **B. Tranquilidad y ruido moderado** | Zonas residenciales, hoteles; universidades y colegios; parques urbanos | 65 | 55 |
| **C. Ruido intermedio restringido** | Zonas industriales | 75 | 75 |

Si el ruido de un sector **trasciende** a uno vecino, se aplica el estándar del sector **más restrictivo**.''',
  'Resolución 627 de 2006, art. 9, Tabla 1', 'Hospital 55/50; vivienda 65/55; industria 75/75.'),
P('P063', 'ruido', '¿Qué diferencia hay entre emisión de ruido y ruido ambiental?', '''
- **Emisión de ruido:** el **aporte de una fuente específica** (un bar, una fábrica), calculado descontando el **ruido residual**. Sirve para **verificar** si esa fuente cumple y, si no, para la **medida preventiva** o la **sanción**.
- **Ruido ambiental:** el **nivel global** de ruido en un sector, de todas las fuentes. Sirve para **diagnóstico**, **mapas de ruido** y **planes de descontaminación**.''',
  'Resolución 627 de 2006, arts. 7 y 8', 'Emisión = una fuente; ambiental = todo el sector.'),
P('P064', 'ruido', 'Un vecino se queja del ruido de un bar en un municipio de Cundinamarca. ¿Quién actúa?', '''
Pueden actuar **dos autoridades**, cada una en lo suyo:

- **La autoridad ambiental (la CAR):** mide la **emisión de ruido** con sonómetro calibrado según la Resolución 627 y, si se superan los estándares, impone **medida preventiva** y adelanta el **sancionatorio ambiental**.
- **La Policía y el alcalde:** atienden el **comportamiento contrario a la convivencia** por ruido que afecta a los vecinos (Código Nacional de Seguridad y Convivencia, Ley 1801 de 2016).

Ambas actuaciones pueden darse al mismo tiempo.''',
  'Resolución 627 de 2006, arts. 28 y 29; Ley 1801 de 2016, art. 33', 'Medir y sancionar: CAR. Convivencia: Policía.', v=False),
P('P065', 'ruido', '¿Se puede operar maquinaria industrial en zonas residenciales u hospitalarias?', '''
**No.** Está **prohibida la emisión de ruido por máquinas industriales** en los sectores clasificados como **A** (tranquilidad y silencio) y **B** (tranquilidad y ruido moderado).

Además, los responsables de fuentes de ruido deben **impedir que perturben** a la vecindad y usar sistemas de **mitigación**.''',
  'Decreto 1076 de 2015, arts. 2.2.5.1.5.4 y ss. (Decreto 948 de 1995)', 'Máquina industrial: nunca en sectores A ni B.'),
P('P066', 'ruido', '¿Qué son los mapas de ruido?', '''
Son representaciones cartográficas de los **niveles de ruido ambiental** de un territorio, en horario diurno y nocturno. Sirven para identificar **zonas críticas** y formular **planes de descontaminación por ruido**.

Los elaboran las **autoridades ambientales**, prioritariamente para los municipios de mayor población, con la periodicidad que fija la Resolución 627 de 2006.''',
  'Resolución 627 de 2006, Capítulo IV', 'Mapa de ruido → zonas críticas → plan de descontaminación.', v=False),

# ===================== Residuos =====================
P('P067', 'residuos', '¿Cómo se clasifican los generadores de residuos peligrosos (RESPEL) y quién debe registrarse?', '''
| Categoría | Cantidad generada (media móvil de 6 meses) |
|---|---|
| **Gran generador** | ≥ 1.000 kg/mes |
| **Mediano generador** | ≥ 100 y < 1.000 kg/mes |
| **Pequeño generador** | ≥ 10 y < 100 kg/mes |

- Quien genera **menos de 10 kg/mes** está **exento del registro**, aunque la autoridad ambiental puede exigirlo si hay una problemática diagnosticada.
- El registro se hace ante la **autoridad ambiental** de la jurisdicción (la CAR), que **reporta al IDEAM** cada año, en enero.''',
  'Decreto 1076 de 2015, arts. 2.2.6.1.6.1 y 2.2.6.1.6.2 (mod. Decreto 766 de 2026); Resolución 0839 de 2023', '1.000 / 100 / 10 kg al mes; menos de 10, exento.'),
P('P068', 'residuos', '¿Cuáles son las principales obligaciones de un generador de residuos peligrosos?', '''
- **Plan de gestión integral** de sus RESPEL.
- **Caracterizar**, **identificar** y **etiquetar** los residuos.
- **Almacenar** en condiciones seguras **máximo 12 meses**.
- **Entregar** solo a **gestores con licencia ambiental**, con transporte autorizado, y conservar las **certificaciones** de aprovechamiento, tratamiento o disposición final.
- Su **responsabilidad subsiste** hasta que el residuo sea aprovechado o dispuesto de forma definitiva.''',
  'Decreto 1076 de 2015, arts. 2.2.6.1.3.1 y ss. (Decreto 4741 de 2005)', 'Plan, etiqueta, 12 meses máximo, gestor licenciado, certificado.'),
P('P069', 'residuos', '¿Quién es gran generador de residuos de construcción y demolición (RCD) y qué debe hacer?', '''
Es **gran generador** quien desarrolla una obra que requiere **licencia de construcción** (o de intervención del espacio público) o **licencia ambiental**, con **área construida igual o superior a 2.000 m²**.

Debe:
- **Inscribirse** ante la **autoridad ambiental** antes de iniciar;
- formular e implementar el **Programa de Manejo Ambiental de RCD**;
- cumplir las **metas de aprovechamiento** de RCD;
- **informar a la autoridad**, al menos **30 días calendario antes**, la entrega de RCD aprovechable a un receptor, y reportar su cumplimiento.''',
  'Resolución 0472 de 2017 (mod. Resolución 1257 de 2021)', 'Obra de 2.000 m² o más: gran generador, inscripción y programa de RCD.'),
P('P070', 'residuos', '¿Quién hace el PGIRS y qué papel tiene la CAR en los residuos ordinarios?', '''
- El **Plan de Gestión Integral de Residuos Sólidos (PGIRS)** lo **formulan, adoptan e implementan los municipios y distritos** (Decreto 1077 de 2015; Resolución 0754 de 2014).
- La **CAR** no presta el servicio de aseo, pero:
  - otorga la **licencia ambiental** de los **rellenos sanitarios** y hace su **seguimiento**;
  - hace **control y seguimiento** a los aspectos ambientales del PGIRS;
  - controla botaderos a cielo abierto y vertimientos de lixiviados.''',
  'Decreto 1077 de 2015; Resolución 0754 de 2014; Decreto 1076 de 2015, art. 2.2.2.3.2.3', 'Municipio: PGIRS. CAR: licencia y control del relleno.'),
P('P071', 'residuos', '¿Qué es la responsabilidad extendida del productor (posconsumo)?', '''
Es la obligación de **fabricantes e importadores** de hacerse cargo de sus productos **al final de su vida útil**, mediante **planes de gestión de devolución posconsumo** o sistemas de recolección selectiva. Ejemplos:

- **Envases y empaques:** Resolución 1407 de 2018 (mod. Resolución 1342 de 2020).
- **Llantas usadas:** Resolución 1326 de 2017.
- **Residuos de aparatos eléctricos y electrónicos (RAEE):** Ley 1672 de 2013.
- Medicamentos vencidos, baterías plomo-ácido, pilas, bombillas y plaguicidas, con sus resoluciones propias.

El consumidor debe **entregar** estos residuos en los puntos o mecanismos de devolución.''',
  'Resoluciones 1407 de 2018, 1326 de 2017; Ley 1672 de 2013; Decreto 1076, art. 2.2.6.1.4.1', 'El que lo vende responde por su residuo.', v=False),
P('P072', 'residuos', '¿Qué establece la Ley 2232 de 2022 sobre plásticos de un solo uso?', '''
Prohíbe de forma **gradual** la **introducción al mercado, comercialización y distribución** de una lista de **14 grupos de productos** fabricados con plásticos de un solo uso, incluidos los oxodegradables:

- un primer grupo (numerales 1, 2, 3, 6, 7 y 11 del art. 5) a los **2 años** de su vigencia, es decir, desde **julio de 2024**;
- el resto (numerales 4, 5, 8, 9, 10, 12, 13 y 14) a los **8 años**, es decir, desde **julio de 2030**.

Mientras tanto, quienes los comercializan deben hacer la **sustitución gradual** por alternativas sostenibles. La Corte Constitucional declaró razonables esos plazos (C-194 de 2023).''',
  'Ley 2232 de 2022, arts. 4 a 6; Sentencia C-194 de 2023', 'Plásticos de un solo uso: unos prohibidos desde 2024, el resto desde 2030.'),
]

# ===================== M23 · Casos estilo examen (uno por subtema) =====================
m23_qs = [
MQ('X23a01', 'Un floricultor de Tocancipá capta agua de una quebrada con una motobomba para regar su cultivo. Cuando el profesional de la CAR llega a la visita, el floricultor afirma que no necesita concesión porque «el agua es de todos» y la toma «solo para regar». Muestra el recibo del predial al día.',
   'Ante esta situación, el profesional debe',
   ('explicarle que ese uso exige concesión y documentar la captación para la actuación que corresponda', 'Con derivación y motobomba para producir no hay uso por ministerio de la ley: Decreto-Ley 2811, arts. 86 y 88.'),
   [('aceptar su explicación, porque el riego es un uso por ministerio de la ley que no requiere trámite', 'El ministerio de la ley no cubre derivaciones con máquinas.'),
    ('indicarle que basta con pagar la tasa por utilización de aguas para quedar al día', 'El cobro de la tasa no legaliza la captación.'),
    ('remitir el caso a la alcaldía, porque el predial es un asunto municipal', 'Competencia ajena; el predial no tiene que ver.')],
   'Decreto-Ley 2811 de 1974', 'arts. 86 y 88', 'D1076C', b=3, f='quesigue', r='Motobomba para producir = concesión.'),
MQ('X23a02', 'Una fábrica de alimentos en Cajicá vierte sus aguas residuales tratadas a un canal que desemboca en el río. Tiene permiso de vertimiento vigente y la última caracterización cumple todos los límites de la Resolución 631. El gerente pregunta por qué le siguen facturando tasa retributiva.',
   'El profesional le explica que la tasa retributiva',
   ('se cobra por la carga contaminante vertida, aunque se tenga permiso y se cumpla la norma', 'Ley 99, art. 42: el sujeto pasivo es todo usuario con vertimientos puntuales.'),
   [('solo procede cuando el usuario supera los límites de la Resolución 631', 'Confunde tasa con sanción.'),
    ('se suspende mientras el permiso de vertimiento esté vigente', 'El permiso no exime de la tasa.'),
    ('la cobra el municipio, no la CAR, por tratarse de un canal', 'La cobra la autoridad ambiental.')],
   'Ley 99 de 1993', 'art. 42', 'TASAS', b=3, f='quepasa', r='La tasa se paga por lo que llega al agua, cumpla o no.'),
MQ('X23a03', 'El alcalde de un municipio de la cuenca del río Bogotá propone en el ajuste del POT un nuevo suelo de expansión urbana en una zona que el POMCA adoptado definió como de conservación. Argumenta que el POT es la norma que aprueba el concejo y que debe prevalecer.',
   'Frente a esa propuesta, la CAR debe advertir que',
   ('el POMCA es determinante ambiental de superior jerarquía y el POT debe acogerlo', 'Decreto 1076, art. 2.2.3.1.5.6; Ley 388, art. 10.'),
   [('el POT prevalece porque lo aprueba una corporación de elección popular', 'Invierte la jerarquía.'),
    ('la zonificación del POMCA es indicativa y el municipio puede cambiarla', 'Es vinculante para el POT.'),
    ('basta con compensar la pérdida de conservación con una siembra de árboles', 'Atajo; no sustituye la determinante.')],
   'Decreto 1076 de 2015', 'art. 2.2.3.1.5.6', 'D1076PL', b=4, f='mejor', r='POMCA manda sobre el POT.'),
MQ('X23a04', 'En un retén en la vía a La Mesa, la Policía encuentra a un comerciante que lleva un mono aullador en una jaula. El comerciante dice que lo compró en un mercado y que lo quiere como mascota para sus hijos. La Policía llama a la CAR.',
   'La actuación correcta de la CAR es',
   ('recibir el animal en un centro de atención y valoración e iniciar la actuación por tenencia ilegal', 'Aprehensión preventiva, valoración y disposición; Ley 1333.'),
   [('dejarlo con el comerciante como tenedor, porque lo compró de buena fe en un mercado', 'La compra no legaliza la procedencia.'),
    ('liberarlo de inmediato en el bosque más cercano para evitarle estrés', 'Sin valoración la liberación puede ser fatal y no es su hábitat.'),
    ('remitir el caso solo a la Fiscalía, porque es un delito y no un asunto ambiental', 'Es ambas cosas; la CAR actúa.')],
   'Ley 1333 de 2009', 'arts. 36 y 38', 'L1333', b=3, f='quesigue', r='Fauna silvestre ilegal: aprehender, valorar, decidir.'),
MQ('X23a05', 'Una junta de acción comunal de Fusagasugá pide a la CAR permiso para talar un eucalipto aislado de gran tamaño en el parque del barrio, porque sus raíces están levantando el andén y una rama cayó sobre un carro. El presidente de la junta quiere que la tala se haga este fin de semana.',
   'Para atender la solicitud, la CAR debe',
   ('hacer la visita técnica y, si se justifica, autorizar la tala con la compensación que corresponda', 'Decreto 1076, arts. 2.2.1.1.9.1 y ss.'),
   [('negarla, porque los árboles urbanos no se pueden talar', 'Se pueden, con autorización.'),
    ('decirle que no necesita autorización porque el árbol es de un parque público', 'Los árboles aislados requieren autorización.'),
    ('remitirla al Ministerio de Ambiente, que autoriza las talas en parques', 'Competencia ajena.')],
   'Decreto 1076 de 2015', 'art. 2.2.1.1.9.1 y ss.', '', b=3, f='quien', r='Árbol aislado: visita, autorización y compensación.'),
MQ('X23a06', 'Un propietario de un predio en la vereda alta de un municipio del Guavio quiere talar 5 hectáreas de bosque natural para sembrar papa. El predio está dentro de la reserva forestal de Ley 2 de 1959. Dice que ya habló con el alcalde y tiene su visto bueno.',
   'El profesional de la CAR le indica que',
   ('además del permiso de aprovechamiento, requiere sustracción de la reserva por parte del Ministerio', 'Ley 2 de 1959 y Resolución 110 de 2022.'),
   [('el visto bueno del alcalde es suficiente porque el uso del suelo lo define el municipio', 'El alcalde no sustrae reservas.'),
    ('la CAR puede sustraer la reserva en el mismo permiso de aprovechamiento', 'La sustracción es del Ministerio.'),
    ('puede talar si siembra el doble de árboles en otro lugar', 'Atajo; no reemplaza la sustracción.')],
   'Ley 2 de 1959', '', '', b=4, f='quien', r='Reserva de Ley 2: sustrae el Ministerio.'),
MQ('X23a07', 'En un páramo delimitado de Cundinamarca, un campesino tiene desde hace 20 años un cultivo de papa de bajo impacto. Un ingeniero de una empresa le ofrece abrir una vía nueva para sacar la cosecha y le dice que la CAR puede darle un permiso porque la vía «es para el campo».',
   'Sobre estas dos situaciones, la CAR debe indicar que',
   ('el cultivo de bajo impacto puede seguir con buenas prácticas, pero la vía nueva está prohibida', 'Ley 1930, arts. 5 y 10.'),
   [('ambas actividades están prohibidas y el cultivo debe erradicarse de inmediato', 'La ley permite el bajo impacto y ordena transición gradual.'),
    ('ambas pueden continuar si el campesino tramita una licencia ambiental', 'La vía nueva está prohibida sin excepción de licencia.'),
    ('la vía se permite si es de uso agropecuario y no supera cierto ancho', 'Razón legal falsa.')],
   'Ley 1930 de 2018', 'arts. 5 y 10', '', b=4, f='mejor', r='Páramo: bajo impacto sigue; vía nueva, nunca.'),
MQ('X23a08', 'Una ladrillera de Nemocón tiene tres hornos con chimenea. Solicita a la CAR la renovación de su permiso de emisiones atmosféricas y pide que esta vez se lo otorguen por 10 años, «igual que el permiso de vertimientos de la empresa vecina».',
   'Sobre el término solicitado, la CAR debe responder que',
   ('el permiso de emisiones no puede superar 5 años', 'Decreto 1076, art. 2.2.5.1.7.5, num. 5.'),
   [('puede otorgarse por 10 años, como el de vertimientos', 'Confunde los términos de dos permisos.'),
    ('el permiso de emisiones es indefinido mientras no cambie la actividad', 'Tiene un máximo legal.'),
    ('el término lo fija libremente la CAR según la capacidad de los hornos', 'Hay un tope de 5 años.')],
   'Decreto 1076 de 2015', 'art. 2.2.5.1.7.5', '', b=2, f='cuando', r='Emisiones: máximo 5 años.'),
MQ('X23a09', 'La estación de monitoreo de la CAR en Soacha registra un promedio de 24 horas de PM2,5 de 48 µg/m³ en un día de febrero. Un funcionario propone esperar a tener el promedio anual antes de hacer cualquier anuncio, porque «la norma se evalúa en el año».',
   'Frente a ese registro, la actuación correcta es',
   ('reconocer que supera el límite diario y el umbral de prevención, e informar a salud y a la población', 'Resolución 2254: 37 µg/m³ diario; prevención 38-55.'),
   [('esperar el promedio anual, porque solo el anual tiene valor normativo', 'El límite de 24 horas también es norma.'),
    ('declarar emergencia ambiental, porque cualquier exceso equivale a emergencia', 'La emergencia empieza en 151 para PM2,5.'),
    ('descartar el dato, porque febrero es temporada seca', 'Inacción con excusa técnica.')],
   'Resolución 2254 de 2017', 'arts. 2 y 10', '', b=4, f='quepasa', r='PM2,5 diario: 37 es el límite; 38 abre prevención.'),
MQ('X23a10', 'Vecinos de un barrio residencial de Zipaquirá se quejan de una discoteca. La CAR mide la emisión de ruido a las 11 de la noche y obtiene 68 dB(A) corregidos frente a una vivienda. El dueño alega que antes de las 12 de la noche el ruido está permitido.',
   'Con esa medición, el profesional debe concluir que',
   ('el horario ya es nocturno y la emisión supera el estándar residencial de 55 dB(A)', 'Resolución 627: nocturno desde las 21:01; sector B residencial 55 de noche.'),
   [('la emisión cumple porque hasta medianoche rige el estándar diurno de 65', 'El diurno termina a las 21:00.'),
    ('la emisión cumple porque las discotecas pertenecen al sector de ruido intermedio', 'Si trasciende a residencial, rige el más restrictivo.'),
    ('el asunto es solo de la Policía y la medición de la CAR no tiene efectos', 'La CAR sí es competente para la emisión de ruido.')],
   'Resolución 627 de 2006', 'arts. 2 y 9', '', b=4, f='quepasa', r='Después de las 21:00 es noche; vivienda de noche: 55.'),
MQ('X23a11', 'Un taller automotriz de Facatativá genera en promedio 60 kg/mes de aceites usados y filtros contaminados. El dueño pregunta a la CAR si debe inscribirse en el registro de generadores de residuos peligrosos y en qué categoría quedaría.',
   'Se le debe responder que',
   ('debe inscribirse como pequeño generador, porque genera entre 10 y 100 kg al mes', 'Decreto 1076, arts. 2.2.6.1.6.1 (mod. Decreto 766 de 2026, remite a la Resolución 0839 de 2023) y 2.2.6.1.6.2.'),
   [('está exento, porque solo se registran quienes generan más de 100 kg al mes', 'El umbral de exención es 10 kg.'),
    ('debe inscribirse como mediano generador, porque los aceites son residuos de alto riesgo', 'La categoría depende de la cantidad.'),
    ('debe inscribirse ante el IDEAM, que es quien lleva el registro nacional', 'Se inscribe ante la CAR, que reporta al IDEAM.')],
   'Decreto 1076 de 2015', 'art. 2.2.6.1.6.2', '', b=3, f='quien', r='10-100 kg/mes: pequeño; se inscribe en la CAR.'),
MQ('X23a12', 'Una constructora inicia en Chía un conjunto residencial de 8.000 m² construidos, con licencia de construcción. El residente de obra dice que los escombros los recogerá «el volquetero de siempre» y que no hace falta avisar a nadie porque el municipio ya aprobó la licencia.',
   'Sobre la gestión de los RCD, la CAR debe indicar que la constructora',
   ('es gran generador y debe inscribirse y presentar el programa de manejo de RCD ante la autoridad ambiental', 'Resolución 0472 de 2017, mod. Resolución 1257 de 2021.'),
   [('no tiene obligaciones ambientales porque la licencia de construcción ya incluye los escombros', 'La licencia urbanística no reemplaza las obligaciones de RCD.'),
    ('solo debe cumplir obligaciones si la obra supera 10.000 m²', 'El umbral es 2.000 m².'),
    ('puede entregar los RCD a cualquier transportador si conserva las facturas', 'Debe entregarlos a gestores y cumplir metas de aprovechamiento.')],
   'Resolución 0472 de 2017', 'art. 2', '', b=3, f='quien', r='2.000 m² o más: gran generador de RCD.'),
]

m23_micro = [
L('M23L1', 'Recurso hídrico en cifras', '''
| Tema | Dato clave | Norma |
|---|---|---|
| Concesión de aguas | Hasta **10 años**; servicios públicos u obras de interés social, hasta **50** | Decreto 1076, art. 2.2.3.2.7.4 |
| Prioridad | **Consumo humano colectivo** primero | Art. 2.2.3.2.7.6 |
| Permiso de vertimiento | Hasta **10 años**; renovar en el **primer trimestre del último año** | Arts. 2.2.3.3.5.7 y 10 |
| Tasa por utilización (TUA) | VP = TUA × V × Fop; TUA = TM × FR; FR tope **7** superficial y **12** subterránea | Decreto 1155 de 2017 |
| Tasa retributiva | Por carga vertida (**DBO5**, **SST**), con o sin permiso | Ley 99, art. 42; Decreto 1553 de 2024 |
| POMCA | Determinante de **superior jerarquía** para el POT; fases de aprestamiento a seguimiento | Decreto 1076, Parte 2, Título 3, Cap. 1 |
| Ronda hídrica | Faja de **hasta 30 m**; la acota la CAR | Decreto-Ley 2811, art. 83 |
''', rec='10 años concesión y vertimiento; consumo humano primero; la tasa se paga siempre.',
  trampa='Pagar la tasa no legaliza una captación ni autoriza a verter por encima de la norma.', fuentes=['D1076C', 'D1076V', 'TASAS', 'D1076PL']),
L('M23L2', 'Recurso biótico, bosques y páramos en cifras', '''
| Tema | Dato clave | Norma |
|---|---|---|
| Especies amenazadas | Categorías **CR, EN, VU**; más de 2.100 especies | Resolución 0126 de 2024 |
| Movilización | **SUNL** por VITAL | Resolución 1909 de 2017 |
| Aprovechamiento forestal | **Único, persistente, doméstico** | Decreto 1076, art. 2.2.1.1.3.1 |
| Reservas de Ley 2 | **7** reservas; sustrae el **Ministerio** | Ley 2 de 1959 |
| Deforestación | Delito (arts. 330A y 330B del Código Penal) | Ley 2111 de 2021 |
| Páramos | Delimita el Ministerio a **1:25.000**; plan de manejo en **4 años**, horizonte **10**, actualización cada **5** | Ley 1930, arts. 4 y 6 |
| Prohibiciones en páramo | Minería, hidrocarburos, vías nuevas, expansión urbana, quemas, maquinaria pesada | Ley 1930, art. 5 |
''', rec='Páramo: delimita el Ministerio; la CAR hace el plan en 4 años. Ley 2: sustrae el Ministerio.',
  trampa='El alcalde no puede autorizar tala en una reserva de Ley 2 ni vías nuevas en páramo.', fuentes=[]),
L('M23L3', 'Aire, ruido y residuos en cifras', '''
| Tema | Dato clave | Norma |
|---|---|---|
| Permiso de emisiones | Hasta **5 años** | Decreto 1076, art. 2.2.5.1.7.5 |
| Calidad del aire 2018 | PM10 **50** anual / **75** diario; PM2,5 **25** anual / **37** diario | Resolución 2254 de 2017 |
| Calidad del aire 2030 | PM10 **30** y PM2,5 **15** anuales | Resolución 2254, art. 3 |
| Prevención PM2,5 | **38-55** µg/m³ (24 h) | Resolución 2254 |
| Horarios de ruido | Día **7:01-21:00**; noche **21:01-7:00** | Resolución 627 de 2006 |
| Ruido residencial | **65** día / **55** noche | Resolución 627, Tabla 1 |
| RESPEL | Gran ≥ **1.000**; mediano ≥ **100**; pequeño ≥ **10** kg/mes | Decreto 1076, art. 2.2.6.1.6.2 |
| RCD gran generador | Obra de **2.000 m²** o más | Resolución 1257 de 2021 |
| Plásticos de un solo uso | Prohibición desde **2024** y **2030** | Ley 2232 de 2022 |
''', rec='Emisiones 5 años; PM2,5 37 diario; noche desde las 21:01; RESPEL 10/100/1.000.',
  trampa='La norma de emisión mide la fuente; la de calidad del aire mide lo que se respira.', fuentes=[]),
]
m23_mapa = T('Sector ambiente: preguntas y respuestas',
   T('Recurso hídrico', T('!Concesiones: 10 años'), T('Vertimientos: 10 años'), T('Tasas: TUA y retributiva'), T('POMCA manda sobre el POT')),
   T('Biótico y suelo', T('Fauna: CR, EN, VU'), T('Flora: único, persistente, doméstico'), T('Bosques: 7 reservas de Ley 2'), T('!Páramos: Ley 1930')),
   T('Aire y residuos', T('Emisiones: 5 años'), T('Calidad: Res. 2254'), T('Ruido: Res. 627'), T('RESPEL y RCD')))
m23_audio = {'t': 'Sector ambiente en preguntas y respuestas', 'txt': '''Repasemos los tres ejes del sector ambiente.
Recurso hídrico: la concesión de aguas se otorga hasta por diez años, salvo servicios públicos, que pueden llegar a cincuenta. El consumo humano colectivo va primero. El permiso de vertimiento también dura máximo diez años. La tasa por utilización de aguas se paga por el agua captada y la retributiva por la carga contaminante, con o sin permiso. El POMCA es determinante ambiental de superior jerarquía para el plan de ordenamiento territorial.
Recurso biótico: las especies amenazadas se clasifican en peligro crítico, en peligro y vulnerables. Para mover especímenes se necesita el salvoconducto único nacional en línea. Las reservas forestales de la Ley 2 de 1959 son siete y las sustrae el Ministerio. En páramos están prohibidas la minería, los hidrocarburos, las vías nuevas y las quemas; la CAR formula el plan de manejo en cuatro años.
Aire y residuos: el permiso de emisiones dura máximo cinco años. El límite diario de PM dos punto cinco es treinta y siete microgramos por metro cúbico. La noche empieza a las nueve y un minuto y en zonas residenciales el límite nocturno es de cincuenta y cinco decibeles. Un gran generador de residuos peligrosos produce mil kilos o más al mes.'''}

M23 = MOD('M23', '23', 'Preguntas y respuestas del sector ambiente', 'Repaso de pregunta abierta y respuesta por ejes: recurso hídrico, biótico y suelo, aire y residuos.', '#E0F7FA', 'mixto', ['T'],
          {'250015': [1, 2, 4], '250013': [1, 3]}, 'Repaso amplio para la prueba funcional: el SAC absuelve consultas de todos los recursos y el cargo de recurso hídrico necesita el contexto de los demás (pedido del aspirante, 6 dic 2026).', 2,
          m23_micro, m23_mapa, m23_audio, m23_qs, [])
MODS = [M23]

SHORT = {}
SHORT = {
 'X23a01': 'explicarle que ese uso exige concesión y documentar la captación',
 'X23a02': 'se cobra por la carga contaminante vertida, tenga o no permiso',
 'X23a03': 'el POMCA es de superior jerarquía y el POT debe acogerlo como determinante',
 'X23a04': 'recibirlo en un centro de valoración e iniciar la actuación por tenencia ilegal',
 'X23a05': 'hacer visita técnica y, si se justifica, autorizar la tala con compensación',
 'X23a06': 'requiere, además del permiso, la sustracción de la reserva por el Ministerio',
 'X23a07': 'el cultivo de bajo impacto puede seguir, pero la vía nueva está prohibida',
 'X23a09': 'reconocer que supera el límite diario y el umbral de prevención, e informar',
 'X23a10': 'ya es horario nocturno y supera el estándar residencial de 55 dB(A)',
 'X23a12': 'es gran generador: debe inscribirse y presentar el programa de manejo de RCD',
}
for _q in m23_qs:
    if _q['id'] in SHORT: _q['o'][0]['t'] = SHORT[_q['id']]
