# -*- coding: utf-8 -*-
"""Noviembre completo (1–30) y diciembre (1–28) 2026.
Fuentes: GA4 Blanco Salud - GA4 / Ocupacional, Google Ads 430-198-2662, Meta Ads 1703158916814818.
Extraído el 18-dic-2026 (noviembre) y el 29-dic-2026 (diciembre).
"""

_RM = 'Resonancia Magnética RM'
_OC = 'Remarketing Ocupacional RM'


def add_nov_dic(MONTHS, kw, daily_new, daily_concat, PUB):
    # ═══════════════════════════ NOVIEMBRE (1–30) ═══════════════════════════
    MONTHS['nov'] = dict(
        key='nov', name='Noviembre 2026', short='Nov', range_long='1 – 30 Noviembre 2026',
        range_short='1–30 Nov 2026', range_text='1 al 30 Noviembre 2026', ndays=30, mnum=11,
        first_day='2026-11-01', last_day='2026-11-30',
        img=dict(
            sessions=89708, paso8=6186, engagement=61.1,
            channels=dict(organico=56689 + 159, directo=15417, pagado=13420 + 49 + 153 + 1,
                          referral=1167, otros=971 + 230 + 196),
            bounce=[('Display', 100 - 18.37), ('Unassigned', 100 - 34.4), ('Direct', 100 - 42.39),
                    ('Organic Social', 100 - 45.91), ('Referral', 100 - 48.67), ('Email', 100 - 53.57),
                    ('AI Assistant', 100 - 64.78), ('Organic Search', 100 - 65.19), ('Paid Search', 100 - 69.98),
                    ('Cross-network', 100 - 94.12)],
            funnel=[5301, 4841, 3506, 3351, 3135, 2987, 2562, 2306],
            call_center=1774,
            devices=dict(total=48065, mobile=29313, desktop=18185, tablet=290),
            regions=[('Reg. Metropolitana', 40372), ('Antofagasta', 4125), ('Valparaíso', 1636),
                     ('Biobío', 1497), ('Araucanía', 961), ('Coquimbo', 199)],
        ),
        ocup=dict(
            sessions=1848, users=1580, engagement=53.84, leads=51,
            paid=1465 + 177 + 16, paid_note=None,
            canal=[1465, 81, 177, 16, 48, 43 + 18 + 1],
            campaigns=[('B2B - Exámenes ocupacionales', 571, 60.95), ('B2B - Exámenes preocupacionales', 442, 61.31),
                       ('B2B - Salud Ocup. Genérica', 278, 53.96), ('B2B - Evaluaciones Psico.', 166, 50.6),
                       ('B2B - Display ocupacional', 177, 22.03), ('(organic)', 48, 66.67)],
            pages=[('Exámenes Ocup.', 1262), ('Inicio', 786), ('Evaluaciones Psico.', 223),
                   ('Agendar Evaluación', 179), ('Exámenes Laborales', 133), ('Contacto', 91), ('Gracias', 46)],
            form=dict(start=85, steps=65, submit=36),
            geo=[('R. Metropolitana', 1279), ('Valparaíso', 63), ('Antofagasta', 54), ('Bío Bío', 54),
                 ("O'Higgins", 20), ('Otras regiones', 1580 - 1279 - 63 - 54 - 54 - 20)],
            devices=[1362, 210, 8],
        ),
        b2b=[
            dict(name='Salud Ocup. Genérica', impr=5396, clicks=359, cost=163892, conv=16,
                 kw=kw('examenes fisicos laborales (60); exámenes médicos laborales (50); centro médico laboral (29); "salud ocupacional para empresas" (28)')),
            dict(name='Exámenes ocupacionales', impr=7662, clicks=696, cost=318923, conv=53.14,
                 kw=kw('examen ocupacional altura física (288); exámenes ocupacionales (122); examenes laborales (85); examen gran altura geográfica (72)')),
            dict(name='Exámenes preocupacionales', impr=5753, clicks=552, cost=263659, conv=34.16,
                 kw=kw('exámenes preocupacionales (146); examen preocupacional (119); examen pre ocupacional (111); [examen preocupacional] (83)')),
            dict(name='Evaluaciones Psico.', impr=3690, clicks=218, cost=49969, conv=1,
                 kw=kw('[examen psicosensotécnico] (56); evaluación psicológica laboral (32); examen de aversión al riesgo (28); evaluaciones psicosensotécnicas (26)')),
            dict(name='Display ocupacional', impr=296345, clicks=213, cost=42804, conv=0, display=True),
        ],
        b2c=[
            dict(name='Laboratorio + muestras', impr=17333, clicks=5181, cost=160970, conv=379,
                 kw=kw('laboratorio clínico cerca de mí (1255); examenes de laboratorio particular (1064); examenes de laboratorio precio (999); examenes de laboratorio Fonasa (398)')),
            dict(name='Resonancia RM — Providencia, SC y Ñuñoa', impr=26016, clicks=2042, cost=302067, conv=73 + 5,
                 kw=kw('resonancia magnetica valor (305); resonancia magnetica (302); resonancia magnetica precio (282); resonancia rodilla (237)')),
            dict(name='Resonancia RM — Las Condes y Vitacura', impr=13936, clicks=1166, cost=190076, conv=48,
                 kw=kw('resonancia magnetica (214); resonancia magnetica valor (160); resonancia magnetica precio (157); resonancia rodilla (152)')),
            dict(name='Resonancia — Norte Grande', impr=14157, clicks=1200, cost=202080, conv=42,
                 kw=kw('resonancia magnetica precio (187); resonancia magnetica valor (182); resonancia magnetica (169); resonancia rodilla (128)')),
            dict(name='Mamografía', impr=14344, clicks=932, cost=150924, conv=12,
                 kw=kw('mamografía sin orden médica (109); mamografía y ecografía de mama (95); mamografía y ecografía mamaria (87); mamografía Antofagasta (52)')),
            dict(name='TAC-Scanner', impr=23620, clicks=1901, cost=302026, conv=156,
                 kw=kw('scanner copago (314); pedir hora tac (256); tac fonasa (217); tac de cerebro (173)')),
            dict(name='Ecografía', impr=37403, clicks=1762, cost=202632, conv=15,
                 kw=kw('ecotomografía precio (144); eco doppler venoso (129); cuánto cuesta una ecografía (125); ecotomografía abdominal (118)')),
            dict(name='Resonancia Antofagasta (pausada el 17-nov)', impr=2980, clicks=286, cost=72253, conv=17,
                 kw=kw('"resonancia magnetica antofagasta" (57); resonancia magnetica precio (32); resonancia magnetica valor (28); [resonancia magnetica antofagasta] (27)')),
            dict(name='Resonancia Calama (pausada el 17-nov)', impr=302, clicks=40, cost=13693, conv=3, kw=[]),
        ],
        meta=dict(subtitle='Campaña Resonancia Magnética RM', ads=[
            dict(name='Anuncio Resonancia Magnética 2', icon='🖼️', campaign=_RM, status='activo', color='#1B4F8A', cost=17774, lp=894, impr=13824, reach=9640),
            dict(name='Anuncio Resonancia Magnética', icon='🖼️', campaign=_RM, status='activo', color='#1B4F8A', cost=12140, lp=560, impr=5328, reach=4276),
        ]),
    )
    MONTHS['nov']['daily'] = daily_concat(PUB['nov'], daily_new('n', 18, 30, 11))

    # ═══════════════════════════ DICIEMBRE (1–28) ═══════════════════════════
    MONTHS['dic'] = dict(
        key='dic', name='Diciembre 2026 (1–28)', short='Dic', range_long='1 – 28 Diciembre 2026',
        range_short='1–28 Dic 2026', range_text='1 al 28 Diciembre 2026', ndays=28, mnum=12,
        first_day='2026-12-01', last_day='2026-12-28',
        img=dict(
            sessions=69016, paso8=4898, engagement=59.81,
            channels=dict(organico=42668 + 81 + 1, directo=10395, pagado=11545 + 1034 + 113 + 55,
                          referral=483, otros=923 + 135 + 191),
            bounce=[('Display', 100 - 24.18), ('Paid Social', 100 - 32.73), ('Unassigned', 100 - 38.35),
                    ('Direct', 100 - 42.36), ('Referral', 100 - 51.55), ('Organic Social', 100 - 54.32),
                    ('Email', 100 - 57.07), ('AI Assistant', 100 - 62.96), ('Organic Search', 100 - 63.53),
                    ('Paid Search', 100 - 67.54), ('Cross-network', 100 - 94.69)],
            funnel=[4029, 3658, 2656, 2599, 2439, 2338, 2001, 1751],
            call_center=1258,
            devices=dict(total=39113, mobile=25291, desktop=13476, tablet=247),
            regions=[('Reg. Metropolitana', 33221), ('Antofagasta', 2706), ('Biobío', 1204),
                     ('Valparaíso', 1199), ('Araucanía', 659), ('Coquimbo', 196)],
        ),
        ocup=dict(
            sessions=2017, users=1841, engagement=44.92, leads=33,
            paid=1225 + 66 + 16 + 335, paid_note='Google Ads + remarketing Meta',
            # Meta = campaña "Remarketing ocupacional RM" (327) + variante con "+" (8); los otros 18 de Organic Social van en Otros
            canal=[1225, 294, 66, 16, 56, 335, 18 + 10 + 1],
            canal_labels=['Paid Search', 'Directo', 'Display', 'Cross-network', 'Orgánico', 'Meta (remarketing)', 'Otros'],
            campaigns=[('B2B - Exámenes ocupacionales', 455, 60.88), ('B2B - Exámenes preocupacionales', 385, 60.52),
                       ('Remarketing ocupacional RM (Meta)', 335, (74 + 2) / 335 * 100),
                       ('B2B - Salud Ocup. Genérica', 209, 45.45), ('B2B - Evaluaciones Psico.', 173, 48.55),
                       ('B2B - Display ocupacional', 66, 24.24), ('(organic)', 56, 66.07)],
            pages=[('Exámenes Ocup.', 1175), ('Inicio', 970), ('Evaluaciones Psico.', 223),
                   ('Agendar Evaluación', 171), ('Exámenes Laborales', 148), ('Contacto', 59), ('Gracias', 30)],
            form=dict(start=52, steps=39, submit=23),
            geo=[('R. Metropolitana', 1245), ('Antofagasta', 73), ('Bío Bío', 66), ('Valparaíso', 58),
                 ('Araucanía', 41), ('Otras regiones', 1841 - 1245 - 73 - 66 - 58 - 41)],
            devices=[1547, 290, 8],
        ),
        b2b=[
            dict(name='Salud Ocup. Genérica', impr=3582, clicks=239, cost=106346, conv=5.24,
                 kw=kw('outsourcing salud ocupacional (47); examenes fisicos laborales (27); centro médico laboral (26); exámenes médicos laborales (23)')),
            dict(name='Exámenes ocupacionales', impr=7039, clicks=606, cost=298031, conv=25,
                 kw=kw('examen ocupacional altura física (234); exámenes ocupacionales (83); examenes laborales (64); examen gran altura geográfica (52)')),
            dict(name='Exámenes preocupacionales', impr=5185, clicks=501, cost=270994, conv=19.83,
                 kw=kw('exámenes preocupacionales (120); examen pre ocupacional (104); examen preocupacional (87); [examen preocupacional] (86)')),
            dict(name='Evaluaciones Psico.', impr=3786, clicks=230, cost=64801, conv=1,
                 kw=kw('[examen psicosensotécnico] (47); evaluación psicológica laboral (46); examen de aversión al riesgo (31); examen psicolaboral (26)')),
            dict(name='Display ocupacional', impr=93474, clicks=70, cost=13227, conv=0, display=True),
        ],
        b2c=[
            dict(name='Laboratorio + muestras', impr=23038, clicks=2754, cost=130485, conv=183,
                 kw=kw('laboratorio clínico cerca de mí (557); examenes de laboratorio particular (536); examenes de laboratorio precio (445); examenes de laboratorio Fonasa (189)')),
            dict(name='Resonancia RM — Providencia, SC y Ñuñoa', impr=27687, clicks=2283, cost=482201, conv=105,
                 kw=kw('resonancia magnetica precio (393); resonancia magnetica valor (355); resonancia magnetica (293); resonancia rodilla (268)')),
            dict(name='Resonancia RM — Las Condes y Vitacura', impr=23648, clicks=2127, cost=451631, conv=106,
                 kw=kw('resonancia magnetica precio (405); resonancia magnetica valor (369); resonancia magnetica (315); resonancia rodilla (217)')),
            dict(name='Resonancia — Norte Grande', impr=11162, clicks=820, cost=187161, conv=25,
                 kw=kw('resonancia magnetica precio (152); resonancia magnetica valor (133); resonancia magnetica (122); resonancia rodilla (75)')),
            dict(name='Mamografía', impr=5334, clicks=385, cost=79846, conv=1,
                 kw=kw('mamografía y ecografía de mama (71); cuánto cuesta una mamografía (54); mamografía precio (36); dónde hacerse una mamografía (31)')),
            dict(name='TAC-Scanner', impr=34287, clicks=2332, cost=513119, conv=76,
                 kw=kw('tac fonasa (527); pedir hora tac (218); scanner abdomen y pelvis (199); escáner médico (193)')),
            dict(name='Ecografía', impr=39412, clicks=2057, cost=294931, conv=13,
                 kw=kw('cuánto cuesta una ecografía (194); eco doppler venoso (186); ecotomografía precio (183); ecografía transvaginal precio (118)')),
            dict(name='Display - Remarketing Resonancia Magnética', impr=905564, clicks=690, cost=130878, conv=0, display=True),
            dict(name='Display - Copago TAC Scanner', impr=886623, clicks=734, cost=132087, conv=0, display=True),
        ],
        meta=dict(subtitle='Campañas Resonancia Magnética RM, Remarketing Ocupacional RM y Ecocardiograma', ads=[
            dict(name='Anuncio Resonancia Magnética 2', icon='🖼️', campaign=_RM, status='activo', color='#1B4F8A', cost=21660, lp=852, impr=23446, reach=15922),
            dict(name='Anuncio Resonancia Magnética', icon='🖼️', campaign=_RM, status='activo', color='#1B4F8A', cost=6439, lp=205, impr=6965, reach=5467),
            dict(name='Anuncio 2 — Cumple con la ley', icon='🖼️', campaign=_OC, status='activo', color='#00B4D8', cost=17132, lp=280, impr=19239, reach=14192),
            dict(name='Anuncio 1 — Trabajador', icon='🖼️', campaign=_OC, status='activo', color='#00B4D8', cost=8217, lp=156, impr=12893, reach=9040),
            # Objetivo alcance: no reporta visitas a landing (lp=0 → "—"). Terminó el 9-dic.
            dict(name='Jornada ecocardiograma', icon='🖼️', campaign='Programa especial Ecocardiograma (objetivo alcance)', status='completado', color='#9B59B6', cost=16506, lp=0, impr=69882, reach=60837),
        ]),
    )
    MONTHS['dic']['daily'] = daily_new('d', 1, 28, 12)
