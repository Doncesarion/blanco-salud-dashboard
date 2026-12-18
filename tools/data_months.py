# -*- coding: utf-8 -*-
"""Datos por mes para el dashboard Blanco Salud (oct y nov 2026).
Fuentes: GA4 (Blanco Salud - GA4 / Ocupacional), Google Ads (Laboratorio Blanco 430-198-2662).
Septiembre queda tal cual estaba en el HTML original.
"""

# ── Gasto diario Google Ads (día|clics|cpc|costo) ─────────────────────────────
import json as _json, os as _os
_D = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'data')
_PUB = _json.load(open(_os.path.join(_D, 'daily_published.json')))
def _read(path):
    rows = {}
    for x in open(path).read().strip().split(';'):
        d, clicks, cpc, cost = x.split('|')
        rows[d] = (int(cpc), int(cost))
    return rows
_B2B_NEW = _read(_os.path.join(_D, 'daily_b2b.txt'))
_B2C_NEW = _read(_os.path.join(_D, 'daily_b2c.txt'))

def daily_new(suffix, d0, d1, mnum):
    days = range(d0, d1 + 1)
    return dict(labels=[f'{d}/{mnum}' for d in days],
                b2b_cost=[_B2B_NEW[f'{d}{suffix}'][1] for d in days], b2b_cpc=[_B2B_NEW[f'{d}{suffix}'][0] for d in days],
                b2c_cost=[_B2C_NEW[f'{d}{suffix}'][1] for d in days], b2c_cpc=[_B2C_NEW[f'{d}{suffix}'][0] for d in days])

def daily_concat(a, b):
    return {k: a[k] + b[k] for k in a}


def kw(s):
    """'a (12); b (3)' -> [(a,12),(b,3)]"""
    out = []
    for part in s.split('; '):
        name, n = part.rsplit(' (', 1)
        out.append((name, int(n.rstrip(')').replace('.', ''))))
    return out


MONTHS = {}

