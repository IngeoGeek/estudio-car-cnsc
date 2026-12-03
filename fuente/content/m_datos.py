# -*- coding: utf-8 -*-
from _h import Q, C, L, T, MOD, BOTH, H, SAC
TEC = 'Conocimiento técnico (no normativo)'

# ======================= M12 DATOS: EXCEL, BASES DE DATOS, POWER BI =======================
m12_micro = [
L('M12L1', 'Excel para el seguimiento de expedientes', '''
**Tabla de datos limpia:** una fila por registro (por ejemplo, una concesión), una columna por variable, sin celdas combinadas, encabezado único. Convierte el rango en **Tabla** (Ctrl+T) para que fórmulas y gráficos crezcan solos.

| Necesidad | Herramienta |
|---|---|
| Traer el caudal otorgado desde otra hoja por número de expediente | **BUSCARX** (o BUSCARV con coincidencia exacta) |
| Contar visitas por municipio | **CONTAR.SI.CONJUNTO** o tabla dinámica |
| Sumar caudales por fuente y uso | **SUMAR.SI.CONJUNTO** o tabla dinámica |
| Días que faltan para vencer un término | `=FECHA_VENCE-HOY()`; días hábiles: **DIAS.LAB** y **DIA.LAB** con lista de festivos |
| Evitar que escriban «Zipaquira», «zipaquirá» y «ZIPAQUIRÁ» | **Validación de datos** con lista |
| Alertar términos por vencer | **Formato condicional** |
| Errores #N/D en búsquedas | **SI.ERROR** |
| Limpiar y unir archivos de varias regionales | **Power Query** |

**Ejemplo de término en días hábiles:** si una petición se radicó en A2, el vencimiento a 15 días hábiles es `=DIA.LAB(A2;15;Festivos)`.
''', rec='Una fila, un registro. BUSCARX para traer, DIA.LAB para términos, Power Query para limpiar.', trampa='BUSCARV sin «FALSO» (coincidencia exacta) devuelve datos de otro expediente sin avisar.', tipo='inferido'),
L('M12L2', 'Bases de datos y SQL básico', '''
- **Modelo relacional:** tablas con **clave primaria** (identifica cada fila, por ejemplo `id_expediente`) y **claves foráneas** que las relacionan (la tabla `visitas` guarda `id_expediente`).
- **Normalización:** cada dato en un solo lugar. Si el nombre del titular está repetido en 500 visitas, va en la tabla `titulares` y se relaciona por su id (evita inconsistencias).
- **Integridad referencial:** no puede existir una visita de un expediente que no existe.

| Pregunta | SQL |
|---|---|
| Concesiones de Sabana Centro | `SELECT * FROM concesiones WHERE regional = 'Sabana Centro';` |
| Caudal total por fuente | `SELECT fuente, SUM(caudal_ls) FROM concesiones GROUP BY fuente;` |
| Fuentes con más de 10 L/s otorgados | `... GROUP BY fuente HAVING SUM(caudal_ls) > 10;` |
| Visitas con el nombre del titular | `SELECT v.fecha, t.nombre FROM visitas v JOIN titulares t ON v.id_titular = t.id;` |

**WHERE** filtra filas antes de agrupar; **HAVING** filtra grupos después de agrupar.
''', rec='WHERE antes de agrupar; HAVING después. Clave primaria identifica; foránea relaciona.', tipo='inferido'),
L('M12L3', 'Power BI para informes de gestión', '''
1. **Obtener y transformar (Power Query):** conectar Excel, SQL o carpetas; limpiar tipos de dato, quitar duplicados, unir consultas.
2. **Modelo en estrella:** una **tabla de hechos** (por ejemplo, `Visitas`, `Mediciones`) rodeada de **dimensiones** (`Fecha`, `Municipio`, `Fuente`, `Usuario`) con relaciones **uno a varios** desde la dimensión hacia los hechos.
3. **DAX:** una **medida** se calcula según el filtro del visual (`Caudal total = SUM(Concesiones[caudal_ls])`); una **columna calculada** se calcula fila por fila y ocupa memoria. Para totales y porcentajes, medidas. **CALCULATE** cambia el contexto de filtro: `Caudal Sabana = CALCULATE([Caudal total]; Municipio[Regional] = "Sabana Centro")`.
4. **Visuales:** barras para comparar regionales; línea para series de tiempo (caudal, DBO5 por año); mapa para ubicación; tarjetas para indicadores (porcentaje de peticiones respondidas a tiempo).
5. **Publicar y actualizar:** servicio de Power BI con actualización programada; **seguridad por filas (RLS)** para que cada regional vea solo lo suyo.

**Indicador típico del SAC:** % de PQRSD respondidas dentro del término = respondidas a tiempo / total radicadas.
''', rec='Hechos al centro, dimensiones alrededor, medidas en DAX y RLS para cada regional.', trampa='Una columna calculada para un total no responde a los filtros como una medida.', tipo='inferido'),
]
m12_mapa = T('Datos para la gestión', T('Excel', 'Tabla estructurada', '!BUSCARX / coincidencia exacta', 'SUMAR.SI.CONJUNTO', '!DIA.LAB para términos', 'Validación y formato condicional', 'Power Query'),
  T('Bases de datos', 'Clave primaria y foránea', 'Normalización', '!WHERE vs HAVING', 'JOIN'),
  T('Power BI', 'Power Query (ETL)', '!Modelo estrella', '!Medida vs columna calculada', 'CALCULATE', 'RLS por regional'))
