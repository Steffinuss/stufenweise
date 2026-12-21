"""Vormachen in Mathe und Deutsch (Komplettcheck F2, Stefan 14.12.2026: „ja“, „in den Einstellungen an-/abschaltbar“, Standard an):
- Vor der ersten Aufgabe einer neuen Aufgabenart zeigt die App „Schau zu“: erst die Aufgabe, dann die Lösung eingesetzt; nichts ist antippbar.
- „Jetzt du“ bringt eine neue Aufgabe derselben Art; dieselbe Art wird in der Sitzung nicht noch einmal vorgemacht.
- Je Kind abschaltbar (Einstellungen → Vormachen), Standard für alle Kinder „an“. Basis macht wie bisher immer vor.
Bilder: vormachen_*.png"""
import asyncio
from common import URL, launch
from playwright.async_api import async_playwright

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

ON = "try{const k='stufenweise.settings',s=JSON.parse(localStorage.getItem(k)||'{}');s.vormachen='on';localStorage.setItem(k,JSON.stringify(s))}catch(e){}"
KID = """(demo) => { const id = newId('p-'); data.profiles.push({id, name:'Kind A', created:1, updated:1, world:'HS', ...(demo ? {demo} : {})}); data.current = id; saveData(); return id; }"""
GO = """(lvl) => { setCtx('practice'); app.kiste = false; settings.subject = /^[UGHZ]/.test(lvl) ? 'M' : 'D'; app.mode = 'read'; app.read.lvl = lvl; app.read.item = null; app.read.seen = new Set(); render(); }"""
STATE = """() => { const R = app.read; return {demo: !!R.demo, end: !!R.demoEnd, art: rdArtKey(R.item), solved: !!R.fb?.ok, watch: !!document.querySelector('#stage .bz-watch'),
  you: !!document.querySelector('#stage .bz-you'), tryOn: !!document.querySelector('#r-try:not([disabled])'), pe: getComputedStyle(document.querySelector('#stage .dg-stage > :not(.bz-watch)') || document.body).pointerEvents}; }"""

