# -*- coding: utf-8 -*-
"""Genera index.html con selector de mes (Sep original + Oct + Nov)."""
import json, re, sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_months import MONTHS

SRC = sys.argv[1]
OUT = sys.argv[2]
META_JSON = sys.argv[3] if len(sys.argv) > 3 else None
if META_JSON:
    meta = json.load(open(META_JSON))
    for k, v in meta.items():
        if k in MONTHS:
            MONTHS[k]['meta'] = v

src = open(SRC, encoding='utf-8').read()

# ── helpers ────────────────────────────────────────────────────────────────
def n(x):  # 12345 -> 12.345
    return f'{int(round(x)):,}'.replace(',', '.')

def money(x):
    return '$' + n(x)

def pct(x, d=1):
    return f'{x:.{d}f}'.replace('.', ',') + '%'

def conv_fmt(x):
    if abs(x - round(x)) < 1e-9:
        return n(x)
    return f'{x:.1f}'.replace('.', ',')

LOGO = re.search(r'<div class="logo-box"><img src="(data:image/[^"]+)"', src).group(1)

def header(title, subtitle, month, source):
    return f'''<header class="header">
  <div class="header-left">
    <div class="logo-box"><img data-logo src="" alt="Blanco Salud" style="height:52px;object-fit:contain;display:block;"></div>
    <div style="display:flex;flex-direction:column;gap:3px;">
      <h1 style="font-size:21px;font-weight:700;color:#fff;letter-spacing:-0.3px;margin:0;line-height:1.2;">{title}</h1>
      <p style="font-size:13px;color:rgba(255,255,255,0.72);margin:0;font-weight:400;letter-spacing:0.2px;">{subtitle}</p>
    </div>
  </div>
  <div class="header-right">
    <div class="badge-period">{month['range_long']}</div>
    <div class="badge-source">Fuente: {source}</div>
  </div>
</header>'''

CARD = 'background:#fff;border-radius:12px;padding:24px;box-shadow:0 2px 12px rgba(0,0,0,.07);'
JS = []  # (tab, month, js) chart init bodies

# ═════════════════════════════ IMAGENOLOGÍA ════════════════════════════════
def page_img(m):
    k = m['key']; d = m['img']
    total_ads = sum(c['cost'] for c in m['b2b'] + m['b2c'])
    cpa = total_ads / d['paso8']
    ch = d['channels']; chs = sum(ch.values())
    chp = {kk: v / chs * 100 for kk, v in ch.items()}
    dev = d['devices']; f = d['funnel']
    legend = ''.join(
        f'<span style="font-size:12px;"><span style="display:inline-block;width:10px;height:10px;border-radius:2px;background:{c};margin-right:4px;"></span>{lab} {pct(chp[key])}</span>\n          '
        for key, lab, c in [('organico', 'Orgánico', '#1B4F8A'), ('directo', 'Directo', '#00B4D8'), ('pagado', 'Pagado', '#F39C12'),
                            ('referral', 'Referral', '#8B5CF6'), ('otros', 'Otros', '#95A5A6')])
    def devrow(lab, c, val):
        return f'''<div style="display:flex; align-items:center; gap:10px;">
            <div style="width:12px;height:12px;border-radius:3px;background:{c};flex-shrink:0;"></div>
            <div style="flex:1; font-size:13px; font-weight:600;">{lab}</div>
            <div style="font-size:13px; font-weight:700;">{n(val)} usuarios</div>
            <div style="width:40px;text-align:right;font-size:12px;color:var(--muted);">{pct(val / dev['total'] * 100)}</div>
          </div>'''
    html = f'''<div id="page-imagenologia-{k}" class="month-page" style="display:none;">
{header('Dashboard Digital', 'Principales métricas e indicadores', m, 'Google Analytics 4')}
<div class="container">
  <section>
    <div class="section-title"><div class="icon">📊</div>Indicadores Clave — {m['name']}</div>
    <div class="kpi-grid">
      <div class="kpi-card" style="--accent: var(--blue);">
        <div class="kpi-icon" style="--icon-bg: #EBF3FF; color: var(--blue);">👥</div>
        <div class="kpi-label">Sesiones Totales</div>
        <div class="kpi-value">{n(d['sessions'])}</div>
        <div class="kpi-sub">Visitas al sitio web</div>
      </div>
      <div class="kpi-card kpi-star">
        <div class="kpi-icon" style="--icon-bg: #E8F8F1; color: var(--green);">✅</div>
        <div class="kpi-label">Paso 8 — Confirmación</div>
        <div class="kpi-value">{n(d['paso8'])}</div>
        <div class="kpi-sub">confirmacion_paso8</div>
      </div>
      <div class="kpi-card" style="--accent: #F39C12;">
        <div class="kpi-icon" style="--icon-bg: #FFF8E1; color: #F39C12;">💰</div>
        <div class="kpi-label">Costo por Conv.</div>
        <div class="kpi-value">{money(cpa)}</div>
        <div class="kpi-sub">Google Ads · ${n(total_ads / 1000)}k ÷ {n(d['paso8'])} paso8</div>
      </div>
      <div class="kpi-card" style="--accent: #8B5CF6;">
        <div class="kpi-icon" style="--icon-bg: #F3F0FF; color: #8B5CF6;">🎯</div>
        <div class="kpi-label">Tasa de Conversión</div>
        <div class="kpi-value">{pct(d['paso8'] / d['sessions'] * 100, 2)}</div>
        <div class="kpi-sub">Sesiones → Hora agendada</div>
      </div>
      <div class="kpi-card" style="--accent: var(--orange);">
        <div class="kpi-icon" style="--icon-bg: #FFF3E0; color: var(--orange);">↩️</div>
        <div class="kpi-label">Tasa de Rebote</div>
        <div class="kpi-value">{pct(100 - d['engagement'])}</div>
        <div class="kpi-sub">Promedio ponderado</div>
      </div>
    </div>
  </section>
  <section>
    <div class="section-title"><div class="icon">📡</div>Tráfico Pago vs Orgánico — Distribución de Canales</div>
    <div class="two-col">
      <div class="card">
        <div class="chart-title">Sesiones por Tipo de Canal</div>
        <div class="chart-wrap" style="max-width: 320px; margin: 0 auto;"><canvas id="chartDonutTrafico-{k}" height="280"></canvas></div>
        <div style="display:flex; flex-wrap:wrap; gap:8px 16px; margin-top:14px; justify-content:center;">
          {legend}
        </div>
      </div>
      <div class="card">
        <div class="chart-title">Tasa de Rebote por Canal</div>
        <canvas id="chartBounceCanal-{k}" height="220"></canvas>
      </div>
    </div>
  </section>
  <section>
    <div class="section-title"><div class="icon">🔽</div>Embudo de Agendamiento — Pasos del Proceso</div>
    <div class="card">
      <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;">
        <div><div class="funnel-grid" id="funnelContainer-{k}"></div></div>
        <div style="display:flex; flex-direction:column; justify-content:center;">
          <div class="chart-title" style="margin-bottom:16px;">Usuarios por Etapa</div>
          <canvas id="chartFunnel-{k}" height="280"></canvas>
        </div>
      </div>
      <div class="funnel-final-banner" style="margin-top:20px;">
        <div class="funnel-final-icon">✅</div>
        <div class="funnel-final-text">
          <strong>{n(f[7])} pacientes agendaron</strong>
          <span>Completaron el proceso online · Conversión embudo: {pct(f[7] / f[0] * 100)} desde paso 2</span>
        </div>
      </div>
      <div class="funnel-call-out">
        <span>📞</span>
        <span><strong>{n(d['call_center'])} usuarios</strong> hicieron clic para llamar al call center (evento llamar_call_center) — canal alternativo de conversión</span>
      </div>
    </div>
  </section>
  <section>
    <div class="section-title"><div class="icon">📍</div>Dispositivos y Distribución Geográfica</div>
    <div class="three-col">
      <div class="card">
        <div class="chart-title">Usuarios por Dispositivo</div>
        <div style="max-width: 280px; margin: 0 auto;"><canvas id="chartDevices-{k}" height="240"></canvas></div>
        <div style="margin-top:16px; display:flex; flex-direction:column; gap:8px;">
          {devrow('Móvil', '#1B4F8A', dev['mobile'])}
          {devrow('Escritorio', '#00B4D8', dev['desktop'])}
          {devrow('Tablet', '#95A5A6', dev['tablet'])}
        </div>
      </div>
      <div class="card">
        <div class="chart-title">Top Regiones por Usuarios Activos</div>
        <canvas id="chartRegiones-{k}" height="240"></canvas>
      </div>
    </div>
  </section>
</div>
<footer class="footer"><strong>Período:</strong> {m['range_short']} &nbsp;·&nbsp; <strong>Fuente:</strong> Google Analytics 4 &nbsp;·&nbsp; <strong>Blanco Salud</strong></footer>
</div>'''
    steps = ['examen_paso2', 'sucursal_paso3', 'fecha_paso4', 'horario_paso5', 'RUT_paso6', 'datospaciente_paso7', 'confirmacion_paso8', 'aceptar_paso9']
    names = ['Selección de examen', 'Selección de sucursal', 'Selección de fecha', 'Selección de horario', 'Ingreso de RUT', 'Datos del paciente', 'Confirmación', 'Hora agendada ✓']
    fs = [dict(id=a, name=b, users=c) for a, b, c in zip(steps, names, f)]
    js = f'''
  renderImg('{k}', {json.dumps([ch['organico'], ch['directo'], ch['pagado'], ch['referral'], ch['otros']])},
    {json.dumps([b[0] for b in d['bounce']])}, {json.dumps([round(b[1], 1) for b in d['bounce']])},
    {json.dumps(fs, ensure_ascii=False)},
    {json.dumps([round(dev[x] / dev['total'] * 100, 1) for x in ('mobile', 'desktop', 'tablet')])},
    {json.dumps([r[0] for r in d['regions']], ensure_ascii=False)}, {json.dumps([r[1] for r in d['regions']])});'''
    JS.append(('imagenologia', k, js))
    return html

