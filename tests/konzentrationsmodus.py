"""Konzentrationsmodus (Backlog H, Stefan 24.11.2026) und Punkte aus dem Usability-Review:
- Standard an: beim Üben keine Leiste, keine Einstellleiste, kein Name/Menü; oben Fortschritt, Pause, Zahnrad
- Startseite: keine Leiste, kurzer Satz; Bereich über die Kacheln
- „Weiter“ erst nach Lösung oder zwei Fehlversuchen (Plus, Geld, Einmaleins, Lesen); Pause → Startseite
- Zahnrad mit PIN: alles sichtbar bis zur Pause
- Geld: Auswahl Betrag legen/Wechselgeld als Kacheln; Wechselgeld: ein Satz, Rechnung erst nach dem Lösen, Tipp erst nach Fehlversuch
- Zahlen mit Material: Zählaufgabe, Zahl erst nach dem Zählen
- Rundenende: „Runde vorbei“ statt „Geschafft!“, wenn nichts gelöst wurde
- Einstellung „aus“: alles wie vorher"""
import asyncio
from common import URL, launch  # noqa: E402
from playwright.async_api import async_playwright

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

KID = """() => { const id = newId('p-'); data.profiles.push({id, name:'Mia', created:1, updated:1, world:'HS'}); data.current = id; saveData(); }"""
VIS = """sel => { const e = document.querySelector(sel); if(!e) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).display !== 'none'; }"""

