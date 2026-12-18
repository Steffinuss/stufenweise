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
    chk(f'{tag}: ohne Vergrößern keine Übersicht', await pg.locator('#nl-svg [data-zsov]').count() == 0)
    await pg.evaluate("document.querySelector('[data-zsz=in]').click()"); await pg.wait_for_timeout(250)
    chk(f'{tag}: vergrößert mit Übersicht', await pg.locator('#nl-svg [data-zsov]').count() == 1)
    r = await pg.evaluate("(()=>{const r=document.querySelector('#nl-svg [data-zsov]').getBoundingClientRect();return {x:r.left,y:r.top,width:r.width,height:r.height}})()")
    await pg.mouse.click(r['x'] + 10 + (r['width'] - 20) * 0.8, r['y'] + r['height'] / 2); await pg.wait_for_timeout(250)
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


async def finger(p):
    """iPad: zwei Finger zoomen, danach ein Finger verschiebt nur (Stefan 18.12.: „scrollen mit einem Finger zoomte weiter“)."""
    b = await launch(p)
    ctx = await b.new_context(viewport={'width': 1180, 'height': 820}, is_mobile=True, has_touch=True,
                              user_agent='Mozilla/5.0 (iPad; CPU OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1')
    pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.add_init_script(FOKUS_AUS)
    await pg.goto(URL); await pg.wait_for_timeout(600)
    await pg.evaluate("setCtx('class'); app.mode='nline'; app.nl.range=100; render()"); await pg.wait_for_timeout(400)
    # Finger als Pointer-Events nachgestellt (wie Safari sie schickt): zwei Finger auseinander, Finger 2 hebt ab, Finger 1 zieht weiter
    w1, w2 = await pg.evaluate("""async () => {
      const svg = document.querySelector('#nl-svg'), r = svg.getBoundingClientRect(), cx = r.left + r.width/2, cy = r.top + r.height*0.45;
      const ev = (t, id, x) => svg.dispatchEvent(new PointerEvent(t, {pointerId:id, pointerType:'touch', clientX:x, clientY:cy, bubbles:true, isPrimary:id===1}));
      const wait = ms => new Promise(f => setTimeout(f, ms));
      ev('pointerdown', 1, cx - 60); ev('pointerdown', 2, cx + 60);
      for(let k = 1; k <= 8; k++){ ev('pointermove', 1, cx - 60 - 25*k); ev('pointermove', 2, cx + 60 + 25*k); await wait(20); }
      ev('pointerup', 2, cx + 260); await wait(50);
      const a = {...app.nl.win};
      for(let k = 1; k <= 8; k++){ ev('pointermove', 1, cx - 260 + 30*k); await wait(20); }
      ev('pointerup', 1, cx - 20); await wait(100);
      return [a, {...app.nl.win}];
    }""")
    chk('iPad: zwei Finger vergrößern', w1 and w1['H'] - w1['L'] < 50, str(w1))
    chk('iPad: ein Finger danach verschiebt nur (Breite bleibt)', w2 and abs((w2['H'] - w2['L']) - (w1['H'] - w1['L'])) <= 1 and w2['L'] < w1['L'], f'{w1} → {w2}')
    chk('iPad: Geste setzt keinen Startpunkt', await pg.evaluate("app.nl.start") is None)
    chk('iPad: keine Fehler', not errs, '; '.join(errs[:3]))
    await b.close()


async def main():
    async with async_playwright() as p:
        await durchgang(p, False)
        await durchgang(p, True)
        await finger(p)
    print(f'{sum(RES)}/{len(RES)} ok')
    print('ERR', [] if all(RES) else ['siehe oben'])

asyncio.run(main())