# ═════════════════════════════ OCUPACIONAL ═════════════════════════════════
def page_ocup(m):
    k = m['key']; d = m['ocup']
    bounce = 100 - d['engagement']
    rows = ''
    for i, (name, ses, eng) in enumerate(d['campaigns']):
        b = 100 - eng
        red = 'color:#c0392b;' if b >= 60 else ''
        strong = f'<strong>{name}</strong>' if not name.startswith('(') else name
        border = 'border-bottom:1px solid #f0f2f8;' if i < len(d['campaigns']) - 1 else ''
        rows += f'<tr style="{border}"><td style="padding:8px 10px;">{strong}</td><td style="text-align:right;padding:8px 10px;font-weight:700;">{n(ses)}</td><td style="text-align:right;padding:8px 10px;{red}">{pct(b)}</td></tr>\n'
    fm = d['form']; S = d['sessions']
    def fstep(label, val, color, width):
        return f'''<div style="margin-bottom:14px;">
          <div style="display:flex;justify-content:space-between;margin-bottom:4px;">
            <span style="font-size:12.5px;font-weight:600;color:#333;">{label}</span>
            <span style="font-size:12.5px;font-weight:700;color:{color};">{n(val)} <span style="color:#aaa;font-weight:400;">({pct(val / S * 100)})</span></span>
          </div>
          <div style="background:#f0f2f8;border-radius:4px;height:10px;overflow:hidden;">
            <div style="height:100%;width:{width};background:{color};border-radius:4px;transition:width .6s;"></div>
          </div>
        </div>'''
    kpi = lambda label, val, sub, color, vcolor='#1a1a2e': f'''<div style="background:#fff;border-radius:12px;padding:20px 18px;box-shadow:0 2px 12px rgba(0,0,0,.07);border-top:3px solid {color};">
      <div style="font-size:11px;font-weight:700;color:#888;text-transform:uppercase;letter-spacing:1px;margin-bottom:8px;">{label}</div>
      <div style="font-size:30px;font-weight:800;color:{vcolor};letter-spacing:-1px;">{val}</div>
      <div style="font-size:11px;color:#aaa;margin-top:4px;">{sub}</div>
    </div>'''
    html = f'''<div id="page-ocupacional-{k}" class="month-page" style="display:none;">
{header('Dashboard Digital', 'Salud Ocupacional — Principales métricas e indicadores', m, 'Google Analytics 4')}
<div style="max-width:1300px;margin:0 auto;padding:28px 32px;overflow-x:hidden;">
  <div style="background:#EBF3FF;border-left:4px solid #1B4F8A;border-radius:8px;padding:12px 18px;margin-bottom:24px;font-size:13px;color:#1a3a6b;display:flex;align-items:center;gap:10px;">
    <span style="font-size:16px;">💼</span>
    <span><strong>Vista B2B — Empresas:</strong> Esta propiedad mide el sitio de Salud Ocupacional, orientado a captación de empresas. La conversión clave es el <strong>formulario de contacto</strong>, no el agendamiento online.</span>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:16px;margin-bottom:28px;">
    {kpi('Sesiones', n(S), m['range_short'], '#1B4F8A')}
    {kpi('Usuarios Activos', n(d['users']), 'usuarios únicos', '#00B4D8')}
    {kpi('Tasa de Rebote', pct(bounce), 'promedio ponderado', '#F39C12', '#c97a00')}
    <div style="background:#fff;border-radius:12px;padding:20px 18px;box-shadow:0 2px 12px rgba(0,0,0,.07);border-top:3px solid #2ECC71;transform:scale(1.03);">
      <div style="font-size:11px;font-weight:700;color:#1a8c4e;text-transform:uppercase;letter-spacing:1px;margin-bottom:8px;">⭐ Leads Generados</div>
      <div style="font-size:36px;font-weight:900;color:#1a8c4e;letter-spacing:-1.5px;">{n(d['leads'])}</div>
      <div style="font-size:11px;color:#aaa;margin-top:4px;">formularios enviados</div>
    </div>
    {kpi('% Tráfico Pagado', pct(d['paid'] / S * 100), f"{n(d['paid'])} de {n(S)} sesiones" + (f" · {d['paid_note']}" if d.get('paid_note') else ''), '#9B59B6', '#7d3c98')}
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px;margin-bottom:24px;">
    <div style="{CARD}">
      <h2 style="font-size:15px;font-weight:700;color:#1a1a2e;margin:0 0 18px;padding-left:10px;border-left:3px solid #1B4F8A;">Distribución de Tráfico</h2>
      <canvas id="chartCanalOcup-{k}" height="220"></canvas>
    </div>
    <div style="{CARD}">
      <h2 style="font-size:15px;font-weight:700;color:#1a1a2e;margin:0 0 18px;padding-left:10px;border-left:3px solid #1B4F8A;">Performance por Campaña</h2>
      <table style="width:100%;border-collapse:collapse;font-size:12.5px;">
        <thead><tr><th style="text-align:left;">Campaña</th><th style="text-align:right;">Sesiones</th><th style="text-align:right;">Rebote</th></tr></thead>
        <tbody>
{rows}        </tbody>
      </table>
    </div>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px;margin-bottom:24px;">
    <div style="{CARD}">
      <h2 style="font-size:15px;font-weight:700;color:#1a1a2e;margin:0 0 18px;padding-left:10px;border-left:3px solid #00B4D8;">Páginas Más Visitadas</h2>
      <canvas id="chartPaginasOcup-{k}" height="200"></canvas>
    </div>
    <div style="{CARD}">
      <h2 style="font-size:15px;font-weight:700;color:#1a1a2e;margin:0 0 4px;padding-left:10px;border-left:3px solid #2ECC71;">Embudo de Conversión — Formulario</h2>
      <p style="font-size:12px;color:#888;margin:0 0 18px;padding-left:14px;">De sesión a lead enviado (usuarios por evento)</p>
        {fstep('Sesiones totales', S, '#1B4F8A', '100%')}
        {fstep('Iniciaron formulario', fm['start'], '#00B4D8', f"{fm['start'] / S * 100:.1f}%")}
        {fstep('Completaron pasos', fm['steps'], '#F39C12', f"{fm['steps'] / S * 100:.1f}%")}
        {fstep('Formulario enviado ✓', fm['submit'], '#2ECC71', f"{fm['submit'] / S * 100:.1f}%")}
      <div style="background:#E8F8F1;border-radius:8px;padding:12px 14px;margin-top:16px;text-align:center;">
        <div style="font-size:11px;color:#1a8c4e;font-weight:700;text-transform:uppercase;letter-spacing:0.5px;">Tasa de conversión a lead</div>
        <div style="font-size:28px;font-weight:900;color:#1a8c4e;margin-top:2px;">{pct(fm['submit'] / S * 100)}</div>
        <div style="font-size:11px;color:#888;margin-top:2px;">{n(fm['submit'])} leads de {n(S)} sesiones</div>
      </div>
    </div>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:20px;margin-bottom:24px;">
    <div style="{CARD}">
      <h2 style="font-size:15px;font-weight:700;color:#1a1a2e;margin:0 0 18px;padding-left:10px;border-left:3px solid #9B59B6;">Distribución Geográfica</h2>
      <canvas id="chartGeoOcup-{k}" height="200"></canvas>
    </div>
    <div style="{CARD}">
      <h2 style="font-size:15px;font-weight:700;color:#1a1a2e;margin:0 0 18px;padding-left:10px;border-left:3px solid #E67E22;">Dispositivos</h2>
      <canvas id="chartBrowserOcup-{k}" height="200"></canvas>
    </div>
  </div>
</div>
<footer style="background:#0f2d5c;color:rgba(255,255,255,0.5);text-align:center;padding:16px;font-size:12px;">
  Período: {m['range_short']} &nbsp;·&nbsp; Fuente: Google Analytics 4 &nbsp;·&nbsp; Blanco Salud — Salud Ocupacional
</footer>
</div>'''
    js = f'''
  renderOcup('{k}', {json.dumps(d['canal'])},
    {json.dumps([p[0] for p in d['pages']], ensure_ascii=False)}, {json.dumps([p[1] for p in d['pages']])},
    {json.dumps([g[0] for g in d['geo']], ensure_ascii=False)}, {json.dumps([g[1] for g in d['geo']])},
    {json.dumps(d['devices'])}, {json.dumps(d.get('canal_labels'), ensure_ascii=False)});'''
    JS.append(('ocupacional', k, js))
    return html

