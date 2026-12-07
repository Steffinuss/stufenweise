"""Plus und Minus aufgeteilt (Backlog A, Stefan 19.11.2026).
Üben: sofort eine Zufallsaufgabe, keine eigene Eingabe, keine Darstellungs-Knöpfe unten; Darstellung kommt nacheinander
(bis 20 Zwanzigerfeld → Zahlenstrahl, ohne Zehner/Einer-Material (Stefan 07.12.2026), bis 100 Material → Hundertertafel → Zahlenstrahl,
bis 1000 Material → Zahlenstrahl), nach 8 auf Anhieb richtigen die nächste, nach 3 Fehlern in Folge zurück – der Wechsel kommt erst mit
der nächsten Runde (eine Darstellung je Runde); Lehrkraft kann oben wählen (mit PIN gesperrt).
Rechenhilfe (seit Backlog D in der Materialkiste): Plus/Minus wählbar, eigene Zahlen, Darstellung frei, keine Zufallsaufgabe;
nicht mehr in der Mathe-Leiste und nicht mehr als Kachel bei Mathe."""
import asyncio
from playwright.async_api import async_playwright
from common import URL, launch, FOKUS_AUS  # noqa: E402

# Arbeitspaket PS (07.12.2026): am Zahlenstrahl springt das Kind selbst, beim Material legt es mit Knöpfen dazu – erst dann zählt die Antwort
ACT = "(()=>{const t=task(); if(jumpOn(t)){ t.jp=[]; for(const [v,k] of lineParts(t.b)){ const u={h:100,z:10,e:1}[k]; for(let i=0;i<v/u;i++) t.jp.push((app.mode==='add'?1:-1)*u); } t.ask=null; } if(!document.querySelector('#guess')) t.done=true; renderWork(); })()"
SOLVE = "(()=>{" + ACT + "; const t=task(); const g=document.querySelector('#guess'); g.value=String(resultOf(app.mode,t.a,t.b)); t.tries=TRIES; checkGuess(); })()"


async def run(pg, n, tries=0):
    out = []
    for _ in range(n):
        out.append(await pg.evaluate("task().view"))
        await pg.evaluate(SOLVE.replace('TRIES', str(tries))); await pg.wait_for_timeout(20)
        await pg.click('#btn-random'); await pg.wait_for_timeout(30)
    return out


