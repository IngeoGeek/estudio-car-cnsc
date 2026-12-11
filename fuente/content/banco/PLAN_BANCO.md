# Plan del banco ampliado (v2.1, 8 dic. 2026)

Casos propios en estilo examen (caso largo + enunciado incompleto + 4 opciones «x, porque…»), con explicación ampliada (`ex`, ≥ 400 caracteres: La regla / Interpretación / En este caso / Las trampas).
Del material pagado (Misión Mérito) solo se toman el formato y el diagnóstico de errores; los casos se escriben desde cero, en la CAR, y se verifican en la norma oficial.

| Archivo | Módulo | Casos | Énfasis (errores detectados en los intentos de Misión Mérito) |
|---|---|---|---|
| x_M19.py | Derecho y procedimiento administrativo | 8 | desconcentración/delegación, recursos y queja, firmeza, pérdida de ejecutoriedad, revocatoria con o sin consentimiento, silencio en recursos, caducidad CPACA frente a Ley 1333 |
| x_M10.py | Petición, PQRSD y CPACA | 6 | notificación electrónica, comunicación a terceros, tercero interviniente, aviso, conducta concluyente, peticiones entre autoridades |
| x_M22.py | Tutela y acciones | 2 | tutela transitoria (4 meses), nulidad y restablecimiento frente a reparación directa |
| x_M17.py | Planeación | 6 | CTP, principios de la Ley 152 (continuidad, subsidiariedad), fases de proyectos de inversión, PAC frente a plan de acción anual |
| x_M21.py | MIPG | 4 | controles correctivos, rol de control interno, cierre por eficacia, cadena de valor |
| x_M09.py | Planificación del recurso hídrico | 2 | POMCA como determinante, estudios detallados de riesgo |
| x_M18.py | Instrumentos económicos | 2 | destinación de la tasa retributiva y de la TUA |

Reglas: ids nuevos (Xnnd01…), nunca se cambia un id publicado; validación en build.py; balance de longitud < 40 %.

## v2.3 (11 dic 2026)
- 200 casos nuevos en archivos `x_Mnn_f.py` y `x_Mnn_g.py`, con el estilo calibrado de la v2.2 (caso ≥ 280 caracteres, enunciado ≥ 100, opciones ≥ 85 con razón máx./mín. ≤ 1,35, explicación ≥ 450).
- Reparto: M17 20, M22 18, M19 17, M02 16, M04 12, M08 12, M16 12, M03 10, M09 10, M11 10, M12 10, M13 10, M14 10, M01 9, M05 8, M07 8, M15 8.
- Total del banco ampliado: 329 casos (300 en el estilo de los operadores). Balance: correcta más larga 14 %.
- `build.py` acepta opciones que empiezan con número o signo menos (casos de cálculo).