# ═════════════════════════════ GOOGLE ADS ══════════════════════════════════
def chips(kws):
    if not kws:
        return '<span style="font-size:11px;color:#aaa;">Sin datos de keywords en el período</span>'
    return ''.join(f'<span style="display:inline-block;background:#EBF3FF;color:#1B4F8A;border-radius:12px;padding:2px 10px;font-size:11px;margin:2px 3px 2px 0;">{w} <span style="color:#888;">({n(c)}c)</span></span>' for w, c in kws)

TD = 'text-align:right;padding:10px 12px;font-size:12.5px;'

def camp_row(c, alt=False):
    ctr = '—' if not c['impr'] else pct(c['clicks'] / c['impr'] * 100)
    cpa = money(c['cost'] / c['conv']) if c['conv'] else '—'
    disp = c.get('display')
    sub = '<span style="font-size:11px;color:#aaa;">Sin keywords (Display)</span>' if disp else chips(c.get('kw', []))
    bg = 'background:#FAFBFF;' if disp else ''
    ccol = '#1a8c4e' if c['conv'] else '#888'
    return f'''<tr style="border-bottom:1px solid #f0f2f8;{bg}">
      <td style="padding:10px 12px;">
        <strong style="font-size:12.5px;">{c['name']}</strong>
        <div style="margin-top:5px;">{sub}</div>
      </td>
      <td style="{TD}">{n(c['impr'])}</td>
      <td style="{TD}font-weight:700;">{n(c['clicks'])}</td>
      <td style="{TD}">{ctr}</td>
      <td style="{TD}font-weight:700;">{money(c['cost'])}</td>
      <td style="{TD}font-weight:700;color:{ccol};">{conv_fmt(c['conv'])}</td>
      <td style="{TD}color:#555;">{cpa}</td>
    </tr>'''

