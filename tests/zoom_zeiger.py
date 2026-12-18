"""Zeiger und Finger treffen auch mit CSS-zoom (Stefan 18.12.2026: iMac/Firefox und Smartboard – Antippen im Zahlenstrahl
und gezogene Wortkarten lagen neben dem Zeiger). Unterricht auf großem Bildschirm (zoom 1,25 auf body, 0,9 auf html).
Zweiter Durchgang ahmt Firefox nach: getScreenCTM ohne zoom. Dazu: Übersicht an der Tafel, wenn vergrößert."""
import asyncio
from common import URL, launch, FOKUS_AUS
from playwright.async_api import async_playwright

RES = []
def chk(name, cond, info=''):
    RES.append(cond); print(('ok ' if cond else 'FEHLER ') + f' [{name}] {info}')

FIREFOX = """(()=>{const P=SVGGraphicsElement.prototype,o=P.getScreenCTM;P.getScreenCTM=function(){const m=o.call(this);if(!m)return m;
let z=1;for(let e=this;e&&e.nodeType===1;e=e.parentElement)z*=parseFloat(getComputedStyle(e).zoom)||1;
return new DOMMatrix([m.a/z,m.b/z,m.c/z,m.d/z,m.e/z,m.f/z]);};})()"""


async def durchgang(p, ff):
    tag = 'Firefox-Art' if ff else 'Chrome'
    b = await launch(p)
    pg = await b.new_page(viewport={'width': 1900, 'height': 980})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.add_init_script(FOKUS_AUS)
    if ff: await pg.add_init_script(FIREFOX)
    await pg.goto(URL); await pg.wait_for_timeout(600)
    await pg.evaluate("setCtx('class'); app.mode='nline'; app.nl.range=100; render()"); await pg.wait_for_timeout(500)
    chk(f'{tag}: Unterricht vergrößert', await pg.evaluate("getComputedStyle(document.body).zoom") == '1.25')
    for lab in ['10', '50', '90']:
        x, y = await pg.evaluate(f"(()=>{{const t=[...document.querySelectorAll('#nl-svg text')].find(x=>x.textContent.trim()==='{lab}');const r=t.getBoundingClientRect();return [r.left+r.width/2,r.top]}})()")
        await pg.evaluate("app.nl.start=null; app.nl.jumps=[]; renderNline()"); await pg.wait_for_timeout(150)
        await pg.mouse.click(x, y - 60); await pg.wait_for_timeout(250)
        st = await pg.evaluate("app.nl.start")
        chk(f'{tag}: Klick auf {lab} setzt {lab}', st == int(lab), str(st))
    # Übersicht erscheint erst beim Vergrößern
    chk(f'{tag}: ohne Vergrößern keine Übersicht', await pg.locator('.zs-ov').count() == 0)
    await pg.evaluate("document.querySelector('[data-zsz=in]').click()"); await pg.wait_for_timeout(250)
    chk(f'{tag}: vergrößert mit Übersicht', await pg.locator('.zs-ov').count() == 1)
    r = await pg.locator('.zs-ov').bounding_box()
    await pg.mouse.move(r['x'] + r['width'] * 0.8, r['y'] + r['height'] / 2); await pg.mouse.down(); await pg.mouse.up(); await pg.wait_for_timeout(250)
    w = await pg.evaluate("app.nl.win")
    chk(f'{tag}: Antippen der Übersicht verschiebt den Ausschnitt', w and w['L'] < 80 < w['H'], str(w))
    # Wortkarte ziehen: Kopie bleibt unter dem Zeiger
    await pg.evaluate("setCtx('class'); app.mode='tsatz'; render()"); await pg.wait_for_timeout(400)
    c = await pg.evaluate("(()=>{const r=document.querySelector('[data-sdw]').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
    await pg.mouse.move(c[0], c[1]); await pg.mouse.down(); await pg.mouse.move(c[0] + 120, c[1] - 90, steps=8); await pg.wait_for_timeout(150)
    g = await pg.evaluate("(()=>{const r=document.querySelector('.bz-ghost').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
    await pg.mouse.up()
    chk(f'{tag}: gezogene Karte unter dem Zeiger', abs(g[0] - c[0] - 120) < 4 and abs(g[1] - c[1] + 90) < 4, f'{g} statt {[c[0] + 120, c[1] - 90]}')
    chk(f'{tag}: keine Fehler', not errs, '; '.join(errs[:3]))
    await b.close()


async def main():
    async with async_playwright() as p:
        await durchgang(p, False)
        await durchgang(p, True)
    print(f'{sum(RES)}/{len(RES)} ok')

asyncio.run(main())