m12_audio = {'t': 'Excel, bases de datos y Power BI en un expediente ambiental', 'txt': '''Imagina que tu jefe te pide un tablero de concesiones de la regional. Primero, los datos: una fila por concesión y una columna por variable, sin celdas combinadas. Para traer el caudal desde otra hoja usas buscar equis con coincidencia exacta. Para los vencimientos, día punto lab con la lista de festivos, porque los términos se cuentan en días hábiles.
Si los datos crecen, pasas a una base de datos: una tabla de titulares, otra de concesiones y otra de visitas, unidas por claves. En consultas, where filtra filas antes de agrupar y having filtra los grupos.
En Power BI, el modelo en estrella: una tabla de hechos, como las visitas, en el centro, y dimensiones como fecha, municipio y fuente alrededor. Los totales se hacen con medidas en DAX, que responden a los filtros. Y con seguridad por filas cada regional ve solo sus datos.'''}
m12_qs = [
Q('M12q01', 'Eres Profesional Especializado en la Dirección Regional Sabana Centro y llevas en Excel el control de peticiones. Necesitas calcular automáticamente la fecha de vencimiento a 15 días hábiles desde la radicación (columna A), descontando festivos (rango Festivos).',
  '¿Qué fórmula usas?',
  [('=DIA.LAB(A2;15;Festivos)', 'DIA.LAB suma días hábiles excluyendo fines de semana y la lista de festivos.'),
   ('=A2+15', 'Atajo: suma días calendario y desconoce que el término es en días hábiles.'),
   ('=DIAS.LAB(A2;15;Festivos)', 'Confunde funciones: DIAS.LAB cuenta días hábiles entre dos fechas; no devuelve una fecha.')],
  TEC, 'Excel: DIA.LAB', '', d=2, b=3, f='calculo', r='Fecha de vencimiento hábil: DIA.LAB.', opec=BOTH, fuente=TEC),
Q('M12q02', 'Al traer el caudal otorgado con BUSCARV desde la hoja de concesiones, varios expedientes muestran caudales de otros titulares sin ningún error visible.',
  '¿Cuál es la causa más probable?',
  [('La búsqueda quedó en coincidencia aproximada; hay que usar coincidencia exacta (FALSO) o BUSCARX.', 'Con coincidencia aproximada y datos sin ordenar, BUSCARV devuelve el valor más cercano, no el exacto.'),
   ('El archivo está dañado y hay que rehacerlo.', 'Atajo: no diagnostica la causa.'),
   ('Los caudales tienen decimales y BUSCARV no los lee.', 'Razón técnica falsa.')],
  TEC, 'Excel: BUSCARV/BUSCARX', '', d=2, b=4, f='quepasa', r='BUSCARV siempre con FALSO.', opec=BOTH, fuente=TEC),
Q('M12q03', 'En la base de datos de concesiones necesitas listar solo las fuentes cuyo caudal total otorgado supera 10 L/s.',
  '¿Qué cláusula filtra ese resultado agrupado?',
  [('HAVING SUM(caudal_ls) > 10', 'HAVING filtra grupos después del GROUP BY.'),
   ('WHERE SUM(caudal_ls) > 10', 'Error: WHERE filtra filas antes de agrupar y no admite funciones de agregado.'),
   ('ORDER BY caudal_ls > 10', 'ORDER BY ordena; no filtra.')],
  TEC, 'SQL: GROUP BY / HAVING', '', d=2, b=3, f='calculo', r='Filtrar grupos: HAVING.', opec=BOTH, fuente=TEC),
Q('M12q04', 'En la hoja de visitas el nombre del titular aparece escrito de varias formas y repetido en cientos de filas, lo que genera reportes inconsistentes.',
  '¿Qué solución de diseño es la adecuada?',
  [('Normalizar: crear una tabla de titulares con clave primaria y relacionarla con las visitas mediante una clave foránea.', 'La normalización guarda cada dato una sola vez y evita inconsistencias.'),
   ('Corregir a mano cada mes los nombres mal escritos.', 'Atajo: no elimina la causa.'),
   ('Agregar una columna nueva con el nombre corregido.', 'Duplica la información y mantiene el problema.')],
  TEC, 'Bases de datos: normalización', '', d=2, b=4, f='mejor', r='Dato repetido: tabla propia y clave.', opec=BOTH, fuente=TEC),
Q('M12q05', 'En Power BI creaste una columna calculada con el caudal total de la regional y, al filtrar por municipio, la tarjeta sigue mostrando el mismo número.',
  '¿Qué deberías usar?',
  [('Una medida DAX, por ejemplo SUM(Concesiones[caudal_ls]), que se recalcula según los filtros.', 'Las medidas se evalúan en el contexto de filtro del visual; las columnas calculadas se fijan fila por fila al actualizar.'),
   ('Una columna calculada adicional por cada municipio.', 'Atajo: multiplica columnas y no escala.'),
   ('Exportar a Excel y filtrar allá.', 'Evita el problema en lugar de resolverlo.')],
  TEC, 'Power BI: medidas DAX', '', d=3, b=4, f='mejor', r='Totales que responden a filtros: medidas.', opec=BOTH, fuente=TEC),
Q('M12q06', 'Vas a publicar un tablero de Power BI con datos de las 14 direcciones regionales, pero cada director debe ver solo su regional.',
  '¿Qué funcionalidad usas?',
  [('Seguridad a nivel de filas (RLS) con roles por regional.', 'RLS restringe las filas visibles según el usuario o rol.'),
   ('Un archivo distinto para cada regional.', 'Atajo: multiplica el mantenimiento.'),
   ('Ocultar las demás regionales con un filtro de página.', 'Un filtro de página puede quitarse; no es seguridad.')],
  TEC, 'Power BI: RLS', '', d=2, b=3, f='mejor', r='Cada uno ve lo suyo: RLS.', opec=BOTH, fuente=TEC),
Q('M12q07', 'Diseñas el modelo de Power BI para el seguimiento de vertimientos: mediciones de DBO5 y SST por fecha, punto y usuario.',
  '¿Cuál es la estructura recomendada?',
  [('Una tabla de hechos de mediciones relacionada con dimensiones de fecha, punto y usuario (modelo en estrella).', 'El modelo en estrella simplifica filtros y DAX.'),
   ('Una sola tabla enorme con todas las columnas repetidas.', 'Funciona en lo pequeño pero se vuelve lento e inconsistente.'),
   ('Una tabla por cada usuario de vertimiento.', 'Fragmenta los datos e impide comparar.')],
  TEC, 'Power BI: modelado', '', d=2, b=4, f='mejor', r='Hechos al centro, dimensiones alrededor.', opec=BOTH, fuente=TEC),
]
m12_cards = [
C('Fecha de vencimiento a 15 días hábiles.', '=DIA.LAB(fecha;15;Festivos).', 'Excel'),
C('BUSCARV que trae datos de otro registro.', 'Falta coincidencia exacta (FALSO); mejor BUSCARX.', 'Excel'),
C('WHERE frente a HAVING.', 'WHERE filtra filas antes de agrupar; HAVING filtra grupos.', 'SQL'),
C('Clave primaria y foránea.', 'Primaria identifica cada fila; foránea relaciona tablas.', 'Bases de datos'),
C('Medida frente a columna calculada.', 'Medida responde a filtros; columna se calcula fila por fila.', 'Power BI (DAX)'),
C('Cada regional ve solo sus datos.', 'Seguridad a nivel de filas (RLS).', 'Power BI'),
C('Modelo en estrella.', 'Tabla de hechos + dimensiones con relaciones uno a varios.', 'Power BI'),
]
M12 = MOD('M12', '12', 'Datos para la gestión: Excel, bases de datos y Power BI', 'Funciones clave, términos hábiles, SQL, modelo estrella, DAX y seguridad.', '#D9F2B3', 'inferido', ['T'],
  {'250015': [5, 10], '250013': [4, 6]}, 'Inferido de «sistemas de información» y de «elaborar estudios, análisis e informes».', 2,
  m12_micro, m12_mapa, m12_audio, m12_qs, m12_cards)