async def main():
    async with async_playwright() as p:
        b = await launch(p); errs = []
        pg = await b.new_page(viewport={'width': 1180, 'height': 820}); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.add_init_script(FOKUS_AUS); await pg.goto(URL); await pg.wait_for_timeout(400)
        await pg.evaluate("app.ctx='practice'; settings.subject='M'; app.range=20; app.mode='home'; render()")
        await pg.click('[data-mode="add"]'); await pg.wait_for_timeout(200)
        st = await pg.evaluate("[app.mode, !!app.calc, task().ready, task().view, !!document.querySelector('#in-a'), document.querySelectorAll('[data-view]').length, document.querySelectorAll('[data-pmv]').length, document.querySelector('#btn-random').textContent]")
        if st != ['add', False, True, 'field', False, 0, 4, 'Neue Aufgabe']: errs.append(f'Üben Start: {st}')   # Zwanzigerfeld › Zahlenstrahl › Gemischt › Im Kopf
        v = await run(pg, 17)   # Runde mit 10 Aufgaben: nach 8 richtigen ist der Wechsel vorgemerkt, er kommt mit Aufgabe 11
        # PS (07.12.2026): je Darstellung 5 richtige, Wechsel erst mit der nächsten Runde; nach dem Zahlenstrahl die Mischrunde (vor „im Kopf“)
        if v[:10] != ['field'] * 10 or v[10:15] != ['line'] * 5 or not set(v[15:]) <= {'field', 'line'} or await pg.evaluate("pmStage(pmMem())") != 'mix': errs.append(f'Reihenfolge bis 20: {v}')
        v = await run(pg, 3, tries=1)  # 3 Aufgaben nicht auf Anhieb → zurück
        if await pg.evaluate("pmStage(pmMem())") != 'line': errs.append(f'nach 3 Fehlern nicht zurück: {await pg.evaluate("pmStage(pmMem())")}')
        await pg.evaluate("(()=>{const M=pmMem(); M.v=0; M.next=null; pmSave(M); startRandom();})()")
        # bis 100: Material → Hundertertafel → Zahlenstrahl; bis 1000 ohne Tafel
        await pg.click('[data-range="100"]'); await pg.wait_for_timeout(150)
        if await pg.evaluate("pmViews().join()") != 'material,board,line,none': errs.append('Reihenfolge bis 100')
        await pg.click('[data-range="1000"]'); await pg.wait_for_timeout(150)
        if await pg.evaluate("pmViews().join()") != 'material,line,none': errs.append('Reihenfolge bis 1000')
        await pg.click('[data-range="20"]'); await pg.wait_for_timeout(150)
        # Lehrkraft wählt (ohne PIN erlaubt), mit PIN gesperrt
        await pg.click('[data-pmv="1"]'); await pg.wait_for_timeout(100)
        if await pg.evaluate("task().view") != 'line': errs.append('Lehrkraft-Wahl der Darstellung')
        await pg.evaluate("settings.pin='1234'; app.teacherUntil=0; render()")
        if not await pg.evaluate("document.querySelector('[data-pmv=\"0\"]').disabled"): errs.append('Darstellung mit PIN nicht gesperrt')
        await pg.evaluate("settings.pin=''; render()")
        # Rechenhilfe: nicht mehr in der Mathe-Leiste, sondern in der Materialkiste
        if await pg.locator('[data-calc]').count(): errs.append('Rechenhilfe noch in der Mathe-Leiste')
        await pg.evaluate("kisteGo('calc')"); await pg.wait_for_timeout(200)
        st = await pg.evaluate("[app.mode, !!app.calc, task().ready, !!document.querySelector('#in-a'), !!document.querySelector('[data-calcop]'), document.querySelector('#btn-random').hidden, document.querySelector('.rail [data-kiste=\"calc\"]').getAttribute('aria-pressed'), !!document.querySelector('.rail [data-mode=\"add\"]')]")
        if st != ['add', True, False, True, True, True, 'true', False]: errs.append(f'Rechenhilfe Start: {st}')
        await pg.fill('#in-a', '13'); await pg.fill('#in-b', '6'); await pg.click('[data-calcop="sub"]'); await pg.wait_for_timeout(150)
        await pg.click('#btn-commit'); await pg.wait_for_timeout(150)
        st = await pg.evaluate("[app.mode, task().a, task().b, document.querySelectorAll('[data-view]').length]")
        if st != ['sub', 13, 6, 3]: errs.append(f'Rechenhilfe eigene Aufgabe: {st}')
        await pg.click('[data-view="line"]'); await pg.wait_for_timeout(100)
        if await pg.evaluate("task().view") != 'line': errs.append('Rechenhilfe: Darstellung frei')
        # zurück zum Üben: neue Zufallsaufgabe, nicht die eigene
        await pg.click('[data-kiste-end]'); await pg.wait_for_timeout(150)
        await pg.evaluate("goHome()"); await pg.click('[data-mode="sub"]'); await pg.wait_for_timeout(200)
        st = await pg.evaluate("[app.mode, !!app.calc, task().ready, task().a === 13 && task().b === 6]")
        if st != ['sub', False, True, False]: errs.append(f'zurück zum Üben: {st}')
        # Zahlenstrahl: Das Ergebnis steht nicht als Zahl unter dem Landepunkt, solange es gesucht ist – auch nicht mit Lupe (Stefan 04.12.2026)
        await pg.evaluate("app.mode='add'; app.range=1000; render()"); await pg.wait_for_timeout(150)
        nums = "[...document.querySelectorAll('#stage .nl-svg text')].map(t=>t.textContent.trim())"
        for lz in ['null', '{L:988,H:998}', '{L:900,H:1000}']:
            await pg.evaluate(f"(()=>{{const t=task(); t.view='line'; t.a=818; t.b=176; t.check=null; t.reveal=false; renderWork(); }})()"); await pg.evaluate(ACT)
            await pg.evaluate(f"(()=>{{const t=task(); t.lz={lz}; renderWork();}})()"); await pg.wait_for_timeout(100)
            tx = await pg.evaluate(nums)
            if '994' in tx: errs.append(f'Zahlenstrahl {lz}: Ergebnis 994 ablesbar')
            if lz == 'null' and ('918' in tx or '988' in tx): errs.append(f'Zahlenstrahl: Zwischenstände sichtbar {tx}')
            if '?' not in tx: errs.append(f'Zahlenstrahl {lz}: kein „?“')
        await pg.evaluate("(()=>{const t=task(); t.check='ok'; t.lz={L:988,H:998}; renderWork();})()"); await pg.wait_for_timeout(100)
        if '994' not in await pg.evaluate(nums): errs.append('Zahlenstrahl: nach dem Lösen fehlt 994')
        # Mathe-Kacheln: keine Rechenhilfe mehr
        await pg.evaluate("app.mode='home'; app.wz={step:'area', subj:'M'}; render()")
        if await pg.locator('.wz-tile[data-wz-calc]').count(): errs.append('Kachel Rechenhilfe noch bei Mathe')
        await pg.close()
        # Handy
        pg = await b.new_page(viewport={'width': 390, 'height': 844}); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.add_init_script(FOKUS_AUS); await pg.goto(URL); await pg.wait_for_timeout(300)
        await pg.evaluate("app.ctx='practice'; settings.subject='M'; app.range=20; app.mode='add'; render()"); await pg.wait_for_timeout(200)
        if await pg.evaluate("document.documentElement.scrollWidth") > 392: errs.append('Handy: zu breit')
        print('ERR', errs); await b.close()
asyncio.run(main())