async def main():
    async with async_playwright() as p:
        br = await launch(p); pg = await br.new_page(viewport={'width': 1180, 'height': 820}, has_touch=True)
        pg.on('pageerror', lambda e: (ERR.append('pageerror'), print('ERR [pageerror]', e)))
        await pg.goto(URL); await pg.wait_for_timeout(400)
        await pg.evaluate(KID); await pg.evaluate("location.reload()"); await pg.wait_for_timeout(700)
        check('Standard an', await pg.evaluate("settings.fokus") == 'on')
        await pg.click("[data-ctx='practice']"); await pg.wait_for_timeout(300)
        if await pg.locator('[data-home-pick]').count(): await pg.locator('[data-home-pick]').first.click(); await pg.wait_for_timeout(300)
        check('Startseite ohne Leiste', not await pg.evaluate(VIS, '.rail'))
        check('Startseite: kurzer Satz', 'Lehrkraft' not in await pg.evaluate("$('#stage').innerText"))
        check('Startseite: Menü bleibt', await pg.evaluate(VIS, '#btn-more'))

        # Plus über die Kacheln
        await pg.click('[data-home-subj="M"]'); await pg.wait_for_timeout(300)
        await pg.click('[data-wz-mode="add"]'); await pg.wait_for_timeout(500)
        check('Plus: Aufgabe läuft', await pg.evaluate("task().ready"))
        check('Plus: Leiste, Einstellleiste, Menü weg', not any([await pg.evaluate(VIS, s) for s in ['.rail', '.toolbar', '#btn-more', '#btn-profile']]))
        bar = await pg.evaluate("$('#fokus-bar').innerText")
        check('Plus: Fortschritt und Pause', 'Aufgabe 1 von 10' in bar and 'Pause' in bar and 'Weiter' not in bar, bar.replace('\n', ' | '))
        # Material zusammenlegen, dann zweimal falsch
        await pg.evaluate("task().view !== 'material' || !$('#c-join') || $('#c-join').click()"); await pg.wait_for_timeout(300)
        # Arbeitspaket PS: Material dazulegen bzw. am Zahlenstrahl selbst springen (seit 15.12.2026 ist das Ergebnisfeld immer da; Fehlversuche zählen nach dem Legen)
        await pg.evaluate("(()=>{const t=task(); if(jumpOn(t)){ t.jp=[]; for(const [v,k] of lineParts(t.b)){ const u={h:100,z:10,e:1}[k]; for(let i=0;i<v/u;i++) t.jp.push((app.mode==='add'?1:-1)*u); } t.ask=null; } if(t.view==='material') t.done=true; if(t.view==='board') t.bpath=[t.a, resultOf(app.mode,t.a,t.b)]; renderWork(); })()"); await pg.wait_for_timeout(200)
        res = await pg.evaluate("resultOf(app.mode, task().a, task().b)")
        for i in (1, 2):
            await pg.evaluate("v=>{const e=document.querySelector('#guess'); e.focus(); e.value=v; e.dispatchEvent(new Event('input',{bubbles:true}))}", str(res + i)); await pg.click('#c-check'); await pg.wait_for_timeout(200)
            bar = await pg.evaluate("$('#fokus-bar').innerText")
            check(f'Plus: nach {i} Fehlversuch(en) Weiter {"da" if i == 2 else "noch nicht"}', ('Weiter' in bar) == (i == 2), bar.replace('\n', ' | '))
        await pg.evaluate("v=>{const e=document.querySelector('#guess'); e.focus(); e.value=v; e.dispatchEvent(new Event('input',{bubbles:true}))}", str(res)); await pg.click('#c-check'); await pg.wait_for_timeout(300)
        # Stefan 07.12.2026: gelöst → kein „Weiter“ neben „Pause“, die nächste Aufgabe kommt nach 1,5 s von selbst
        check('Plus: gelöst, kein Weiter-Knopf', await pg.locator('#fk-next').count() == 0)
        a0 = await pg.evaluate("[task().a, task().b]")
        await pg.wait_for_timeout(1800)
        check('Plus: nächste Aufgabe kommt von selbst, Runde zählt', await pg.evaluate("[task().a, task().b]") != a0 and 'Aufgabe 2 von 10' in await pg.evaluate("$('#fokus-bar').innerText"))
        # Stefan 14.12.2026: nur beim schriftlichen Rechnen (Plus und Minus) wartet die App auf „Weiter“
        man = await pg.evaluate("(() => { const m = app.mode, o = app.written.op, r = []; for (const [mo, op] of [['written','add'], ['written','sub'], ['add','add'], ['money','add']]) { app.mode = mo; app.written.op = op; r.push(fkManual()); } app.mode = m; app.written.op = o; return r; })()")
        check('Weiter von Hand nur beim schriftlichen Rechnen', man == [True, True, False, False], str(man))
        check('Plus: oben steht, was geübt wird', 'Plus bis' in await pg.evaluate("$('#fokus-bar').innerText"))

        # Zahnrad: alles sichtbar bis zur Pause
        await pg.click('#fk-teacher'); await pg.wait_for_timeout(300)
        if await pg.locator('#dlg-pin[open]').count(): await pg.keyboard.press('Escape')
        check('Zahnrad ohne PIN: alles sichtbar', await pg.evaluate(VIS, '.toolbar') and await pg.evaluate(VIS, '.rail'))
        # Stefan 07.12.2026: „Kinderansicht“ schaltet ohne Pause zurück
        check('Knopf „Kinderansicht“ sichtbar', await pg.evaluate(VIS, '#btn-kidview'))
        await pg.click('#btn-kidview'); await pg.wait_for_timeout(300)
        check('Kinderansicht: wieder Konzentrationsmodus, Aufgabe bleibt', await pg.evaluate("document.body.classList.contains('fokus') && app.mode === 'add' && !app.fokusAus") and not await pg.evaluate(VIS, '#btn-kidview'))
        # Zahlen bis 20: Zählen im Zwanzigerfeld, ohne Zehner/Einer, Platz für die Zahl bleibt (kein Springen)
        await pg.evaluate("applyOffer({mode:'number', range:20, view:'material'})"); await pg.wait_for_timeout(400)
        h0 = await pg.evaluate("document.querySelector('#stage svg').getBoundingClientRect().height")
        check('Zählen bis 20 im Zwanzigerfeld', await pg.evaluate("!!document.querySelector('#stage .nf-wrap') && !document.querySelector('#stage .pc') && countOn(task())") and 'Zwanzigerfeld' in await pg.evaluate("$('#fokus-bar').innerText"))
        await pg.evaluate("(()=>{const g=$('#guess'); g.value=String(task().a); g.dispatchEvent(new Event('input')); $('#c-check').click()})()"); await pg.wait_for_timeout(200)
        h1 = await pg.evaluate("document.querySelector('#stage svg').getBoundingClientRect().height")
        check('Zählen: Bild springt nach der Antwort nicht', abs(h1 - h0) <= 0.03*h0, f'{h0:.0f} → {h1:.0f}')
        await pg.evaluate("app.tasks.number = blankTask(); app.range = 100; goHome()"); await pg.wait_for_timeout(300)
        check('nach Pause wieder Konzentrationsmodus', await pg.evaluate("app.fokusAus") is False)

        # Geld: Wechselgeld
        await pg.click('[data-home-subj="M"]'); await pg.wait_for_timeout(300)
        await pg.click('[data-wz-mode="money"]'); await pg.wait_for_timeout(400)
        check('Geld: Kacheln Betrag legen/Wechselgeld', await pg.locator('[data-fk-money]').count() == 2)
        await pg.click('[data-fk-money="change"]'); await pg.wait_for_timeout(400)
        eq = await pg.evaluate("$('#equation').textContent")
        check('Wechselgeld: Auftrag statt Rechnung', eq == 'Lege das Wechselgeld.' and '−' not in eq, eq)
        check('Wechselgeld: kein zweiter Satz, kein Tipp', await pg.evaluate("$('#prompt').textContent") == '' and await pg.evaluate("$('#hint').textContent") == '')
        check('Wechselgeld: Feld heißt „Wechselgeld“', 'Lege hier hin' not in await pg.evaluate("$('#stage').innerHTML"))
        check('Wechselgeld: Weiter versteckt', await pg.evaluate("$('#m-next').hidden") and await pg.locator('#fk-next').count() == 0)
        tgt = await pg.evaluate("app.money.target")
        # einmal falsch: zu wenig (nichts geht nicht, also kleinste Münze, wenn sie nicht passt)
        await pg.evaluate("""t => { const m = app.money, d = moneyDenoms().filter(c => c !== t).sort((a, b) => a - b)[0]; m.items = [{id:1, c:d, x:300, y:150}]; m.check = null; renderMoney(); }""", tgt)
        await pg.click('#m-check'); await pg.wait_for_timeout(200)
        await pg.click('#m-clear'); await pg.wait_for_timeout(200)
        check('Wechselgeld: Tipp nach Fehlversuch', 'Tipp' in await pg.evaluate("$('#hint').textContent"))
        await pg.evaluate("""t => { const m = app.money; m.items = greedy(t, moneyDenoms()).map((c, i) => ({id:10 + i, c, x:200 + 60*i, y:150})); m.check = null; renderMoney(); }""", tgt)
        await pg.click('#m-check'); await pg.wait_for_timeout(300)
        eq = await pg.evaluate("$('#equation').textContent")
        check('Wechselgeld: Rechnung nach dem Lösen', '−' in eq and '=' in eq, eq)
        check('Wechselgeld: Weiter heißt „Weiter“', await pg.evaluate("!$('#m-next').hidden && $('#m-next').textContent.includes('Weiter')"))

        # Rundenende ohne Lösung
        await pg.evaluate("app.round = {key: roundKey(), res: Array(10).fill('skip')}; roundEnd()"); await pg.wait_for_timeout(300)
        check('Rundenende: „Runde vorbei“', await pg.evaluate("document.querySelector('.round-card h2')?.textContent") == 'Runde vorbei')
        await pg.click('[data-round="pause"]'); await pg.wait_for_timeout(300)
        check('Rundenende: Pause → Startseite', await pg.evaluate("app.mode") == 'home')

        # Einmaleins: „Nächste Aufgabe“ erst nach Lösung/Fehlversuchen
        await pg.click('[data-home-subj="M"]'); await pg.wait_for_timeout(300)
        await pg.click('[data-wz-mode="times"]'); await pg.wait_for_timeout(400)
        check('Einmaleins: Überspringen versteckt', await pg.evaluate("$('#t-next')?.hidden") is True)
        await pg.evaluate("goHome()"); await pg.wait_for_timeout(200)

        # Zahlen: Zählaufgabe
        await pg.click('[data-home-subj="M"]'); await pg.wait_for_timeout(300)
        await pg.click('[data-wz-mode="number"]'); await pg.wait_for_timeout(400)
        check('Zahlen: Zählaufgabe, Zahl verdeckt', await pg.evaluate("!!$('#equation #guess') && !showDigits() && ($('#words').hidden || $('#words').style.visibility === 'hidden')"))   # Platz bleibt frei (07.12.2026)
        a = await pg.evaluate("task().a")
        await pg.evaluate("v=>{const e=document.querySelector('#guess'); e.focus(); e.value=v; e.dispatchEvent(new Event('input',{bubbles:true}))}", str(a)); await pg.click('#c-check'); await pg.wait_for_timeout(300)
        check('Zahlen: gezählt, Zahl steht da', await pg.evaluate("task().check") == 'ok' and str(a) in await pg.evaluate("$('#equation').textContent"))
        check('Zahlen: Protokoll „count“', await pg.evaluate("data.log[data.current].at(-1).mode") == 'count')
        check('Zahlen: keine Darstellungswahl', not await pg.evaluate(VIS, '#controls .views'))

        # Lesen: Weiter erst nach zwei Fehlversuchen
        await pg.evaluate("goHome()"); await pg.wait_for_timeout(200)
        await pg.click('[data-home-subj="D"]'); await pg.wait_for_timeout(300)
        await pg.locator('[data-wz-lvl="L4"]').first.click(); await pg.wait_for_timeout(500)
        check('Lesen: Konzentrationsmodus', await pg.evaluate("document.body.classList.contains('fokus')"))
        for i in (1, 2):
            await pg.evaluate("""() => { const R = app.read, it = R.item; const ch = [...document.querySelectorAll('#stage [data-dgc]')]; const wrong = ch.find(b => { R.r.choice = +b.dataset.dgc; return !evalItem(it, R.r, [])?.ok; }); R.r.choice = null; wrong?.click(); }"""); await pg.wait_for_timeout(150)
            await pg.evaluate("$('#r-check')?.click()"); await pg.wait_for_timeout(250)
        check('Lesen: nach zwei Fehlversuchen Weiter', await pg.locator('#fk-next').count() == 1, str(await pg.evaluate("app.read.tries")))

        # Einstellung aus
        await pg.evaluate("settings.fokus = 'off'; saveSettings(); goHome()"); await pg.wait_for_timeout(200)
        check('aus: Startseite mit Leiste', await pg.evaluate(VIS, '.rail'))
        await pg.click('[data-home-subj="M"]'); await pg.wait_for_timeout(300)
        await pg.click('[data-wz-mode="add"]'); await pg.wait_for_timeout(400)
        check('aus: Einstellleiste da, kein Balken', await pg.evaluate(VIS, '.toolbar') and await pg.evaluate("$('#fokus-bar').hidden"))
        await pg.evaluate("settings.fokus = 'on'; saveSettings()")

        # Handy (0.51.1): Punkte, Text und Knöpfe oben überdecken sich nicht, auch mit „Weiter“
        LAP = """() => { const R = [...document.querySelectorAll('#fokus-bar .fk-dots, #fokus-bar .fk-prog > span, #fokus-bar button')].filter(e => e.offsetWidth).map(e => [e.id || e.className || 'Text', e.getBoundingClientRect()]), o = [];
          for(let i = 0; i < R.length; i++) for(let j = i + 1; j < R.length; j++){ const a = R[i][1], b = R[j][1]; if(a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - 1 && b.top < a.bottom - 1) o.push(R[i][0] + ' × ' + R[j][0]); } return o; }"""
        await pg.evaluate("settings.subject = 'M'; goHome(); setCtx('practice'); app.wz = null; app.mode = 'add'; render()"); await pg.wait_for_timeout(300)
        for w in (320, 390, 430):
            await pg.set_viewport_size({'width': w, 'height': 844}); await pg.evaluate("document.querySelector('#fk-next')?.remove(); render()"); await pg.wait_for_timeout(250)
            a = await pg.evaluate(LAP); da = 'Aufgabe' in await pg.evaluate("$('#fokus-bar').innerText")
            await pg.evaluate("document.querySelector('#fk-next')?.remove(); document.querySelector('#fokus-bar .fk-prog').insertAdjacentHTML('afterend', `<button id=\"fk-next\">${icon('next')}<span>Weiter</span></button>`)")
            b = await pg.evaluate(LAP)
            check(f'Handy {w} px: oben überdeckt sich nichts', da and not a and not b, str(a + b))
        print('Fehler:', ERR or 'keine')
        await br.close()
        if ERR: raise SystemExit(1)

asyncio.run(main())