# ======================= M13 MUESTREO ESTADÍSTICO E HIDROMETRÍA =======================
m13_micro = [
L('M13L1', 'Diseños de muestreo en recursos naturales', '''
| Diseño | Cómo | Cuándo |
|---|---|---|
| **Aleatorio simple** | Toda unidad tiene la misma probabilidad | Población homogénea |
| **Estratificado** | Se divide en estratos homogéneos por dentro (por cobertura, por tramo del río) y se muestrea en cada uno | Población heterogénea: más precisión con el mismo esfuerzo |
| **Sistemático** | Una unidad cada k (malla de parcelas, una muestra cada 500 m) | Inventarios en campo; cuidado con patrones periódicos |
| **Por conglomerados** | Se eligen grupos (veredas) y se mide dentro | Cuando desplazarse es costoso |

**Error y confianza:** el **error estándar** de la media es s/√n; el intervalo de confianza aproximado es media ± t·s/√n. Más muestras reducen el error, pero con rendimiento decreciente (para reducirlo a la mitad se necesitan cuatro veces más muestras).

**Tamaño de muestra (inventario forestal):** n ≈ (t · CV / E)², con CV el coeficiente de variación (%) y E el error admisible (%). Ejemplo: t = 2, CV = 30 %, E = 10 % → n ≈ 36 parcelas.
''', rec='Heterogéneo: estratifica. Error a la mitad: cuatro veces más muestras.', trampa='Más parcelas en la zona fácil no es estratificar: es sesgar.', tipo='inferido'),
L('M13L2', 'Caudal y aforos', '''
- **Caudal:** Q = V · A (velocidad media × área de la sección). Unidades: 1 m³/s = 1.000 L/s.
- **Método área-velocidad:** se divide la sección en verticales; en cada una se mide profundidad y velocidad con **correntómetro** o molinete; se suma el caudal de cada franja.
- **Volumétrico:** volumen / tiempo (balde y cronómetro), para caudales pequeños (descargas, nacimientos).
- **Vertederos y canaletas Parshall:** relacionan la altura del agua con el caudal en canales.
- **Flotador:** aproximado; la velocidad superficial se corrige con un factor porque es mayor que la media.

**Para qué lo usas:** verificar que una captación no excede lo otorgado (M02), calcular la carga contaminante (M03) y conocer la oferta de una fuente antes de conceder.

**Ejemplo:** sección de 2,0 m de ancho, profundidad media 0,4 m, velocidad media 0,5 m/s → Q = 0,5 × 0,8 = 0,40 m³/s = 400 L/s.
''', rec='Q = V × A; 1 m³/s = 1.000 L/s.', tipo='inferido'),
]
m13_mapa = T('Muestreo y caudal', T('Diseños', 'Aleatorio simple', '!Estratificado (heterogéneo)', 'Sistemático (malla)', 'Conglomerados'),
  T('Precisión', 'Error estándar s/√n', 'IC = media ± t·s/√n', '!n ≈ (t·CV/E)²'),
  T('Caudal', '!Q = V × A', 'Área-velocidad con correntómetro', 'Volumétrico', 'Vertedero / Parshall', '1 m³/s = 1.000 L/s'))
