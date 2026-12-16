"""Stefan 24.11.: Test „mit Material“ (Rechnen R1–R7), Plus/Minus und Einmaleins beim Üben bis „im Kopf“,
Geld im Test auch ziehen (14.12.: Beobachtung „mehr Teile als nötig“), Runden-Punkte bei „Mengen legen und abzählen“."""
import asyncio
from playwright.async_api import async_playwright
from common import URL, launch

def check(ok, msg):
    if not ok: raise AssertionError(msg)
    print('ok', msg)

async def main():
    async with async_playwright() as p:
        b = await launch(p); ctx = await b.new_context(viewport={'width':1180, 'height':820})
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)
        # Test: ohne Material falsch, mit Material richtig → teilweise, mat erreicht
        for key in ['R|R1', 'R|R5', 'R|R7']:
            await pg.evaluate(f"diagStart('M'); const d=app.diag; d.started=true; d.key='{key}'; d.items=itemsFor('{key}').map(g=>g()); d.idx=0; d.answers=[]; d.resp=null; d.gen=(function*(){{}})(); renderDiag()")
            if key != 'R|R1': await pg.evaluate(f"app.diag.res['R|R4'] = 'erreicht'")   # Material-Nachtest nur an der Grenze (T1): Stufe darunter erreicht (R1 immer; R4 wäre dort ein Widerspruch → Nachprüfung, TR2)
            await pg.evaluate("diagAnswer(true)"); await pg.evaluate("diagAnswer(true)")
            check(await pg.evaluate("!!app.diag.items[app.diag.idx].mat"), f'{key}: danach Aufgaben mit Material')
            for k in range(3):
                it = await pg.evaluate("app.diag.done || !app.diag.items[app.diag.idx]?.mat ? null : app.diag.items[app.diag.idx]")
                if not it: break
                if it['type'] == 'build':
                    t = it['target']; await pg.evaluate(f"app.diag.resp={{mat:[{t//10},{t%10}]}}; diagAnswer(false)")
                else:
                    await pg.evaluate(f"document.querySelector('#stage .dg-in').value='{it['fields'][0]}'; diagAnswer(false)")
            c = await pg.evaluate(f"matrixOf('guest')['{key}']")
            check(c['status'] == 'teilweise' and c.get('mat') == 'erreicht', f'{key}: „mit Material erreicht“')
        await pg.evaluate("delete data.matrix.guest")   # R5 von oben (teilweise) wäre ein Widerspruch zu R4 → Nachprüfung (TR2)
        await pg.evaluate("diagStart('M'); const d=app.diag; d.started=true; d.key='R|R4'; d.items=itemsFor('R|R4').map(g=>g()); d.idx=0; d.answers=[]; d.resp=null; d.gen=(function*(){})(); renderDiag()")
        await pg.evaluate("diagAnswer(true)"); await pg.evaluate("diagAnswer(true)")
        check(await pg.evaluate("matrixOf('guest')['R|R4']?.status === 'nicht' && !matrixOf('guest')['R|R4']?.mat"), 'R|R4 ohne erreichtes R3: kein Material-Nachtest (T1)')
        # Lege-Aufgabe „Tausche so, dass …“ im Test: Tauschen wie beim Üben – Teile antippen, dann Tausch-Knopf (Stefan 04.12.2026)
        await pg.evaluate("diagStart('M'); const d=app.diag; d.started=true; d.key='S|S2'; d.items=[{type:'build', start:[4,3], allowTrade:true, prompt:'Hier liegt 43. Tausche so, dass es 13 Einer sind.', exact:[3,13], label:'43 mit 13 Einern'}]; d.idx=0; d.answers=[]; d.resp=null; renderDiag()")
        check(await pg.evaluate("document.querySelector('[data-bld=\"trade\"]').disabled && !document.querySelector('[data-bld=\"down\"]')"), 'Lege-Aufgabe: ein Tausch-Knopf, erst nach dem Antippen aktiv')
        await pg.click('#stage [data-bsel="z1"]'); await pg.wait_for_timeout(100)
        check('1 Zehner gegen 10 Einer' in await pg.evaluate("document.querySelector('[data-bld=\"trade\"]').getAttribute('aria-label')"), 'Lege-Aufgabe: Zehner antippen → „1 Zehner gegen 10 Einer“')
        await pg.click('[data-bld="trade"]'); await pg.wait_for_timeout(100)
        check(await pg.evaluate("JSON.stringify([app.diag.resp.mat, app.diag.resp.trades, app.diag.resp.bsel.size])") == '[[3,13],1,0]', 'Lege-Aufgabe: getauscht, Auswahl leer')
        for i in range(10): await pg.click(f'#stage [data-bsel="e{i}"]')
        await pg.click('[data-bld="trade"]'); await pg.wait_for_timeout(100)
        check(await pg.evaluate("JSON.stringify(app.diag.resp.mat)") == '[4,3]', 'Lege-Aufgabe: 10 Einer antippen → zurück zu 1 Zehner')
        await pg.evaluate("settings.exchangeMode='buttons'; app.diag.resp=null; renderDiag()")
        check(await pg.evaluate("!document.querySelector('[data-bsel]') && document.querySelectorAll('.dg-build-trade .tool.trade svg').length === 4"), 'Lege-Aufgabe mit Tausch-Knöpfen: zwei Knöpfe mit Bild')
        await pg.click('[data-bld="down"]'); await pg.wait_for_timeout(100)
        check(await pg.evaluate("JSON.stringify(app.diag.resp.mat)") == '[3,13]', 'Lege-Aufgabe mit Tausch-Knöpfen: 1 Zehner → 10 Einer')
        await pg.evaluate("settings.exchangeMode='select'; app.diag = null; goHome()")
        # Geld im Test ziehen
        await pg.evaluate("diagStart('M'); app.diag.started=true; app.diag.key='M|20|I'; app.diag.items=[{type:'money', target:1300, denoms:[1000,500,200,100], prompt:'Lege 13 €.', label:'13 € legen'}]; app.diag.idx=0; app.diag.resp=null; renderDiag()")
        bb = await pg.locator('[data-dgden="1000"]').bounding_box(); tb = await pg.locator('#stage .mtable').bounding_box()
        await pg.mouse.move(bb['x'] + 20, bb['y'] + 20); await pg.mouse.down()
        for i in range(8): await pg.mouse.move(bb['x'] + 20, bb['y'] - i*25)
        await pg.mouse.move(tb['x'] + tb['width']/2, tb['y'] + tb['height']/2); await pg.mouse.up(); await pg.wait_for_timeout(200)
        check(await pg.evaluate("app.diag.resp.items.join()") == '1000', 'Test: Geldschein ziehen legt ihn hin')
        # Stefan 16.12.2026: Antippen eines gelegten Teils legt nichts zurück (Kinder tippen beim Nachzählen); Wegziehen schon
        await pg.wait_for_timeout(450)   # nach dem Ziehen werden Klicks 400 ms lang verschluckt
        await pg.click('#stage [data-dgden="200"]'); await pg.wait_for_timeout(100)
        await pg.click('#stage [data-dgrm="1000"]'); await pg.wait_for_timeout(150)
        check(await pg.evaluate("app.diag.resp.items.join()") == '1000,200', 'Test: Antippen eines gelegten Scheins legt ihn nicht zurück')
        rb = await pg.locator('#stage [data-dgrm="1000"]').bounding_box(); tb = await pg.locator('#stage .mtable').bounding_box()
        await pg.mouse.move(rb['x'] + 20, rb['y'] + 20); await pg.mouse.down()
        for i in range(8): await pg.mouse.move(rb['x'] + 20, rb['y'] + 20 + i*25)
        await pg.mouse.move(rb['x'] + 20, tb['y'] + tb['height'] + 120); await pg.mouse.up(); await pg.wait_for_timeout(200)
        check(await pg.evaluate("app.diag.resp.items.join()") == '200', 'Test: Wegziehen legt den Schein zurück')
        await pg.wait_for_timeout(450); await pg.click('#stage [data-dgundo]'); await pg.wait_for_timeout(100)
        check(await pg.evaluate("app.diag.resp.items.length") == 0, 'Test: „zurück“ legt das letzte Teil zurück')
        await pg.evaluate("app.diag = null; goHome()")
        # Üben: dasselbe
        await pg.evaluate("setCtx('practice'); app.mode='money'; app.money.sub='pay'; app.money.range=20; moneyNew(); render()"); await pg.wait_for_timeout(200)
        for c in ('1000', '200'): await pg.click(f'#stage [data-den="{c}"]'); await pg.wait_for_timeout(100)
        await pg.click('#mtab [data-mi]'); await pg.wait_for_timeout(150)
        check(await pg.evaluate("app.money.items.length") == 2, 'Geld üben: Antippen eines gelegten Teils legt es nicht zurück')
        gb = await pg.locator('#mtab [data-mi]').first.bounding_box(); tab = await pg.locator('#mtab').bounding_box()
        await pg.mouse.move(gb['x'] + gb['width']/2, gb['y'] + gb['height']/2); await pg.mouse.down()
        for i in range(8): await pg.mouse.move(gb['x'] + gb['width']/2, gb['y'] + gb['height']/2 + i*30)
        await pg.mouse.move(gb['x'] + gb['width']/2, tab['y'] + tab['height'] + 60); await pg.mouse.up(); await pg.wait_for_timeout(200)
        check(await pg.evaluate("app.money.items.length") == 1, 'Geld üben: Wegziehen legt zurück')
        await pg.evaluate("goHome()")
        await pg.evaluate("diagStart('M'); app.diag.started=true; app.diag.key='M|20|I'; app.diag.items=[{type:'money', target:1300, denoms:[1000,500,200,100], prompt:'Lege 13 €.', label:'13 € legen'}]; app.diag.idx=0; app.diag.resp={items:[1000]}; renderDiag()")
        # Stefan 14.12.2026: richtig, aber nur 100er/10er/1er und mehr Teile als nötig → Beobachtung (Wertung bleibt)
        ob = await pg.evaluate("""() => { const it = {type:'money', target:1900, denoms:[1000,500,200,100]}, ev = items => evalItem(it, {items}, []);
          return [ev([1000, ...Array(9).fill(100)]), ev([1000, 500, 200, 200]), ev([1000, 500, 100, 100, 100, 100]), ev([1000, ...Array(8).fill(100)])]; }""")
        check(ob[0]['ok'] and any('mehr Teile als nötig (10 statt 4' in o for o in ob[0]['obs']), f'Geld: 10 € + 9 × 1 € richtig, Beobachtung „mehr Teile als nötig“ {ob[0]}')
        check(ob[1]['ok'] and not ob[1]['obs'], 'Geld: 10 + 5 + 2 + 2 ohne Beobachtung')
        check(ob[2]['ok'] and not any('mehr Teile' in o for o in ob[2]['obs']), 'Geld: mit 5 €-Schein keine Beobachtung (nicht nur 100er/10er/1er)')
        check(not ob[3]['ok'] and not any('mehr Teile' in o for o in ob[3]['obs']), 'Geld: falscher Betrag ohne diese Beobachtung')
        rg = await pg.evaluate("""() => { const id = newId('p-'); data.profiles.push({id, name:'Kind A', created:1, updated:1}); for(const k of ['M|10|I','M|10|II','M|10|III']) setCell(id, k, {status:'erreicht', quelle:'test'});
          setCell(id, 'M|20|I', {status:'erreicht', quelle:'test', items:[{label:'19 € legen', ok:true, obs:['mehr Teile als nötig (10 statt 4, nur 100er, 10er und 1er)']}]}); setCell(id, 'M|20|II', {status:'nicht', quelle:'test'});
          const r = zoneReport(id, 'M'); data.profiles = data.profiles.filter(p => p.id !== id); return [r.geld, r.ileb.lernstand, r.ileb.massnahmen]; }""")
        check(rg[0] == ['19 € legen: 10 statt 4 Teile'] and 'nur 100er, 10er und 1er' in rg[1] and 'wenigen Scheinen' in rg[2], f'Geld-Beobachtung im Lernstand und ILEB {rg}')
        await pg.evaluate("app.diag = null; goHome()")
        # Plus/Minus: letzte Darstellung „im Kopf“
        await pg.evaluate("app.ctx='practice'; settings.subject='M'; app.range=20; app.mode='add'; app.calc=false; pmMem().v = pmStages().length - 1; app.tasks.add = blankTask(); render()")
        await pg.evaluate("document.querySelector('#btn-random')?.click()"); await pg.wait_for_timeout(200)
        check(await pg.evaluate("task().view === 'none' && !!document.querySelector('#stage .pm-none') && !!document.querySelector('#guess')"), 'Plus/Minus: Stufe „Im Kopf“ ohne Bild')
        # Einmaleins: nach 8 richtigen im Kopf
        await pg.evaluate("app.mode='times'; timesRandom()")
        for i in range(8):
            await pg.evaluate("const t=app.times; document.querySelector('#guess').value=String(t.a*t.b); timesCheck(); timesRandom()")
        check(await pg.evaluate("tmKopf() && !!document.querySelector('#stage .pm-none')"), 'Einmaleins: nach 8 richtigen im Kopf')
        await pg.evaluate("document.querySelector('#t-pic').click()")
        check(await pg.evaluate("!document.querySelector('#stage .pm-none')"), 'Einmaleins: „Bild zeigen“ zeigt das Punktebild')
        # Runden-Punkte bei der Zählaufgabe
        await pg.evaluate("app.mode='number'; app.range=10; render()"); await pg.wait_for_timeout(200)
        if await pg.evaluate("!task().ready"): await pg.evaluate("document.querySelector('#btn-random')?.click()")
        await pg.wait_for_timeout(200)
        check(await pg.evaluate("countOn(task()) && roundOn() && /Aufgabe \\d+ von/.test(document.querySelector('#fokus-bar').innerText)"), 'Zählaufgabe: „Aufgabe … von …“ oben')
        print('ERR', errs)
        await b.close()

asyncio.run(main())
