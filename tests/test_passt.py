"""Jede Testaufgabe passt auf kleinere iPads (0.24.0).
Safari auf einem 10,2-Zoll-iPad lässt etwa 1080 × 740 Pixel frei. Vorher lagen dort bei
46 Aufgaben Antworten unsichtbar unter dem Rand (z. B. Zehnerpartner: Auswahl ganz weg).
Jetzt verkleinert itFit() die Aufgabe; nur sehr lange Lesetexte (L9) dürfen scrollen und
zeigen dann „Weiter unten“. Am Handy (390 × 664) darf mehr scrollen, aber nie ohne Hinweis."""
import asyncio
from playwright.async_api import async_playwright
from common import URL, launch  # noqa: E402

LIST = r"""(()=>{const pools=[]; const add=(ax,o)=>{for(const k in o) if(Array.isArray(o[k])) o[k].forEach((g,i)=>pools.push(ax+'|'+k+'#'+i));};
add('S',STELL);add('L',READ);add('W',WRITE);add('U',CLOCK);add('G',G_ITEMS);add('H',H_ITEMS);add('R',R_ITEMS);add('Z',Z_ITEMS);
for(const l of ['I','II','III','IV','V']) for(const zr of [10,20,100,1000]) MATH[l](zr).forEach((g,i)=>pools.push('M|'+zr+'|'+l+'#'+i));
return pools.filter(p=>!/^[LW]\|[LW]X/.test(p));})()"""
GET = r"""(id)=>{const [key,gi]=id.split('#'); const [ax,a,b]=key.split('|'); const arr= ax==='M'?MATH[b](+a): ({S:STELL,L:READ,W:WRITE,U:CLOCK,G:G_ITEMS,H:H_ITEMS,R:R_ITEMS,Z:Z_ITEMS})[ax][a];
 const d=app.diag; d.key=key; d.items=[arr[+gi]()]; d.idx=0; d.resp=null; d.answers=[]; renderDiag();
 const w=document.querySelector('#stage .it-wrap'); const st=document.querySelector('#stage').getBoundingClientRect();
 const btns=[...document.querySelectorAll('#stage [data-dgc], #stage .dg-in, #stage [data-hb]')].filter(e=>e.getBoundingClientRect().bottom>st.bottom+2).length;
 const vis=e=>{const b=e.getBoundingClientRect(); return b.width>0&&b.height>0&&!e.closest('[hidden]');};
 const bands=[...document.querySelectorAll('#prompt .dg-prompt:not(.dg-lead), #stage .dg-ask')].filter(vis);
 const bar=document.querySelector('#equation .dg-bar'), pr=document.querySelector('#prompt .dg-prompt');
 const gap= bar&&pr&&vis(pr) ? Math.round(pr.getBoundingClientRect().top-bar.getBoundingClientRect().bottom) : 99;
 return {more: !!w?.classList.contains('it-more'), hidden: btns, bands: bands.length, empty: bands.filter(e=>!e.textContent.trim()).length, gap};}"""

NP_HIT = r"""(()=>{const f=document.querySelector('#stage .dg-in'); if(!f) return ''; f.focus(); npPlace();
 const np=document.querySelector('#numpad'); if(!np||np.hidden) return ''; const a=np.getBoundingClientRect();
 const hit=[...document.querySelectorAll('#stage .dg-t svg, #stage .dg-in, #stage [data-dgc]')].filter(e=>{const b=e.getBoundingClientRect(); return b.width>0 && b.right>a.left+1 && b.left<a.right-1 && b.bottom>a.top+1 && b.top<a.bottom-1;});
 return [...new Set(hit.map(e=>e.getAttribute('class')||e.tagName))].join(',');})()"""

async def main():
    async with async_playwright() as p:
        b = await launch(p); errs = []
        for vw, vh in [(1080, 740), (810, 1010), (390, 664)]:
            pg = await b.new_page(viewport={'width': vw, 'height': vh}); pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(URL); await pg.wait_for_timeout(400)
            ids = await pg.evaluate(LIST); cur = None; bad = []
            for id_ in ids:
                subj = {'L': 'L', 'W': 'W'}.get(id_[0], 'M2')
                if subj != cur:
                    await pg.evaluate("app.diag=null"); await pg.evaluate(f"diagStart('{subj}', false)"); await pg.wait_for_timeout(120)
                    await pg.click('#d-start'); await pg.wait_for_timeout(80); cur = subj
                for rep in range(3):
                    r = await pg.evaluate(GET, id_)
                    if r['more'] and not id_.startswith(('L|L9', 'L|L12')) and vw > 560: bad.append(f'{id_} scrollt')  # Handy: Scrollen mit Hinweis erlaubt
                    if r['hidden'] and not r['more']: bad.append(f'{id_}: {r["hidden"]} Antwortknöpfe unsichtbar')
                    # Auftrag deutlich (Stefan 10.12.2026, ohne Fläche seit 11.12.): genau eine große Auftrags-/Fragezeile je Aufgabe, nie leer, nicht am Fortschrittsbalken klebend
                    if r['bands'] != 1: bad.append(f'{id_}: {r["bands"]} Auftrags-Bänder')
                    if r['empty']: bad.append(f'{id_}: leeres Band')
                    if r['gap'] < 14: bad.append(f'{id_}: Auftrag {r["gap"]} px unter dem Kopf')
            print(vw, vh, len(ids), 'Aufgaben, Probleme:', sorted(set(bad))[:8])
            errs += sorted(set(bad)); await pg.close()
        # Schwebende Zifferntastatur (iPad quer) verdeckt kein Bild und kein Feld (Stefan 10.12.2026: Schrauben unter der Tastatur)
        for vw, vh in [(1080, 810), (1080, 740), (1180, 820)]:
            pg = await b.new_page(viewport={'width': vw, 'height': vh}); pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(URL); await pg.wait_for_timeout(400); await pg.evaluate("settings.numpad='on'; saveSettings()")
            ids = [i for i in await pg.evaluate(LIST) if i[0] in 'MRSZGHU']; bad = []
            await pg.evaluate("diagStart('M2', false)"); await pg.wait_for_timeout(120); await pg.click('#d-start'); await pg.wait_for_timeout(80)
            for id_ in ids:
                for rep in range(2):
                    await pg.evaluate(GET, id_)
                    r = await pg.evaluate(NP_HIT)
                    if r: bad.append(f'{id_}: {r} unter der Tastatur')
            print(vw, vh, 'Tastatur:', len(ids), 'Aufgaben, Probleme:', sorted(set(bad))[:8])
            errs += sorted(set(bad)); await pg.close()
        # Waage: Die Ware liegt sichtbar drauf (Stefan 10.12.2026: „Wie schwer sind die Tomaten?“ ohne Tomaten)
        pg = await b.new_page(); await pg.goto(URL); await pg.wait_for_timeout(300)
        leer = await pg.evaluate("SCALE_GOODS.filter(it=>[100,500,950].some(g=>!/<(circle|ellipse|path)[^>]*\\/>/.test(scaleGoods(it,g)) || !scaleSvg(g,it).includes(scaleGoods(it,g))))")
        print('Waage ohne Ware:', leer); errs += [f'Waage ohne {x}' for x in leer]; await pg.close()
        print('ERR', errs[:8]); await b.close()
asyncio.run(main())
