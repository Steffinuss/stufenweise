"""Plus und Minus in Schritten (Arbeitspaket PS, Stefan 07.12.2026).
- Schritte nach Stellenwerten (bis 20, 100, 1000), erst ohne, dann mit Übergang; jede Aufgabe passt zu ihrem Schritt.
- Leiter je Schritt: Darstellungen mit Bild → Mischrunde → im Kopf (Stefan 15:49: Mischrunde vor „im Kopf“), je 5 richtige; dann der nächste Schritt.
  Erreichter Schritt und Stufe bleiben im Profil (p.ladder).
- Zahlenstrahl: Das Kind springt selbst (Knöpfe ±100/±10/±1), Zwischenstand bei mehreren Stellen selbst eintragen, zu weit → Hinweis.
  Im Kopf rechnen geht immer; nach einer falschen Antwort zählt die nächste erst nach den Sprüngen (Stefan 15.12.2026).
- Material: nur die erste Zahl liegt; Knöpfe legen dazu bzw. nehmen weg; fehlt ein Teil → Tausch-Hinweis."""
import asyncio
from playwright.async_api import async_playwright
from common import URL, launch, FOKUS_AUS  # noqa: E402

GEN = """(()=>{ const bad = [];
  for(const r of [20, 100, 1000]) for(const st of PS_STEPS[r]) for(const m of ['add', 'sub']) for(let i = 0; i < 150; i++){
    const p = psPair(m, r, st[0]); if(!p){ bad.push(`${r} ${st[0]} ${m}: keine Aufgabe`); break; }
    const [a, b] = p, res = m === 'add' ? a + b : a - b, tr = transitions(m, a, b), id = st[0];
    if(res < 1 || res > r) bad.push(`${r} ${id} ${a} ${m} ${b}`);
    if(id.endsWith('m') && !(tr.ten || tr.hundred)) bad.push(`${r} ${id} ohne Übergang: ${a} ${m} ${b}`);
    if(id.endsWith('o') && (r === 1000 ? tr.ten || tr.hundred : tr.ten)) bad.push(`${r} ${id} mit Übergang: ${a} ${m} ${b}`);
    if(r === 100 && id === '1' && (a % 10 || b % 10)) bad.push(`100 1: ${a} ${m} ${b}`);
    if(r === 100 && id === '2' && (b % 10 || !(a % 10))) bad.push(`100 2: ${a} ${m} ${b}`);
    if(r === 1000 && id === '2' && b % 100) bad.push(`1000 2: ${a} ${m} ${b}`);
    if(r === 1000 && id[0] === '5' && (b % 10 || b < 100)) bad.push(`1000 5: ${a} ${m} ${b}`);
  }
  return bad.slice(0, 8); })()"""

SET = """(r, m, id, view) => { app.ctx='practice'; settings.subject='M'; settings.ten='any'; app.range=r; app.mode=m; render();
  const M = pmMem(); M.s = psList().findIndex(x => x[0] === id); M.v = pmStages().indexOf(view); M.next = null; M.nextStep = null; M.ok = 0; M.miss = 0; startRandom(); }"""
ACT = "(()=>{const t=task(); if(jumpOn(t)){ t.jp=[]; for(const [v,k] of lineParts(t.b)){ const u={h:100,z:10,e:1}[k]; for(let i=0;i<v/u;i++) t.jp.push((app.mode==='add'?1:-1)*u); } t.ask=null; } if(t.view==='material') t.done=true; if(t.view==='board') t.bpath=[t.a, resultOf(app.mode,t.a,t.b)]; renderWork(); })()"
SOLVE = "(()=>{" + ACT + "; const t=task(); const g=document.querySelector('#guess'); g.value=String(resultOf(app.mode,t.a,t.b)); t.tries=0; checkGuess(); })()"


