"""Optimierungen vom 15.12.2026 (Stefan):
1. Wenige Übungen: Kacheln „Was möchtest du üben?“ stehen mittig.
2. „Alles sichtbar (Förderzone markiert)“: Förderzone auf den Kacheln markiert (★), bei „Nur die Förderzone“ nicht.
3. Montessori-Farben: was dazugelegt wurde, ist heller.
4. Kein Springen: Das Bild (#stage) bleibt an seinem Platz, wenn das Ergebnisfeld erscheint, ein Ergebnis eingetragen,
   geprüft oder eine Rückmeldung gezeigt wird – in allen Übungen mit Rechnung und in den Aufgaben-Übungen (Uhr, Größen, Tafel, Deutsch).
   Dass das Stellenwert-Bild mit mehr Material kleiner wird, ist gewollt (das passiert innerhalb von #stage).
5. Plus/Minus üben: im Kopf rechnen geht immer; nach einer falschen Antwort „Nutze das Material …“, die nächste Antwort zählt erst danach.
7. Auswahl: gleicher Rahmen (3 px), kein Fokusrahmen des Browsers nach dem Antippen.
8. Zeichen „lege“: eine Hand."""
import asyncio
from playwright.async_api import async_playwright
from common import URL, launch

SET = """(r, m, id, view) => { app.ctx='practice'; settings.subject='M'; settings.ten='any'; app.range=r; app.mode=m; render();
  const M = pmMem(); M.s = psList().findIndex(x => x[0] === id); M.v = pmStages().indexOf(view); M.next = null; M.nextStep = null; M.ok = 0; M.miss = 0; startRandom(); }"""
POS = "(()=>{const b=document.querySelector('#stage').getBoundingClientRect(); return [b.top, b.bottom]})()"
FILL = "(v=>{const g=document.querySelector('#guess'); g.value=String(v); g.dispatchEvent(new Event('input',{bubbles:true}))})"
CHECK = "document.querySelector('#c-check').click()"
RES = "resultOf(app.mode,task().a,task().b)"
USE = """(()=>{const t=task(); if(t.view==='line'){ t.jp=[]; for(const [v,k] of lineParts(t.b)){ const u={h:100,z:10,e:1}[k]; for(let i=0;i<v/u;i++) t.jp.push((app.mode==='add'?1:-1)*u); } t.ask=null; }
  else if(t.view==='board'){ t.bpath=[t.a, resultOf(app.mode,t.a,t.b)]; } else { const k = app.mode==='add' ? 'b' : 'z'; for(let i=0;i<t.b/10;i++) matGo(t, app.mode==='add'?10:-10); } renderWork(); })()"""
READ = "(lvl => { app.ctx='practice'; settings.subject = /^[LW]/.test(lvl) ? 'D' : 'M'; leaveMode(); Object.assign(app.read, {lvl, item:null, streak:0, miss:0}); app.mode='read'; render(); })"
R_WRONG = "(()=>{const R=app.read,it=R.item; if(it.type==='choice'){R.r.choice=(it.correct+1)%(it.options?.length||2); renderRead();} document.querySelector('#r-check')?.click();})()"
R_OK = "(()=>{const R=app.read; R.fb=null; readSolve(R); renderRead(); document.querySelector('#r-check')?.click();})()"


