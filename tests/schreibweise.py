"""Hinweis auf die richtige Schreibweise (Stefan 22.12.2026, 18:40): Klein geschriebene Nomen und lautgetreue Wörter gelten,
   danach steht da, wie man das Wort schreibt. Nur beim Üben, nicht im Test. In der Kinderansicht geht es erst mit „Weiter“ weiter."""
import asyncio
from playwright.async_api import async_playwright
from common import URL, launch  # noqa: E402
ERR = []
def check(n, ok, x=''):
    print('ok ' if ok else 'ERR', f'[{n}]', x)
    if not ok: ERR.append(n)
W = "wItem('%s')"
SATZ = "({type:'write', word:'Der Hund bellt.', target:'Der Hund bellt.', memo:true, check:'satzgleich', free:true, prompt:'Schreibe den Satz.', label:'x'})"
ANL = "({type:'write', icon:'Hose', target:'H', check:'ci', max:1, prompt:'Schreibe den ersten Buchstaben.', label:'x'})"
FAELLE = [  # Aufgabe, Antwort, richtiges Wort, markierte Stellen, Regel
    (W % 'Salat', 'salat', 'Salat', 'S', 'Nomen schreibt man groß.'), (W % 'Seife', 'Saife', 'Seife', 'e', ''), (W % 'Seife', 'saife', 'Seife', 'Se', 'Nomen schreibt man groß.'),
    (W % 'Salat', 'SALAT', 'Salat', 'alat', 'Nur der erste Buchstabe ist groß.'), (ANL, 'h', 'Hose', 'H', 'Nomen schreibt man groß.'), (SATZ, 'Der Hunt belt.', 'Der Hund bellt.', 'dl', ''),
    (W % 'Salat', 'Salat', '', '', ''), (ANL, 'H', '', '', ''), (SATZ, 'Der Hund bellt.', '', '', '')]
async def main():
    async with async_playwright() as p:
        b = await launch(p)
        for w, h in ((1148, 802), (390, 844)):
            pg = await b.new_page(viewport={'width': w, 'height': h}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(URL); await pg.wait_for_timeout(300); await pg.evaluate("settings.subject = 'D'; setCtx('practice'); app.wz = null; app.mode = 'read'; app.read.lvl = 'W4'")
            for js, a, soll, marks, why in FAELLE:
                await pg.evaluate(f"app.read.fb = null; app.read.tries = 0; app.read.r = {{hidden:true}}; app.read.item = {js}; render()")
                await pg.evaluate("t => { for(const c of t) wType(app.read.item, app.read.r, c); renderRead(); }", a); await pg.wait_for_timeout(250)
                top = "Math.round(document.querySelector('#stage .w-boxes, #stage .w-free').getBoundingClientRect().top)"
                vor = await pg.evaluate(top); await pg.evaluate("document.querySelector('#r-check').click()"); await pg.wait_for_timeout(250); nach = await pg.evaluate(top)
                r = await pg.evaluate("""(() => { const s = document.querySelector('.w-soll'); if(!s) return ['', '', '', true]; const q = s.getBoundingClientRect(), z = document.querySelector('#stage').getBoundingClientRect();
                  return [s.querySelector('b').textContent, [...s.querySelectorAll('mark')].map(x => x.textContent).join(''), s.querySelector('b + span')?.textContent || '', q.left >= z.left - 1 && q.right <= z.right + 1 && q.bottom <= z.bottom + 1]; })()""")
                ok = await pg.evaluate("app.read.fb?.ok")
                check(f'{w} px: „{a}“ gilt, Hinweis {soll or "keiner"}', ok and r == [soll, marks, why, True] and ('word' in js or abs(vor - nach) <= 2), (r, vor, nach))
            # Kinderansicht: mit Hinweis bleibt die Aufgabe stehen, ohne geht es von selbst weiter
            for a, bleibt in (('salat', True), ('Salat', False)):
                await pg.evaluate(f"app.round = {{key:null, res:[]}}; app.read.fb = null; app.read.tries = 0; app.read.r = {{}}; app.read.item = {W % 'Salat'}; render()")
                await pg.evaluate("t => { for(const c of t) wType(app.read.item, app.read.r, c); renderRead(); document.querySelector('#r-check').click(); }", a); await pg.wait_for_timeout(2300)
                v = await pg.evaluate("[fokusTask(), !!app.read.fb?.ok]"); check(f'{w} px Kinderansicht: „{a}“ {"wartet auf Weiter" if bleibt else "geht von selbst weiter"}', v == [True, bleibt], v)
            # Test: keine Hinweise
            await pg.evaluate(f"diagStart('W')"); await pg.wait_for_timeout(150); await pg.evaluate("document.querySelector('#d-start')?.click()"); await pg.wait_for_timeout(150)
            await pg.evaluate(f"app.diag.items = [{W % 'Salat'}]; app.diag.idx = 0; app.diag.resp = {{text:'salat'}}; renderDiag()"); v = await pg.evaluate("[app.mode, !!document.querySelector('.w-soll')]"); check('Test: kein Hinweis', v == ['diag', False], v)
            check(f'{w} px: keine Fehler', not errs, errs); await pg.close()
        print('ERR', ERR); await b.close()
    raise SystemExit(1 if ERR else 0)
asyncio.run(main())
