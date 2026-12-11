# -*- coding: utf-8 -*-
"""Presentaciones interactivas públicas (Genially) del Aula Virtual de la ANLA, por tema.
Fuente: módulos del Aula Virtual ANLA (aulavirtual.anla.gov.co), revisados el 11 dic 2026.
Todas estaban marcadas como públicas y publicadas en Genially; se abren con internet."""

TEMAS = [
    ('sanc', 'Procedimiento sancionatorio ambiental', 'Curso «Lecciones de Proceso Sancionatorio Ambiental» (cuarta versión, actualizado con la Ley 2387 de 2024)'),
    ('prev', 'Medidas preventivas', 'Módulo 6 del curso de sancionatorio'),
    ('apa', 'Audiencias públicas ambientales', 'Curso «Audiencias Públicas Ambientales» (cuarta versión)'),
    ('part', 'Ruta de la participación en el licenciamiento', 'Curso «Ruta de la Participación en el Licenciamiento y Permisos Ambientales» (quinta versión)'),
    ('esc', 'Acuerdo de Escazú', 'Curso «Acuerdo de Escazú en el Licenciamiento Ambiental» (tercera versión)'),
    ('conf', 'Conflictividad socioecológica', 'Curso «Conflictividad Socioecológica» (segunda versión)'),
]

def G(i, tema, t, url, mods, min_=15):
    return {'id': 'G' + i, 'tema': tema, 't': t, 'url': url, 'mods': mods, 'min': min_}

GEN = [
    G('01', 'sanc', 'Guía del participante del curso', 'https://view.genially.com/660b0ae0339334001350db8f/dossier-reporting-guia-del-participante', ['M08'], 5),
    G('02', 'sanc', 'Módulo 1. ¿Qué es la facultad sancionatoria ambiental? (competencias, glosario y Ley 2387)', 'https://view.genially.com/65f8783454f04c00144cec96/dossier-reporting-modulo-1-psa', ['M08', 'M01']),
    G('03', 'sanc', 'Módulo 2. Principios del derecho sancionatorio ambiental (debido proceso, tipicidad, non bis in idem)', 'https://view.genially.com/65f9bb598da8400014b9a358/dossier-reporting-modulo-2-psa', ['M08']),
    G('04', 'sanc', 'Módulo 3. ¿Cómo identificar una infracción ambiental? (antijuridicidad, sanción, compensación e indemnización)', 'https://view.genially.com/65fb3d5dd80a2f001551d253/dossier-reporting-modulo-3-psa', ['M08']),
    G('05', 'sanc', 'Módulo 4. Elementos probatorios (conducencia, fotografías, indicios, confesión)', 'https://view.genially.com/6602db391876e5001442f11c/dossier-reporting-modulo-4-psa', ['M08']),
    G('06', 'sanc', 'Módulo 5. Etapas del procedimiento sancionatorio (indagación, cargos, pruebas, decisión, suspensión)', 'https://view.genially.com/6602ed26102f4700144f5031/dossier-reporting-modulo-5-psa', ['M08']),
    G('07', 'prev', 'Módulo 6. Medidas preventivas: competencia, a prevención, flagrancia, tipos y levantamiento', 'https://view.genially.com/660aa5128d6c2800143fad39/dossier-reporting-modulo-6-psa', ['M07']),
    G('08', 'apa', 'Guía del participante del curso', 'https://view.genially.com/66d246ea19b8626682e2edad/interactive-content-apa-guia-del-participante', ['M06'], 5),
    G('09', 'apa', 'Módulo 1. Introducción: qué es la audiencia pública ambiental y cuál es su alcance', 'https://view.genially.com/66d25b71d7944acaca2efead/interactive-content-apa-modulo-1', ['M06', 'M16']),
    G('10', 'apa', 'Módulo 2. Paso a paso: solicitud, evaluación, convocatoria, celebración y acta', 'https://view.genially.com/66d9ced09e831af7bb820c89/interactive-content-apa-modulo-2', ['M06']),
    G('11', 'apa', 'Módulo 3. Recomendaciones para una participación incidente (roles, inscripción, intervenciones)', 'https://view.genially.com/66d9f41437c091b7acba3d28/interactive-content-apa-modulo-3', ['M06', 'M16']),
    G('12', 'part', 'Guía del participante del curso', 'https://view.genially.com/65f4aee2048caf0014aef9b6/presentation-guia-del-participante-ruta-participacion', ['M16'], 5),
    G('13', 'part', 'Módulo 1. Fundamentos de la participación ciudadana (marco constitucional y legal)', 'https://view.genially.com/6569c48513edac001480e21d/presentation-copy-modulo-1-ruta-participacion', ['M16']),
    G('14', 'part', 'Módulo 2. Mecanismos por etapa: consulta previa, visitas, diálogo territorial, tercero interviniente, control social y monitoreo participativo', 'https://view.genially.com/6569c49213edac001480eacb/presentation-modulo-2-ruta-participacion', ['M16', 'M06']),
    G('15', 'esc', 'Guía del participante: un recorrido por el Acuerdo de Escazú', 'https://view.genially.com/672b74a01a75e35497fd5432/interactive-content-guia-del-participante', ['M16'], 5),
    G('16', 'esc', 'Punto de partida: historia, propósitos y principios del Acuerdo', 'https://view.genially.com/661e8436a4700c00145e171b/interactive-content-punto-de-partida', ['M16']),
    G('17', 'esc', 'Mirador', 'https://view.genially.com/670fad8152d5a7963f2bbb3c/interactive-content-mirador', ['M16'], 10),
    G('18', 'esc', 'Pilares de acceso a la información y de participación pública', 'https://view.genially.com/666a17c56ef83d00146300ea/interactive-content-pilar-informacion-y-participacion', ['M16', 'M10']),
    G('19', 'esc', 'Pilar de acceso a la justicia en asuntos ambientales', 'https://view.genially.com/668b45b215d7a800147f1406/interactive-content-pilar-justicia-ambiental', ['M16', 'M22']),
    G('20', 'esc', 'Pilar de personas defensoras de derechos humanos en asuntos ambientales', 'https://view.genially.com/6702b8aa3e5d44eb7a3af6fc/interactive-content-pilar-defensoras', ['M16']),
    G('21', 'conf', 'Guía del participante del curso', 'https://view.genially.com/68f021ac51d086557962d05a/interactive-content-guia-participante-conflcitividad', ['M16'], 5),
    G('22', 'conf', 'Módulo 1. Fundamentos para el análisis integral del conflicto socioecológico', 'https://view.genially.com/6896628422577cf2344b2a11/interactive-content-conflictividad-modulo-1', ['M16']),
    G('23', 'conf', 'Módulo 2', 'https://view.genially.com/68d1adf7bfc80898369bc796/interactive-content-modulo-2', ['M16']),
    G('24', 'conf', 'Módulo 3', 'https://view.genially.com/68e4078417d5fcd658619c56/interactive-content-modulo-3-conflictividad', ['M16']),
    G('25', 'conf', 'Módulo 4', 'https://view.genially.com/68ee87ddf6894d4bfdb5882f/interactive-content-conflictividad-modulo-4', ['M16']),
]