def foot_row(label, note, rows, ctr_override=None):
    impr = sum(c['impr'] for c in rows); clicks = sum(c['clicks'] for c in rows)
    cost = sum(c['cost'] for c in rows); conv = sum(c['conv'] for c in rows)
    ctr = ctr_override or (pct(clicks / impr * 100) if impr else '—')
    return f'''<tr style="background:#EBF3FF;border-top:2px solid #1B4F8A;">
        <td style="padding:10px 12px;font-size:12.5px;font-weight:700;color:#1a1a2e;">{label} <span style="font-size:10px;font-weight:400;color:#888;">{note}</span></td>
        <td style="{TD}font-weight:700;">{n(impr)}</td>
        <td style="{TD}font-weight:700;">{n(clicks)}</td>
        <td style="{TD}font-weight:700;">{ctr}</td>
        <td style="{TD}font-weight:700;">{money(cost)}</td>
        <td style="{TD}font-weight:700;color:#1a8c4e;">{conv_fmt(conv)}</td>
        <td style="{TD}font-weight:700;color:#555;">{money(cost / conv) if conv else '—'}</td>
      </tr>'''

def kpi_ads(label, val, sub, color):
    return f'''<div style="background:#fff;border-radius:12px;padding:20px;box-shadow:0 2px 12px rgba(0,0,0,.07);border-top:3px solid {color};text-align:center;">
    <div style="font-size:11px;font-weight:700;color:#888;text-transform:uppercase;letter-spacing:1px;margin-bottom:8px;">{label}</div>
    <div style="font-size:26px;font-weight:800;color:{color};">{val}</div>
    <div style="font-size:11px;color:#888;margin-top:4px;">{sub}</div>
  </div>'''

def page_ads(m, seg):
    k = m['key']; rows = m[seg]
    search = [c for c in rows if not c.get('display')]
    display = [c for c in rows if c.get('display')]
    s_impr = sum(c['impr'] for c in search); s_clicks = sum(c['clicks'] for c in search)
    cost_all = sum(c['cost'] for c in rows); clicks_all = sum(c['clicks'] for c in rows)
    conv = sum(c['conv'] for c in rows)
    cost_search = sum(c['cost'] for c in search)
    tbody = ''.join(camp_row(c) for c in rows)
    up = seg.upper()
    if seg == 'b2b':
        title, h2, col = 'Google Ads B2B — Salud Ocupacional', 'B2B — Salud Ocupacional', '#00B4D8'
        kpis = (kpi_ads('Inversión B2B', money(cost_all), 'CLP', '#1B4F8A') +
                kpi_ads('Clics B2B', n(clicks_all), 'búsqueda + display', '#00B4D8') +
                kpi_ads('CTR búsqueda', pct(s_clicks / s_impr * 100), 'promedio B2B', '#2ECC71') +
                kpi_ads('Conversiones', conv_fmt(conv), 'formularios B2B (Google Ads)', '#F39C12') +
                kpi_ads('CPA Promedio', money(cost_all / conv), 'CLP', '#9B59B6'))
        tfoot = foot_row('Total B2B', '', rows, '—')
    else:
        title, h2, col = 'Google Ads B2C — Imagenología', 'B2C — Imagenología', '#1B4F8A'
        disp_cost = sum(c['cost'] for c in display)
        inv_sub = f'CLP · incl. Display {money(disp_cost)}' if disp_cost else 'CLP'
        kpis = (kpi_ads('Inversión B2C', money(cost_all), inv_sub, '#1B4F8A') +
                kpi_ads('Clics B2C', n(s_clicks), 'búsqueda', '#00B4D8') +
                kpi_ads('CTR búsqueda', pct(s_clicks / s_impr * 100), 'promedio B2C', '#2ECC71') +
                kpi_ads('Conversiones', n(conv), 'agendamientos (paso 8 GA4)', '#F39C12') +
                kpi_ads('CPA Promedio', money(cost_search / conv), 'CLP · campañas de búsqueda', '#9B59B6'))
        tfoot = foot_row('Total B2C', '(excl. Display)', search)
        if display:
            tfoot += foot_row('Total B2C', '(incl. Display)', rows)
    note_conv = ('Conv. B2C = eventos confirmacion_paso8 en GA4 por campaña de la sesión. '
                 'Resonancia RM Providencia suma también "Campaña Resonancia RM 2025" (nombre anterior).') if seg == 'b2c' else \
                'Conv. B2B = conversiones registradas en Google Ads (formularios).'
    filt = ''
    if seg == 'b2b':
        filt = f'''<div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:16px;padding:12px 16px;background:#F4F7FB;border-radius:10px;border:1px solid #E2E8F2;">
    <span style="font-size:12px;font-weight:700;color:#1B4F8A;">📅 Filtrar período:</span>
    <label style="font-size:12px;color:#6B7A99;font-weight:600;">Desde</label>
    <input type="date" id="dateStart-{k}" value="{m['first_day']}" min="{m['first_day']}" max="{m['last_day']}" onchange="applyDateFilterM('{k}')" style="border:1px solid #E2E8F2;border-radius:6px;padding:4px 8px;font-size:12px;color:#1A2340;cursor:pointer;background:#fff;">
    <label style="font-size:12px;color:#6B7A99;font-weight:600;">Hasta</label>
    <input type="date" id="dateEnd-{k}" value="{m['last_day']}" min="{m['first_day']}" max="{m['last_day']}" onchange="applyDateFilterM('{k}')" style="border:1px solid #E2E8F2;border-radius:6px;padding:4px 8px;font-size:12px;color:#1A2340;cursor:pointer;background:#fff;">
    <button onclick="document.getElementById('dateStart-{k}').value='{m['first_day']}';document.getElementById('dateEnd-{k}').value='{m['last_day']}';applyDateFilterM('{k}');" style="background:#E2E8F2;border:none;border-radius:6px;color:#1B4F8A;padding:5px 12px;font-size:11px;font-weight:700;cursor:pointer;">Reset</button>
    <span style="font-size:11px;color:#95A5A6;margin-left:4px;">· Afecta ambos gráficos de gasto diario</span>
  </div>'''
    html = f'''<div id="page-googleads-{seg}-{k}" class="month-page" style="display:none;">
{header(title, f"Performance campañas {up} — {m['range_text']}", m, 'Google Ads')}
<div style="max-width:1300px;margin:0 auto;padding:28px 32px;overflow-x:hidden;">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:16px;margin-bottom:24px;">
  {kpis}
</div>
<div style="{CARD}margin-bottom:24px;">
  {filt}
  <h2 style="font-size:15px;font-weight:700;color:#1a1a2e;margin:0 0 18px;padding-left:10px;border-left:4px solid #1B4F8A;">Gasto diario {up} y CPC — {m['name']}</h2>
  <canvas id="chartGadsTimeline{up}-{k}" height="100"></canvas>
</div>
<div style="{CARD}margin-bottom:24px;">
  <h2 style="font-size:15px;font-weight:700;color:#1a1a2e;margin:0 0 18px;padding-left:10px;border-left:4px solid {col};">{h2}</h2>
  <div style="overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;font-size:12.5px;">
    <thead><tr>
      <th style="text-align:left;width:38%;">Campaña + Keywords top <span style="font-size:10px;font-weight:400;color:rgba(255,255,255,0.65);">(c = clics en el período)</span></th>
      <th style="text-align:right;">Impr.</th><th style="text-align:right;">Clics</th><th style="text-align:right;">CTR</th>
      <th style="text-align:right;">Inversión</th><th style="text-align:right;">Conv.</th><th style="text-align:right;">CPA</th>
    </tr></thead>
    <tbody>{tbody}</tbody>
    <tfoot>{tfoot}</tfoot>
  </table>
  </div>
  <p style="font-size:11px;color:#888;margin:12px 0 0;">{note_conv}</p>
</div>
</div>
<div style="max-width:1300px;margin:0 auto;padding:0 32px 24px;font-size:12px;color:#888;text-align:center;">Período: {m['range_short']} &nbsp;·&nbsp; Fuente: Google Ads &nbsp;·&nbsp; Blanco Salud</div>
</div>'''
    dd = m['daily']
    js = f'''
  renderGads('{k}', '{up}', {json.dumps(dd['labels'])}, {json.dumps(dd[seg + '_cost'])}, {json.dumps(dd[seg + '_cpc'])});'''
    JS.append(('googleads-' + seg, k, js))
    return html