async def main():
    async with async_playwright() as p:
        b = await launch(p); errs = []

        def check(name, ok, info=''):
            print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
            if not ok: errs.append(name)

        # ---------- 4. Kein Springen (iPad quer und hoch) ----------
        for vw in [(1180, 820), (820, 1180)]:
            pg = await b.new_page(viewport={'width': vw[0], 'height': vw[1]}); pe = []; pg.on('pageerror', lambda e: pe.append(str(e)))
            await pg.goto(URL); await pg.wait_for_timeout(400)
            await pg.evaluate("settings.roundLen=0; saveSettings()")

            # Falsche Antworten immer „Ergebnis + 1“ …: feste Zahlen (1, 2, 3) waren manchmal zufällig richtig, dann gab es kein Feld mehr (D5, 22.12.2026)
            async def flow(name, steps):
                pos = []
                for js in steps:
                    if js: await pg.evaluate(js)
                    await pg.wait_for_timeout(120)
                    pos.append(await pg.evaluate(POS))
                d = max(max(abs(a[0] - pos[0][0]), abs(a[1] - pos[0][1])) for a in pos)
                check(f'{vw[0]}: {name} – Bild bleibt', d <= 1.5, f'{d:.1f} px')
            for m in ['add', 'sub']:
                for view in ['material', 'board', 'line']:
                    await pg.evaluate(f"({SET})(100,'{m}','2','{view}')")
                    await flow(f'{m} {view} richtig', [None, USE, f"{FILL}({RES})", CHECK])
                    await pg.evaluate(f"({SET})(100,'{m}','2','{view}')")
                    await flow(f'{m} {view} Kopf falsch', [None, f"{FILL}({RES} + 1); {CHECK}", f"{FILL}({RES} + 2); {CHECK}", USE, f"{FILL}({RES} + 3); {CHECK}", f"{FILL}({RES}); {CHECK}"])
            await pg.evaluate("app.ctx='practice'; settings.subject='M'; leaveMode(); app.mode='times'; render(); timesRandom()")
            await flow('Einmaleins richtig', [None, f"{FILL}(app.times.a*app.times.b)", CHECK])
            await pg.evaluate("timesRandom()")
            await flow('Einmaleins falsch', [None, f"{FILL}(app.times.a*app.times.b + 1); {CHECK}", f"{FILL}(app.times.a*app.times.b + 2); {CHECK}", f"{FILL}(app.times.a*app.times.b); {CHECK}"])
            await pg.evaluate("app.ctx='practice'; settings.subject='M'; leaveMode(); app.mode='number'; app.range=1000; render(); startRandom()")
            await flow('Zahlen zählen', [None, f"{FILL}(task().a + 1); {CHECK}", f"{FILL}(task().a); {CHECK}"])
            await pg.evaluate("app.ctx='practice'; settings.subject='M'; leaveMode(); app.mode='blitz'; render(); app.blitz.dur=0.3")
            await flow('Blitzblick', ["blitzStart()", "new Promise(r=>setTimeout(r,700))", f"{FILL}(app.blitz.n+3); blitzCheck()", f"{FILL}(app.blitz.n); blitzCheck()"])
            for lvl in ['U1', 'U4', 'G2', 'H1', 'H4', 'Z2', 'L2', 'L5', 'W1', 'W4']:
                await pg.evaluate(f"{READ}('{lvl}')")
                await flow(f'{lvl} ({await pg.evaluate("app.read.item.type")})', [None, R_WRONG, R_OK])
            check(f'{vw[0]}: keine Fehler auf der Seite', not pe, str(pe[:2]))
            await pg.close()

        pg = await b.new_page(viewport={'width': 1180, 'height': 820}); pe = []; pg.on('pageerror', lambda e: pe.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(400)
        await pg.evaluate("settings.roundLen=0; settings.colors='montessori'; saveSettings()")

        # ---------- 5. Kopfrechnen ----------
        await pg.evaluate(f"({SET})(100,'add','1','material')")
        await pg.evaluate("(()=>{const t=task(); t.a=40; t.b=60; setupRows(t); renderWork();})()")
        check('Material: Ergebnisfeld von Anfang an', await pg.locator('#guess').count() == 1)
        await pg.evaluate(f"{FILL}(100); {CHECK}")
        check('Material: richtig im Kopf', await pg.evaluate("task().check") == 'ok')
        await pg.evaluate("(()=>{const t=task(); t.a=40; t.b=60; setupRows(t); renderWork();})()")
        await pg.evaluate(f"{FILL}(90); {CHECK}")
        hint = await pg.evaluate("$('#hint').textContent")
        check('Material: falsch im Kopf → „Nutze das Material“', 'Nutze das Material: Lege 60 dazu.' in hint and await pg.evaluate("task().tries") == 1, hint)
        await pg.evaluate(f"{FILL}(100); {CHECK}")
        check('Material: zweite Antwort erst nach dem Legen', await pg.evaluate("[task().tries, task().check]") == [1, None])
        for _ in range(6): await pg.click('[data-pm="10"]')
        await pg.evaluate(f"{FILL}(100); {CHECK}")
        check('Material: nach dem Legen richtig', await pg.evaluate("[task().tries, task().check]") == [2, 'ok'])
        await pg.evaluate(f"({SET})(100,'sub','1','board')")
        await pg.evaluate("(()=>{const t=task(); t.a=70; t.b=30; setupRows(t); renderWork();})()")
        await pg.evaluate(f"{FILL}(30); {CHECK}")
        check('Hundertertafel: falsch → „Nutze die Hundertertafel“', 'Nutze die Hundertertafel: Gehe 30 zurück.' in await pg.evaluate("$('#hint').textContent"))
        await pg.evaluate("(()=>{const t=task(); t.bpath=[70,60,50,40]; renderWork();})()")
        await pg.evaluate(f"{FILL}(40); {CHECK}")
        check('Hundertertafel: nach den Schritten richtig', await pg.evaluate("task().check") == 'ok')
        await pg.evaluate("pmSetCalc(true); app.mode='add'; app.range=100; render()")
        await pg.evaluate("(()=>{const t=task(); t.draft=['40','60']; commitTask?.(); renderWork();})()")
        check('Rechenhilfe: Ergebnisfeld erst nach dem Zusammenlegen (wie bisher)', await pg.locator('#guess').count() == 0 and await pg.evaluate("[task().a, task().b, task().rows.length]") == [40, 60, 2])
        await pg.evaluate("pmSetCalc(false)")

        # ---------- 3. Montessori: dazugelegt heller ----------
        check('Montessori: dazugelegt heller', await pg.evaluate("fillOf('z','b') !== fillOf('z','a') && fillOf('z','a') === PLACE.z"))

        # ---------- 7. Auswahl ----------
        await pg.evaluate("setCtx('practice'); settings.lastMath='sub'; kisteGo('calc'); app.range=100; render()"); await pg.wait_for_timeout(300)
        await pg.fill('#in-a', '89'); await pg.fill('#in-b', '56'); await pg.click('#btn-commit'); await pg.wait_for_timeout(300)
        g = pg.locator('#stage g.pc')
        for i in [5, 6]: await g.nth(i).click(); await pg.wait_for_timeout(120)
        st = await pg.evaluate("(()=>{const a=document.activeElement, o=[...document.querySelectorAll('#stage .pc.sel .outline')].map(e=>getComputedStyle(e)); return [a.classList.contains('pc'), getComputedStyle(a).outlineStyle, o.length, o.map(c=>c.strokeWidth+' '+c.vectorEffect)]})()")
        check('Auswahl: kein Fokusrahmen nach dem Antippen', st[0] and st[1] == 'none', str(st))
        check('Auswahl: gleicher Rahmen, 3 px', st[2] == 2 and all(x == '3px non-scaling-stroke' for x in st[3]), str(st[3]))

        # ---------- 8. Zeichen „lege“ ----------
        check('Zeichen „lege“: Hand', 'a1.5 1.5 0 0 1 3 0' in await pg.evaluate("OP_GLYPH.lege"))

        # ---------- 1./2. Kacheln mittig, Förderzone markiert ----------
        await pg.evaluate("""(()=>{ leaveMode(); app.kiste=false; pmSetCalc(false); const p={id:'kA', name:'Kind A', created:Date.now()}; data.profiles.push(p); data.current='kA'; saveData();
            setCell('kA','M|10|I',{status:'nicht',quelle:'test'}); settings.guide='all'; saveSettings();
            app.ctx='practice'; app.mode='home'; app.wz={step:'area',subj:'M'}; render(); })()""")
        await pg.wait_for_timeout(300)
        z = await pg.evaluate("[...document.querySelectorAll('.wz-tile[data-zone]')].map(e=>e.dataset.wzMode + (e.dataset.wzLvl||''))")
        check('Alles sichtbar: Förderzone auf den Kacheln markiert', len(z) >= 1, str(z))
        await pg.evaluate("settings.guide='plus'; saveSettings(); render()"); await pg.wait_for_timeout(200)
        n, mid = await pg.evaluate("""(()=>{ const ts=[...document.querySelectorAll('.wz-tile')].map(e=>e.getBoundingClientRect()), body=document.querySelector('.wz-tiles').getBoundingClientRect();
            const l=Math.min(...ts.map(r=>r.left)), r=Math.max(...ts.map(r=>r.right)); return [ts.length, Math.abs((l - body.left) - (body.right - r))]; })()""")
        check('Wenige Kacheln stehen mittig', n < 7 and mid <= 2, f'{n} Kacheln, Abweichung {mid:.1f} px')
        check('Förderzone und Geschafftes: markiert', await pg.locator('.wz-tile[data-zone]').count() >= 1)
        await pg.evaluate("settings.guide='zone'; saveSettings(); render()"); await pg.wait_for_timeout(200)
        check('Nur die Förderzone: keine Markierung nötig', await pg.locator('.wz-tile[data-zone]').count() == 0)
        check('keine Fehler auf der Seite', not pe, str(pe[:2]))
        await b.close()
        print('Fehler:', errs if errs else 'keine')


asyncio.run(main())