m13_audio = {'t': 'Muestreo y aforos sin fórmulas complicadas', 'txt': '''Si la población es parecida en todas partes, el muestreo aleatorio simple funciona. Si es heterogénea, como un bosque con rastrojo, bosque secundario y potrero, estratifica: muestrea dentro de cada tipo y ganas precisión con el mismo esfuerzo.
Recuerda que el error de la media baja con la raíz de n: para reducirlo a la mitad necesitas cuatro veces más muestras.
Y el caudal: velocidad media por área de la sección. Si el río tiene dos metros de ancho, cuarenta centímetros de profundidad media y medio metro por segundo, el caudal es cero coma cuatro metros cúbicos por segundo, es decir, cuatrocientos litros por segundo.'''}
m13_qs = [
Q('M13q01', 'Debes estimar el volumen de madera de un predio en Sasaima que tiene tres coberturas muy distintas: bosque secundario, rastrojo y potrero arbolado.',
  '¿Qué diseño de muestreo es el más eficiente?',
  [('Estratificado por cobertura, con parcelas dentro de cada estrato.', 'Con estratos homogéneos por dentro, la estratificación reduce la varianza del estimador.'),
   ('Aleatorio simple en todo el predio.', 'Válido, pero menos preciso en una población heterogénea.'),
   ('Parcelas solo en el bosque secundario, que es lo más representativo.', 'Sesgo: excluye parte de la población.')],
  TEC, 'muestreo estratificado', '', d=2, b=4, f='mejor', r='Heterogéneo: estratifica.', opec=H, fuente=TEC),
Q('M13q02', 'Un inventario forestal piloto arrojó un coeficiente de variación del 30 % y se acepta un error del 10 % con t ≈ 2.',
  '¿Cuántas parcelas se necesitan aproximadamente?',
  [('Unas 36 parcelas.', 'n ≈ (t·CV/E)² = (2 × 30 / 10)² = 6² = 36.'),
   ('Unas 6 parcelas.', 'Olvida elevar al cuadrado.'),
   ('Unas 60 parcelas.', 'Multiplica sin aplicar la fórmula.')],
  TEC, 'tamaño de muestra', '', d=3, b=3, f='calculo', r='n ≈ (t·CV/E)².', opec=H, fuente=TEC),
Q('M13q03', 'En una quebrada de Zipaquirá mides una sección de 2,0 m de ancho, con profundidad media de 0,4 m y velocidad media de 0,5 m/s. La concesión aguas abajo es de 50 L/s.',
  '¿Cuál es el caudal de la quebrada en ese punto?',
  [('400 L/s.', 'Q = V × A = 0,5 × (2,0 × 0,4) = 0,40 m³/s = 400 L/s.'),
   ('40 L/s.', 'Error de conversión de m³/s a L/s.'),
   ('0,8 L/s.', 'Confunde el área con el caudal.')],
  TEC, 'Q = V × A', '', d=2, b=3, f='calculo', r='Q = V × A; ×1.000 para L/s.', opec=H, fuente=TEC),
Q('M13q04', 'Un técnico quiere reducir a la mitad el error estándar de un muestreo de calidad que hoy tiene 10 muestras.',
  '¿Cuántas muestras necesitará aproximadamente?',
  [('Unas 40 muestras.', 'El error estándar es s/√n: para reducirlo a la mitad, n se multiplica por cuatro.'),
   ('Unas 20 muestras.', 'Atajo lineal: el error no baja en proporción directa a n.'),
   ('Unas 15 muestras.', 'Sin sustento.')],
  TEC, 'error estándar', '', d=3, b=4, f='calculo', r='Mitad del error = 4 × n.', opec=H, fuente=TEC),
Q('M13q05', 'Debes aforar la descarga de una tubería de 2" de un lavadero en Fusagasugá, de caudal pequeño.',
  '¿Qué método es el más práctico y preciso?',
  [('Volumétrico: recipiente aforado y cronómetro, con varias repeticiones.', 'Para caudales pequeños y descargas libres, volumen/tiempo es directo y preciso.'),
   ('Molinete en la tubería.', 'Inviable en una descarga pequeña de tubería.'),
   ('Flotador en la descarga.', 'Impreciso y poco aplicable a una tubería.')],
  TEC, 'aforo volumétrico', '', d=1, b=3, f='mejor', r='Caudal pequeño: balde y cronómetro.', opec=H, fuente=TEC),
]
m13_cards = [
C('Población heterogénea: diseño de muestreo.', 'Estratificado.', 'Estadística'),
C('Tamaño de muestra en inventario.', 'n ≈ (t·CV/E)².', 'Estadística forestal'),
C('Reducir el error estándar a la mitad.', 'Cuatro veces más muestras.', 'Estadística'),
C('Fórmula de caudal.', 'Q = V × A; 1 m³/s = 1.000 L/s.', 'Hidrometría'),
C('Aforo de una descarga pequeña.', 'Volumétrico: volumen/tiempo.', 'Hidrometría'),
]
M13 = MOD('M13', '13', 'Muestreo estadístico y aforos', 'Diseños de muestreo, tamaño de muestra, error y medición de caudal.', '#FFE0C2', 'inferido', ['250015'],
  {'250015': [2, 5, 11]}, 'Inferido de las funciones 2, 5 y 11 (seguimiento, diagnóstico y visitas de verificación).', 1.5,
  m13_micro, m13_mapa, m13_audio, m13_qs, m13_cards)

MODS = [M12, M13]