# ═════════════════════════════ META ════════════════════════════════════════
META_IMGS = re.findall(r'<img src="(data:image/[^"]+)" alt="(Reel|Anuncio|Carrusel)"', src)

def page_meta(m):
    k = m['key']; d = m['meta']
    imgs = {alt: src_ for src_, alt in META_IMGS}
    ads = d['ads']
    tot = dict(cost=sum(a['cost'] for a in ads), impr=sum(a['impr'] for a in ads),
               reach=sum(a['reach'] for a in ads), lp=sum(a['lp'] for a in ads))
    fx = lambda v: f"{v:.2f}".replace('.', ',') + 'x'
    def kc(label, val, sub, color):
        return f'''<div style="background:#fff;border-radius:12px;padding:20px;box-shadow:0 2px 12px rgba(0,0,0,.07);border-top:3px solid {color};text-align:center;">
    <div style="font-size:11px;font-weight:700;color:#888;text-transform:uppercase;letter-spacing:1px;margin-bottom:8px;">{label}</div>
    <div style="font-size:26px;font-weight:800;color:{color};">{val}</div>
    <div style="font-size:11px;color:#888;margin-top:4px;">{sub}</div>
  </div>'''
    kpis = (kc('Inversión Total', money(tot['cost']), 'CLP', '#1877F2') +
            kc('Alcance', n(tot['reach']), 'suma por anuncio', '#1B4F8A') +
            kc('Impresiones', n(tot['impr']), 'total', '#00B4D8') +
            kc('Visitas a Landing', n(tot['lp']), 'visualizaciones landing', '#2ECC71') +
            kc('Costo / Resultado', money(tot['cost'] / tot['lp']), 'CLP promedio', '#F39C12'))
    rows = ''
    for a in ads:
        cpr = f"{money(a['cost'] / a['lp'])} CLP" if a['lp'] else '—'
        rows += f'''<tr style="border-bottom:1px solid #f0f2f8;">
  <td style="padding:10px 12px;font-size:12.5px;font-weight:700;">{a['icon']} {a['name']}<div style="font-size:11px;font-weight:400;color:#888;">{a['campaign']}</div></td>
  <td style="{TD}font-weight:700;">$CLP {n(a['cost'])}</td>
  <td style="{TD}">{n(a['impr'])}</td>
  <td style="{TD}">{n(a['reach'])}</td>
  <td style="{TD}font-weight:700;">{n(a['lp']) if a['lp'] else '—'}</td>
  <td style="{TD}">{cpr}</td>
  <td style="{TD}">{fx(a['impr'] / a['reach'])}</td>
  <td style="{TD}">{money(a['cost'] / a['impr'] * 1000)} CLP</td>
</tr>'''
    table = f'''<div style="{CARD}margin-bottom:24px;">
  <h2 style="font-size:15px;font-weight:700;color:#1a1a2e;margin:0 0 18px;padding-left:10px;border-left:4px solid #1877F2;">Comparativo por anuncio</h2>
  <div style="overflow-x:auto;">
  <table style="width:100%;border-collapse:collapse;font-size:12.5px;">
    <thead><tr><th style="text-align:left;">Anuncio</th><th style="text-align:right;">Inversión</th><th style="text-align:right;">Impresiones</th><th style="text-align:right;">Alcance</th>
      <th style="text-align:right;">Visitas a Landing</th><th style="text-align:right;">Costo/Res.</th><th style="text-align:right;">Frecuencia</th><th style="text-align:right;">CPM</th></tr></thead>
    <tbody>{rows}</tbody>
    <tfoot><tr style="background:#EEF3FC;border-top:2px solid #1877F2;">
      <td style="padding:10px 12px;font-size:12.5px;font-weight:700;">Total</td>
      <td style="{TD}font-weight:700;">$CLP {n(tot['cost'])}</td>
      <td style="{TD}font-weight:700;">{n(tot['impr'])}</td>
      <td style="{TD}font-weight:700;">{n(tot['reach'])}</td>
      <td style="{TD}font-weight:700;color:#1a8c4e;">{n(tot['lp'])}</td>
      <td style="{TD}font-weight:700;">{money(tot['cost'] / tot['lp'])} CLP</td>
      <td style="{TD}font-weight:700;">—</td>
      <td style="{TD}font-weight:700;">{money(tot['cost'] / tot['impr'] * 1000)} CLP</td>
    </tr></tfoot>
  </table></div>
  <p style="font-size:11px;color:#888;margin:12px 0 0;">Alcance total = suma del alcance de cada anuncio (puede incluir personas repetidas entre anuncios). Resultado = visitas a la página de destino.</p>
</div>'''
    cards = ''
    for a in ads:
        img = imgs.get(a.get('img'))
        pic = (f'<div style="height:220px;overflow:hidden;background:#f8f9fc;"><img data-metaimg="{a.get("img")}" src="" alt="{a["name"]}" style="height:220px;width:100%;object-fit:cover;object-position:50% 45%;"></div>' if img else '')
        cell = lambda lab, val, big=False: f'<div style="padding:8px 10px;border-bottom:1px solid #f4f6fa;"><div style="font-size:10px;font-weight:700;color:#999;text-transform:uppercase;letter-spacing:0.7px;">{lab}</div><div style="font-size:{15 if big else 13}px;font-weight:{800 if big else 600};color:{"#1a1a2e" if big else "#444"};margin-top:2px;">{val}</div></div>'
        cards += f'''<div style="background:#fff;border-radius:12px;box-shadow:0 2px 12px rgba(0,0,0,.07);overflow:hidden;display:flex;flex-direction:column;">
  <div style="background:{a['color']};color:#fff;padding:10px 14px;display:flex;align-items:center;gap:8px;">
    <span style="font-size:13px;font-weight:700;">{a['icon']} {a['name']}</span>
    <span style="margin-left:auto;background:rgba(255,255,255,0.2);border-radius:8px;padding:2px 8px;font-size:10px;">{a['status']}</span>
  </div>
  {pic}
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));">
    {cell('Inversión', money(a['cost']) + ' CLP', True)}{cell('Visitas a Landing', n(a['lp']) if a['lp'] else '—', True)}
    {cell('Costo/Res.', (money(a['cost'] / a['lp']) + ' CLP') if a['lp'] else '—')}{cell('Alcance', n(a['reach']))}
    {cell('Impresiones', n(a['impr']))}{cell('Frecuencia', fx(a['impr'] / a['reach']))}
    {cell('CPM', money(a['cost'] / a['impr'] * 1000) + ' CLP')}{cell('Campaña', a['campaign'])}
  </div>
</div>'''
    body = f'''<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:16px;margin-bottom:24px;">{kpis}</div>
{table}
<h2 style="font-size:15px;font-weight:700;color:#1a1a2e;margin:0 0 16px;padding-left:10px;border-left:4px solid #1877F2;">Detalle por anuncio</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;margin-bottom:24px;">{cards}</div>'''
    return f'''<div id="page-meta-{k}" class="month-page" style="display:none;">
{header('Meta Ads — Blanco Salud', d['subtitle'] + ' — ' + m['range_text'], m, 'Meta Ads')}
<div style="max-width:1300px;margin:0 auto;padding:28px 32px;overflow-x:hidden;">
{body}
</div>
<footer style="background:#0f2d5c;color:rgba(255,255,255,0.5);text-align:center;padding:16px;font-size:12px;">
  Período: {m['range_short']} &nbsp;·&nbsp; Fuente: Meta Ads Manager &nbsp;·&nbsp; Blanco Salud
</footer>
</div>'''

