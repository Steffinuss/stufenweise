"""Zahlenstrahl hüpft beim Vergrößern nicht (Stefan 22.12.2026, 18:46): Lage und Breite bleiben in Unterricht, Materialkiste und beim Üben gleich,
   der Überblick passt in den frei gehaltenen Platz."""
import asyncio
from playwright.async_api import async_playwright
from common import URL, launch, FOKUS_AUS  # noqa: E402
ERR = []
def check(n, ok, x=''):
    print('ok ' if ok else 'ERR', f'[{n}]', x)
    if not ok: ERR.append(n)
LAGE = """(() => { const s = document.querySelector('#nl-svg, #stage .nl-svg'), m = s.getScreenCTM(), y = s.id ? ZS.y : jumpOn(task()) ? 190 : 180, p = new DOMPoint(50, y).matrixTransform(m), q = new DOMPoint(950, y).matrixTransform(m); return [p.x, p.y, q.x].map(Math.round); })()"""
INNEN = """(() => { const s = document.querySelector('#nl-svg, #stage .nl-svg'), v = s.viewBox.baseVal; return [...s.querySelectorAll('text, rect, circle')].filter(e => !e.closest('defs')).every(e => { const b = e.getBBox(); return b.y + b.height <= v.y + v.height + 1; }); })()"""
def ueb(mode, a, b, r): return f"settings.subject='M'; setCtx('practice'); app.wz=null; app.mode='{mode}'; app.range={r}; render(); Object.assign(task(), {{a:{a}, b:{b}, ready:true, view:'line', find:false, jp:[], marks:[], ask:null, lz:null}}); renderWork()"
def tafel(r, start, jumps): return f"setCtx('class'); app.mode='nline'; app.nl={{range:{r}, start:{start}, jumps:{jumps}, hide:false, empty:false, shown:false, win:null}}; render()"
FAELLE = [('Unterricht leer', tafel(100, 'null', '[]'), 'zsz'), ('Unterricht mit Sprüngen', tafel(100, 43, '[10,10,1,1]'), 'zsz'), ('Unterricht, Ziel nah am Start', tafel(100, 43, '[1,1]'), 'zsz'), ('Unterricht bis 1000', tafel(1000, 340, '[100,10]'), 'zsz'),
          ('Materialkiste', tafel(20, 5, '[2]').replace("'class'", "'kiste'"), 'zsz'), ('Plus', ueb('add', 43, 25, 100), 'nlz'), ('Plus nah', ueb('add', 43, 4, 100), 'nlz'), ('Minus', ueb('sub', 72, 30, 100), 'nlz'), ('Zahl', ueb('number', 47, 0, 100), 'nlz'), ('Plus bis 1000', ueb('add', 340, 200, 1000), 'nlz')]
async def main():
    async with async_playwright() as p:
        b = await launch(p)
        for w, h in ((1200, 760), (1148, 802), (390, 844)):
            pg = await b.new_page(viewport={'width': w, 'height': h}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.add_init_script(FOKUS_AUS); await pg.goto(URL); await pg.wait_for_timeout(300)
            for n, js, z in FAELLE:
                await pg.evaluate(js); await pg.wait_for_timeout(200); await pg.evaluate(f"document.querySelector('[data-{z}=all]:not([disabled])')?.click()"); await pg.wait_for_timeout(120)
                lagen = [await pg.evaluate(LAGE)]; innen = await pg.evaluate(INNEN)
                for _ in range(3): await pg.evaluate(f"document.querySelector('[data-{z}=in]:not([disabled])')?.click()"); await pg.wait_for_timeout(120); lagen.append(await pg.evaluate(LAGE)); innen = innen and await pg.evaluate(INNEN)
                ov = await pg.evaluate("!!document.querySelector('[data-ov], [data-zsov]')")
                check(f'{w} px {n}: bleibt stehen, Überblick da', ov and innen and all(max(abs(x - y) for x, y in zip(l, lagen[0])) <= 1 for l in lagen), (lagen[0], lagen[-1], ov, innen))
            check(f'{w} px: keine Fehler', not errs, errs); await pg.close()
        print('ERR', ERR); await b.close()
    raise SystemExit(1 if ERR else 0)
asyncio.run(main())
