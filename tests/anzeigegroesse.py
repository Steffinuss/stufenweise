"""Anzeigegröße je Gerät und Fächer-Trennung (Backlog AG1/AG2, Ausnahme vom Cut, Stefan 04.12.2026)
AG1: Stufen 80–120 %, „100 %“ = Faktor 0,9 auf allen Geräten (Stefan 16:36), A−/A+ im Menü ⋯ (Menü bleibt offen), Einstellung „Anzeigegröße“,
     Computer = zoom auf <html> und Shell füllt den Bildschirm, iPad = Breite im Viewport, nicht in der Sicherung.
AG2: Übersichten und Leisten von Unterricht und Materialkiste mit Überschriften „Mathe“ und „Deutsch“ (ohne Farbe, Stefan 16:56)."""
import asyncio, json
from common import URL, launch, rolle_js
from playwright.async_api import async_playwright

RES = []
def chk(name, cond, info=''):
    RES.append(cond); print(('ok ' if cond else 'FEHLER ') + f' [{name}] {info}')

ST = """() => { const r = document.querySelector('.shell').getBoundingClientRect(), m = document.querySelector('meta[name=viewport]');
  return {z: document.documentElement.style.zoom, ui: +document.documentElement.dataset.ui, bottom: Math.round(r.bottom), inner: innerHeight,
          cw: document.documentElement.clientWidth, meta: m.content, val: document.querySelector('#ui-val').textContent}; }"""
IPAD = 'Mozilla/5.0 (iPad; CPU OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'