# ═══════════════════════════════ OCTUBRE ═══════════════════════════════════
MONTHS['oct'] = dict(
    key='oct', name='Octubre 2026', short='Oct', range_long='1 – 31 Octubre 2026',
    range_short='1–31 Oct 2026', range_text='1 al 31 Octubre 2026', ndays=31, mnum=10,
    first_day='2026-10-01', last_day='2026-10-31',
    img=dict(
        sessions=85554, paso8=5679,
        engagement=61.3,
        channels=dict(organico=48973 + 200, directo=12308, pagado=18542 + 1481 + 227 + 2,
                      referral=1221, otros=2425 + 210 + 127),
        bounce=[('Display', 100 - 22.15), ('Unassigned', 100 - 46.6), ('Direct', 100 - 47.9),
                ('Organic Social', 100 - 49.5), ('Referral', 100 - 52.91), ('AI Assistant', 100 - 59.05),
                ('Email', 100 - 59.06), ('Organic Search', 100 - 64.8), ('Paid Search', 100 - 68.9),
                ('Cross-network', 100 - 97.8)],
        funnel=[4965, 4483, 3195, 3088, 2869, 2751, 2321, 2083],
        call_center=1664,
        devices=dict(total=47623, mobile=31235, desktop=16027, tablet=320),
        regions=[('Reg. Metropolitana', 40251), ('Antofagasta', 3688), ('Valparaíso', 1825),
                 ('Biobío', 1562), ('Araucanía', 874), ("O'Higgins", 290)],
    ),
    ocup=dict(
        sessions=1931, users=1614, engagement=50.18, leads=38,
        paid=1485 + 194 + 15,
        canal=[1485, 106, 194, 15, 75, 30 + 26 + 1],
        campaigns=[('B2B - Exámenes ocupacionales', 596, 57.89), ('B2B - Exámenes preocupacionales', 471, 57.96),
                   ('B2B - Salud Ocup. Genérica', 251, 48.21), ('B2B - Evaluaciones Psico.', 156, 39.74),
                   ('B2B - Display ocupacional', 194, 17.01), ('(organic)', 76, 71.05)],
        pages=[('Exámenes Ocup.', 1299), ('Inicio', 800), ('Agendar Evaluación', 200),
               ('Evaluaciones Psico.', 199), ('Exámenes Laborales', 146), ('Contacto', 134), ('Gracias', 47)],
        form=dict(start=71, steps=49, submit=26),
        geo=[('R. Metropolitana', 1301), ('Valparaíso', 59), ('Bío Bío', 57), ('Antofagasta', 40),
             ("O'Higgins", 25), ('Otras regiones', 1614 - 1301 - 59 - 57 - 40 - 25)],
        devices=[1357, 242, 17],
    ),
    b2b=[
        dict(name='Salud Ocup. Genérica', impr=5374, clicks=303, cost=139391, conv=5,
             kw=kw('exámenes médicos laborales (69); outsourcing salud ocupacional (48); centro médico laboral (38); evaluaciones médicas laborales (36)')),
        dict(name='Exámenes ocupacionales', impr=8353, clicks=735, cost=334313, conv=44,
             kw=kw('examen ocupacional altura física (371); exámenes ocupacionales (100); examen gran altura geográfica (77); examen ocupacional (70)')),
        dict(name='Exámenes preocupacionales', impr=6443, clicks=566, cost=276595, conv=37.56,
             kw=kw('exámenes preocupacionales (195); examen preocupacional (162); [examen preocupacional] (77); "examen preocupacional para empresas" (71)')),
        dict(name='Evaluaciones Psico.', impr=3375, clicks=204, cost=48566, conv=1,
             kw=kw('evaluación psicológica laboral (60); [examen psicosensotécnico] (34)')),
        dict(name='Display ocupacional', impr=333841, clicks=262, cost=51468, conv=0, display=True),
    ],
    b2c=[
        dict(name='Laboratorio + muestras', impr=21394, clicks=9844, cost=150139, conv=798,
             kw=kw('laboratorio clínico cerca de mí (2755); examenes de laboratorio precio (2427); examenes de laboratorio particular (1787); examenes de laboratorio Fonasa (650)')),
        dict(name='Resonancia RM — Providencia, SC y Ñuñoa', impr=31189, clicks=2797, cost=515480, conv=94 + 12,
             kw=kw('resonancia magnetica precio (285); resonancia magnetica (263); resonancia magnetica valor (232); resonancia magnética precio (179)')),
        dict(name='Resonancia RM — Las Condes y Vitacura', impr=8813, clicks=980, cost=258607, conv=27,
             kw=kw('resonancia magnetica (162); resonancia magnetica precio (157); resonancia magnetica valor (150); resonancia rodilla (100)')),
        dict(name='Resonancia RM — Maipú, Cerrillos y Pudahuel', impr=8661, clicks=942, cost=257797, conv=42,
             kw=kw('resonancia magnetica precio (150); resonancia magnetica valor (147); resonancia magnetica (146); resonancia rodilla (94)')),
        dict(name='Mamografía', impr=17024, clicks=1099, cost=189350, conv=3,
             kw=kw('mamografía y ecografía (112); "Necesito una mamografía" (84); mamografía sin orden médica (83); mamografía precio (66)')),
        dict(name='TAC-Scanner', impr=21206, clicks=2201, cost=690549, conv=148,
             kw=kw('cuánto cuesta un TAC (214); escáner médico (151); tac fonasa (144); examen scanner (131)')),
        dict(name='Ecografía', impr=30049, clicks=1459, cost=190357, conv=11,
             kw=kw('ecotomografía precio (135); cuánto cuesta una ecografía (117); eco doppler venoso (102); ecografía abdominal precio (98)')),
        dict(name='Resonancia Antofagasta', impr=9356, clicks=857, cost=341760, conv=13,
             kw=kw('resonancia magnetica precio (70); resonancia magnética valor (66); resonancia magnética precio (55); resonancia magnetica valor (54)')),
        dict(name='Resonancia Calama', impr=1391, clicks=147, cost=174766, conv=0,
             kw=kw('resonancia magnetica precio (38)')),
        dict(name='Display - Remarketing Resonancia Magnética', impr=587286, clicks=662, cost=89762, conv=0, display=True),
        dict(name='Display - Copago TAC Scanner', impr=792016, clicks=929, cost=120303, conv=0, display=True),
    ],
    meta=None,
)
MONTHS['oct']['daily'] = _PUB['oct']

# ── Meta Ads octubre (cuenta Laboratorio Blanco 1703158916814818) ──
_RM = 'Resonancia Magnética'; _UB = 'Uber Call Center'
MONTHS['oct']['meta'] = dict(subtitle='Campañas Resonancia Magnética y Uber Call Center', ads=[
    dict(name='Anuncio Resonancia Magnética 2', icon='🖼️', campaign=_RM, status='activo', color='#1B4F8A', cost=101095, lp=4045, impr=56543, reach=35224),
    dict(name='Anuncio Resonancia Magnética', icon='🖼️', campaign=_RM, status='activo', color='#1B4F8A', cost=13703, lp=545, impr=6963, reach=6196),
    dict(name='Reel / Video Uber', icon='📹', campaign=_UB, status='pausada', color='#00B4D8', cost=13126, lp=167, impr=7398, reach=6187, img='Reel'),
    dict(name='Imagen estática Uber', icon='🖼️', campaign=_UB, status='pausada', color='#00B4D8', cost=4590, lp=60, impr=2839, reach=2313, img='Anuncio'),
    dict(name='Carrusel Uber', icon='🎠', campaign=_UB, status='pausada', color='#9B59B6', cost=145, lp=0, impr=120, reach=110, img='Carrusel'),
])

from data_novdic import add_nov_dic
add_nov_dic(MONTHS, kw, daily_new, daily_concat, _PUB)