async def main():
    async with async_playwright() as p:
        br = await launch(p)
        ctx = await br.new_context(viewport={'width': 1148, 'height': 802})
        await ctx.add_init_script(ON)
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: (ERR.append('pageerror'), print('ERR [pageerror]', e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)
        check('Einstellung „Vormachen“ steht auf „an“', await pg.evaluate("settings.vormachen") == 'on')
        await pg.evaluate(KID, None)

        for lvl in ['L6', 'U2', 'G2', 'Z2', 'W3']:
            await pg.evaluate(GO, lvl); await pg.wait_for_timeout(300)
            a = await pg.evaluate(STATE)
            check(f'{lvl}: neue Art → „Schau zu“, nichts antippbar, „Jetzt du“ noch aus', a['demo'] and a['watch'] and not a['end'] and not a['tryOn'] and a['pe'] == 'none', str(a))
            if lvl in ('L6', 'U2'): await pg.screenshot(path=f'vormachen_{lvl}_1.png')
            # Hand macht jede Handlung einzeln vor (Stefan 15.12.2026); am Ende tippt sie auf „Prüfen“
            hand = False
            for _ in range(60):
                await pg.wait_for_timeout(250)
                hand = hand or await pg.evaluate("!!document.querySelector('#stage .rd-hand, #controls .bz-hand')")
                if await pg.evaluate("app.read.demoEnd"): break
            check(f'{lvl}: beim Vormachen zeigt eine Hand die Handlung', hand)
            b = await pg.evaluate(STATE)
            check(f'{lvl}: dann Lösung eingesetzt, „Jetzt du“ an', b['demo'] and b['end'] and b['solved'] and b['tryOn'], str(b))
            if lvl in ('L6', 'U2'): await pg.screenshot(path=f'vormachen_{lvl}_2.png')
            await pg.evaluate("document.querySelector('#r-try').click()"); await pg.wait_for_timeout(300)
            c = await pg.evaluate(STATE)
            check(f'{lvl}: „Jetzt du“: neue Aufgabe derselben Art, kein zweites Vormachen', not c['demo'] and c['you'] and c['art'] == b['art'] and not c['solved'], f"{c['art']} / {b['art']}")
            if lvl == 'L6': await pg.screenshot(path='vormachen_L6_3.png')

        # „Überspringen“ (Stefan 21.12.2026): überall außer in Basis, geht in jedem Moment, der Knopf wird unterwegs nicht neu gebaut
        for lvl in ['L4', 'L6', 'P1', 'W3', 'U2', 'G2', 'H1', 'Z2', 'A3', 'AS']:
            await pg.evaluate(GO, lvl); await pg.wait_for_timeout(200)
            a = await pg.evaluate(STATE); same = await pg.evaluate("() => { window.__b = document.querySelector('#r-skip'); return !!window.__b; }")
            await pg.wait_for_timeout(1700)
            same = same and await pg.evaluate("document.querySelector('#r-skip') === window.__b && !app.read.demoEnd")
            await pg.click('#r-skip'); await pg.wait_for_timeout(200); c = await pg.evaluate(STATE); it = await pg.evaluate("app.read.item.label"); await pg.wait_for_timeout(1500)
            d = await pg.evaluate("[app.read.item.label, !!app.read.demo, document.querySelectorAll('#r-skip, .rd-hand, #controls .bz-hand').length, Object.keys(app.read.r).filter(k => !['m', 'tool', 'h'].includes(k)).length]")
            check(f'{lvl}: Überspringen → „Jetzt du“, gleiche Art, Vormachen läuft nicht weiter', a['demo'] and same and not c['demo'] and c['you'] and c['art'] == a['art'] and d[0] == it and not d[1] and d[2] == 0, f'{same} {c} {d}')
        await pg.evaluate("() => { settings.subject = 'B'; app.read.seen = new Set(); app.read.lvl = 'V1'; app.read.item = null; app.mode = 'read'; render(); }"); await pg.wait_for_timeout(300)
        check('Basis: kein „Überspringen“', await pg.evaluate("app.read.demo && !document.querySelector('#r-skip') && !!document.querySelector('#r-try')"))

        # Fehler 14.12.2026 (Stefan, iPad): Hundertertafel lief beim Vormachen und danach über die Knöpfe – die Fläche muss absolut bleiben
        await pg.set_viewport_size({'width': 1148, 'height': 802})
        await pg.evaluate(GO, 'H1'); await pg.wait_for_timeout(500)
        ov = await pg.evaluate("() => { const a = document.querySelector('#stage .hb').getBoundingClientRect(), b = document.querySelector('#controls').getBoundingClientRect(); return [Math.round(a.bottom), Math.round(b.top), app.read.demo]; }")
        check('H1 (iPad): Tafel beim Vormachen über den Knöpfen, nicht darunter', ov[2] and ov[0] <= ov[1], str(ov))
        for _ in range(60):
            await pg.wait_for_timeout(250)
            if await pg.evaluate("app.read.demoEnd"): break
        await pg.evaluate("document.querySelector('#r-try').click()"); await pg.wait_for_timeout(400)
        ov = await pg.evaluate("() => { const a = document.querySelector('#stage .hb').getBoundingClientRect(), b = document.querySelector('#controls').getBoundingClientRect(); return [Math.round(a.bottom), Math.round(b.top)]; }")
        check('H1 (iPad): Tafel nach „Jetzt du“ über den Knöpfen', ov[0] <= ov[1], str(ov))

        # Uhr (Stefan 15.12.2026): Startstellung nie die Lösung, „Prüfen“ geht sofort; beim Vormachen bewegt sich der Zeiger schrittweise
        st = await pg.evaluate("Array.from({length:200}, () => { const it = clockSet(rnd(1, 12), pick([0, 30]), 30, false); return it.start.h !== it.target.h && it.start.m === 0; }).every(Boolean)")
        check('Uhr stellen: Startstellung ist nie die Lösung', st)
        ev = await pg.evaluate("(() => { const it = clockSet(12, 0, 60, false); return evalClockSet(it, {}); })()")
        check('Uhr stellen: „Prüfen“ ohne Drehen gibt eine Antwort (falsch)', ev is not None and ev['ok'] is False, str(ev))
        await pg.evaluate("() => { app.read.lvl = 'U2'; app.read.item = CLOCK.U2[2](); app.read.r = {}; rdDemoStart(); renderRead(); }")
        seen = set()
        for _ in range(40):
            await pg.wait_for_timeout(150)
            seen.add(await pg.evaluate("[app.read.r.h, app.read.r.m].join(':')"))
            if await pg.evaluate("app.read.demoEnd"): break
        check('Uhr vormachen: Zeiger laufen über viele Zwischenstellungen', len(seen) >= 6, str(len(seen)))

        # dieselbe Art später in der Sitzung: nicht noch einmal
        await pg.evaluate("() => { app.read.lvl = 'L6'; app.read.item = null; render(); }"); await pg.wait_for_timeout(200)
        for lvl in ['L6', 'G2', 'U5', 'L11']:
            await pg.evaluate("(l) => { app.read.lvl = l; app.read.item = null; app.read.demo = false; }", lvl)
            n = await pg.evaluate("""() => { const R = app.read, seen = new Set(); let again = 0, shown = 0; for(let i = 0; i < 30; i++){ clearTimeout(app.demoT); R.demo = false; readNew(); const k = rdArtKey(R.item); if(R.demo){ shown++; if(seen.has(k)) again++; } seen.add(k); } clearTimeout(app.demoT); R.demo = false; return [again, shown, seen.size]; }""")
            check(f'{lvl}: jede Art höchstens einmal vorgemacht', n[0] == 0 and n[1] <= n[2], str(n))
        # „Vormachen“-Knopf zeigt es auf Wunsch noch einmal
        await pg.evaluate("() => { app.read.demo = false; renderRead(); }"); await pg.evaluate("document.querySelector('#r-demo').click()"); await pg.wait_for_timeout(200)
        check('Knopf „Vormachen“ macht noch einmal vor', await pg.evaluate("app.read.demo"))

        # je Kind aus
        await pg.evaluate("() => { clearTimeout(app.demoT); app.read.demo = false; }")
        await pg.evaluate(KID, 'off'); await pg.evaluate(GO, 'L6'); await pg.wait_for_timeout(300)
        check('Kind mit „Vormachen: aus“ sieht keine Vorführung', not (await pg.evaluate(STATE))['demo'])
        # Einstellungen: Auswahl Standard und Liste je Kind
        await pg.evaluate("openSettings()"); await pg.wait_for_timeout(300)
        check('Einstellungen: „Vormachen“ mit Standard und je Kind', await pg.locator("select[data-key='vormachen']").count() == 1 and await pg.locator('[data-demo-pid]').count() == 2)
        await pg.evaluate("() => { const s = document.querySelector('[data-demo-pid]'); s.value = 'off'; s.dispatchEvent(new Event('change', {bubbles:true})); }"); await pg.wait_for_timeout(100)
        check('Auswahl je Kind wird gespeichert', await pg.evaluate("data.profiles[0].demo") == 'off')
        await pg.evaluate("document.querySelectorAll('dialog[open]').forEach(d => d.close())")

        # Auftrags-Symbole (Komplettcheck F3, Variante B): Zeichen vor dem Auftrag, Basis behält ihr eigenes Zeichen
        ops = {}
        for lvl in ['L6', 'U2', 'W3']:
            await pg.evaluate(GO, lvl); await pg.wait_for_timeout(200)
            ops[lvl] = await pg.evaluate("[document.querySelector('#prompt').dataset.op || '', getComputedStyle(document.querySelector('#prompt .dg-prompt'), '::before').backgroundImage.slice(0, 20)]")
        await pg.evaluate("() => { setCtx('practice'); app.kiste = false; settings.subject = 'M'; app.mode = 'add'; render(); }"); await pg.wait_for_timeout(300)
        ops['Plus'] = await pg.evaluate("[document.querySelector('#prompt').dataset.op || '', document.querySelector('#prompt').textContent.slice(0, 30)]")
        check('Auftrags-Symbole: lies, tippe, schreibe, Plus mit Material lege/rechne', ops['L6'][0] == 'lies' and ops['U2'][0] == 'tippe' and ops['W3'][0] == 'schreibe' and ops['L6'][1].startswith('url(') and ops['Plus'][0] in ('lege', 'rechne', 'tippe'), str(ops))

        # Basis macht weiter wie bisher vor (eigene Mechanik)
        await pg.evaluate("() => { data.profiles[0].demo = 'off'; data.current = data.profiles[0].id; }")
        await pg.evaluate(GO, 'V1'); await pg.wait_for_timeout(300)
        check('Basis: Vormachen unabhängig vom Schalter', await pg.evaluate("app.read.demo"))
        check('Basis: kein zusätzliches Auftrags-Symbol', await pg.evaluate("!document.querySelector('#prompt').dataset.op"))
        await br.close()
    print('FEHLER:', ERR) if ERR else print('alles ok')

asyncio.run(main())
