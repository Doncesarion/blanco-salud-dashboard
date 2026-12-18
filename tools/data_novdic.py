# -*- coding: utf-8 -*-
"""Noviembre completo (1–30) y diciembre (1–17) 2026.
Fuentes: GA4 Blanco Salud - GA4 / Ocupacional, Google Ads 430-198-2662, Meta Ads 1703158916814818.
Extraído el 18-dic-2026.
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

    # ═══════════════════════════ DICIEMBRE (1–17) ═══════════════════════════
    MONTHS['dic'] = dict(
        key='dic', name='Diciembre 2026 (1–17)', short='Dic', range_long='1 – 17 Diciembre 2026',
        range_short='1–17 Dic 2026', range_text='1 al 17 Diciembre 2026', ndays=17, mnum=12,
        first_day='2026-12-01', last_day='2026-12-17',
        img=dict(
            sessions=46078, paso8=3305, engagement=61.09,
            channels=dict(organico=29004 + 47 + 1, directo=7271, pagado=7759 + 619 + 76 + 55,
                          referral=386, otros=548 + 105 + 154),
            bounce=[('Display', 100 - 24.88), ('Paid Social', 100 - 32.73), ('Unassigned', 100 - 37.77),
                    ('Direct', 100 - 42.59), ('Referral', 100 - 52.07), ('Organic Social', 100 - 53.19),
                    ('Email', 100 - 60.39), ('AI Assistant', 100 - 63.81), ('Organic Search', 100 - 64.82),
                    ('Paid Search', 100 - 67.62), ('Cross-network', 100 - 94.74)],
            funnel=[2783, 2540, 1857, 1778, 1675, 1604, 1384, 1216],
            call_center=901,
            devices=dict(total=26767, mobile=17181, desktop=9457, tablet=162),
            regions=[('Reg. Metropolitana', 22904), ('Antofagasta', 1848), ('Biobío', 812),
                     ('Valparaíso', 809), ('Araucanía', 443), ('Coquimbo', 153)],
        ),
        ocup=dict(
            sessions=1240, users=1130, engagement=47.18, leads=24,
            paid=792 + 64 + 14 + 143, paid_note='Google Ads + remarketing Meta',
            canal=[792, 168, 64, 14, 36, 143, 22 + 1],
            canal_labels=['Paid Search', 'Directo', 'Display', 'Cross-network', 'Orgánico', 'Meta (remarketing)', 'Otros'],
            campaigns=[('B2B - Exámenes ocupacionales', 290, 62.41), ('B2B - Exámenes preocupacionales', 254, 59.45),
                       ('B2B - Salud Ocup. Genérica', 149, 48.32), ('Remarketing ocupacional RM (Meta)', 143, 21.68),
                       ('B2B - Evaluaciones Psico.', 97, 50.52), ('B2B - Display ocupacional', 64, 25.0),
                       ('(organic)', 35, 65.71)],
            pages=[('Exámenes Ocup.', 740), ('Inicio', 596), ('Evaluaciones Psico.', 125),
                   ('Agendar Evaluación', 121), ('Exámenes Laborales', 103), ('Contacto', 31), ('Gracias', 20)],
            form=dict(start=39, steps=26, submit=16),
            geo=[('R. Metropolitana', 797), ('Antofagasta', 44), ('Valparaíso', 40), ('Bío Bío', 29),
                 ('Araucanía', 22), ('Otras regiones', 1130 - 797 - 44 - 40 - 29 - 22)],
            devices=[948, 177, 7],
        ),
        b2b=[
            dict(name='Salud Ocup. Genérica', impr=2592, clicks=172, cost=74099, conv=5.24,
                 kw=kw('examenes fisicos laborales (26); exámenes médicos laborales (20); "salud ocupacional para empresas" (20); centro médico laboral (20)')),
            dict(name='Exámenes ocupacionales', impr=4469, clicks=389, cost=168292, conv=18.5,
                 kw=kw('examen ocupacional altura física (148); exámenes ocupacionales (61); examenes laborales (37); examen gran altura geográfica (37)')),
            dict(name='Exámenes preocupacionales', impr=3377, clicks=328, cost=163138, conv=18.33,
                 kw=kw('exámenes preocupacionales (91); examen pre ocupacional (76); [examen preocupacional] (55); examen preocupacional (53)')),
            dict(name='Evaluaciones Psico.', impr=2250, clicks=137, cost=33005, conv=0,
                 kw=kw('[examen psicosensotécnico] (29); examen psicosensotécnico (17); examen psicolaboral (16); evaluaciones psicosensotécnicas (15)')),
            dict(name='Display ocupacional', impr=93476, clicks=70, cost=13227, conv=0, display=True),
        ],
        b2c=[
            dict(name='Laboratorio + muestras', impr=8832, clicks=2162, cost=62919, conv=169,
                 kw=kw('laboratorio clínico cerca de mí (510); examenes de laboratorio particular (484); examenes de laboratorio precio (382); examenes de laboratorio Fonasa (150)')),
            dict(name='Resonancia RM — Providencia, SC y Ñuñoa', impr=16885, clicks=1401, cost=275646, conv=48,
                 kw=kw('resonancia magnetica precio (239); resonancia magnetica valor (232); resonancia rodilla (178); resonancia magnetica (169)')),
            dict(name='Resonancia RM — Las Condes y Vitacura', impr=14350, clicks=1245, cost=245109, conv=75,
                 kw=kw('resonancia magnetica precio (234); resonancia magnetica valor (226); resonancia magnetica (180); resonancia rodilla (129)')),
            dict(name='Resonancia — Norte Grande', impr=9230, clicks=721, cost=152078, conv=23,
                 kw=kw('resonancia magnetica precio (142); resonancia magnetica valor (114); resonancia magnetica (103); resonancia rodilla (69)')),
            dict(name='Mamografía', impr=1168, clicks=79, cost=20706, conv=0,
                 kw=kw('mamografía y ecografía de mama (22); mamografía precio (16); cuánto cuesta una mamografía (11); dónde hacerse una mamografía (8)')),
            dict(name='TAC-Scanner', impr=19178, clicks=1453, cost=298057, conv=57,
                 kw=kw('tac fonasa (321); pedir hora tac (176); escáner médico (125); scanner abdomen y pelvis (114)')),
            dict(name='Ecografía', impr=25331, clicks=1333, cost=178222, conv=9,
                 kw=kw('eco doppler venoso (129); cuánto cuesta una ecografía (127); ecotomografía precio (124); ecotomografía abdominal (80)')),
            dict(name='Display - Remarketing Resonancia Magnética', impr=805805, clicks=636, cost=116146, conv=0, display=True),
            dict(name='Display - Copago TAC Scanner', impr=288683, clicks=239, cost=43600, conv=0, display=True),
        ],
        meta=dict(subtitle='Campañas Resonancia Magnética RM y Remarketing Ocupacional RM', ads=[
            dict(name='Anuncio Resonancia Magnética 2', icon='🖼️', campaign=_RM, status='activo', color='#1B4F8A', cost=14860, lp=625, impr=12524, reach=9260),
            dict(name='Anuncio Resonancia Magnética', icon='🖼️', campaign=_RM, status='activo', color='#1B4F8A', cost=1986, lp=64, impr=1888, reach=1650),
            dict(name='Anuncio 2 — Cumple con la ley', icon='🖼️', campaign=_OC, status='activo', color='#00B4D8', cost=11192, lp=155, impr=9388, reach=7151),
            dict(name='Anuncio 1 — Trabajador', icon='🖼️', campaign=_OC, status='activo', color='#00B4D8', cost=909, lp=13, impr=847, reach=795),
        ]),
    )
    MONTHS['dic']['daily'] = daily_new('d', 1, 17, 12)
