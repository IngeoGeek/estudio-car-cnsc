# -*- coding: utf-8 -*-
from _h import Q, C, L, T, MOD, BOTH, H, SAC

# ======================= M02 CONCESIONES =======================
m02_micro = [
L('M02L1', 'Uso por ministerio de la ley frente a concesión', '''
El agua de uso público se puede usar de tres maneras: **por ministerio de la ley**, por **concesión** o por **permiso**. La pregunta que decide casi todos los casos es: **¿hay derivación, máquina o aparato?**

- **Por ministerio de la ley** (art. 2.2.3.2.6.1): cualquier persona usa el agua que corre por cauces naturales para **beber, bañarse, abrevar animales, lavar ropa** y fines similares, sin autorización, respetando las restricciones del art. 86 del Decreto-ley 2811 de 1974 (sin derivaciones, sin máquinas ni aparatos, sin detener ni desviar el curso).
- **Concesión** (art. 2.2.3.2.7.1): la necesita **toda persona natural o jurídica, pública o privada**, para usos como abastecimiento doméstico **cuando requiera derivación**, riego, abrevadero con derivación, uso industrial, minería, generación, acuicultura, recreación y similares.
- En cauces artificiales también se permite el uso doméstico o de abrevadero, sin dañar el canal ni estorbar al concesionario (art. 2.2.3.2.6.2).

| Situación | ¿Concesión? |
|---|---|
| Familia que recoge agua con baldes de la quebrada | No: ministerio de la ley |
| Misma familia con manguera y motobomba hasta el tanque | Sí: hay derivación y aparato |
| Finca que riega 3 ha con bocatoma | Sí |
| Ganado que bebe directo en la orilla | No |

**Conexión con el cargo:** en la visita técnica (F11) lo primero que registras es **cómo** se capta el agua: punto, tipo de obra, caudal estimado y si hay acto administrativo que lo ampare.
''', rec='Balde y orilla: ley. Manguera, bomba o bocatoma: concesión.', trampa='Que el uso sea «doméstico» no basta: si hay derivación, también requiere concesión.', fuentes=['D1076C']),
L('M02L2', 'Prelación, término, prórroga, traspaso e inalterabilidad', '''
### Orden de prioridades (art. 2.2.3.2.7.6)
1. Consumo humano **colectivo o comunitario**, urbano o rural.
2. Necesidades **domésticas individuales**.
3. Usos agropecuarios **comunitarios** (incluye acuicultura y pesca).
4. Usos agropecuarios **individuales**.
5. Generación hidroeléctrica.
6. Usos industriales o manufactureros.
7. Usos mineros.
8. Recreativos comunitarios.
9. Recreativos individuales.

La autoridad **puede variar ese orden** según las necesidades económico-sociales de la región, atendiendo lluvias, demanda, planes de desarrollo y reservas de agua (art. 2.2.3.2.7.7).

### Reglas de la concesión otorgada
- **Término:** no mayor de **10 años**; hasta **50 años** para servicios públicos u obras de interés público o social (art. 2.2.3.2.7.4).
- **Prórroga:** procede salvo por conveniencia pública (art. 2.2.3.2.7.5) y se pide **durante el último año** del periodo (art. 2.2.3.2.8.4).
- **Inalterabilidad:** las condiciones de la resolución no se modifican sin autorización previa (art. 2.2.3.2.8.6).
- **Traspaso:** requiere **autorización previa**; si se vende el predio beneficiario, el nuevo dueño pide el traspaso **dentro de los 60 días** (arts. 2.2.3.2.8.7 y 2.2.3.2.8.8).
''', rec='Primero la gente (colectivo), luego la casa, luego el campo comunitario. Diez años de regla; cincuenta para lo público.', trampa='La prórroga pedida dos años antes no es oportuna: se solicita en el último año.', fuentes=['D1076C']),
L('M02L3', 'Procedimiento de la concesión, PUEAA y tasa', '''
### Ruta del trámite (Sección 9)
1. **Solicitud** con fuente, uso, predios, término y **caudal en litros por segundo**, más anexos de legitimación y del predio (arts. 2.2.3.2.9.1 y 9.2).
2. Se ordena **visita ocular a costa del interesado** (9.3).
3. **Aviso** por lo menos **10 días antes** de la visita, en lugar público de la autoridad y en la alcaldía o inspección, con lugar, fecha y objeto (9.4).
4. En la visita se verifican **aforos**, usos y poblaciones que pueden afectarse, sobrantes y servidumbres (9.5).
5. **Oposición**: antes o durante la visita; pruebas en un término que **no excede 30 días**; se resuelve en la misma resolución (9.7).
6. **Decisión** dentro de los **15 días** siguientes a la visita o al término probatorio (9.8), con el contenido del 9.9.
7. **Publicación** en el boletín (9.10; Ley 99, art. 71).
8. **No se usa** la concesión hasta construir las obras hidráulicas y que la autoridad las **apruebe** (9.11).

### PUEAA
Quien solicita concesión de aguas (o licencia que la incluya) presenta el **Programa para el Uso Eficiente y Ahorro del Agua** (Decreto 1090 de 2018, art. 2.2.3.2.1.1.3). La Ley 373 de 1997 lo hace **quinquenal**. Hay PUEAA **simplificado** para caudales bajos (Resolución 1257 de 2018).

### Tasa por utilización de aguas
La cobran las autoridades ambientales por el uso del recurso (Ley 99 de 1993, art. 43; Decreto 1076, Libro 2, Parte 2, Título 9, Cap. 6).
''', rec='Aviso 10 días antes; pruebas hasta 30; decisión en 15; sin obras aprobadas no hay captación.', trampa='La oposición no se presenta después de la visita: es antes o durante.', fuentes=['D1076P', 'D1076PL', 'TASAS']),
]
m02_mapa = T('Concesión de aguas', T('Modos de uso', 'Ministerio de la ley: sin derivación ni aparato', '!Concesión: cualquier derivación o uso productivo', 'Permiso (casos especiales)'),
  T('Prelación', '!a) Consumo humano colectivo', 'b) Doméstico individual', 'c-d) Agropecuario comunitario e individual', 'e-g) Hidroeléctrico, industrial, minero', 'h-i) Recreativo', 'La CAR puede variar el orden'),
  T('Vida de la concesión', '!≤ 10 años (≤ 50 servicios públicos)', 'Prórroga en el último año', 'Traspaso con autorización; venta del predio: 60 días', 'Inalterabilidad'),
  T('Trámite', 'Solicitud en L/s', '!Aviso ≥ 10 días antes de la visita', 'Visita con aforo', 'Oposición antes o durante; pruebas ≤ 30 días', 'Decisión en 15 días', 'Obras aprobadas antes de captar'),
  T('Instrumentos asociados', 'PUEAA (quinquenal)', 'Tasa por utilización de aguas', 'Seguimiento y medición'))