# ═════════════════════════════ ENSAMBLE ════════════════════════════════════
pages = ''
for key in ('oct', 'nov', 'dic'):
    m = MONTHS[key]
    pages += page_img(m) + '\n' + page_ocup(m) + '\n' + page_ads(m, 'b2b') + '\n' + page_ads(m, 'b2c') + '\n' + page_meta(m) + '\n'

init_fns = '\n'.join(f"MONTH_INIT['{tab}|{k}'] = function() {{{js}\n}};" for tab, k, js in JS)
daily_js = 'const DAILY = ' + json.dumps({k: MONTHS[k]['daily'] for k in ('oct', 'nov', 'dic')}) + ';'

script = '''
<script>
// ══════════ Selector de mes (agregado nov 2026) ══════════
const MONTH_INIT = {};
const MONTH_CHARTS = {};
let currentMonth = 'dic';
let currentTab = 'imagenologia';
''' + daily_js + '''
function _k(v){return v>=1000?(v/1000).toFixed(0)+'K':v}
function renderImg(k, donut, bLabels, bData, steps, dev, rLabels, rData){
  new Chart(document.getElementById('chartDonutTrafico-'+k), {type:'doughnut', data:{labels:['Orgánico','Directo','Pagado','Referral','Otros'], datasets:[{data:donut, backgroundColor:['#1B4F8A','#00B4D8','#F39C12','#8B5CF6','#95A5A6'], borderWidth:3, borderColor:'#fff', hoverOffset:8}]},
    options:{cutout:'68%', plugins:{legend:{display:false}, tooltip:{callbacks:{label:ctx=>{const t=ctx.dataset.data.reduce((a,b)=>a+b,0);return ` ${ctx.parsed.toLocaleString('es-CL')} sesiones (${((ctx.parsed/t)*100).toFixed(1).replace('.',',')}%)`}}}}}});
  new Chart(document.getElementById('chartBounceCanal-'+k), {type:'bar', data:{labels:bLabels, datasets:[{label:'Tasa de Rebote (%)', data:bData,
    backgroundColor:ctx=>{const v=ctx.parsed.x; if(v>=60) return '#D9766E'; if(v>=47) return '#F39C12'; return '#2ECC71';}, borderRadius:4, borderSkipped:false}]},
    options:{indexAxis:'y', plugins:{legend:{display:false}, tooltip:{callbacks:{label:ctx=>` ${ctx.parsed.x.toFixed(1).replace('.',',')}%`}}}, scales:{x:{max:100, ticks:{callback:v=>v+'%'}, grid:{color:'#E2E8F2'}}, y:{grid:{display:false}, ticks:{font:{size:11}}}}}});
  const maxU = steps[0].users; const cont = document.getElementById('funnelContainer-'+k);
  steps.forEach((s,i)=>{const p=Math.round(s.users/maxU*100); const prev=i>0?steps[i-1].users:null; const drop=prev?(((prev-s.users)/prev)*100).toFixed(1).replace('.',','):null;
    const fin=s.id==='confirmacion_paso8'; const a=Math.round((1-i*0.055)*100)/100; const col=fin?'#2ECC71':`rgba(27,79,138,${a})`;
    const row=document.createElement('div'); row.className='funnel-step';
    row.innerHTML=`<div class="funnel-step-num ${fin?'final':''}">${i+1}</div><div class="funnel-step-info"><div class="funnel-step-name">${s.name}</div><div class="funnel-step-id">${s.id}</div></div><div class="funnel-bar-wrap"><div class="funnel-bar-bg"><div class="funnel-bar-fill" style="width:${p}%; background:${col};"></div></div></div><div class="funnel-value">${s.users.toLocaleString('es-CL')}</div><div class="funnel-drop ${drop?'drop-neg':'drop-start'}">${drop?`▼ ${drop}%`:'—'}</div>`;
    cont.appendChild(row);});
  new Chart(document.getElementById('chartFunnel-'+k), {type:'bar', data:{labels:steps.map((s,i)=>`Paso ${i+1}`), datasets:[{label:'Usuarios', data:steps.map(s=>s.users),
    backgroundColor:steps.map((s,i)=>s.id==='confirmacion_paso8'?'#2ECC71':`rgba(27, 79, 138, ${1-(i*0.07)})`), borderRadius:6, borderSkipped:false}]},
    options:{plugins:{legend:{display:false}, tooltip:{callbacks:{title:ctx=>steps[ctx[0].dataIndex].name, label:ctx=>` ${ctx.parsed.y.toLocaleString('es-CL')} usuarios`}}}, scales:{x:{grid:{display:false}, ticks:{font:{size:11}}}, y:{grid:{color:'#E2E8F2'}, ticks:{callback:v=>v.toLocaleString('es-CL')}}}}});
  new Chart(document.getElementById('chartDevices-'+k), {type:'doughnut', data:{labels:['Móvil','Escritorio','Tablet'], datasets:[{data:dev, backgroundColor:['#1B4F8A','#00B4D8','#95A5A6'], borderWidth:3, borderColor:'#fff', hoverOffset:8}]},
    options:{cutout:'65%', plugins:{legend:{display:false}, tooltip:{callbacks:{label:ctx=>` ${ctx.parsed.toFixed(1).replace('.',',')}%`}}}}});
  new Chart(document.getElementById('chartRegiones-'+k), {type:'bar', data:{labels:rLabels, datasets:[{label:'Usuarios activos', data:rData, backgroundColor:['#1B4F8A','#00B4D8','#2ECC71','#F39C12','#8B5CF6','#E74C3C'], borderRadius:6, borderSkipped:false}]},
    options:{indexAxis:'y', plugins:{legend:{display:false}, tooltip:{callbacks:{label:ctx=>` ${ctx.parsed.x.toLocaleString('es-CL')} usuarios`}}}, scales:{x:{grid:{color:'#E2E8F2'}, ticks:{callback:_k}}, y:{grid:{display:false}, ticks:{font:{size:12}}}}}});
}
function renderOcup(k, canal, pLabels, pData, gLabels, gData, dev, cLabels){
  new Chart(document.getElementById('chartCanalOcup-'+k), {type:'doughnut', data:{labels:cLabels||['Paid Search','Directo','Display','Cross-network','Orgánico','Otros'], datasets:[{data:canal, backgroundColor:['#1B4F8A','#00B4D8','#F39C12','#9B59B6','#2ECC71','#1877F2','#BDC3C7'].filter((c,i)=>cLabels?true:i!==5), borderWidth:2, borderColor:'#fff'}]},
    options:{responsive:true, plugins:{legend:{position:'right', labels:{font:{size:11}, padding:10}}}}});
  const pc = pLabels.map(l=>l==='Agendar Evaluación'?'#00B4D8':(l==='Gracias'?'#2ECC71':'#1B4F8A'));
  new Chart(document.getElementById('chartPaginasOcup-'+k), {type:'bar', data:{labels:pLabels, datasets:[{label:'Vistas', data:pData, backgroundColor:pc, borderRadius:4}]},
    options:{indexAxis:'y', responsive:true, plugins:{legend:{display:false}}, scales:{x:{grid:{color:'#f0f2f8'}}, y:{ticks:{font:{size:10}}}}}});
  new Chart(document.getElementById('chartGeoOcup-'+k), {type:'bar', data:{labels:gLabels, datasets:[{label:'Usuarios', data:gData, backgroundColor:'#9B59B6', borderRadius:4}]},
    options:{indexAxis:'y', responsive:true, plugins:{legend:{display:false}}, scales:{x:{grid:{color:'#f0f2f8'}}, y:{ticks:{font:{size:11}}}}}});
  new Chart(document.getElementById('chartBrowserOcup-'+k), {type:'doughnut', data:{labels:['Mobile','Desktop','Tablet'], datasets:[{data:dev, backgroundColor:['#1B4F8A','#00B4D8','#F39C12'], borderWidth:2, borderColor:'#fff'}]},
    options:{responsive:true, plugins:{legend:{position:'right', labels:{font:{size:12}, padding:14}}}}});
}
function renderGads(k, seg, labels, cost, cpc){
  const opts = {responsive:true, interaction:{mode:'index', intersect:false},
    plugins:{legend:{position:'top', labels:{font:{size:11}, padding:12}}, tooltip:{callbacks:{label:ctx=>ctx.dataset.label+': $'+ctx.parsed.y.toLocaleString('es-CL')+' CLP'}}},
    scales:{ySpend:{type:'linear', position:'left', ticks:{callback:v=>'$'+(v/1000).toFixed(0)+'k', font:{size:11}}, grid:{color:'#f0f2f8'}},
            yCPC:{type:'linear', position:'right', ticks:{callback:v=>'$'+v, font:{size:11}}, grid:{display:false}}}};
  MONTH_CHARTS[seg+'|'+k] = new Chart(document.getElementById('chartGadsTimeline'+seg+'-'+k), {data:{labels:[...labels], datasets:[
    {type:'bar', label:'Gasto diario '+seg+' (CLP)', data:[...cost], backgroundColor:'rgba(27,79,138,0.7)', borderRadius:3, yAxisID:'ySpend'},
    {type:'line', label:'CPC (CLP)', data:[...cpc], borderColor:'#F39C12', backgroundColor:'rgba(243,156,18,0.1)', borderWidth:2, pointRadius:3, tension:0.3, yAxisID:'yCPC'}]}, options:opts});
}
function applyDateFilterM(k){
  const sv=document.getElementById('dateStart-'+k).value, ev=document.getElementById('dateEnd-'+k).value;
  if(!sv||!ev) return; const s=parseInt(sv.split('-')[2])-1, e=parseInt(ev.split('-')[2]); const D=DAILY[k];
  if(s<0||e>D.labels.length||s>=e) return;
  [['B2B','b2b'],['B2C','b2c']].forEach(([S,s2])=>{const c=MONTH_CHARTS[S+'|'+k]; if(!c) return;
    c.data.labels=D.labels.slice(s,e); c.data.datasets[0].data=D[s2+'_cost'].slice(s,e); c.data.datasets[1].data=D[s2+'_cpc'].slice(s,e); c.update();});
}
''' + init_fns + '''
function pageIdFor(name, month){
  if(name==='googleads-agosto' || month==='sep') return 'page-'+name;
  return 'page-'+name+'-'+month;
}
function showPage(name){
  currentTab = name;
  window.scrollTo(0,0);
  document.querySelectorAll('[id^="page-"]').forEach(p=>p.style.display='none');
  const id = pageIdFor(name, currentMonth);
  document.getElementById(id).style.display='block';
  ['imagenologia','ocupacional','googleads-b2b','googleads-b2c','googleads-agosto','meta'].forEach(p=>{
    const tab=document.getElementById('tab-'+p);
    tab.style.color=(p===name)?'#fff':'rgba(255,255,255,0.6)';
    tab.style.borderBottomColor=(p===name)?'#00B4D8':'transparent';
    tab.style.background=(p===name)?'rgba(255,255,255,0.08)':'transparent';
  });
  if(name==='googleads-agosto') return;
  if(currentMonth==='sep'){
    if((name==='googleads-b2b'||name==='googleads-b2c') && !window._gadsChartsDone){window._gadsChartsDone=true; initGadsCharts();}
    if(name==='ocupacional' && !window._ocupChartsDone){window._ocupChartsDone=true; initOcupCharts();}
    return;
  }
  const key = name+'|'+currentMonth;
  const segs = [name];
  segs.forEach(sname=>{const kk=sname+'|'+currentMonth; if(MONTH_INIT[kk]){const f=MONTH_INIT[kk]; delete MONTH_INIT[kk]; f();}});
}
function setMonth(m){
  currentMonth = m;
  try{ localStorage.setItem('bsMonth2', m); }catch(e){}
  showPage(currentTab);
}
document.querySelectorAll('img[data-metaimg]').forEach(i=>{const o=document.querySelector('img[alt="'+i.dataset.metaimg+'"]:not([data-metaimg])'); if(o) i.src=o.src;});
document.querySelectorAll('img[data-logo]').forEach(i=>{i.src=document.querySelector('.logo-box img:not([data-logo])').src;});
(function(){
  let m = 'dic';
  try{ const s = localStorage.getItem('bsMonth2'); if(s && ['sep','oct','nov','dic'].includes(s)) m = s; }catch(e){}
  currentMonth = m;
  const sel = document.getElementById('globalMonth'); if(sel) sel.value = m;
  showPage('imagenologia');
})();
</script>
'''

