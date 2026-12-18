# Actualización semanal del dashboard Blanco Salud

Este documento es el procedimiento de la tarea programada de los viernes. Quien lo ejecute arranca sin contexto: todo lo necesario está aquí.

## Qué produce
`index.html` (raíz del repo) = dashboard publicado por Vercel en https://blanco-salud-dashboard.vercel.app.
Se genera con:
```
python3 tools/build.py tools/data/sep_base.html index.html
```
- `tools/data/sep_base.html`: base fija con septiembre 2026 (no tocar).
- `tools/data_months.py`: octubre 2026 (cerrado, no tocar) + carga el resto.
- `tools/data_novdic.py`: noviembre 2026 (cerrado) y diciembre 2026. **Aquí se agregan/actualizan los meses nuevos** (función `add_nov_dic`; se puede agregar un módulo nuevo por mes con la misma estructura de dict).
- `tools/data/daily_b2b.txt`, `daily_b2c.txt`: gasto diario Google Ads (`<día><sufijo>|clics|cpc|costo` separados por `;`, sufijo `n`=nov, `d`=dic; agregar sufijos nuevos para meses nuevos, p.ej. `e`=enero).
- Cada mes nuevo necesita: entrada en `MONTHS`, su `daily`, y en `build.py` agregar la clave al loop `for key in (...)`, al `DAILY` (`for k in (...)`), a la lista válida del selector (`['sep','oct','nov','dic',...]`), una `<option>` en el `<select id="globalMonth">` y el mes por defecto (`currentMonth` y `let m =`).

## Período a actualizar
- El mes en curso: del día 1 hasta **ayer**. Nombre: "Mes AAAA (1–N)".
- Si el mes anterior quedó parcial en el dashboard, completarlo hasta su último día y quitarle el "(1–N)".

## Fuentes (todas en el Chrome del usuario con la extensión Claude in Chrome; usar el navegador donde Meta muestra la cuenta Laboratorio Blanco)
1. **GA4 Imagenología** — propiedad `a89466921p396608694`.
   - Adquisición de tráfico (`r=lifecycle-traffic-acquisition-v2`): por grupo de canales → sesiones y % interacción (rebote = 100 − interacción); total sesiones, % interacción y total de eventos `confirmacion_paso8` (poner la columna "Número de eventos" en `confirmacion_paso8`). Cambiar dimensión a "Campaña de la sesión" → `confirmacion_paso8` por campaña (conversiones B2C).
   - Eventos (`r=top-events`): usuarios de `examen_paso2`…`aceptar_paso9` (embudo) y `llamar_call_center`.
   - Tecnología (`r=user-technology-detail`, dimensión Categoría de dispositivo): usuarios activos mobile/desktop/tablet y total.
   - Demografía (`r=user-demographics-detail`, dimensión Región): top 6 regiones por usuarios activos.
2. **GA4 Salud Ocupacional** — propiedad `a89466921p546425183`: mismos reportes; eventos `form_start`, `form_step_complete`, `form_submit` (leads = eventos form_submit; embudo = usuarios); páginas (`r=all-pages-and-screens`); región y dispositivo por usuarios activos.
3. **Google Ads** — cuenta "Laboratorio Blanco" 430-198-2662 (ocid=473648605). Campañas con estado "Todos": impresiones, clics, costo y conversiones (B2B usa conversiones de Ads; B2C usa `confirmacion_paso8` de GA4). Verificar que la suma de campañas = "Total: cuenta". Gasto diario y CPC: Editor de informes, informe predefinido "Cuándo se han mostrado los anuncios" (`predefinedReportId=131`), filtro Campaña incluye las 5 B2B (→ daily_b2b) y luego excluye esas (→ daily_b2c). Keywords top 4 por campaña: página Palabras clave ordenada por clics.
4. **Meta Ads** — cuenta Laboratorio Blanco `act=1703158916814818`, business `1678448692191880`. Vista Anuncios con `&date=AAAA-MM-DD_AAAA-MM-DD` (fecha final exclusiva = día siguiente): monto gastado, visitas a landing (resultados), impresiones, alcance, y campaña de cada anuncio con gasto > 0.

## Reglas
- No inventar ni estimar datos. Si una fuente no carga o falta acceso, dejar ese mes/pestaña como estaba y reportarlo.
- No modificar septiembre ni octubre 2026.
- Las campañas pausadas siguen contando en el mes donde gastaron.
- Si una campaña cambia de nombre, mantener su fila y anotarlo.
- No guardar cambios en vistas ni informes de Google Ads / GA4 / Meta del usuario.

## Verificación antes de publicar
1. Generar y abrir con Playwright (Chromium en `/opt/pw-browsers/chromium`; Chart.js desde npm `chart.js@4.4.1` vía route si el CDN no carga). Recorrer las 5 pestañas de cada mes: 0 errores de JS y gráficos visibles (esperar ~3 s).
2. Comparar que las páginas de los meses cerrados no cambiaron respecto del `index.html` anterior.
3. Commit (autor `Claude <noreply@anthropic.com>`) y push a `main`; confirmar en GitHub que el deploy de Vercel quedó en `success`.
4. Commit también los cambios de `tools/` (datos nuevos) para que la próxima ejecución los tenga.