async def main():
    async with async_playwright() as p:
        b = await launch(p)
        pg = await b.new_page(viewport={'width': 1180, 'height': 820})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(600)
        s = await pg.evaluate(ST)
        chk('Computer: Standard „100 %“ = zoom 0,9', s['ui'] == 100 and s['z'] == '0.9' and s['val'] == '100 %', str(s))
        chk('Computer: Shell füllt den Bildschirm', abs(s['bottom'] - s['inner']) <= 1, str(s))
        # Menü ⋯: A+ und A− (Menü bleibt offen)
        await pg.click('#btn-more'); await pg.wait_for_timeout(150)
        await pg.click('#ui-plus'); await pg.wait_for_timeout(150)
        s = await pg.evaluate(ST); offen = await pg.evaluate("!document.querySelector('#more-menu').hidden")
        chk('A+ → 110 %, Menü bleibt offen', s['ui'] == 110 and s['z'] == '0.99' and s['val'] == '110 %' and offen, str(s))
        for _ in range(3): await pg.click('#ui-minus'); await pg.wait_for_timeout(80)
        s = await pg.evaluate(ST); dis = await pg.evaluate("document.querySelector('#ui-minus').disabled")
        chk('A− bis 80 %, dann gesperrt', s['ui'] == 80 and s['z'] == '0.72' and dis and abs(s['bottom'] - s['inner']) <= 1, str(s))
        st = await pg.evaluate("JSON.parse(localStorage.getItem('stufenweise.settings')).uiSize")
        chk('gespeichert je Gerät', st == '80', str(st))
        # Einstellung
        await pg.evaluate("openSettings()"); await pg.wait_for_timeout(200)
        v = await pg.evaluate("document.querySelector('#dlg-settings [data-key=uiSize]').value")
        await pg.select_option('#dlg-settings [data-key=uiSize]', '110'); await pg.wait_for_timeout(200)
        s = await pg.evaluate(ST)
        chk('Einstellung zeigt und setzt die Größe', v == '80' and s['ui'] == 110 and s['z'] == '0.99', f'{v} {s}')
        await pg.select_option('#dlg-settings [data-key=uiSize]', ''); await pg.wait_for_timeout(200)
        s = await pg.evaluate(ST)
        chk('Standard wieder 100 %', s['ui'] == 100 and s['z'] == '0.9', str(s))
        await pg.evaluate("dlgSet.close()")
        # Sicherung ohne Anzeigegröße
        r = await pg.evaluate("""(()=>{ settings.uiSize = '125'; const p = {...settings, pin: undefined, role: undefined, uiSize: undefined};
          const q = qrPayload([], true); return {exp: !/uiSize/.test(JSON.stringify(p)), qr: typeof q === 'string' || typeof q === 'object'}; })()""")
        src = await pg.evaluate("String(exportData) + String(qrPayload)")
        chk('Anzeigegröße nicht in Sicherung und QR-Umzug', src.count('uiSize: undefined') + src.count('uiSize:undefined') >= 2, '')
        # Fächer-Trennung (AG2)
        await pg.evaluate("settings.uiSize = ''; applyUiSize(); setCtx('class')"); await pg.wait_for_timeout(300)
        g = await pg.evaluate("""[...document.querySelectorAll('#stage .sj-grp')].map(s => [s.className.match(/sj-[MD]/)[0], [...s.querySelectorAll('[data-ctool]')].map(b => b.dataset.ctool)])""")
        chk('Unterricht: Überschriften Mathe und Deutsch, Wörter bei Deutsch', len(g) == 2 and g[0][0] == 'sj-M' and g[1][0] == 'sj-D' and 'tword' in g[1][1] and 'tword' not in g[0][1] and 'tclock' in g[0][1], str(g))
        await pg.click('[data-ctool="tfield"]'); await pg.wait_for_timeout(300)
        r = await pg.evaluate("[...document.querySelectorAll('#modes .rail-grp')].map(s => s.className.match(/sj-[MD]/)[0] + ':' + s.querySelectorAll('[data-ctool]').length)")
        chk('Unterricht: Leiste mit zwei Gruppen', r == ['sj-M:7', 'sj-D:4'], str(r))
        await pg.evaluate("goHome(); setCtx('class')"); await pg.wait_for_timeout(300)
        top = await pg.evaluate("[...document.querySelectorAll('#stage .sj-M .ct-tile')].map(b => Math.round(b.getBoundingClientRect().top))")
        chk('Unterricht: alle Mathe-Werkzeuge in einer Reihe (1180 px)', len(set(top)) == 1 and len(top) == 7, str(top))
        await pg.evaluate("goHome(); setCtx('practice'); kisteHome()"); await pg.wait_for_timeout(300)
        g = await pg.evaluate("[...document.querySelectorAll('#stage .sj-grp')].map(s => s.className.match(/sj-[MD]/)[0] + ':' + s.querySelectorAll('[data-kiste]').length)")
        chk('Materialkiste: Überschriften Mathe und Deutsch', g == ['sj-M:7', 'sj-D:3'], str(g))
        await pg.click('[data-kiste="tfield"]'); await pg.wait_for_timeout(300)
        r = await pg.evaluate("[...document.querySelectorAll('#modes .rail-grp')].map(s => s.className.match(/sj-[MD]/)[0] + ':' + s.querySelectorAll('[data-kiste]').length)")
        chk('Materialkiste: Leiste mit zwei Gruppen', r == ['sj-M:7', 'sj-D:3'], str(r))
        chk('keine Fehler', not errs, str(errs))
        await pg.close()

        # Tafel: 100 %
        ctx = await b.new_context(viewport={'width': 1180, 'height': 820})
        await ctx.add_init_script(rolle_js('tafel').replace("if(s.role===undefined)", "if(true)"))
        pg = await ctx.new_page(); await pg.goto(URL); await pg.wait_for_timeout(600)
        s = await pg.evaluate(ST)
        chk('Tafel: auch „100 %“ = 0,9', s['ui'] == 100 and s['z'] == '0.9', str(s))
        await ctx.close()

        # iPad (Querformat): Breite im Viewport statt zoom
        ctx = await b.new_context(viewport={'width': 1180, 'height': 820}, screen={'width': 820, 'height': 1180}, is_mobile=True, has_touch=True, user_agent=IPAD, device_scale_factor=2)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(800)
        s = await pg.evaluate(ST)
        chk('iPad: Viewport-Breite 1311 statt zoom', s['ui'] == 100 and s['z'] == '' and 'width=1311' in s['meta'] and abs(s['cw'] - 1311) <= 2, str(s))
        await pg.evaluate("uiStep(1)"); await pg.wait_for_timeout(300)
        s = await pg.evaluate(ST)
        chk('iPad: 110 % = Breite 1192', 'width=1192' in s['meta'] and abs(s['cw'] - 1192) <= 2, str(s))
        chk('iPad: keine Fehler', not errs, str(errs))
        await ctx.close()
        await b.close()
    print('ERR', [] if all(RES) else ['siehe oben'])

asyncio.run(main())