# B2B septiembre: quitar el antiguo selector "Mes:" (lo reemplaza el selector global)
src2, nsub = re.subn(r'\s*<div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">\s*<span[^>]*>Mes:</span>\s*<select id="monthSelector".*?</select>\s*</div>', '', src, flags=re.S)
assert nsub == 1, nsub

selector = '''  <div style="margin-left:auto;display:flex;align-items:center;gap:8px;padding:8px 0;">
    <span style="font-size:12px;color:rgba(255,255,255,0.75);font-weight:600;">Mes:</span>
    <select id="globalMonth" onchange="setMonth(this.value)" style="background:rgba(255,255,255,0.12);border:1px solid rgba(255,255,255,0.35);border-radius:6px;color:#fff;padding:6px 10px;font-size:12.5px;font-weight:600;cursor:pointer;">
      <option value="dic" style="color:#1a1a2e;">Diciembre 2026 (1–17)</option>
      <option value="nov" style="color:#1a1a2e;">Noviembre 2026</option>
      <option value="oct" style="color:#1a1a2e;">Octubre 2026</option>
      <option value="sep" style="color:#1a1a2e;">Septiembre 2026</option>
    </select>
  </div>
</nav>'''
assert src2.count('</nav>') == 1
src2 = src2.replace('</nav>', selector, 1)
# nav: permitir que el selector baje de línea en pantallas chicas
src2 = src2.replace('<nav id="tab-nav" style="background:#0f2d5c;padding:0 40px;display:flex;align-items:center;',
                    '<nav id="tab-nav" style="background:#0f2d5c;padding:0 40px;display:flex;flex-wrap:wrap;align-items:center;', 1)
n_ = src2.count("// Activar tab inicial\nshowPage('imagenologia');")
assert n_==1, n_
src2 = src2.replace("// Activar tab inicial\nshowPage('imagenologia');", '// (tab inicial lo activa el selector de mes)')
# Septiembre: el script original llama showPage('imagenologia') al final; lo dejamos, el nuevo lo reemplaza.
assert src2.count('</body>') == 1
src2 = src2.replace('</body>', pages + script + '\n</body>', 1)
open(OUT, 'w', encoding='utf-8').write(src2)
print('ok', len(src2), 'charts', len(JS))
