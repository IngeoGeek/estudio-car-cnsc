# -*- coding: utf-8 -*-
"""Notas clave: hojas de consulta rápida pedidas por el aspirante (3 dic 2026).
Cada nota: id, grupo, título, descripción corta, módulos relacionados y contenido en Markdown."""

GRUPOS_N = [
    ('plazos', 'Plazos, recursos y órdenes'),
    ('agua', 'Calidad del agua y muestreo'),
    ('datos', 'Excel y Power BI'),
    ('info', 'Información pública'),
]

NOTAS = [
{'id': 'N01', 'g': 'plazos', 't': 'Línea de tiempo: petición, recursos e insistencia', 'd': 'Del radicado al juez, día por día.', 'mods': ['M10', 'M19'], 'md': '''
## Derecho de petición (Ley 1755 de 2015)
1. **Día 0 · Radicación.** Se recibe por cualquier medio; no se puede negar la radicación (art. 15).
2. **Hasta el día 5 · ¿No es competente?** Remitir a la entidad competente e informar al peticionario (art. 21).
3. **Hasta el día 10 · ¿Está incompleta?** Requerir que la complete; el peticionario tiene 1 mes, prorrogable por otro (art. 17). Si no responde: desistimiento tácito.
4. **Día 10 · Vence** la petición de **documentos e información**. Si no se responde, se entiende aceptada y los documentos se entregan en los 3 días siguientes (art. 14).
5. **Día 15 · Vence** la petición de **interés general o particular** (regla general).
6. **Día 30 · Vence** la **consulta**.
- **¿No alcanza el plazo?** Avisar **antes de que venza**, con los motivos y la nueva fecha, sin pasar del **doble** del término inicial (art. 14, par.).
- **¿Llega otra igual antes de responder?** No es reiterativa, porque el art. 19 habla de peticiones *ya resueltas*. Se acumula al mismo trámite (CPACA, art. 36) y se responde a tiempo.
- **¿Llega otra igual después de responder?** Se puede remitir a la respuesta anterior (art. 19), salvo derechos imprescriptibles o si ahora subsana requisitos.
- **¿Más de 10 personas piden lo mismo?** Se puede dar una respuesta única, publicada (art. 22).

## Si se niega por reserva
1. **Respuesta de rechazo motivada:** indica la norma de reserva y se notifica (art. 25).
2. **Insistencia (art. 26):** el peticionario la presenta **por escrito, sustentada, en la notificación o dentro de los 10 días siguientes**.
3. **La entidad envía** la documentación al **Tribunal Administrativo** (autoridades nacionales, departamentales o del Distrito Capital) o al **juez administrativo** (autoridades distritales y municipales) en **máximo 10 días**.
4. **El juez o tribunal decide en única instancia** dentro de los **10 días** siguientes.

## Recursos contra actos administrativos (CPACA)
| Recurso | Ante quién | Plazo | Nota |
|---|---|---|---|
| **Reposición** | Quien expidió la decisión | 10 días hábiles tras la notificación | Para que aclare, modifique, adicione o revoque |
| **Apelación** | Inmediato superior | 10 días hábiles (puede ir subsidiaria a la reposición) | No procede contra decisiones de ministros, directores de departamento administrativo, superintendentes ni **representantes legales de entidades descentralizadas** (el director general de la CAR): contra ellas, solo reposición |
| **Queja** | Superior de quien **rechazó la apelación** | 5 días tras la notificación del rechazo | Con copia de la providencia que negó la apelación (art. 74, num. 3) |
| **Insistencia** | Juez o tribunal administrativo | 10 días tras la negativa por reserva | Solo para información reservada (Ley 1755, art. 26) |

- **Silencio:** si no se resuelve la petición en 3 meses, hay silencio negativo (art. 83). Si no se resuelve el recurso en 2 meses, también hay silencio negativo (art. 86).
- **Para el sancionatorio ambiental y los demás términos,** ver la **Tabla de términos** de la app (pestaña Más).

> Para recordarlo: **10 · 15 · 30** para peticiones · **10** para reponer o apelar · **5** para la queja · **10 + 10 + 10** en la insistencia.
'''},
{'id': 'N02', 'g': 'plazos', 't': 'Órdenes de prioridad y prevalencia', 'd': 'Concesiones, 1 %, PMA, normas y control interno.', 'mods': ['M02', 'M20', 'M06', 'M21'], 'md': '''
## Prioridad para otorgar concesiones (Decreto 1076, art. 2.2.3.2.7.6)
1. Consumo humano **colectivo o comunitario**, urbano o rural.
2. Necesidades **domésticas individuales**.
3. Usos agropecuarios **comunitarios** (incluye acuicultura y pesca).
4. Usos agropecuarios **individuales**.
5. Generación de **energía hidroeléctrica**.
6. Usos **industriales** o manufactureros.
7. Usos **mineros**.
8. Usos **recreativos comunitarios**.
9. Usos **recreativos individuales**.

> Si dos usuarios piden la misma agua y no alcanza para ambos, gana el de mayor prioridad, no el que radicó primero. La autoridad puede variar el orden según las necesidades de la región (art. 2.2.3.2.7.7).

## Inversión forzosa del 1 % (Decreto 1076, arts. 2.2.9.3.1.4 y 2.2.9.3.1.9)
**Dónde se invierte:**
1. Subzona hidrográfica del proyecto.
2. Zona hidrográfica, solo con sustento técnico.

**En qué se invierte:**
1. Con POMCA: (a) restauración y uso sostenible, (b) PTAR en municipios de categorías 4, 5 y 6, (c) instrumentación con el IDEAM.
2. Acciones complementarias: compra de predios.
3. Sin POMCA: formular el POMCA hasta el tope del Ministerio; el resto, al punto 1.

## Jerarquía de las medidas de manejo (PMA)
1. **Prevenir**
2. **Mitigar**
3. **Corregir**
4. **Compensar**, solo lo que no se pudo evitar, mitigar ni corregir.

## Prevalencia de instrumentos de planificación
- El **POMCA** es norma de **superior jerarquía** y **determinante ambiental** de los POT (Decreto 1076, art. 2.2.3.1.5.6; Ley 388, art. 10).
- **Pirámide normativa:** Constitución → leyes (estatutarias y orgánicas primero) → decretos → resoluciones y acuerdos → actos particulares.

## Control interno (MIPG): líneas de defensa
1. **Estratégica:** alta dirección y comité de control interno.
2. **Primera:** líderes de proceso, que ejecutan los controles.
3. **Segunda:** planeación y coordinadores, que monitorean.
4. **Tercera:** Oficina de Control Interno, que evalúa con independencia.
'''},
{'id': 'N03', 'g': 'datos', 't': 'Excel: fórmulas que más sirven en la CAR', 'd': 'Plazos hábiles, búsquedas, sumas con criterios.', 'mods': ['M12'], 'md': '''
Excel en español usa **punto y coma (;)** como separador de argumentos. Entre paréntesis va el nombre en inglés.

## Fechas y plazos
| Necesito | Fórmula | Ejemplo CAR |
|---|---|---|
| Fecha de vencimiento en días hábiles | `=DIA.LAB(inicio; días; Festivos)` (WORKDAY) | `=DIA.LAB(B2; 15; Festivos)` vence una petición |
| Días hábiles entre dos fechas | `=DIAS.LAB(inicio; fin; Festivos)` (NETWORKDAYS) | ¿Cuántos días hábiles tardó la respuesta? |
| Días que faltan para vencer | `=DIAS.LAB(HOY(); C2; Festivos)` | Semáforo de PQRSD |
| Sumar meses | `=FECHA.MES(B2; 6)` (EDATE) | 6 meses tras el montaje (plan del 1 %) |
| Años de vigencia | `=SIFECHA(B2; HOY(); "y")` (DATEDIF) | Antigüedad de una concesión |

> Ponga los festivos de Colombia en un rango con nombre (Fórmulas → Administrador de nombres) llamado **Festivos**.

## Buscar y cruzar
| Necesito | Fórmula |
|---|---|
| Traer un dato por expediente | `=BUSCARX(A2; Exp[Número]; Exp[Usuario]; "No existe")` (XLOOKUP) |
| Versión clásica | `=BUSCARV(A2; Tabla; 3; FALSO)`: siempre **FALSO** para coincidencia exacta |
| Evitar #N/D | `=SI.ERROR(fórmula; "Sin dato")` (IFERROR) |
| Lista sin repetidos | `=UNICOS(Tabla[Municipio])` (UNIQUE) |
| Filtrar registros | `=FILTRAR(Tabla; Tabla[Estado]="Vencida")` (FILTER) |

## Contar y sumar con condiciones
| Necesito | Fórmula |
|---|---|
| Caudal por municipio y uso | `=SUMAR.SI.CONJUNTO(Tabla[Caudal]; Tabla[Municipio]; "Guatavita"; Tabla[Uso]; "Doméstico")` |
| Número de PQRSD vencidas por regional | `=CONTAR.SI.CONJUNTO(Tabla[Regional]; "Sumapaz"; Tabla[Estado]; "Vencida")` |
| Promedio de DBO5 por punto | `=PROMEDIO.SI(Tabla[Punto]; "P1"; Tabla[DBO5])` |
| Porcentaje de oportunidad | `=CONTAR.SI(Tabla[A tiempo]; "Sí") / CONTARA(Tabla[A tiempo])` |

## Lógica
- `=SI(C2<HOY(); "Vencida"; SI(C2-HOY()<=3; "Por vencer"; "En término"))` sirve de semáforo.
- `=Y(pH>=6; pH<=9)` verifica rangos; `=O(...)` comprueba si cumple al menos una condición.

## Buenas prácticas
- Convierta los datos en **Tabla** (Ctrl + T): las fórmulas usan nombres de columna y crecen solas.
- Use **validación de datos** (listas) para municipio, uso y estado; evita errores de digitación.
- Use **formato condicional** para el semáforo de plazos y para los valores que superan la norma.
- **Tablas dinámicas** para resúmenes por regional, uso o año, sin fórmulas.
'''},
{'id': 'N04', 'g': 'datos', 't': 'Power BI: modelo, relaciones y DAX', 'd': 'Cómo armar un tablero que no mienta.', 'mods': ['M12'], 'md': '''
## 1. El modelo en estrella
- **Tabla de hechos**, al centro: lo que se mide, con muchas filas (PQRSD, concesiones, monitoreos).
- **Tablas de dimensión**, alrededor: cómo se filtra (Calendario, Municipio, Regional, Usuario, Fuente, Parámetro).
- **Relación uno a varios (1:*)** desde la dimensión hacia los hechos, con **clave única** en la dimensión.
- **Dirección de filtro simple:** de la dimensión hacia los hechos. Evite la bidireccional, porque crea ambigüedades y resultados raros.
- **Una sola tabla Calendario**, continua y **marcada como tabla de fechas**, relacionada con cada fecha de los hechos (si hay varias fechas, se usa USERELATIONSHIP).

| Error típico | Síntoma | Solución |
|---|---|---|
| Clave repetida en la dimensión | Relación varios a varios; totales duplicados | Depurar la dimensión con claves únicas |
| Sin tabla de fechas | TOTALYTD o SAMEPERIODLASTYEAR en blanco | Crear y marcar el Calendario |
| Filtro bidireccional | Totales que cambian sin lógica | Volver a dirección simple |
| Tabla plana gigante | Archivo pesado y lento | Separar hechos y dimensiones |

## 2. Power Query: limpiar antes de cargar
1. **Obtener datos → Carpeta:** combina todos los Excel de las regionales.
2. **Promover encabezados**, **cambiar tipos** (fecha, número, texto).
3. **Quitar duplicados** y filas vacías; **reemplazar valores** («Sabana centro» → «Sabana Centro»).
4. **Columna condicional** (por ejemplo, rango de caudal).
5. Los pasos quedan grabados y se repiten en cada **Actualizar**.

## 3. DAX: medidas, no columnas, para los totales
| Medida | Fórmula |
|---|---|
| Total PQRSD | `Total PQRSD = COUNTROWS(PQRSD)` |
| Vencidas | `Vencidas = CALCULATE(COUNTROWS(PQRSD), PQRSD[Estado] = "Vencida")` |
| % oportunidad | `% a tiempo = DIVIDE([Respondidas a tiempo], [Total respondidas])` |
| Caudal otorgado | `Caudal total = SUM(Concesiones[Caudal_Ls])` |
| Usuarios distintos | `Usuarios = DISTINCTCOUNT(Concesiones[NIT])` |
| Acumulado del año | `Caudal acumulado = TOTALYTD([Caudal total], Calendario[Fecha])` |
| Mismo periodo año anterior | `Año anterior = CALCULATE([Total PQRSD], SAMEPERIODLASTYEAR(Calendario[Fecha]))` |
| Participación sobre el total | `% del total = DIVIDE([Caudal total], CALCULATE([Caudal total], ALL(Municipio)))` |
| Clasificar | `Semáforo = SWITCH(TRUE(), [% a tiempo] >= 0.95, "Verde", [% a tiempo] >= 0.8, "Amarillo", "Rojo")` |
| Traer un dato de la dimensión | `RELATED(Municipio[Regional])` (en una columna calculada de la tabla de hechos) |

- **DIVIDE** evita el error de división por cero.
- **CALCULATE** cambia el contexto de filtro; es la función más importante.
- **Medida:** se calcula según los filtros del visual. **Columna calculada:** se calcula fila por fila al cargar y ocupa memoria.

## 4. El tablero
- **Arriba, tarjetas** con 3 a 5 indicadores: total, vencidas, % a tiempo, caudal otorgado.
- **Barras** para comparar regionales; **líneas** para series de tiempo; **mapa** para puntos de monitoreo.
- **Segmentadores** de regional, año y tipo.
- **Seguridad por filas (RLS):** cada regional ve solo lo suyo. Se usa un rol con un filtro DAX sobre la tabla Regional.
- Publicar en el servicio y programar la **actualización**.
'''},
{'id': 'N05', 'g': 'agua', 't': 'Agua para consumo humano: Resolución 2115 de 2007 e IRCA', 'd': 'Valores máximos y cómo se califica el riesgo.', 'mods': ['M05'], 'md': '''
## Características físicas (arts. 2 a 4)
| Parámetro | Valor máximo aceptable |
|---|---|
| Color aparente | 15 UPC |
| Olor y sabor | Aceptable |
| Turbiedad | 2 UNT |
| Conductividad | Hasta 1000 µS/cm |
| pH | 6,5 a 9,0 |

## Químicas con efecto adverso en la salud (art. 5) · mg/L
| Sustancia | Valor | Sustancia | Valor |
|---|---|---|---|
| Antimonio | 0,02 | Cromo total | 0,05 |
| Arsénico | 0,01 | Mercurio | 0,001 |
| Bario | 0,7 | Níquel | 0,02 |
| Cadmio | 0,003 | Plomo | 0,01 |
| Cianuro libre y disociable | 0,05 | Selenio | 0,01 |
| Cobre | 1,0 | Trihalometanos totales | 0,2 |
| HAP | 0,01 | | |

## Químicas con implicaciones en la salud (art. 6) · mg/L
COT 5,0 · nitritos 0,1 · nitratos 10 · fluoruros 1,0.

## Químicas con consecuencias económicas (art. 7) · mg/L
| Sustancia | Valor | Sustancia | Valor |
|---|---|---|---|
| Calcio | 60 | Magnesio | 36 |
| Alcalinidad total (CaCO3) | 200 | Manganeso | 0,1 |
| Cloruros | 250 | Molibdeno | 0,07 |
| Aluminio | 0,2 | Sulfatos | 250 |
| Dureza total (CaCO3) | 300 | Zinc | 3 |
| Hierro total | 0,3 | Fosfatos | 0,5 |

## Desinfección y microbiología (arts. 9 y 11)
- **Cloro residual libre: 0,3 a 2,0 mg/L** en cualquier punto de la red.
- **Coliformes totales y E. coli: 0 UFC/100 cm³** (filtración por membrana). Ninguna muestra puede tener E. coli.

## IRCA (arts. 13 y 15)
| IRCA (%) | Nivel de riesgo | Se notifica a |
|---|---|---|
| 0 – 5 | Sin riesgo | Se continúa la vigilancia |
| 5,1 – 14 | Bajo | Prestador y COVE |
| 14,1 – 35 | Medio | Además, alcalde y gobernador |
| 35,1 – 80 | Alto | Además, Superservicios |
| 80,1 – 100 | Inviable sanitariamente | Además, Ministerios, INS, Contraloría y Procuraduría |

- **Puntajes de riesgo** de los que más pesan: E. coli 25 · coliformes totales 15 · turbiedad 15 · cloro residual libre 15 · color 6. Los 22 parámetros suman 100.
- **Regla de oro:** si una sustancia del **art. 5** (o un plaguicida del art. 8) supera su valor, el IRCA de la muestra es **100**, sin importar lo demás.
- **Quién vigila:** la autoridad **sanitaria** (secretaría de salud), no la CAR. La CAR protege la **fuente**.
'''},
{'id': 'N06', 'g': 'agua', 't': 'Criterios por uso y límites de vertimiento', 'd': 'Agrícola, pecuario, industrial, Res. 0565 de 2026 y Res. 631 de 2015.', 'mods': ['M03', 'M05'], 'md': '''
## Criterios de calidad por uso del agua: qué rige hoy
- **Hoy (diciembre de 2026):** siguen los **criterios transitorios** de los arts. 2.2.3.3.9.2 a 2.2.3.3.9.13 del Decreto 1076, que vienen del Decreto 1594 de 1984.
- **Resolución 0565 de 2026 (Minambiente):** fija nuevos criterios para todos los usos. Se publicó el 21 de mayo de 2026 y **rige un año después** (art. 15), hacia mayo de 2027. Los PORH ya adoptados o en elaboración no están obligados a ajustar sus objetivos.

## Criterios transitorios vigentes (Decreto 1076) · mg/L
| Parámetro | Uso agrícola (art. 2.2.3.3.9.5) | Uso pecuario (art. 2.2.3.3.9.6) |
|---|---|---|
| Aluminio | 5,0 | 5,0 |
| Arsénico | 0,1 | 0,2 |
| Cadmio | 0,01 | 0,05 |
| Cinc | 2,0 | 25,0 |
| Cobre | 0,2 | 0,5 |
| Cromo (Cr+6) | 0,1 | 1,0 |
| Berilio · cobalto · flúor (agrícola) | 0,1 · 0,05 · 1,0 | — |
| Boro · mercurio · plomo (pecuario) | — | 5,0 · 0,01 · 0,1 |
| Nitratos + nitritos (N) · nitrito (N) (pecuario) | — | 100 · 10 |

Consulte en la Biblioteca la tabla completa de cada artículo; aquí van los parámetros más preguntados.

## Resolución 0565 de 2026 (cuando entre a regir) · valores destacados
| Parámetro | Consumo humano, previo tratamiento | Agrícola | Pecuario |
|---|---|---|---|
| pH | 5,0 a 9,0 | 6,5 a 8,5 | 6,5 a 8,5 |
| Arsénico (mg/L) | 0,01 | 0,1 | 0,025 |
| Plomo (mg/L) | 0,01 | 5 | 0,1 |
| Mercurio (mg/L) | 0,002 | 0,002 | 0,01 |
| Cadmio (mg/L) | 0,003 | 0,01 | 0,05 |
| Boro (mg/L) | 2,4 | 3 | 5 |
| Coliformes termotolerantes (NMP/100 mL) | 2000 a 20000, según tratamiento | 200 (cultivos de consumo crudo) o 1000 | 100 |

- **Uso industrial:** la Resolución 0565 **no fija criterios de calidad** (art. 8). Cada industria define la calidad que necesita su proceso.
- Verifique estos valores en el Diario Oficial antes de aplicarlos; se tomaron de una copia publicada por terceros.

## Vertimientos: Resolución 631 de 2015
- **Aplica** a vertimientos puntuales a **aguas superficiales** y al **alcantarillado**. **No aplica** al suelo ni al mar.
- **Al suelo:** para ARD tratadas rige la **Resolución 0699 de 2021**.
- **Temperatura:** máximo 40 °C. En la zona de mezcla, la diferencia de temperatura debe ser de 5 °C o menos a 100 m del vertimiento.

**Art. 8 · ARD de soluciones individuales (viviendas unifamiliares o bifamiliares):**
| Parámetro | Límite |
|---|---|
| pH | 6,00 a 9,00 |
| DQO | 200 mg/L |
| DBO5 | 90 mg/L |
| SST | 100 mg/L |
| Sólidos sedimentables | 5 mL/L |
| Grasas y aceites | 20 mg/L |
| SAAM, hidrocarburos, fósforo y nitrógeno | Análisis y reporte |

- **ARD y ARnD de prestadores de alcantarillado** con carga ≤ 625 kg/d de DBO5: DQO 180 mg/L y SST 90 mg/L. Para cargas mayores los límites son más estrictos (consulte el artículo).
- **ARnD:** cada actividad industrial, comercial o de servicios tiene su propia tabla en los artículos siguientes, con parámetros específicos de su sector.

> Criterio de calidad = cómo debe estar el **río** para un uso. Límite de vertimiento = cómo puede salir el **tubo**. No se mezclan.
'''},
{'id': 'N07', 'g': 'agua', 't': 'Para qué se mide cada parámetro', 'd': 'Qué indica cada análisis y cuándo pedirlo.', 'mods': ['M05', 'M03', 'M13'], 'md': '''
| Parámetro | Qué indica | Cuándo lo pido |
|---|---|---|
| **pH** | Acidez o alcalinidad; controla la solubilidad de metales y la vida acuática | Siempre; se mide en campo |
| **Temperatura** | Afecta el oxígeno disuelto y las reacciones; contaminación térmica | Siempre en campo |
| **Oxígeno disuelto (OD)** | Salud del río; bajo OD = materia orgánica consumiéndolo | Evaluar el estado de un tramo aguas abajo de un vertimiento |
| **DBO5** | Materia orgánica **biodegradable**: el oxígeno que consumen los microorganismos en 5 días | Vertimientos domésticos, lácteos, mataderos |
| **DQO** | Materia orgánica e inorgánica **oxidable químicamente**; siempre mayor o igual a la DBO5 | Industria; la relación DBO5/DQO indica si el agua es tratable biológicamente |
| **SST** | Partículas en suspensión: turbiedad, colmatación, metales adheridos | Minería, construcción, vertimientos |
| **Sólidos sedimentables** | Lo que se asienta en una hora (cono Imhoff) | Eficiencia de desarenadores y sedimentadores |
| **Turbiedad** | Claridad; protege a los patógenos de la desinfección | Agua potable, captaciones |
| **Color** | Materia orgánica disuelta (húmicos), hierro, manganeso | Agua potable |
| **Conductividad** | Sales disueltas totales | Salinidad para riego; detectar vertimientos industriales |
| **Grasas y aceites** | Película superficial que impide el intercambio de oxígeno | Restaurantes, talleres, mataderos |
| **SAAM (detergentes)** | Tensoactivos; espuma y toxicidad | Lavanderías, vertimientos domésticos |
| **Nitrógeno y fósforo** | Nutrientes: **eutrofización** (algas, buchón) | Embalses, humedales, ARD |
| **Nitratos y nitritos** | Contaminación agrícola o fecal; riesgo en bebés (metahemoglobinemia) | Pozos en zonas agrícolas |
| **Coliformes totales y E. coli** | Contaminación **fecal** y riesgo de patógenos | Agua potable, recreación, riego de hortalizas |
| **Cloro residual libre** | Que la desinfección sigue activa en la red | Agua potable, en red |
| **Hierro y manganeso** | Color, sabor, manchas; agua subterránea | Pozos |
| **Dureza y alcalinidad** | Incrustaciones; capacidad de amortiguar el pH | Agua potable e industria |
| **Metales (Pb, Cd, Hg, As, Cr)** | Tóxicos acumulables | Minería, curtiembres (cromo), galvanoplastia |
| **Hidrocarburos (HTP)** | Derrames y talleres | Estaciones de servicio, contingencias |
| **Trihalometanos** | Subproducto de clorar agua con materia orgánica | Plantas de potabilización |

> **DBO5 alta + OD bajo aguas abajo** = la materia orgánica del vertimiento se está comiendo el oxígeno del río.
'''},
{'id': 'N08', 'g': 'agua', 't': 'Cloro libre, combinado y total: cómo medirlo', 'd': 'Método DPD en campo, paso a paso.', 'mods': ['M05', 'M13'], 'md': '''
## Conceptos
- **Cloro libre:** ácido hipocloroso más hipoclorito. Es el que **desinfecta** con rapidez.
- **Cloro combinado:** cloraminas; el cloro reacciona con el amoníaco y la materia orgánica. Desinfecta poco.
- **Cloro total = libre + combinado.** Por eso **combinado = total − libre**.
- **La norma (Res. 2115, art. 9) regula el cloro residual LIBRE: 0,3 a 2,0 mg/L** en cualquier punto de la red. Un cloro total alto con libre bajo **no cumple**.

## Por qué se mide en campo
El cloro se pierde con el tiempo, la luz y la temperatura. Se analiza **de inmediato** en el sitio; no se lleva al laboratorio.

## Método DPD (colorimétrico, el más usado)
1. **Abra el grifo** y deje correr el agua 2 o 3 minutos, para tomar agua de la red y no la estancada en la tubería.
2. **Enjuague la celda** del comparador o colorímetro dos veces con el agua de la muestra.
3. **Blanco:** llene una celda con la muestra sola y ajuste el cero del equipo.
4. **Cloro libre:** agregue el reactivo **DPD para cloro libre**, tape y agite. **Lea dentro del primer minuto.**
5. **Cloro total:** en otra celda, agregue el reactivo **DPD para cloro total** (contiene yoduro de potasio), espere el tiempo de reacción del fabricante (por lo general, 3 a 6 minutos) y lea.
6. **Registre:** hora, punto, temperatura, lecturas de libre y total, y número de lote de los reactivos.

## Errores frecuentes
- Leer el cloro libre después de varios minutos: el combinado empieza a reaccionar y la lectura sale más alta de lo real.
- **Cloro muy alto** (mayor de unos 5 mg/L): el DPD se blanquea y puede dar una lectura falsamente baja. Se diluye la muestra.
- El **manganeso oxidado** y otros oxidantes interfieren y dan falsos positivos.
- Celdas rayadas o sucias, o reactivos vencidos.

## Qué significa el resultado
| Cloro libre | Lectura |
|---|---|
| Menor de 0,3 mg/L | Desinfección insuficiente: riesgo microbiológico y puntaje de 15 en el IRCA |
| 0,3 a 2,0 mg/L | Cumple |
| Mayor de 2,0 mg/L | Sobredosificación: sabor, olor y más subproductos (trihalometanos) |
'''},
{'id': 'N09', 'g': 'agua', 't': 'Toma de muestras: protocolo de campo', 'd': 'Tipos de muestra, preservación y cadena de custodia.', 'mods': ['M13', 'M05'], 'md': '''
## Antes de salir
1. **Plan de muestreo:** objetivo, puntos (aguas arriba, vertimiento, aguas abajo), parámetros, tipo de muestra y frecuencia.
2. **Laboratorio acreditado por el IDEAM** para los parámetros pedidos. Pida con anticipación los recipientes y preservantes.
3. **Equipos calibrados:** multiparámetro (pH, conductividad, OD, temperatura), colorímetro de cloro, GPS, correntómetro o micromolinete para el aforo.
4. Formatos: **cadena de custodia**, hoja de campo y rótulos.

## Tipos de muestra
| Tipo | Qué es | Cuándo |
|---|---|---|
| **Puntual** | Una toma en un momento | Parámetros que cambian rápido (pH, OD, coliformes, grasas, cloro) y cuerpos de agua estables |
| **Compuesta** | Alícuotas en el tiempo, **proporcionales al caudal**, mezcladas | Vertimientos que varían en la jornada (caracterización del vertimiento) |
| **Integrada** | Varias puntuales tomadas a la vez en distintos puntos o profundidades de una sección | Ríos anchos o embalses |

## En el sitio
1. **Georreferenciar** el punto y tomar fotografías.
2. **Medir en campo:** pH, temperatura, conductividad, OD y cloro residual.
3. **Aforar** el caudal: volumétrico, correntómetro o flotador, según el tamaño.
4. **Llenar los recipientes** contra la corriente, sin tocar el interior de la tapa. Llene completo, sin burbujas, para OD y volátiles; deje espacio en los microbiológicos.
5. **Preservar** según el análisis (tabla).
6. **Rotular:** punto, fecha, hora, parámetro y preservante.
7. **Refrigerar** a menos de 6 °C, en nevera con hielo y en oscuridad.
8. Diligenciar la **cadena de custodia**: quién tomó, quién entrega, quién recibe, con fecha y hora. Así la muestra sirve como prueba.

## Preservación (resumen; confirme con su laboratorio)
| Análisis | Recipiente y preservación | Tiempo máximo |
|---|---|---|
| pH, OD (sonda), cloro, temperatura | En campo | Inmediato |
| Coliformes | Estéril, con tiosulfato si hay cloro; menos de 10 °C | 8 horas |
| DBO5 | Refrigerar | 48 horas |
| DQO, nitrógeno, fósforo | Ácido sulfúrico a pH menor de 2; refrigerar | 28 días |
| Metales (excepto mercurio) | Ácido nítrico a pH menor de 2 | 6 meses |
| Grasas y aceites | Vidrio, ácido a pH menor de 2 | 28 días |
| Isótopos estables (δ18O, δ2H) | Frasco lleno, sin aire, **sin preservante** | Semanas a meses, sin evaporación |

## En el informe
Condiciones del día (lluvia o seco), caudal, resultados de campo, observaciones (olor, color, espuma) y copia de la cadena de custodia.

> Una muestra sin cadena de custodia o analizada fuera de su tiempo máximo pierde valor como prueba en un sancionatorio.
'''},
{'id': 'N10', 'g': 'agua', 't': 'Muestras isotópicas: qué son y para qué sirven', 'd': 'Oxígeno 18, deuterio y tritio en hidrogeología.', 'mods': ['M13', 'M02'], 'md': '''
## Qué son
Los **isótopos** son átomos del mismo elemento con distinta masa. El agua contiene, en pequeñas proporciones, moléculas con **oxígeno 18** (¹⁸O) y **deuterio** (²H), más pesadas que las comunes. A lo largo del ciclo del agua (evaporación, condensación, lluvia a distinta altura) esas proporciones cambian de forma predecible. Por eso funcionan como una **huella digital** del origen del agua.

- **Isótopos estables (δ18O y δ2H):** no son radiactivos. Se expresan como la diferencia, en partes por mil (‰), frente al patrón internacional VSMOW.
- **Isótopos radiactivos:** el **tritio** (³H, vida media cercana a 12 años) marca agua de **recarga reciente**; el **carbono 14** sirve para aguas subterráneas muy antiguas.
- En Colombia, el **IDEAM** mantiene una red de monitoreo de isótopos en la lluvia (oxígeno 18, deuterio y tritio).

## Para qué sirven en la CAR
| Pregunta | Cómo responde la técnica |
|---|---|
| ¿De dónde viene el agua de un manantial o pozo? | Se compara su firma con la de la lluvia a distintas alturas y con la de los ríos (efecto altitudinal: más alto, más «liviana») |
| ¿El río alimenta al acuífero o al revés? | Si el pozo tiene la firma del río, hay conexión hidráulica |
| ¿Cuánta agua se evapora de un embalse o humedal? | El agua evaporada se enriquece en isótopos pesados |
| ¿Es agua reciente o antigua? | Con tritio, recarga de las últimas décadas; sin tritio, agua más vieja |
| ¿De dónde vienen los nitratos de un pozo? | ¹⁵N y ¹⁸O del nitrato distinguen fertilizante de agua residual |

**Uso práctico:** antes de otorgar una concesión de agua subterránea, o para definir zonas de recarga a proteger en un POMCA o un plan de manejo de acuíferos.

## Cómo se toma la muestra
1. **Frascos** de vidrio o polietileno de alta densidad con tapa hermética: unos 30 a 60 mL para isótopos estables y alrededor de 1 L para tritio. Confirme el volumen con el laboratorio.
2. **Llenar hasta el tope, sin burbujas ni espacio de aire.** La evaporación altera el resultado.
3. **Sin preservantes:** ni ácido ni tiosulfato.
4. Cerrar, **sellar con cinta** y proteger del sol y el calor.
5. Registrar fecha, punto, temperatura y conductividad.
6. Para la lluvia se usa un **colector totalizador** que evita la evaporación.

## Cómo se analiza
- **Isótopos estables:** espectrometría de masas de relación isotópica (IRMS) o espectroscopía láser.
- **Tritio:** conteo de centelleo líquido, a menudo con enriquecimiento electrolítico previo.
- Los resultados se grafican frente a la **línea meteórica**, la relación entre δ2H y δ18O de la lluvia. Las aguas evaporadas se desvían de ella.

> Isótopos = **origen y edad** del agua. No miden contaminación como un análisis fisicoquímico.
'''},
{'id': 'N11', 'g': 'info', 't': 'Información pública, clasificada y reservada', 'd': 'Cuándo se puede negar, cuánto dura y cómo se entrega.', 'mods': ['M10', 'M16'], 'md': '''
## La regla general
Toda la información en poder de la CAR es **pública** (Ley 1712, principio de máxima publicidad). La excepción se **motiva**, se interpreta de forma **restrictiva** y la **carga de la prueba es de la entidad** (art. 28). La información ambiental tiene además el respaldo de la Ley 99 (art. 74) y del Acuerdo de Escazú.

## Las dos excepciones
| | Información **clasificada** (art. 18) | Información **reservada** (art. 19) |
|---|---|---|
| Protege | **Derechos de personas** naturales o jurídicas | **Intereses públicos** |
| Ejemplos | Intimidad y datos personales (cédula, teléfono, dirección, historia clínica); vida, salud o seguridad; **secretos comerciales, industriales y profesionales** | Defensa y seguridad nacional; seguridad pública; relaciones internacionales; investigación de delitos; debido proceso; administración de justicia; derechos de la infancia; estabilidad macroeconómica; salud pública; **opiniones del proceso deliberativo** (par.) |
| Duración | **Ilimitada**, salvo que el titular consienta | **Máximo 15 años** (art. 22) |

## Cómo se responde
1. **Identificar** qué parte exacta está protegida y con qué norma.
2. **Divulgación parcial (art. 21):** entregar una **versión pública** que oculte solo lo indispensable. No se niega todo el expediente por una página.
3. **Rechazo motivado (Ley 1755, art. 25):** citar la norma, explicar el daño e informar los recursos.
4. **Insistencia:** el ciudadano la presenta ante la CAR en 10 días; la CAR la remite sin demora y, por ser entidad del **orden nacional**, la decide el **Tribunal Administrativo** del lugar de los documentos (en la práctica, el de Cundinamarca) en 10 días (Ley 1755, art. 26; CPACA, art. 151, num. 5).

## Casos típicos en la CAR
| Solicitud | Respuesta |
|---|---|
| Base de concesiones con cédulas y teléfonos | Entregar titular, fuente, caudal y uso; omitir datos personales |
| Expediente de vertimiento con la fórmula del proceso marcada como secreto industrial | Entregar el expediente y la caracterización del vertimiento; reservar solo la fórmula |
| Borrador de concepto técnico antes de decidir | Reserva mientras dura la deliberación; luego es público |
| Resultados de monitoreo de un río | Públicos: es información ambiental |
| Documento reservado hace 17 años por seguridad pública | Ya venció el máximo de 15 años: se entrega |
| Quejas de ciudadanos con su nombre | Se entregan sin los datos del quejoso si pueden exponerlo |

## Índice de información clasificada y reservada
Cada entidad debe tener y publicar su **índice** (Ley 1712, art. 20), con la norma que sustenta cada excepción. Si un documento no está en el índice, cuesta mucho justificar que se niegue.

> **Pública por regla; clasificada para proteger personas (sin límite); reservada para proteger lo público (máximo 15 años); siempre motivada y, si se puede, parcial.**
'''},
]
