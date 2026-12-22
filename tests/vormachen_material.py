"""Vormachen in den Material-Übungen (F2 Teil 2, Stefans OK 22.12.2026, 19:18).
- Zahlen, Plus/Minus (jede Darstellung), Schriftlich, Einmaleins, Geld, Blitzblick: Eine Hand löst die erste Aufgabe jeder Art mit den echten Knöpfen.
- Beim Vormachen wird nichts gewertet: kein Protokoll, keine Runde, keine Leiter. Danach „Jetzt du“ mit einer neuen, unberührten Aufgabe.
- Einmal je Kind und Art; Überspringen, Wechsel der Übung und die Einstellung „aus“ beenden bzw. verhindern es; nichts verschiebt sich."""
import asyncio
from playwright.async_api import async_playwright
from common import URL, launch  # noqa: E402

FAST = "(()=>{const o=window.setTimeout; window.setTimeout=(f,ms,...a)=>o(f,(ms||0)/12,...a);})()"
SET = """([m, r, view, x]) => { mdStop(); MD.seen.clear(); app.ctx='practice'; settings.subject='M'; settings.ten='any'; leaveMode(); roundNew(); app.mode=m; app.range=r; app.activeZone=null;
  if(view){ render(); const M=pmMem(); M.v=pmStages().indexOf(view); M.next=null; if(M.v<0) return 'fehlt'; }
  if(m==='written'){ app.written.op=x; app.written.range=r; wrRandom(); } else if(m==='money'){ app.money.sub=x; app.money.range=r>20?20:r; moneyNew(); } else if(m==='times') timesRandom(); else if(m==='blitz'){ app.blitz.phase='idle'; app.blitz.range=r; render(); } else startRandom();
  return mdArt() }"""
OKJS = """(() => { const m=app.mode, t=task(), g=document.querySelector('#guess')?.value;
  if(m==='number') return g===String(t.a); if(m==='add'||m==='sub') return g===String(resultOf(m,t.a,t.b)) && pmUsed(t);
  if(m==='written') return app.written.done; if(m==='times') return g===String(app.times.a*app.times.b); if(m==='money') return moneySum()===app.money.target; return g===String(app.blitz.n); })()"""
KID = "(()=>{const id='k1';data.profiles.push({id,name:'Kind A',sym:'Stern',world:'HS',guide:'all',created:1});data.current=id;settings.vormachen='on';saveData();render()})()"
NLOG = "JSON.stringify([(data.log[data.current]||[]).length, app.round.res.length, data.profiles[0].ladder||0, pmMem.length])"


async def main():
    async with async_playwright() as p:
        b = await launch(p); errs = []; bad = []
        pg = await b.new_page(viewport={'width': 1148, 'height': 802})
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        await pg.goto(URL); await pg.wait_for_timeout(600); await pg.evaluate(KID); await pg.evaluate(FAST)
        views = await pg.evaluate("""(()=>{const o=[]; app.ctx='practice'; settings.subject='M'; for(const m of ['add','sub']) for(const r of [10,20,100,1000]){ app.mode=m; app.range=r; for(const v of pmViews()) if(v!=='none') o.push([m,r,v,'']); } return o})()""")
        faelle = [['number', r, '', ''] for r in (6, 10, 20, 100, 1000)] + views + [['written', r, '', o] for r in (100, 1000) for o in ('add', 'sub')] + [['times', 100, '', ''], ['money', 20, '', 'pay'], ['money', 20, '', 'change'], ['blitz', 10, '', '']]
        n = 0
        for f in faelle:
            for i in range(2):
                art = await pg.evaluate(SET, f)
                if not art:
                    bad.append(f'{f}: keine Art'); break
                try:
                    await pg.wait_for_selector('.md-lay', timeout=1500)
                except Exception:
                    bad.append(f'{f}: startet nicht'); break
                vor = await pg.evaluate(NLOG)
                try:
                    await pg.wait_for_selector('.md-end', timeout=20000)
                except Exception:
                    bad.append(f"{f}: endet nicht ({await pg.evaluate('JSON.stringify([task().a,task().b,MD.run])')})"); break
                if not await pg.evaluate(OKJS): bad.append(f"{f}: falsch gelöst {await pg.evaluate('JSON.stringify([task().a,task().b,document.querySelector(`#guess`)?.value])')}")
                if await pg.evaluate(NLOG) != vor: bad.append(f'{f}: wurde gewertet')
                await pg.click('.md-try'); await pg.wait_for_timeout(40)
                if await pg.evaluate("!!document.querySelector('.md-lay') || !mdFresh() || !mdArt()"): bad.append(f'{f}: nach „Jetzt du“ keine frische Aufgabe')
                n += 1
        # Knopf, Überspringen, Wechsel, Einstellung, Springen
        await pg.evaluate(SET, ['add', 20, 'line', '']); await pg.wait_for_selector('.md-skip'); await pg.click('.md-skip'); await pg.wait_for_timeout(60)
        assert await pg.evaluate("!MD.run && !!document.querySelector('.md-go')"), 'Überspringen'
        POS = "JSON.stringify(['#stage','#equation','#prompt'].map(q=>{const r=document.querySelector(q).getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(Math.round)}))"
        a = await pg.evaluate(POS); await pg.click('.md-go'); await pg.wait_for_selector('.md-lay'); assert a == await pg.evaluate(POS), 'Bild verschiebt sich beim Vormachen'
        box = await pg.evaluate("(()=>{const r=document.querySelector('#stage').getBoundingClientRect();return document.elementFromPoint(r.x+r.width/2,r.y+r.height/2).className})()"); assert 'md-lay' in str(box), box
        await pg.evaluate("leaveMode(); app.mode='number'; startRandom()"); await pg.wait_for_timeout(200)
        assert await pg.evaluate("!MD.run || MD.mode==='number'"), 'Wechsel beendet das Vormachen nicht'
        await pg.evaluate("mdStop(); settings.vormachen='off'"); await pg.evaluate(SET, ['sub', 20, 'line', '']); await pg.wait_for_timeout(200)
        assert await pg.evaluate("!document.querySelector('.md-lay') && !document.querySelector('.md-go')"), 'Einstellung aus'
        await pg.evaluate("settings.vormachen='on'; app.kiste=true"); await pg.evaluate("render()"); assert await pg.evaluate("!mdIn()"), 'Materialkiste'
        assert not bad, '\n'.join(bad); assert not errs, errs[:5]
        print(f'ok: {n} Aufgaben in {len(faelle)} Arten vorgemacht, nichts gewertet, Überspringen/Wechsel/Einstellung geprüft'); await b.close()

asyncio.run(main())