async def main():
    async with async_playwright() as p:
        b = await launch(p); errs = []
        pg = await b.new_page(viewport={'width': 1180, 'height': 820}); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.add_init_script(FOKUS_AUS); await pg.goto(URL); await pg.wait_for_timeout(400)
        await pg.evaluate("settings.roundLen = 0; saveSettings()")   # ohne Runden: Wechsel sofort
        bad = await pg.evaluate(GEN)
        if bad: errs.append(f'Aufgaben passen nicht zum Schritt: {bad}')
        # Schritte je Zehnerübergang
        st = await pg.evaluate("[psList(100,'without').map(x=>x[0]).join(), psList(100,'with').map(x=>x[0]).join(), psList(1000,'any').length, psList(20,'any').map(x=>x[0]).join()]")
        if st != ['1,2,3o,4o', '3m,4m', 10, '1,2o,3m']: errs.append(f'Schritt-Listen: {st}')
        # Leiter: Material → Tafel → Strahl → Gemischt → Kopf → nächster Schritt
        await pg.evaluate(f"({SET})(100, 'add', '1', 'material')")
        seen = []
        for _ in range(26):
            seen.append(await pg.evaluate("pmStage(pmMem()) + ':' + psList()[pmMem().s][0]"))
            await pg.evaluate(SOLVE); await pg.evaluate("startRandom()")
        want = ['material:1'] * 5 + ['board:1'] * 5 + ['line:1'] * 5 + ['mix:1'] * 5 + ['none:1'] * 5 + ['material:2']
        if seen != want: errs.append(f'Leiter bis 100: {seen}')
        if await pg.evaluate("pmStages().join()") != 'material,board,line,mix,none': errs.append('Stufen bis 100')
        # Mischrunde nimmt nur Darstellungen mit Bild
        await pg.evaluate(f"({SET})(100, 'add', '2', 'mix')")
        vs = set()
        for _ in range(30):
            vs.add(await pg.evaluate("task().view")); await pg.evaluate("startRandom()")
        if not vs <= {'material', 'board', 'line'} or len(vs) < 2: errs.append(f'Mischrunde: {vs}')
        # Schritt bleibt im Profil
        await pg.evaluate("(()=>{ const p = {id:'kps', name:'Ps', created:Date.now()}; data.profiles.push(p); data.current='kps'; app.pmMem={}; saveData(); })()")
        await pg.evaluate(f"({SET})(1000, 'sub', '5o', 'line')")
        await pg.evaluate("pmSave(pmMem())")
        lad = await pg.evaluate("curProfile().ladder['sub|1000']")
        if lad != {'view': 'line', 'step': '5o'}: errs.append(f'Profil: {lad}')
        await pg.evaluate("app.pmMem={}")
        if await pg.evaluate("[pmStage(pmMem()), psList()[pmMem().s][0]]") != ['line', '5o']: errs.append('Profil wird nicht gelesen')
        # Zahlenstrahl: selbst springen, Zwischenstand, zu weit, Antwort erst nach den Sprüngen
        await pg.evaluate("(()=>{const t=task(); Object.assign(t,{a:567,b:240}); setupRows(t); render();})()")
        if await pg.locator('[data-pj]').count() != 3: errs.append('Zahlenstrahl bis 1000: drei Sprung-Knöpfe')
        if await pg.evaluate("document.querySelectorAll('#stage .nl-svg path[stroke-linecap]').length") != 0: errs.append('Zahlenstrahl: Pfeile schon da')
        # Stefan 15.12.2026: im Kopf rechnen geht immer; nach einer falschen Antwort erst den Zahlenstrahl nutzen
        await pg.evaluate("(()=>{const g=$('#guess'); g.value='337'; checkGuess();})()")
        if await pg.evaluate("[task().tries || 0, !!task().useMat, task().check]") != [1, True, None] or 'Nutze den Zahlenstrahl' not in await pg.evaluate("$('#hint').textContent"): errs.append('falsche Kopf-Antwort: Hinweis „Nutze den Zahlenstrahl“')
        await pg.evaluate("(()=>{const g=$('#guess'); g.value='327'; checkGuess();})()")
        if await pg.evaluate("[task().tries, task().check]") != [1, None] or 'Nutze den Zahlenstrahl' not in await pg.evaluate("$('#hint').textContent"): errs.append('nach falscher Kopf-Antwort: Antwort erst nach den Sprüngen')
        await pg.click('[data-pj="-100"]'); await pg.click('[data-pj="-100"]')
        if await pg.evaluate("task().ask") != 367 or not await pg.locator('#pj-in').count(): errs.append('Zwischenstand wird nicht gefragt')
        if not await pg.evaluate("$('[data-pj=\"-10\"]').disabled"): errs.append('Knöpfe während der Frage nicht gesperrt')
        await pg.fill('#pj-in', '467'); await pg.click('#c-pjok')
        if await pg.evaluate("task().ask") != 367: errs.append('falscher Zwischenstand angenommen')
        await pg.fill('#pj-in', '367'); await pg.click('#c-pjok')
        if await pg.evaluate("[task().ask, task().marks.join()]") != [None, '367']: errs.append('Zwischenstand nicht übernommen')
        for _ in range(5): await pg.click('[data-pj="-10"]')
        if 'zu weit' not in await pg.evaluate("$('#hint').textContent"): errs.append('zu weit: kein Hinweis')
        await pg.click('#c-pjundo')
        if not await pg.evaluate("jumpState(task()).done"): errs.append('Sprünge nicht fertig')
        await pg.evaluate("(()=>{const e=$('#guess'); e.value='327'; e.dispatchEvent(new Event('input',{bubbles:true})); checkGuess();})()")
        if await pg.evaluate("task().check") != 'ok': errs.append('Ergebnis am Zahlenstrahl')
        # Material: dazulegen, wegnehmen, Tausch-Hinweis
        await pg.evaluate(f"({SET})(100, 'add', '4m', 'material')")
        await pg.evaluate("(()=>{const t=task(); Object.assign(t,{a:47,b:35}); setupRows(t); render();})()")
        if await pg.evaluate("[task().rows.length, valueOf(task().rows[0]), !!$('#c-join')]") != [1, 47, False]: errs.append('Material: nur die erste Zahl')
        for k in ['10', '10', '10', '1', '1', '1', '1']: await pg.click(f'[data-pm="{k}"]')
        await pg.click('[data-pm="10"]')
        if 'zu viel' not in await pg.evaluate("$('#hint').textContent"): errs.append('Material: zu viel ohne Hinweis')
        await pg.click('[data-pm="1"]')
        if await pg.evaluate("[task().done, valueOf(task().rows[0])]") != [True, 82]: errs.append(f'Material dazulegen: {await pg.evaluate("[task().done, valueOf(task().rows[0])]")}')
        await pg.evaluate(f"({SET})(1000, 'sub', '3m', 'material')")
        await pg.evaluate("(()=>{const t=task(); Object.assign(t,{a:612,b:30}); setupRows(t); render();})()")
        await pg.click('[data-pm="-10"]'); await pg.click('[data-pm="-10"]')
        if 'Tausche zuerst 1 Hunderter' not in await pg.evaluate("$('#hint').textContent"): errs.append('Material: kein Tausch-Hinweis')
        if await pg.evaluate("removedSum(task())") != 10: errs.append('Material wegnehmen')
        # Hundertertafel-Knöpfe in den Farben der Stellenwerte
        await pg.evaluate(f"({SET})(100, 'sub', '2', 'board')")
        if await pg.locator('.pj-btns [data-tbj]').count() != 2: errs.append('Hundertertafel: farbige Knöpfe')
        # Lehrkraft wählt den Schritt
        await pg.evaluate(f"({SET})(100, 'add', '1', 'line')")
        await pg.select_option('[data-pms]', '4o')   # Wert = Kennung des Schritts (ME 15.12.2026: Lehrkraft sieht alle Schritte)
        if await pg.evaluate("[psList()[pmMem().s][0], pmStage(pmMem())]") != ['4o', 'material']: errs.append('Schritt wählen')
        # Blätter (PS5): „Schrittweise rechnen“ und „Rechenstrich“ – jeder Kasten hat seine Lösung, die Teilschritte stimmen
        bad = await pg.evaluate("""(()=>{ const bad = [];
          for(const zr of [20, 100, 1000]) for(const op of ['+', '−']) for(const pk of ['schritt', 'strich']) for(const st of [1, 2, 3]) for(let i = 0; i < 12; i++){
            Object.assign(app.sheet, {paket: pk, pstufe: st, ue: 'egal', pschritt: 'alle'});
            const r = pkTask(op, zr), d = new DOMParser().parseFromString(r.body, 'text/html'), f = d.querySelector('[data-fill]');
            const nb = d.querySelectorAll('.ab-box').length, fv = f.dataset.fill.split('|');
            if(nb !== fv.length) bad.push(`${zr} ${op} ${pk} ${st}: ${nb} Kästen, ${fv.length} Lösungen`);
            const steps = String(r.a).split(', ').map(x => x.match(/^(\\d+) [+−] (\\d+) = (\\d+)$/));
            if(steps.length < 2 || steps.some(m => !m || (op === '+' ? +m[1] + +m[2] : +m[1] - +m[2]) !== +m[3])) bad.push(`${zr} ${op} ${pk}: Schritte ${r.a}`);
          }
          app.sheet.paket = 'einzeln'; app.sheet.pschritt = '2';
          for(let i = 0; i < 20; i++){ const [a, b] = sheetPair('+', 100); if(b % 10 || !(a % 10)) bad.push(`Schritt 2 auf dem Blatt: ${a} + ${b}`); }
          app.sheet.pschritt = 'alle';
          return bad.slice(0, 6); })()""")
        if bad: errs.append(f'Blätter: {bad}')
        # Heft (PS6): Seiten eines Plus-Kapitels laufen durch die Schritte
        hs = await pg.evaluate("[0, .3, .6, .75, .95].map(p => { const o = heftStufe({topic:'M:plus', zr:100, ue:'ohne'}, p); return (o.pschritt || '-') + (o.paket ? '/' + o.paket : ''); })")
        if hs != ['1', '2', '3o', '4o/schritt', '4o']: errs.append(f'Heft-Schritte: {hs}')
        print('ERR', errs); await b.close()
asyncio.run(main())