m02_audio = {'t': 'Concesiones de agua en cinco minutos', 'txt': '''Imagina que llegas a una vereda de Sumapaz y ves tres cosas. Una señora llena baldes en la quebrada para cocinar. Un vecino tiene una motobomba que sube agua a un tanque. Y una finca riega con una bocatoma de concreto.
La señora usa el agua por ministerio de la ley: puede beber, bañarse, abrevar animales y lavar ropa, siempre que no haga derivaciones ni use máquinas. El vecino y la finca necesitan concesión, porque hay derivación y aparato. Esa es la regla que decide la mayoría de casos.
Cuando el agua no alcanza para todos, manda la prelación: primero el consumo humano colectivo, después el doméstico individual, luego los usos agropecuarios comunitarios y los individuales, y más abajo la generación, la industria, la minería y la recreación. La Corporación puede variar ese orden según las necesidades de la región.
La concesión dura hasta diez años, o hasta cincuenta si es para un servicio público u obra de interés público o social. La prórroga se pide en el último año. Si venden el predio, el nuevo dueño pide el traspaso dentro de sesenta días. Y nadie puede cambiar las condiciones sin autorización previa.
El trámite tiene una secuencia que debes saberte de memoria: solicitud con el caudal en litros por segundo; visita ocular a costa del interesado; aviso al menos diez días antes de esa visita; oposición antes o durante la visita, con pruebas de hasta treinta días; decisión dentro de los quince días siguientes; publicación en el boletín. Y algo que se pregunta mucho: sin obras hidráulicas aprobadas, el concesionario no puede captar.
Por último, quien pide concesión presenta el programa de uso eficiente y ahorro del agua, que es quinquenal.'''}
m02_qs = [
Q('M02q01', 'Eres Profesional Especializado de recurso hídrico de la Dirección Regional Sumapaz. En una visita por queja en Pasca encuentras a una familia que recoge agua con baldes en la quebrada para cocinar y que deja beber a sus tres vacas directamente en la orilla. El quejoso, vecino aguas abajo, exige que la CAR «multe a la familia por usar agua sin permiso».',
  '¿Qué concluyes en el informe técnico?',
  [('Que es un uso por ministerio de la ley, sin derivación ni aparato, que no requiere concesión.', 'Art. 2.2.3.2.6.1: beber, abrevar y usos domésticos en el cauce natural, sin derivaciones ni aparatos, no requieren concesión.'),
   ('Que la familia debe tramitar concesión porque el uso es continuo y diario.', 'Razón legal falsa: la frecuencia no convierte el uso común en concesión; lo que decide es la derivación o el aparato.'),
   ('Que procede abrir indagación preliminar por uso del recurso sin autorización.', 'Extralimitación: no hay conducta que investigar, porque el uso está amparado por la ley.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.2.6.1', 'D1076C', d=1, b=3, f='quepasa', r='Balde y orilla: ministerio de la ley.', opec=BOTH),
Q('M02q02', 'Mismo caso de Pasca, pero ahora la familia instaló una manguera de una pulgada y una motobomba que sube el agua de la quebrada a un tanque junto a la casa. El uso sigue siendo doméstico.',
  '¿Qué cambia?',
  [('Ahora requiere concesión: hay derivación y aparato, aunque el uso sea doméstico.', 'Art. 2.2.3.2.7.1: requiere concesión el abastecimiento doméstico cuando se requiere derivación; el art. 86 del Decreto-ley 2811 excluye del uso común las derivaciones y aparatos.'),
   ('Nada: el uso doméstico siempre está amparado por ministerio de la ley.', 'Atajo: toma solo la finalidad y olvida la forma de captar.'),
   ('Solo requiere concesión si el caudal supera un litro por segundo.', 'Razón legal falsa: la norma no fija ese umbral para exigir concesión.')],
  'Decreto 1076 de 2015', 'arts. 2.2.3.2.6.1 y 2.2.3.2.7.1', 'D1076C', d=2, b=4, f='contrastado', r='Derivación o aparato: concesión.'),
Q('M02q03', 'En la Dirección Regional Sabana Centro hay dos solicitudes en trámite sobre una quebrada de Tabio cuyo caudal disponible no alcanza para ambas: la de un acueducto veredal que abastece a 120 familias y la de un cultivo de flores que generaría 80 empleos. El gremio floricultor envió una carta de apoyo del concejo.',
  'Según el orden legal de prioridades, ¿cuál se atiende primero?',
  [('La del acueducto veredal, porque el consumo humano colectivo está de primero.', 'Art. 2.2.3.2.7.6 lit. a: el consumo humano colectivo o comunitario encabeza la prelación; los usos industriales van en el lit. f.'),
   ('La del cultivo de flores, porque genera empleo y tiene respaldo del concejo.', 'Silla equivocada: el empleo y el apoyo político no alteran el orden legal.'),
   ('Ambas por igual, dividiendo el caudal disponible en partes iguales.', 'Atajo: ignora la prelación que la ley fija cuando el recurso no alcanza.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.2.7.6', 'D1076C', d=1, b=3, f='mejor', r='Primero la gente: consumo humano colectivo.'),
Q('M02q04', 'Un compañero de la Dirección Regional Gualivá afirma en un comité: «El orden de prelación de usos del agua es rígido; la CAR no puede alterarlo ni en época de sequía».',
  '¿Qué tan acertado está?',
  [('No lo está: la autoridad puede variar el orden según las necesidades económico-sociales de la región.', 'Art. 2.2.3.2.7.7: la autoridad puede variar el orden atendiendo lluvias, demanda, planes de desarrollo y reservas de agua.'),
   ('Lo está: el orden es legal y ningún acto de la CAR puede modificarlo.', 'Razón legal falsa: el propio decreto permite variarlo.'),
   ('Lo está a medias: solo el Ministerio puede variarlo, por resolución nacional.', 'Competencia ajena: la facultad es de la autoridad ambiental competente.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.2.7.7', 'D1076C', d=2, b=2, f='comprension', r='Prelación: regla general que la CAR puede variar con motivos.'),
Q('M02q05', 'Eres el profesional de recurso hídrico de la Dirección Regional Magdalena Centro. Una empresa privada de Vianí pide concesión de aguas por 25 años para riego de un cultivo de cítricos, porque el crédito bancario es a ese plazo.',
  '¿Por cuánto tiempo puede otorgarse?',
  [('Por un término no mayor de 10 años.', 'Art. 2.2.3.2.7.4: regla general de 10 años; los 50 años son solo para servicios públicos u obras de interés público o social.'),
   ('Por 25 años, si el crédito demuestra la necesidad económica del plazo.', 'Silla equivocada: el plazo del crédito del particular no cambia el término legal.'),
   ('Hasta 50 años, porque la agricultura es de interés social.', 'Razón legal falsa: un cultivo privado no es servicio público ni obra de interés público o social.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.2.7.4', 'D1076C', d=1, b=3, f='cuando', r='Diez de regla; cincuenta para lo público.', opec=H),
Q('M02q06', 'Una concesión otorgada por 10 años a una avícola de Fusagasugá vence en diciembre de 2029. En noviembre de 2026 el titular radica la solicitud de prórroga «para adelantarse».',
  '¿Qué procede?',
  [('Indicarle que la prórroga se solicita durante el último año del periodo de la concesión.', 'Art. 2.2.3.2.8.4: la prórroga solo puede pedirse durante el último año del periodo, salvo razones de conveniencia pública.'),
   ('Tramitarla de inmediato, porque es mejor decidir con anticipación.', 'Atajo: desconoce la oportunidad que fija la norma.'),
   ('Negar desde ya cualquier prórroga futura, porque se pidió fuera de tiempo.', 'Extralimitación: una solicitud prematura no extingue el derecho a pedirla en el momento oportuno.')],
  'Decreto 1076 de 2015', 'arts. 2.2.3.2.7.5 y 2.2.3.2.8.4', 'D1076C', d=2, b=3, f='cuando', r='Prórroga: en el último año.', opec=H),
Q('M02q07', 'En la Dirección Regional Sabana Centro programas una visita ocular para el 20 de mayo en un trámite de concesión en Cogua. El 15 de mayo te das cuenta de que el aviso no se ha fijado en la alcaldía ni en la sede regional.',
  '¿Cuál es la actuación correcta?',
  [('Reprogramar la visita para garantizar que el aviso se fije al menos 10 días antes.', 'Art. 2.2.3.2.9.4: el aviso se fija por lo menos 10 días antes de la visita, en la sede y en la alcaldía o inspección, para que intervengan quienes se crean con derecho.'),
   ('Hacer la visita el 20 y fijar el aviso después, con la fecha en que se practicó.', 'Atajo: el aviso posterior vacía su finalidad, que es permitir la intervención de terceros.'),
   ('Hacer la visita el 20 sin aviso, porque solo es obligatorio cuando hay opositores.', 'Razón legal falsa: el aviso es obligatorio siempre, precisamente para que aparezcan los opositores.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.2.9.4', 'D1076P', d=2, b=3, f='cuando', r='Aviso: 10 días antes, en sede y alcaldía.', opec=H),
Q('M02q08', 'Durante la visita ocular de una concesión en Subachoque, un vecino presenta oposición verbal y escrita: dice que la captación dejaría sin agua su abrevadero. Trae fotos y pide que se practique un aforo adicional en verano.',
  '¿Qué procede?',
  [('Recibir la oposición, decretar las pruebas en un término que no exceda 30 días y resolverla en la misma resolución.', 'Art. 2.2.3.2.9.7: la oposición se presenta antes o durante la visita; las pruebas se practican en un término no mayor de 30 días y se decide en la resolución que otorga o niega.'),
   ('Rechazarla, porque la oposición solo puede presentarse por escrito antes de la visita.', 'Razón legal falsa: la norma admite la oposición durante la diligencia.'),
   ('Suspender el trámite hasta que el vecino obtenga un fallo judicial sobre su derecho.', 'Extralimitación: la CAR decide la oposición dentro de su propio trámite.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.2.9.7', 'D1076P', d=2, b=3, f='quesigue', r='Oposición: antes o durante; pruebas ≤ 30 días; se decide en la misma resolución.', opec=H),
Q('M02q09', 'Terminada la visita ocular de una concesión en Villeta sin oposición ni pruebas pendientes, el coordinador pregunta en cuánto tiempo debe expedirse la decisión.',
  '¿Qué le respondes?',
  [('Dentro de los 15 días siguientes a la visita.', 'Art. 2.2.3.2.9.8: la providencia motivada se expide dentro de los 15 días siguientes a la visita o al vencimiento del término probatorio.'),
   ('Dentro de los 30 días hábiles siguientes, como en el permiso de vertimientos.', 'Atajo: trae el plazo de otro trámite.'),
   ('En el término de 15 días hábiles del derecho de petición, desde la radicación.', 'Cierta pero no responde: confunde el término de una petición con el del trámite reglado de concesión.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.2.9.8', 'D1076P', d=2, b=1, f='cuando', r='Concesión: decisión en 15 días tras la visita.', opec=H),
Q('M02q10', 'Un propietario de Zipaquirá compró una finca que tenía concesión de aguas a nombre del anterior dueño y sigue captando como siempre. Han pasado cuatro meses desde la escritura y no ha hecho ningún trámite. En el seguimiento lo detectas.',
  '¿Qué debió hacer el nuevo propietario?',
  [('Pedir el traspaso de la concesión dentro de los 60 días siguientes a la adquisición del predio.', 'Art. 2.2.3.2.8.8: quien adquiere el predio beneficiario debe solicitar el traspaso dentro de los 60 días; el traspaso requiere autorización previa (8.7).'),
   ('Nada: la concesión es un derecho real del predio y pasa automáticamente con la escritura.', 'Razón legal falsa: el traspaso exige autorización de la autoridad.'),
   ('Solicitar una concesión nueva, porque las concesiones no se pueden traspasar.', 'Razón legal falsa: el traspaso sí procede, con autorización previa.')],
  'Decreto 1076 de 2015', 'arts. 2.2.3.2.8.7 y 2.2.3.2.8.8', 'D1076C', d=2, b=3, f='quepasa', r='Venta del predio: traspaso en 60 días.', opec=H),
Q('M02q11', 'Una concesión otorgada a un condominio de Sopó ordenó construir una estructura de control de caudal. En la visita de seguimiento ves que ya captan agua, pero la estructura no ha sido presentada ni aprobada por la CAR. El administrador dice que «la resolución ya está en firme».',
  '¿Qué debes concluir?',
  [('Que no podían usar la concesión hasta construir y obtener la aprobación de las obras hidráulicas.', 'Art. 2.2.3.2.9.11: no puede hacerse uso de la concesión hasta que las obras ordenadas se construyan y la autoridad las apruebe.'),
   ('Que la firmeza de la resolución los habilita a captar mientras presentan las obras.', 'Atajo: la firmeza no reemplaza la condición previa de aprobar las obras.'),
   ('Que basta con que envíen fotos de la obra para darla por aprobada.', 'Atajo: la aprobación es un pronunciamiento de la autoridad, no un envío de fotos.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.2.9.11', 'D1076P', d=2, b=4, f='quepasa', r='Sin obras aprobadas no se capta.', opec=H),
Q('M02q12', 'Llega a la Dirección Regional Sumapaz una solicitud de concesión de aguas para un hotel en Silvania. Trae formulario, certificado de tradición y caudal en litros por segundo, pero no incluye el Programa para el Uso Eficiente y Ahorro del Agua.',
  '¿Qué procede primero?',
  [('Requerir al solicitante para que allegue el PUEAA, dentro de los 10 días siguientes a la radicación.', 'Decreto 1076, art. 2.2.3.2.1.1.3 (Decreto 1090 de 2018): quien solicita concesión presenta el PUEAA. Ley 1755, art. 17: si falta un requisito, se requiere dentro de los 10 días y el solicitante tiene 1 mes.'),
   ('Negar de plano la solicitud por incompleta.', 'Extralimitación: la ley no permite rechazar por incompleta sin antes requerir.'),
   ('Otorgar la concesión y exigir el PUEAA en el primer seguimiento.', 'Atajo: invierte el orden: el PUEAA se presenta con la solicitud.')],
  'Decreto 1076 de 2015 y Ley 1755 de 2015', 'art. 2.2.3.2.1.1.3; Ley 1755 art. 17', 'D1076PL', d=2, b=3, f='quesigue', r='Concesión sin PUEAA: requerir, no rechazar.'),
Q('M02q13', 'En el seguimiento a una concesión de un vivero en Fusagasugá, el medidor muestra que captan 2,5 L/s cuando la resolución otorgó 1,2 L/s. El titular explica que amplió el vivero y que «el agua sobra en invierno».',
  '¿Cómo calificas la situación?',
  [('Incumplimiento de las condiciones de la concesión: cualquier variación requiere autorización previa.', 'Art. 2.2.3.2.8.6: las condiciones de la concesión son inalterables sin autorización previa; captar más es un hecho que puede dar lugar a actuación sancionatoria.'),
   ('Situación aceptable mientras el caudal de la fuente sea abundante.', 'Silla equivocada: razona desde la conveniencia del usuario y no desde el acto administrativo.'),
   ('Una modificación tácita que se entiende aprobada si nadie se opone.', 'Razón legal falsa: no existe modificación tácita de una concesión.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.2.8.6', 'D1076C', d=2, b=4, f='quepasa', r='Más caudal sin autorización = incumplimiento.', opec=H),
]
m02_cards = [
C('Campesino abreva su ganado en la orilla del río.', 'No requiere concesión: uso por ministerio de la ley.', 'Decreto 1076, art. 2.2.3.2.6.1'),
C('Uso doméstico con motobomba y manguera.', 'Requiere concesión: hay derivación y aparato.', 'Decreto 1076, art. 2.2.3.2.7.1'),
C('¿Qué uso va primero cuando el agua no alcanza?', 'El consumo humano colectivo o comunitario.', 'Decreto 1076, art. 2.2.3.2.7.6'),
C('Término máximo de una concesión para riego privado.', '10 años (50 para servicios públicos u obras de interés público o social).', 'Decreto 1076, art. 2.2.3.2.7.4'),
C('¿Cuándo se pide la prórroga de una concesión?', 'Durante el último año del periodo.', 'Decreto 1076, art. 2.2.3.2.8.4'),
C('Aviso de la visita ocular.', 'Al menos 10 días antes, en la sede y en la alcaldía o inspección.', 'Decreto 1076, art. 2.2.3.2.9.4'),
C('Oposición a una concesión: ¿hasta cuándo?', 'Antes o durante la visita; pruebas hasta 30 días.', 'Decreto 1076, art. 2.2.3.2.9.7'),
C('Plazo para decidir la concesión.', '15 días tras la visita o tras las pruebas.', 'Decreto 1076, art. 2.2.3.2.9.8'),
C('Nuevo dueño del predio con concesión.', 'Pide el traspaso dentro de 60 días.', 'Decreto 1076, art. 2.2.3.2.8.8'),
C('Concesionario capta antes de que aprueben sus obras.', 'No puede: primero obras construidas y aprobadas.', 'Decreto 1076, art. 2.2.3.2.9.11'),
C('¿Qué programa acompaña la solicitud de concesión?', 'El PUEAA, quinquenal (Ley 373 de 1997; Decreto 1090 de 2018).', 'Decreto 1076, art. 2.2.3.2.1.1.3'),
]
M02 = MOD('M02', '2', 'Concesiones de aguas', 'Uso por ministerio de la ley, prelación, trámite, PUEAA y seguimiento a captaciones.', '#8FD0FF', 'oficial', ['250015','T'],
  {'250015': [1, 2, 11], '250013': [2]}, 'OPEC 250015: funciones 1, 2 y 11; conocimientos «manejo ambiental» y «gestión y conservación del recurso hídrico».', 3,
  m02_micro, m02_mapa, m02_audio, m02_qs, m02_cards, comp=['Aporte técnico-profesional', 'Gestión de procedimientos'])

# ======================= M03 VERTIMIENTOS =======================
m03_micro = [
L('M03L1', '¿Quién necesita permiso de vertimiento?', '''
**Vertimiento** es la descarga de aguas residuales a un cuerpo de agua, al alcantarillado o al suelo. Desde la Ley 1955 de 2019 (art. 13), **solo requiere permiso** la descarga de aguas residuales **a aguas superficiales, a aguas marinas o al suelo**.

- Quien descarga **al alcantarillado público** no tramita permiso ante la CAR: cumple la norma de vertimiento al alcantarillado (Resolución 631 de 2015) y responde ante el prestador del servicio.
- El **prestador del servicio de alcantarillado** maneja sus descargas con el **PSMV** (Plan de Saneamiento y Manejo de Vertimientos, Resolución 1433 de 2004).
- Hay **prohibiciones** (art. 2.2.3.3.4.3), por ejemplo verter en las **cabeceras** de las fuentes de agua o **aguas arriba de bocatomas** de agua potable en el tramo que fije la autoridad.

| Caso | ¿Permiso de la CAR? |
|---|---|
| Lavadero de carros que descarga a una quebrada | Sí |
| Restaurante conectado al alcantarillado municipal | No (cumple norma al alcantarillado) |
| Vivienda rural con pozo séptico y campo de infiltración | Sí: es vertimiento al suelo |
| Municipio que descarga el alcantarillado al río | PSMV |
''', rec='Agua, mar o suelo: permiso. Alcantarillado: norma de vertimiento y prestador.', trampa='Conectarse al alcantarillado no exime de cumplir la Resolución 631; exime del permiso.', fuentes=['D1076V', 'R631']),
L('M03L2', 'Requisitos y procedimiento del permiso (art. 2.2.3.3.5.5)', '''
La solicitud incluye, entre otros, la **caracterización** actual del vertimiento o la proyectada (num. 16), el **plan de gestión del riesgo para el manejo del vertimiento** (num. 20) y la **constancia de pago** del servicio de evaluación (num. 21) (art. 2.2.3.3.5.2). Si el vertimiento es a un cuerpo de agua o al suelo, se presenta además la **evaluación ambiental del vertimiento** (art. 2.2.3.3.5.3).

| Paso | Término |
|---|---|
| Verificar si la documentación está completa | **10 días hábiles** desde la radicación |
| Si falta algo: el usuario la allega | **10 días hábiles** desde la comunicación |
| Estudio de la solicitud y visitas | **30 días hábiles** desde la publicación del auto de inicio |
| Informe técnico | **8 días hábiles** desde la visita |
| Auto de trámite que declara reunida la información | Luego del informe |
| Resolución que otorga o niega | **Máximo 20 días hábiles** desde el auto de trámite |

El permiso se otorga por **máximo 10 años** (art. 2.2.3.3.5.7) y su resolución fija la norma que debe cumplir, condiciones técnicas, término, condiciones de renovación y el polígono de vertimiento (art. 2.2.3.3.5.8).
''', rec='10 · 10 · 30 · 8 · 20, y hasta 10 años de vigencia.', trampa='El plazo de 30 días hábiles para estudiar corre desde la publicación del auto de inicio, no desde la radicación.', fuentes=['D1076V']),
L('M03L3', 'Renovación, seguimiento y tasa retributiva', '''
### Renovación (art. 2.2.3.3.5.10)
Se solicita **dentro del primer trimestre del último año de vigencia**. Si la actividad no cambió, la renovación se supedita a **verificar el cumplimiento de la norma de vertimiento mediante la caracterización**.

### Seguimiento
En control y seguimiento (F2 de tu OPEC) verificas: que el sistema de tratamiento exista y opere; que la **caracterización** la haga un **laboratorio acreditado por el IDEAM**; que los resultados cumplan los **límites de la tabla del sector** en la Resolución 631; que el punto de descarga coincida con el autorizado.

### Tasa retributiva
Es un **tributo ambiental**: se cobra por la **carga contaminante** vertida, a **todos** los usuarios con vertimientos puntuales **directos o indirectos**. Se cobra por **DBO5 y SST** y depende de la tarifa mínima, el factor regional y la carga. Su recaudo va a **descontaminación hídrica y monitoreo**. El Decreto 1553 de 2024 sustituyó el capítulo que la reglamenta en el Decreto 1076.

Carga contaminante: **kg/día = Q (L/s) × C (mg/L) × 0,0864**.
''', rec='Renovar: primer trimestre del último año. Tasa: DBO5 y SST por kilo vertido.', trampa='Tener permiso no exime de la tasa retributiva: se paga por la carga vertida, con o sin permiso.', fuentes=['D1076V', 'TASAS', 'R631']),
]
m03_mapa = T('Vertimientos', T('¿Requiere permiso?', '!Agua superficial, mar o suelo: sí', 'Alcantarillado: no (cumple Res. 631)', 'Prestador de alcantarillado: PSMV', 'Prohibiciones: cabeceras, aguas arriba de bocatomas'),
  T('Solicitud', 'Caracterización', 'Plan de gestión del riesgo del vertimiento', 'Evaluación ambiental del vertimiento', 'Constancia de pago'),
  T('!Trámite: 10 · 10 · 30 · 8 · 20 días hábiles', 'Verificar documentos', 'Completar', 'Estudio y visita', 'Informe técnico', 'Resolución'),
  T('Vida del permiso', '!Máximo 10 años', 'Renovación: primer trimestre del último año', 'Modificación si cambia el vertimiento'),
  T('Seguimiento', 'Laboratorio acreditado IDEAM', 'Límites por sector (Res. 631)', '!Tasa retributiva: DBO5 y SST'))
m03_audio = {'t': 'Permiso de vertimientos sin enredos', 'txt': '''Primera pregunta en cualquier caso de vertimientos: ¿a dónde va el agua residual? Si va a una quebrada, al mar o al suelo, necesita permiso de la Corporación. Si va al alcantarillado público, no tramita permiso: cumple la norma de vertimiento al alcantarillado y responde ante el prestador. Y el prestador del alcantarillado maneja sus descargas con el plan de saneamiento y manejo de vertimientos.
El procedimiento tiene una cadena de números que conviene recitar: diez, diez, treinta, ocho y veinte. Diez días hábiles para verificar que la documentación esté completa. Diez días hábiles para que el usuario complete lo que falte. Treinta días hábiles, contados desde la publicación del auto de inicio, para estudiar y visitar. Ocho días hábiles para el informe técnico después de la visita. Y veinte días hábiles para resolver, desde el auto de trámite.
El permiso dura máximo diez años. La renovación se pide dentro del primer trimestre del último año de vigencia, y si nada cambió, basta con verificar con la caracterización que cumple la norma.
En seguimiento, recuerda: la caracterización la hace un laboratorio acreditado por el IDEAM, y los límites dependen de la tabla del sector en la Resolución 631 de 2015.
Y la tasa retributiva: se cobra por kilo de carga contaminante vertida, por demanda bioquímica de oxígeno y sólidos suspendidos totales, a todo el que vierta, tenga o no permiso.'''}
m03_qs = [
Q('M03q01', 'Eres Profesional Especializado de recurso hídrico en la Dirección Regional Sabana Centro. Un restaurante de Chía conectado al alcantarillado municipal radica una solicitud de permiso de vertimiento porque «un inspector le dijo que todos los negocios lo necesitan». Adjunta una caracterización de su trampa de grasas.',
  '¿Qué le respondes?',
  [('Que no requiere permiso de la CAR, pero debe cumplir la norma de vertimiento al alcantarillado.', 'Ley 1955 de 2019, art. 13: solo requiere permiso la descarga a aguas superficiales, marinas o al suelo; quien vierte al alcantarillado cumple los límites de la Resolución 631 de 2015.'),
   ('Que debe tramitar el permiso, porque toda actividad comercial que genera agua residual lo necesita.', 'Razón legal falsa: es la regla anterior a la Ley 1955 de 2019.'),
   ('Que el permiso lo otorga la empresa de servicios públicos del municipio.', 'Competencia ajena: el prestador no otorga permisos ambientales; aplica su reglamento de servicio.')],
  'Ley 1955 de 2019 y Decreto 1076 de 2015', 'Ley 1955 art. 13; art. 2.2.3.3.5.1', 'D1076V', d=2, b=3, f='quien', r='Alcantarillado: sin permiso, con norma.', opec=BOTH),
Q('M03q02', 'Cambia un hecho: el restaurante está en una vereda de Cogua, sin alcantarillado, y descarga sus aguas residuales tratadas con un pozo séptico a un campo de infiltración en su lote.',
  '¿Qué procede ahora?',
  [('Requiere permiso de vertimiento, porque descarga al suelo.', 'Ley 1955 art. 13 y Decreto 1076, art. 2.2.3.3.5.1: la descarga al suelo requiere permiso.'),
   ('No requiere permiso, porque el pozo séptico es un sistema de tratamiento.', 'Atajo: tener tratamiento no elimina el vertimiento; el agua tratada llega al suelo.'),
   ('Requiere licencia ambiental, porque afecta el suelo y el acuífero.', 'Razón legal falsa: el instrumento para vertimientos es el permiso, no la licencia.')],
  'Ley 1955 de 2019 y Decreto 1076 de 2015', 'art. 2.2.3.3.5.1', 'D1076V', d=2, b=4, f='contrastado', r='Al suelo: permiso.', opec=H),
Q('M03q03', 'En la Dirección Regional Sumapaz se radica el 3 de marzo una solicitud de permiso de vertimiento de una porcícola de Tibacuy. El 20 de marzo el auxiliar pregunta si ya está vencido el plazo para revisar que la documentación esté completa.',
  '¿Cuál era ese plazo?',
  [('10 días hábiles desde la radicación.', 'Art. 2.2.3.3.5.5 num. 1: la autoridad cuenta con 10 días hábiles para verificar que la documentación esté completa.'),
   ('15 días hábiles, el término general del derecho de petición.', 'Atajo: aplica la regla general a un trámite que tiene término especial.'),
   ('30 días hábiles, que es el plazo para estudiar la solicitud.', 'Confunde la verificación documental con el estudio de fondo, que corre desde el auto de inicio.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.3.5.5 num. 1', 'D1076V', d=1, b=1, f='cuando', r='Verificar documentos: 10 días hábiles.', opec=H),
Q('M03q04', 'Revisas el expediente de un permiso de vertimiento de una curtiembre de Villapinzón. La visita técnica se hizo el 4 de agosto y el 1 de septiembre aún no hay informe técnico. El coordinador dice que «no hay término para el informe».',
  '¿Qué le respondes?',
  [('Que el informe técnico debía emitirse dentro de los 8 días hábiles siguientes a la visita.', 'Art. 2.2.3.3.5.5 num. 4: dentro de los 8 días hábiles siguientes a la realización de las visitas se emite el informe técnico.'),
   ('Que tiene razón: el decreto solo fija término para la resolución final.', 'Razón legal falsa: el decreto fija término también para el informe.'),
   ('Que el informe puede emitirse hasta que venza el término de 30 días hábiles del estudio.', 'Atajo: mezcla el término del estudio con el del informe.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.3.5.5 num. 4', 'D1076V', d=2, b=1, f='cuando', r='Informe técnico: 8 días hábiles tras la visita.', opec=H),
Q('M03q05', 'Ya se expidió el auto de trámite que declara reunida la información en un permiso de vertimientos para un matadero de Pacho. El titular llama a preguntar cuánto puede tardar la decisión.',
  '¿Qué le informas?',
  [('Que la CAR decide por resolución en un término no mayor a 20 días hábiles desde el auto de trámite.', 'Art. 2.2.3.3.5.5 num. 6.'),
   ('Que la decisión puede tomar hasta 3 meses, término del silencio administrativo.', 'Atajo: el silencio negativo del CPACA no fija el término de este trámite reglado.'),
   ('Que no hay término; depende de la carga de trabajo de la regional.', 'Razón legal falsa: el decreto fija un término máximo.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.3.5.5 num. 6', 'D1076V', d=1, b=1, f='cuando', r='Resolución: 20 días hábiles desde el auto de trámite.', opec=H),
Q('M03q06', 'Un permiso de vertimiento otorgado a una planta de lácteos de Ubaté por 10 años vence el 15 de julio de 2027. El gerente pregunta cuándo debe pedir la renovación. No ha cambiado el proceso productivo.',
  '¿Qué le indicas?',
  [('Dentro del primer trimestre de 2027, y su renovación dependerá de verificar con la caracterización que cumple la norma.', 'Art. 2.2.3.3.5.10: la renovación se solicita dentro del primer trimestre del último año de vigencia; sin cambios, se supedita a verificar el cumplimiento mediante caracterización.'),
   ('Tres meses antes del vencimiento, es decir, hasta el 15 de abril de 2027.', 'Atajo: cuenta tres meses hacia atrás desde el vencimiento en lugar del primer trimestre del último año.'),
   ('El día siguiente al vencimiento, porque solo entonces se sabe si cumplió todo el periodo.', 'Razón legal falsa: dejaría al usuario sin permiso vigente.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.3.5.10', 'D1076V', d=3, b=3, f='cuando', r='Renovar: enero a marzo del último año.', opec=H),
Q('M03q07', 'En el seguimiento a un lavadero de carros de Guaduas con permiso de vertimiento, el titular entrega una caracterización hecha por un laboratorio universitario que no tiene acreditación del IDEAM para esos parámetros, «porque era más barato».',
  '¿Qué procede con esa caracterización?',
  [('No aceptarla como prueba de cumplimiento y requerir una nueva con laboratorio acreditado por el IDEAM.', 'Decreto 1076, art. 2.2.8.9.1.5: los análisis que piden las autoridades ambientales deben provenir de laboratorios acreditados por el IDEAM.'),
   ('Aceptarla, porque una universidad pública tiene la misma confianza que un laboratorio acreditado.', 'Razón legal falsa: la exigencia es la acreditación, no la naturaleza de la institución.'),
   ('Aceptarla con un descuento del 20 % en los resultados como margen de error.', 'Atajo: inventa un ajuste que la norma no prevé.')],
  'Decreto 1076 de 2015', 'art. 2.2.8.9.1.5 (Decreto 1600 de 1994)', 'LAB', d=2, b=3, f='quepasa', r='Caracterización válida: laboratorio acreditado IDEAM.', opec=H),
Q('M03q08', 'Un gerente de una avícola de Fusagasugá que tiene permiso de vertimiento vigente reclama por la factura de tasa retributiva: «si ya tengo permiso y cumplo la norma, no debo pagar nada más».',
  '¿Qué le explicas?',
  [('Que la tasa retributiva se cobra por la carga contaminante vertida, con o sin permiso, y que el permiso no la sustituye.', 'Decreto 1076, Libro 2, Parte 2, Título 9, Cap. 7 (sustituido por el Decreto 1553 de 2024): son sujetos pasivos todos los usuarios con vertimientos puntuales directos o indirectos; se cobra por DBO5 y SST.'),
   ('Que tiene razón: el permiso vigente exime del pago de la tasa retributiva.', 'Silla equivocada: acoge el argumento del usuario contra la naturaleza del tributo.'),
   ('Que la tasa solo se cobra a quienes incumplen los límites de la Resolución 631.', 'Razón legal falsa: la tasa no es una sanción; grava la carga vertida aunque se cumpla la norma.')],
  'Decreto 1076 de 2015 (Decreto 1553 de 2024)', 'tasa retributiva', 'TASAS', d=2, b=3, f='quepasa', r='Permiso ≠ exoneración de tasa.', opec=BOTH),
Q('M03q09', 'Para liquidar la tasa retributiva de una fábrica de Tocancipá, tienes un caudal promedio vertido de 5 L/s y una DBO5 de 200 mg/L, durante 24 horas al día.',
  '¿Cuál es la carga diaria de DBO5?',
  [('86,4 kg/día.', 'Carga (kg/d) = Q (L/s) × C (mg/L) × 0,0864 = 5 × 200 × 0,0864 = 86,4.'),
   ('1.000 kg/día.', 'Error de unidades: multiplica caudal por concentración sin convertir a kg/día.'),
   ('8,64 kg/día.', 'Error de un orden de magnitud en el factor de conversión.')],
  'Cálculo de carga contaminante', 'kg/d = L/s × mg/L × 0,0864', 'TASAS', d=2, b=3, f='calculo', r='Carga = Q × C × 0,0864.', opec=H),
Q('M03q10', 'En la Dirección Regional Gualivá llega una solicitud de permiso de vertimiento de un hotel de Villeta cuyo punto de descarga propuesto está unos metros aguas arriba de la bocatoma del acueducto veredal, dentro del tramo de protección que fijó la CAR.',
  '¿Cuál es la decisión técnica adecuada?',
  [('Recomendar negar el vertimiento en ese punto, porque la norma prohíbe verter aguas arriba de bocatomas en el tramo fijado.', 'Art. 2.2.3.3.4.3: no se admiten vertimientos aguas arriba de las bocatomas de agua potable en el tramo que determine la autoridad ambiental.'),
   ('Otorgarlo exigiendo un tratamiento de mayor eficiencia.', 'Atajo: un mejor tratamiento no levanta una prohibición expresa.'),
   ('Otorgarlo si la junta del acueducto firma un acta de aceptación.', 'Silla equivocada: la prohibición protege a la comunidad y no se negocia entre particulares.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.3.4.3', 'D1076V', d=2, b=4, f='mejor', r='Aguas arriba de bocatoma: prohibido.', opec=H),
Q('M03q11', 'Un ingeniero de una empresa de Zipaquirá sostiene que la Resolución 631 de 2015 «no aplica» a su descarga de agua residual tratada a una zanja de infiltración en el suelo.',
  '¿Tiene razón en ese punto?',
  [('Sí: la Resolución 631 regula vertimientos a aguas superficiales y alcantarillado, no al suelo.', 'Resolución 631 de 2015, art. 1, parágrafo: no aplica a vertimientos puntuales a aguas marinas o al suelo. Ojo: el vertimiento al suelo sí requiere permiso.'),
   ('No: la Resolución 631 aplica a todo vertimiento, sin excepción.', 'Razón legal falsa: la resolución tiene una exclusión expresa.'),
   ('Sí, y por eso el vertimiento al suelo no requiere ningún permiso.', 'Atajo: de que no aplique la 631 no se sigue que no haya permiso; la Ley 1955 lo exige para el suelo.')],
  'Resolución 631 de 2015', 'art. 1, parágrafo', 'R631', d=3, b=2, f='comprension', r='631: agua superficial y alcantarillado; no suelo ni mar.', opec=H),
]
m03_cards = [
C('Restaurante conectado al alcantarillado.', 'No requiere permiso de la CAR; cumple la norma de vertimiento al alcantarillado.', 'Ley 1955 de 2019, art. 13'),
C('Vivienda rural con pozo séptico y campo de infiltración.', 'Requiere permiso: vertimiento al suelo.', 'Ley 1955 de 2019, art. 13'),
C('Términos del permiso de vertimiento.', '10 (verificar) · 10 (completar) · 30 (estudio) · 8 (informe) · 20 (resolución) días hábiles.', 'Decreto 1076, art. 2.2.3.3.5.5'),
C('Vigencia máxima del permiso de vertimiento.', '10 años.', 'Decreto 1076, art. 2.2.3.3.5.7'),
C('¿Cuándo se pide la renovación del permiso de vertimiento?', 'En el primer trimestre del último año de vigencia.', 'Decreto 1076, art. 2.2.3.3.5.10'),
C('¿Quién debe hacer la caracterización?', 'Un laboratorio acreditado por el IDEAM.', 'Decreto 1076, art. 2.2.8.9.1.5'),
C('Parámetros que se cobran en la tasa retributiva.', 'DBO5 y SST.', 'Decreto 1076, Cap. 7 Título 9 (Decreto 1553 de 2024)'),
C('Fórmula de carga contaminante.', 'kg/día = Q (L/s) × C (mg/L) × 0,0864.', 'Cálculo'),
C('¿Aplica la Resolución 631 al vertimiento al suelo?', 'No; aplica a aguas superficiales y alcantarillado.', 'Resolución 631, art. 1'),
C('Plan del prestador de alcantarillado para sus descargas.', 'PSMV (Resolución 1433 de 2004).', 'Resolución 1433 de 2004'),
]
M03 = MOD('M03', '3', 'Vertimientos', 'Permiso, términos, renovación, caracterización y tasa retributiva.', '#B9E8C8', 'oficial', ['250015','T'],
  {'250015': [1, 2, 6], '250013': [2]}, 'OPEC 250015: funciones 1, 2 y 6 («uso, vertimiento o conservación del recurso hídrico»).', 3,
  m03_micro, m03_mapa, m03_audio, m03_qs, m03_cards, comp=['Aporte técnico-profesional'])

# ======================= M04 CAUCES Y RONDAS =======================
m04_micro = [
L('M04L1', 'Ocupación de cauces', '''
La **construcción de obras que ocupen el cauce** de una corriente o depósito de agua requiere **autorización** de la autoridad ambiental, en las condiciones que ella establezca (art. 2.2.3.2.12.1; Decreto-ley 2811 de 1974, art. 102). Ejemplos: puentes, box coulverts, muros de contención en el cauce, espolones, captaciones con obra en el lecho.

- El **Ministerio de Transporte** no requiere esa autorización para **dragados o obras de navegabilidad**, pero coordina con la autoridad ambiental.
- La **ocupación transitoria de playas para pesca de subsistencia** no requiere permiso.
- Las obras hidráulicas se presentan con planos para su **aprobación** (Sección 19 del mismo capítulo).

**Conexión con el cargo:** la F6 de tu OPEC (proyectos de infraestructura pública) te pone a evaluar puentes y alcantarillas de vías municipales: la entidad pública **también** necesita la autorización de ocupación de cauce.
''', rec='Obra en el cauce = autorización previa, sea pública o privada.', trampa='Que la obra sea de un municipio no la exime de la ocupación de cauce.', fuentes=['D1076O']),
L('M04L2', 'Rondas hídricas y áreas forestales protectoras', '''
### Áreas forestales protectoras (art. 2.2.1.1.18.2; antes Decreto 1449 de 1977)
Los propietarios deben mantener en cobertura boscosa:
- **Nacimientos de agua:** por lo menos **100 m a la redonda**, medidos desde su periferia.
- **Cauces de ríos, quebradas y arroyos, permanentes o no, y lagos:** faja **no inferior a 30 m** de ancho a cada lado, paralela a las líneas de mareas máximas.
- **Terrenos con pendiente superior al 100 % (45°)**.

### Ronda hídrica (Ley 1450 de 2011, art. 206; Decreto 2245 de 2017)
Comprende la **faja paralela** al cauce permanente **hasta de 30 m** (bien del Estado, art. 83 lit. d del Decreto-ley 2811) y el **área de protección o conservación aferente**. Las autoridades ambientales la **acotan** con estudios y fijan directrices de manejo.

| Concepto | Qué es | Medida |
|---|---|---|
| Faja paralela (art. 83 d) | Bien inalienable e imprescriptible del Estado | Hasta 30 m |
| Área forestal protectora de cauce | Obligación del propietario | No inferior a 30 m |
| Área forestal protectora de nacimiento | Obligación del propietario | Al menos 100 m a la redonda |
''', rec='Nacimiento: 100 m a la redonda. Cauce: al menos 30 m a cada lado.', trampa='«Hasta 30 m» (faja del Estado) no es lo mismo que «no inferior a 30 m» (área forestal protectora).', fuentes=['D1076R']),
]
m04_mapa = T('Cauces y rondas', T('Ocupación de cauce', '!Toda obra en el cauce: autorización', 'Pública o privada', 'Excepción: dragado de navegabilidad (MinTransporte)', 'Pesca de subsistencia en playas: sin permiso'),
  T('Áreas forestales protectoras', '!Nacimiento: ≥ 100 m a la redonda', '!Cauce o lago: ≥ 30 m a cada lado', 'Pendiente > 100 % (45°)'),
  T('Ronda hídrica', 'Faja paralela hasta 30 m (bien del Estado)', 'Área de protección aferente', 'Acotamiento por la autoridad (Decreto 2245 de 2017)'),
  T('Gestión del riesgo', 'Inundaciones', 'Determinantes para el POT'))
m04_audio = {'t': 'Cauces, rondas y la regla de los cien metros', 'txt': '''Dos números y una regla. La regla: cualquier obra que ocupe el cauce de una corriente o depósito de agua necesita autorización de la autoridad ambiental, sea un puente municipal, un muro de contención o una bocatoma con obra en el lecho. Que la obra sea pública no la exime.
Los números son los de las áreas forestales protectoras. Alrededor de los nacimientos de agua, al menos cien metros a la redonda. A lo largo de ríos, quebradas y arroyos, permanentes o no, y alrededor de lagos, una faja no inferior a treinta metros a cada lado. Y los terrenos con pendiente mayor al cien por ciento, es decir, cuarenta y cinco grados.
No confundas esa faja con la del artículo ochenta y tres del Código de Recursos Naturales: la faja paralela de hasta treinta metros, que es un bien inalienable e imprescriptible del Estado. La ronda hídrica junta esa faja y un área de protección aferente, y la autoridad ambiental la acota con estudios.
En el examen, cuando veas «hasta treinta metros», piensa en el bien del Estado; cuando veas «no inferior a treinta metros», piensa en la obligación del propietario de mantener el bosque protector.'''}
m04_qs = [
Q('M04q01', 'Eres Profesional Especializado de recurso hídrico en la Dirección Regional Gualivá. La alcaldía de Sasaima empezó a construir un box coulvert sobre una quebrada para una vía terciaria, con recursos del departamento. El secretario de obras dice que «las obras públicas no necesitan permiso de la CAR».',
  '¿Qué procede?',
  [('Advertir que la obra requiere autorización de ocupación de cauce y que debe tramitarla ante la CAR.', 'Art. 2.2.3.2.12.1: toda obra que ocupe el cauce requiere autorización; la norma no exceptúa a las entidades territoriales.'),
   ('Aceptar el argumento, porque la obra es de utilidad pública.', 'Razón legal falsa: la utilidad pública no exime de la autorización ambiental.'),
   ('Pedirle solo un informe final de la obra cuando termine.', 'Atajo: invierte el orden; la autorización es previa.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.2.12.1', 'D1076O', d=1, b=3, f='quien', r='Obra pública en el cauce: también autorización.', opec=H),
Q('M04q02', 'En la Dirección Regional Magdalena Centro, el Ministerio de Transporte adelanta un dragado en un tramo del río Magdalena para mantener la navegabilidad. Un pescador de la zona radica una queja porque no ve el permiso de ocupación de cauce.',
  '¿Qué debes explicar en la respuesta?',
  [('Que para dragados de navegabilidad el Ministerio de Transporte no requiere esa autorización, aunque debe coordinar con la autoridad ambiental.', 'Art. 2.2.3.2.12.1: el Ministerio de Transporte no requiere la autorización para operaciones de dragado u obras para mantener la navegabilidad.'),
   ('Que el dragado es ilegal y que la CAR suspenderá la obra de inmediato.', 'Extralimitación: la norma excepciona este caso.'),
   ('Que la queja debe radicarse en la Dimar, única autoridad sobre los ríos.', 'Competencia ajena y razón falsa: la CAR sí es autoridad ambiental en su jurisdicción.')],
  'Decreto 1076 de 2015', 'art. 2.2.3.2.12.1', 'D1076O', d=3, b=2, f='quien', r='Dragado de navegabilidad: excepción para MinTransporte.', opec=H),
Q('M04q03', 'Un propietario de La Calera quiere construir una cabaña a 40 metros de un nacimiento de agua que está dentro de su predio. Dice que «la ronda es de 30 metros, así que está por fuera».',
  '¿Qué le indicas?',
  [('Que alrededor de los nacimientos el área forestal protectora es de al menos 100 metros a la redonda.', 'Art. 2.2.1.1.18.2 lit. a: nacimientos de fuentes de agua, en una extensión por lo menos de 100 metros a la redonda, medidos a partir de su periferia.'),
   ('Que tiene razón: la ronda de 30 metros aplica igual a nacimientos y quebradas.', 'Atajo: aplica a un nacimiento la medida de los cauces.'),
   ('Que puede construir si deja 30 metros de pasto sin intervenir.', 'Razón legal falsa: la obligación es mantener cobertura boscosa en 100 m.')],
  'Decreto 1076 de 2015', 'art. 2.2.1.1.18.2 lit. a', 'D1076R', d=1, b=3, f='quepasa', r='Nacimiento: 100 m a la redonda.', opec=BOTH),
Q('M04q04', 'En la Dirección Regional Sumapaz se evalúa un proyecto de vivienda campestre en Arbeláez junto a una quebrada intermitente. El constructor alega que, como la quebrada se seca en verano, no hay que dejar franja protectora.',
  '¿Qué concluyes?',
  [('Que se debe mantener una faja no inferior a 30 metros a cada lado, porque la norma cubre cauces permanentes o no.', 'Art. 2.2.1.1.18.2 lit. b: faja no inferior a 30 m a cada lado de ríos, quebradas y arroyos, sean permanentes o no.'),
   ('Que no hay franja, porque las quebradas intermitentes no son cauces.', 'Razón legal falsa: la norma incluye expresamente los no permanentes.'),
   ('Que la franja es de 15 metros por tratarse de una quebrada intermitente.', 'Atajo: inventa una medida reducida.')],
  'Decreto 1076 de 2015', 'art. 2.2.1.1.18.2 lit. b', 'D1076R', d=2, b=3, f='quepasa', r='Permanente o no: ≥ 30 m.', opec=H),
Q('M04q05', 'Un compañero de la Dirección Regional Sabana Centro afirma: «La faja paralela de hasta 30 metros del artículo 83 del Código de Recursos Naturales y el área forestal protectora de no menos de 30 metros son exactamente la misma figura».',
  '¿Qué tan acertado está?',
  [('No lo está: la primera es un bien del Estado; la segunda es una obligación de conservación del propietario.', 'Decreto-ley 2811, art. 83 lit. d: faja hasta 30 m, bien inalienable e imprescriptible del Estado. Decreto 1076, art. 2.2.1.1.18.2: área forestal protectora no inferior a 30 m a cargo del propietario. La ronda (Decreto 2245 de 2017) integra la faja y un área aferente.'),
   ('Lo está: ambas miden 30 metros y protegen el cauce.', 'Atajo: iguala dos figuras por la cifra.'),
   ('Lo está a medias: son iguales en zona rural y distintas en zona urbana.', 'Razón legal falsa: la diferencia no depende del suelo urbano o rural.')],
  'Decreto-ley 2811 de 1974 y Decreto 1076 de 2015', 'art. 83 lit. d; art. 2.2.1.1.18.2', 'D1076R', d=3, b=4, f='comprension', r='«Hasta 30» (Estado) ≠ «no menos de 30» (propietario).', opec=H),
Q('M04q06', 'Durante una visita en Villeta encuentras que un particular construyó, sin autorización, un muro de concreto dentro del cauce de una quebrada para proteger su lote. La obra está terminada y ya desvía parte del flujo hacia el predio vecino.',
  '¿Cuál es la actuación técnica más adecuada?',
  [('Documentarlo en el informe técnico con localización y evidencia, y recomendar la actuación sancionatoria y la medida preventiva que corresponda.', 'Art. 2.2.3.2.12.1: la obra requería autorización; el informe técnico soporta la medida preventiva y el procedimiento de la Ley 1333.'),
   ('Exigir al particular que tramite ahora la autorización y archivar el caso si se la otorgan.', 'Atajo: la legalización posterior no borra la infracción ya cometida ni su análisis.'),
   ('Ordenar en la visita que la demuela en 24 horas.', 'Extralimitación: la demolición es una sanción que exige procedimiento; en campo se impone medida preventiva.')],
  'Decreto 1076 de 2015 y Ley 1333 de 2009', 'art. 2.2.3.2.12.1; Ley 1333 arts. 36 y 40', 'D1076O', d=2, b=5, f='mejor', r='Obra sin autorización: informe técnico, medida y sancionatorio.', opec=H),
]
m04_cards = [
C('Municipio construye un box coulvert en una quebrada.', 'Requiere autorización de ocupación de cauce de la CAR.', 'Decreto 1076, art. 2.2.3.2.12.1'),
C('Dragado de navegabilidad del Ministerio de Transporte.', 'No requiere la autorización, pero coordina con la autoridad ambiental.', 'Decreto 1076, art. 2.2.3.2.12.1'),
C('Área forestal protectora de un nacimiento.', 'Al menos 100 m a la redonda desde su periferia.', 'Decreto 1076, art. 2.2.1.1.18.2'),
C('Área forestal protectora de una quebrada intermitente.', 'No inferior a 30 m a cada lado (permanente o no).', 'Decreto 1076, art. 2.2.1.1.18.2'),
C('Faja paralela del art. 83 lit. d del Decreto-ley 2811.', 'Hasta 30 m; bien inalienable e imprescriptible del Estado.', 'Decreto-ley 2811 de 1974'),
C('¿Qué integra la ronda hídrica?', 'La faja paralela y el área de protección o conservación aferente; la acota la autoridad.', 'Ley 1450 de 2011 art. 206; Decreto 2245 de 2017'),
C('Pesca de subsistencia en playas.', 'La ocupación transitoria no requiere permiso.', 'Decreto 1076, sección 12'),
]
M04 = MOD('M04', '4', 'Cauces, rondas y áreas protectoras', 'Ocupación de cauce, faja del Estado, ronda hídrica y áreas forestales protectoras.', '#FFE38F', 'oficial', ['250015'],
  {'250015': [1, 2, 6, 8]}, 'OPEC 250015: funciones 1, 2, 6 y 8 («cauces y áreas forestales protectoras»).', 2,
  m04_micro, m04_mapa, m04_audio, m04_qs, m04_cards)

# ======================= M05 CALIDAD DEL AGUA Y MUESTREO =======================
m05_micro = [
L('M05L1', 'Variables de calidad y qué te dicen', '''
| Variable | Qué indica | Dónde se mide |
|---|---|---|
| **pH** | Acidez o alcalinidad; afecta la vida acuática y la toxicidad de metales | En campo, de inmediato |
| **Temperatura** | Influye en el oxígeno disuelto y las reacciones | En campo |
| **Oxígeno disuelto (OD)** | Capacidad de sostener vida; baja con la carga orgánica | En campo (sonda) o fijado en sitio (Winkler) |
| **DBO5** | Materia orgánica **biodegradable** (oxígeno que consumen los microorganismos en 5 días a 20 °C) | Laboratorio |
| **DQO** | Materia oxidable química (biodegradable y no biodegradable); siempre DQO ≥ DBO5 | Laboratorio |
| **SST** | Sólidos suspendidos: turbiedad, colmatación | Laboratorio |
| **Sólidos sedimentables** | Lo que se asienta en el cono Imhoff en 1 hora | Laboratorio o campo |
| **Grasas y aceites** | Película superficial, problemas en tratamiento | Laboratorio (muestra puntual en vidrio) |
| **Nitrógeno y fósforo** | Nutrientes: eutrofización | Laboratorio |
| **Coliformes (totales, E. coli)** | Contaminación fecal | Laboratorio, tiempo corto |
| **Conductividad** | Sales disueltas | En campo |

**Relación DBO5/DQO:** si es alta (cercana a 0,5 o más), el agua residual es fácilmente biodegradable (típico doméstico); si es baja, hay compuestos poco biodegradables (típico de algunas industrias). Es un criterio técnico para elegir el tratamiento.
''', rec='DBO5 = lo que se comen las bacterias; DQO = todo lo que se oxida. DQO siempre ≥ DBO5.', trampa='Un OD bajo aguas abajo de un vertimiento no prueba por sí solo la infracción: compáralo con aguas arriba y con la carga.', fuentes=['R631'], tipo='inferido'),
L('M05L2', 'Tipos de muestra y cadena de custodia', '''
- **Muestra puntual (simple):** se toma en un momento y lugar. Se usa para parámetros que cambian rápido o se alteran al mezclar: **pH, temperatura, OD, grasas y aceites, coliformes**.
- **Muestra compuesta:** mezcla de alícuotas tomadas en el tiempo, **proporcionales al caudal**, para representar una jornada: **DBO5, DQO, SST, nutrientes**.
- **Muestra integrada:** mezcla de puntos en el espacio (por ejemplo, varias verticales de una sección de río).

**Cadena de custodia:** formato que acompaña la muestra desde la toma hasta el laboratorio: quién tomó, cuándo, dónde (coordenadas), preservación, temperatura de recepción y firmas. Si se rompe, la muestra pierde valor probatorio en un sancionatorio.

**Medición de caudal en el punto:** volumétrico (balde y cronómetro) en descargas pequeñas; vertedero o canaleta Parshall en canales; área-velocidad (correntómetro o molinete) en corrientes.

> La caracterización que exige la CAR la hace un **laboratorio acreditado por el IDEAM** (Decreto 1076, art. 2.2.8.9.1.5).
''', rec='Lo inestable, puntual; lo que representa la jornada, compuesto y proporcional al caudal.', trampa='Una compuesta de grasas y aceites pierde grasa en las paredes de los recipientes: va puntual y en vidrio.', fuentes=['LAB', 'EPA'], v=False, tipo='inferido'),
L('M05L3', 'Preservación y tiempos máximos: qué ensayo, en cuánto tiempo', '''
Tabla de referencia técnica (EPA, 40 CFR 136, Tabla II), la misma lógica que aplican los métodos acreditados:

| Ensayo | Recipiente y preservación | Tiempo máximo |
|---|---|---|
| pH, OD (sonda), cloro residual | Medir en campo | Inmediato |
| OD por Winkler | Botella de vidrio, fijar en sitio, oscuridad | 8 h |
| Coliformes | Estéril, < 10 °C, tiosulfato si hay cloro | 8 h |
| DBO5 | Refrigerar ≤ 6 °C | 48 h |
| Sólidos sedimentables | Refrigerar | 48 h |
| SST | Refrigerar | 7 días |
| DQO | Refrigerar + H2SO4 a pH < 2 | 28 días |
| Nitrógeno amoniacal | Refrigerar + H2SO4 a pH < 2 | 28 días |
| Grasas y aceites | Vidrio, refrigerar + ácido a pH < 2 | 28 días |
| Metales (no mercurio) | HNO3 a pH < 2 | 6 meses |

**Aplicación en campo:** si la muestra de coliformes llega al laboratorio 20 horas después, el resultado **no es válido**; si la DBO5 llega a las 72 horas, tampoco. Por eso la logística de la visita (hora de toma, nevera, transporte) es parte del diseño del muestreo.
''', rec='Coliformes 8 h; DBO 48 h; SST 7 días; DQO y grasas 28 días; metales 6 meses.', trampa='Acidificar la muestra de DBO5 la daña: la DBO solo se refrigera.', fuentes=['EPA'], tipo='inferido'),
L('M05L4', 'Índices y agua para consumo humano', '''
- **ICA (índice de calidad del agua):** el IDEAM lo calcula para corrientes superficiales a partir de variables como OD, SST, DQO, conductividad y pH, y lo expresa en categorías de buena a muy mala. Sirve para el diagnóstico (F5) y para priorizar seguimiento.
- **IRCA (Resolución 2115 de 2007):** índice de riesgo de la calidad del agua **para consumo humano**; lo vigila la autoridad sanitaria. Rangos de referencia: 0-5 sin riesgo; 5,1-14 bajo; 14,1-35 medio; 35,1-80 alto; 80,1-100 inviable sanitariamente.
- **Concesión para consumo humano:** además de la concesión de la CAR, el acueducto requiere la **autorización sanitaria** de la autoridad de salud.

> Competencias: la CAR evalúa la **fuente y los vertimientos**; la autoridad sanitaria vigila el **agua tratada que se entrega**.
''', rec='ICA: el río. IRCA: el agua de la llave.', trampa='La CAR no califica el IRCA de un acueducto: eso es de la autoridad sanitaria.', fuentes=['IRCA'], v=False, tipo='inferido'),
]
m05_mapa = T('Calidad del agua y muestreo', T('Variables', 'Campo: pH, T, OD, conductividad', 'Orgánicas: DBO5 y DQO', 'Sólidos: SST y sedimentables', 'Grasas y aceites', 'Nutrientes: N y P', 'Microbiológicas: coliformes'),
  T('Tipo de muestra', '!Puntual: pH, OD, grasas, coliformes', '!Compuesta proporcional al caudal: DBO5, DQO, SST', 'Integrada en el espacio'),
  T('Preservación y tiempo', '!Coliformes 8 h', '!DBO5 48 h', 'SST 7 días', 'DQO 28 días con ácido', 'Metales 6 meses con HNO3'),
  T('Validez', 'Laboratorio acreditado IDEAM', 'Cadena de custodia', 'Caudal medido en el punto'),
  T('Índices', 'ICA (IDEAM): cuerpo de agua', 'IRCA (Res. 2115/2007): consumo humano'))
m05_audio = {'t': 'Muestreo de agua: qué, cómo y en cuánto tiempo', 'txt': '''Piensa en una visita de seguimiento a una curtiembre. Antes de salir, la pregunta es qué vas a medir y cómo llega eso al laboratorio a tiempo.
En campo mides lo que cambia en minutos: pH, temperatura, oxígeno disuelto y conductividad. Esas variables no se llevan al laboratorio: se miden inmediatamente.
Las grasas y aceites y los coliformes van en muestra puntual. Las grasas, en frasco de vidrio y acidificadas. Los coliformes, en recipiente estéril, frío, y con un tiempo muy corto: ocho horas como referencia.
La DBO cinco, la DQO y los sólidos suspendidos representan la jornada, así que se toman en muestra compuesta proporcional al caudal. La DBO solo se refrigera y aguanta cuarenta y ocho horas. Los sólidos suspendidos, siete días. La DQO se acidifica y aguanta veintiocho días. Los metales, con ácido nítrico, hasta seis meses.
Todo viaja con cadena de custodia: quién tomó la muestra, a qué hora, en qué punto, con qué preservación y a qué temperatura llegó. Si se rompe la cadena, la muestra pierde valor como prueba.
Y la regla legal: la caracterización que pide la Corporación la hace un laboratorio acreditado por el IDEAM.'''}
m05_qs = [
Q('M05q01', 'Programas una visita de seguimiento a un vertimiento industrial en Tocancipá. El laboratorio acreditado queda en Bogotá y la camioneta llegará allí unas 30 horas después de la toma, porque la comisión sigue a otro municipio.',
  '¿Qué parámetro quedaría comprometido con esa logística?',
  [('Los coliformes, cuyo tiempo máximo de referencia es de 8 horas.', 'EPA 40 CFR 136, Tabla II: coliformes, 8 horas; DBO5, 48 horas. Con 30 horas, los coliformes ya no son válidos.'),
   ('La DQO, que debe analizarse en menos de 24 horas.', 'Razón técnica falsa: la DQO acidificada y refrigerada admite 28 días.'),
   ('Los metales, que se degradan en un día.', 'Razón técnica falsa: los metales con HNO3 a pH < 2 admiten hasta 6 meses.')],
  'Referencia técnica EPA 40 CFR 136, Tabla II', 'tiempos máximos de almacenamiento', 'EPA', d=2, b=4, f='cuando', r='Coliformes: 8 h. Planea la ruta con eso.', opec=H),
Q('M05q02', 'Un técnico contratista propone tomar la muestra para grasas y aceites de una trampa de grasas de un restaurante de Fusagasugá como parte de la muestra compuesta de 8 horas, en el mismo bidón plástico de los demás parámetros.',
  '¿Qué corriges?',
  [('Que las grasas y aceites se toman en muestra puntual, en recipiente de vidrio y preservada con ácido.', 'EPA, Tabla II: grasas y aceites en vidrio, refrigeradas y acidificadas; se toman puntuales porque se adhieren a las paredes y se pierden al componer.'),
   ('Nada: la compuesta es más representativa para todos los parámetros.', 'Atajo: la compuesta no sirve para parámetros que se alteran al mezclar.'),
   ('Que deben tomarse a las 24 horas, después de que se enfríe la trampa.', 'Razón técnica falsa: la oportunidad depende del proceso, no del enfriamiento.')],
  'Referencia técnica EPA 40 CFR 136, Tabla II', 'grasas y aceites', 'EPA', d=2, b=3, f='quesigue', r='Grasas: puntual, vidrio, ácido.', opec=H),
Q('M05q03', 'En la caracterización de una planta de sacrificio de Ubaté obtienes DBO5 = 1.200 mg/L y DQO = 900 mg/L, del mismo punto y la misma hora.',
  '¿Qué concluyes de esos resultados?',
  [('Que son inconsistentes, porque la DQO debe ser mayor o igual que la DBO5; hay que revisar el reporte con el laboratorio.', 'La DQO mide toda la materia oxidable químicamente, que incluye la biodegradable; por eso DQO ≥ DBO5.'),
   ('Que el agua es muy biodegradable y apta para tratamiento biológico.', 'Atajo: interpreta la relación sin advertir que es físicamente imposible.'),
   ('Que la DBO5 alta demuestra por sí sola la infracción de la norma.', 'Extralimitación: primero hay que validar el dato y compararlo con el límite de la tabla del sector.')],
  'Conocimiento técnico de calidad del agua', 'relación DBO5/DQO', '', d=3, b=4, f='comprension', r='DQO ≥ DBO5, siempre.', opec=H, fuente='Conocimiento técnico (Standard Methods)'),
Q('M05q04', 'Un vertimiento doméstico tratado tiene DBO5 = 90 mg/L y DQO = 180 mg/L. Otro, de una industria química, tiene DBO5 = 40 mg/L y DQO = 400 mg/L.',
  '¿Qué indica la comparación?',
  [('El doméstico es más biodegradable (DBO5/DQO = 0,5) que el industrial (0,1), que tiene compuestos poco biodegradables.', 'Relación DBO5/DQO alta: fácilmente biodegradable; baja: materia difícil de degradar biológicamente.'),
   ('El industrial contamina menos porque su DBO5 es menor.', 'Atajo: mira una sola variable; la DQO de 400 indica alta carga oxidable.'),
   ('Ambos son iguales porque la DQO duplica o más a la DBO5.', 'Lectura incompleta: la proporción cambia mucho entre ambos.')],
  'Conocimiento técnico de calidad del agua', 'relación DBO5/DQO', '', d=2, b=4, f='calculo', r='DBO5/DQO alto = biodegradable.', opec=H, fuente='Conocimiento técnico (Standard Methods)'),
Q('M05q05', 'Para verificar el cumplimiento de un vertimiento de una procesadora de alimentos que opera de 6 a. m. a 6 p. m. con caudales muy variables, debes definir cómo muestrear DBO5, DQO y SST.',
  '¿Qué tipo de muestra es la adecuada?',
  [('Compuesta, con alícuotas proporcionales al caudal durante la jornada de operación.', 'La muestra compuesta proporcional al caudal representa la carga real de la jornada para parámetros estables.'),
   ('Una muestra puntual a las 6 p. m., al cierre de la jornada.', 'Atajo: un solo instante no representa una descarga variable.'),
   ('Una muestra puntual en el momento de mayor caudal, para ser conservadores.', 'Sesga el resultado: no representa la jornada y puede sobreestimar o subestimar la carga.')],
  'Conocimiento técnico de muestreo', 'muestra compuesta', '', d=2, b=3, f='mejor', r='Variable en el tiempo: compuesta proporcional al caudal.', opec=H, fuente='Conocimiento técnico (Standard Methods)'),
Q('M05q06', 'Al recibir el informe de laboratorio de un vertimiento en Villeta, ves que la cadena de custodia no registra la hora de toma ni la temperatura de recepción de las muestras, y que la firma de entrega está en blanco.',
  '¿Cuál es la implicación principal?',
  [('Que los resultados pierden valor probatorio, porque no se puede verificar la preservación ni el tiempo de análisis.', 'La cadena de custodia demuestra la integridad de la muestra; sin hora ni temperatura no se puede comprobar el cumplimiento de los tiempos y la preservación.'),
   ('Ninguna, porque el laboratorio está acreditado por el IDEAM.', 'Atajo: la acreditación del laboratorio no suple los vacíos de la toma y el transporte.'),
   ('Que hay que repetir solo los parámetros de campo.', 'Respuesta incompleta: el problema afecta a todas las muestras transportadas.')],
  'Conocimiento técnico de muestreo', 'cadena de custodia', 'LAB', d=2, b=4, f='quepasa', r='Sin cadena de custodia no hay prueba sólida.', opec=H, fuente='Conocimiento técnico'),
Q('M05q07', 'Un compañero propone acidificar con ácido sulfúrico la muestra de DBO5 «para que aguante más», porque el laboratorio no recibe los fines de semana.',
  '¿Qué le respondes?',
  [('Que la DBO5 no se acidifica: solo se refrigera y se analiza dentro de 48 horas.', 'EPA, Tabla II: DBO, refrigerar ≤ 6 °C, 48 horas. Acidificar inhibe a los microorganismos que miden la demanda.'),
   ('Que es correcto: con ácido la DBO5 aguanta 28 días, como la DQO.', 'Atajo: copia la preservación de la DQO a la DBO.'),
   ('Que es correcto si además se congela la muestra.', 'Razón técnica falsa: congelar tampoco es preservación válida para DBO.')],
  'Referencia técnica EPA 40 CFR 136, Tabla II', 'DBO', 'EPA', d=2, b=3, f='quepasa', r='DBO: solo frío y 48 h.', opec=H),
Q('M05q08', 'Una junta de acueducto veredal de Supatá pide a la CAR que le certifique el IRCA del agua que entrega a las viviendas, porque la Secretaría de Salud le reportó «riesgo alto».',
  '¿Qué respondes?',
  [('Que la vigilancia de la calidad del agua para consumo humano y el IRCA corresponden a la autoridad sanitaria; la CAR atiende lo relativo a la fuente y la concesión.', 'Resolución 2115 de 2007: el IRCA es un instrumento de vigilancia sanitaria. La CAR otorga la concesión y protege la fuente.'),
   ('Que la CAR hará un muestreo y expedirá el certificado de IRCA.', 'Competencia ajena: la CAR no certifica el IRCA.'),
   ('Que el IRCA alto obliga a la CAR a revocar la concesión del acueducto.', 'Extralimitación: el IRCA no es causal automática de revocatoria de la concesión.')],
  'Resolución 2115 de 2007', 'IRCA', 'IRCA', d=2, b=3, f='quien', r='IRCA: autoridad sanitaria.', opec=BOTH, v=False),
]
m05_cards = [
C('Parámetros que se miden de inmediato en campo.', 'pH, temperatura, oxígeno disuelto (sonda), conductividad y cloro residual.', 'EPA 40 CFR 136, Tabla II'),
C('Tiempo máximo para coliformes.', '8 horas, refrigerados y con tiosulfato si hay cloro.', 'EPA 40 CFR 136, Tabla II'),
C('Tiempo máximo para DBO5.', '48 horas, solo refrigerada (≤ 6 °C).', 'EPA 40 CFR 136, Tabla II'),
C('Preservación de la DQO.', 'Refrigerar y H2SO4 a pH < 2; hasta 28 días.', 'EPA 40 CFR 136, Tabla II'),
C('Grasas y aceites: tipo de muestra.', 'Puntual, en vidrio, refrigerada y acidificada; hasta 28 días.', 'EPA 40 CFR 136, Tabla II'),
C('SST: tiempo máximo.', '7 días refrigerados.', 'EPA 40 CFR 136, Tabla II'),
C('Metales: preservación.', 'HNO3 a pH < 2; hasta 6 meses.', 'EPA 40 CFR 136, Tabla II'),
C('Relación entre DBO5 y DQO.', 'DQO ≥ DBO5 siempre; DBO5/DQO alto = biodegradable.', 'Conocimiento técnico'),
C('Muestra para descarga variable en la jornada.', 'Compuesta, proporcional al caudal.', 'Conocimiento técnico'),
C('¿Quién vigila el IRCA?', 'La autoridad sanitaria (Resolución 2115 de 2007).', 'Resolución 2115 de 2007'),
]
M05 = MOD('M05', '5', 'Calidad del agua, muestreo y ensayos', 'Variables, tipos de muestra, preservación, tiempos máximos, cadena de custodia e índices.', '#C9B8FF', 'inferido', ['250015'],
  {'250015': [2, 5, 6]}, 'Inferido de las funciones 2, 5 y 6 (control y seguimiento de vertimientos; diagnóstico del recurso hídrico).', 2,
  m05_micro, m05_mapa, m05_audio, m05_qs, m05_cards)

MODS = [M02, M03, M04, M05]
