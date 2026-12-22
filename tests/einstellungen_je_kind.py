"""Mathe-Einstellungen je Kind (Arbeitspaket ME, Stefan 15.12.2026: „Kein Kind verändert Einstellungen für andere“).
Prüft:
- Der Reiter „Mathe“ hat keine Einstellungen mehr, die ein Kind betreffen (Zehner-/Hunderterübergang, Minus, Uhr, Rot–Blau/Grün–Blau).
- Zehnerübergang (V1), Einmaleins-Reihen (V2), Übertrag beim schriftlichen Rechnen (F3) und Tauschen (F4) gelten je Kind:
  Was Kind A übt oder die Lehrkraft für Kind A einstellt, ändert nichts bei Kind B, beim Gast und in den allgemeinen Einstellungen.
- Nach dem Neuladen ist alles noch beim richtigen Kind.
- Knopf „Ergebnis“ nur in Materialkiste und Unterricht (F7).
- Uhr (F6): Zeiger ziehen in Minuten, beim Üben einrasten nur knapp neben dem Stufenschritt; neue Stufe U4b „Auf die Minute genau“.
Bilder: je_kind_*.png"""
import asyncio, json
from common import URL, launch
from playwright.async_api import async_playwright

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

KIDS = """() => {
  const mk = (name, reached, open) => { const id = newId('p-'); data.profiles.push({id, name, created:1, updated:1, world:'HS'});
    for(const l of reached) setCell(id, 'R|' + l, {status:'erreicht', quelle:'test'}); setCell(id, 'R|' + open, {status:'nicht', quelle:'test'}); return id; };
  const a = mk('Kind A', ['R1', 'R2', 'R3'], 'R4'), b = mk('Kind B', ['R1', 'R2', 'R3', 'R4'], 'R5'); saveData(); return [a, b]; }"""
AS = """(pid) => { data.current = pid; saveData(); setCtx('practice'); app.kiste = false; pmSetCalc(false); settings.subject = 'M'; app.mode = 'add'; autoConf('add'); render(); }"""
GUEST = """() => { data.current = null; saveData(); setCtx('practice'); app.kiste = false; pmSetCalc(false); app.mode = 'add'; app.range = 100; render(); }"""
MATH_KEYS = ['colors', 'words', 'exchangeMode', 'digits', 'numberWords', 'allowResults', 'viertelOst']
SNAP = "() => { const s = JSON.parse(localStorage.getItem('stufenweise.settings') || '{}'); return s; }"

async def main():
    async with async_playwright() as p:
        br = await launch(p)
        pg = await br.new_page(viewport={'width': 1200, 'height': 760})
        pg.on('pageerror', lambda e: (ERR.append('pageerror'), print('ERR [pageerror]', e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)

        # 1. Reiter „Mathe“
        await pg.evaluate("setCtx('practice'); openSettings(); showSetTab('math')"); await pg.wait_for_timeout(200)
        keys = await pg.evaluate("[...document.querySelectorAll('[data-stab-panel=math] [data-key]')].map(e => e.dataset.key)")
        check('Mathe-Reiter: nur noch Farben, Wortwahl, Ziffern, Zahlwort, Uhr-Sprechweise, Ergebnis-Knopf', sorted(keys) == sorted(['colors', 'words', 'digits', 'numberWords', 'viertelOst', 'allowResults']), str(keys))
        cols = await pg.evaluate("[...document.querySelectorAll('[data-key=colors] option')].map(o => o.value)")
        check('Farben: Stellenwertfarben oder einfarbig (Holz)', cols == ['montessori', 'wood'], str(cols))
        gone = await pg.evaluate("['ten', 'hundred', 'subMode', 'clockMin', 'timesRows'].filter(k => document.querySelector(`[data-key=${k}]`) || k in settings)")
        check('keine globalen Einstellungen für Übergang, Minus, Uhr, Reihen', not gone, str(gone))
        await pg.screenshot(path='je_kind_mathe_reiter.png')
        await pg.evaluate("showSetTab('kids')")
        check('„Material tauschen“ unter Kinder & Daten', await pg.evaluate("!!document.querySelector('[data-stab-panel=kids] [data-key=exchangeMode]') && !!document.querySelector('#exch-list')"))
        await pg.evaluate("document.querySelectorAll('dialog[open]').forEach(d => d.close())")

        a, b = await pg.evaluate(KIDS)
        before = await pg.evaluate("JSON.parse(JSON.stringify(settings))")

        # 2. Zehnerübergang aus dem Lernstand, je Kind
        await pg.evaluate(AS, a); await pg.wait_for_timeout(200)
        ta = await pg.evaluate("[app.range, curTen(), psList().map(s => s[0]).join(' ')]")
        check('Kind A (Förderzone R4): bis 100 ohne Übergang, nur Schritte ohne', ta[0] == 100 and ta[1] == 'without' and 'm' not in ta[2], str(ta))
        await pg.evaluate(AS, b); await pg.wait_for_timeout(200)
        tb = await pg.evaluate("[app.range, curTen(), psList().map(s => s[0]).join(' ')]")
        check('Kind B (Förderzone R5): bis 100 mit Übergang', tb[0] == 100 and tb[1] == 'with' and all(x.endswith('m') for x in tb[2].split()), str(tb))
        await pg.evaluate(AS, a)
        check('Kind A danach unverändert ohne Übergang (Kind B hat nichts verstellt)', await pg.evaluate("curTen()") == 'without')
        await pg.evaluate(GUEST)
        check('Gast: alle Schritte der Reihe nach', await pg.evaluate("[curTen(), psList().length === PS_STEPS[100].length]") == ['any', True])

        # Lehrkraft wählt für Kind A einen Schritt mit Übergang → gilt nur für A
        await pg.evaluate(AS, a)
        await pg.evaluate("""() => { app.teacherUntil = Date.now() + 60e3; render(); const s = document.querySelector('[data-pms]'); s.value = '3m'; s.dispatchEvent(new Event('change', {bubbles:true})); }""")
        await pg.wait_for_timeout(200)
        ra = await pg.evaluate("[curTen(), psList()[pmMem().s][0], document.querySelectorAll('[data-pms] option').length]")
        check('Lehrkraft: Kind A bekommt den Schritt „3m“ (alle Schritte sichtbar)', ra[0] == 'any' and ra[1] == '3m' and ra[2] == 6, str(ra))
        await pg.evaluate("app.teacherUntil = 0")
        await pg.evaluate(AS, b)
        check('… Kind B bleibt bei „mit Übergang“', await pg.evaluate("curTen()") == 'with')
        await pg.evaluate(GUEST)
        check('… Gast bleibt bei „egal“', await pg.evaluate("curTen()") == 'any')

        # 3. Einmaleins-Reihen je Kind
        await pg.evaluate(AS, a); await pg.evaluate("app.mode = 'times'; autoConf('times'); timesRowsSet([2, 3, 5, 10])")
        await pg.evaluate(AS, b); await pg.evaluate("app.mode = 'times'; autoConf('times')")
        check('Einmaleins: Kind A 2, 3, 5, 10 – Kind B 2, 5, 10', await pg.evaluate("[data.profiles[0].timesRows.join(','), timesRows().join(',')]") == ['2,3,5,10', '2,5,10'])
        await pg.evaluate(GUEST); await pg.evaluate("app.mode = 'times'")
        check('Einmaleins: Gast 2, 5, 10', await pg.evaluate("timesRows().join(',')") == '2,5,10')
        # „Für dich“ mit dem Angebot R7 setzt die eigene Wahl von Kind A nicht zurück
        await pg.evaluate(AS, a); await pg.evaluate("applyOffer(R_INFO.R7.offer.set)")
        check('„Für dich“ (Einmaleins) lässt die Reihen von Kind A stehen', await pg.evaluate("timesRows().join(',')") == '2,3,5,10')

        # 4. Schriftlich: erst ohne, dann mit Übertrag – je Kind
        await pg.evaluate(AS, a)
        await pg.evaluate("app.mode = 'written'; app.written.op = 'add'; app.written.range = 1000; render(); wrRandom()")
        noc = await pg.evaluate("Array.from({length:12}, () => { wrRandom(); return app.written.calc.cols.some(c => c.cout); }).some(Boolean)")
        check('Schriftlich: Kind A beginnt ohne Übertrag', await pg.evaluate("wrMem().carry") == 'without' and not noc)
        await pg.evaluate("for(let i = 0; i < 5; i++) adaptTrack({mode:'written', op:'add', range:1000, ok:true})")
        wc = await pg.evaluate("Array.from({length:12}, () => { wrRandom(); return app.written.calc.cols.some(c => c.cout); }).every(Boolean)")
        check('… nach 5 richtigen: mit Übertrag', await pg.evaluate("wrMem().carry") == 'with' and wc)
        await pg.evaluate(AS, b); await pg.evaluate("app.mode = 'written'; app.written.op = 'add'; app.written.range = 1000; render()")
        check('… Kind B beginnt weiter ohne Übertrag', await pg.evaluate("wrMem().carry") == 'without')
        await pg.evaluate("app.teacherUntil = Date.now() + 60e3; render()")
        check('… Lehrkraft sieht oben „Übertrag“', await pg.evaluate("!!document.querySelector('[data-wrc]:not([disabled])')"))
        await pg.screenshot(path='je_kind_schriftlich.png')
        await pg.evaluate("app.teacherUntil = 0")

        # 5. Tauschen je Kind
        await pg.evaluate("data.profiles[0].exch = 'buttons'; saveData()")
        await pg.evaluate(AS, a)
        ea = await pg.evaluate("exchMode()")
        await pg.evaluate(AS, b)
        eb = await pg.evaluate("exchMode()")
        check('Tauschen: Kind A Tausch-Knöpfe, Kind B antippen (Standard)', ea == 'buttons' and eb == 'select', f'{ea} {eb}')
        await pg.evaluate("setCtx('class')")
        check('Tauschen im Unterricht: Standard', await pg.evaluate("exchMode()") == 'select')

        # 6. Allgemeine Einstellungen unverändert
        after = await pg.evaluate(SNAP)
        diff = [k for k in MATH_KEYS if before.get(k) != after.get(k)] + [k for k in ('ten', 'hundred', 'timesRows', 'subMode', 'clockMin') if k in after]
        check('allgemeine Mathe-Einstellungen unverändert, nichts Kind-Bezogenes darin', not diff, str(diff))

        # 7. Neu laden: alles beim richtigen Kind
        await pg.reload(); await pg.wait_for_timeout(500)
        await pg.evaluate(AS, a)
        r1 = await pg.evaluate("[curTen(), timesRows().join(','), exchMode(), (app.mode = 'written', app.written.op = 'add', app.written.range = 1000, wrMem().carry)]")
        await pg.evaluate(AS, b)
        r2 = await pg.evaluate("[curTen(), timesRows().join(','), exchMode(), (app.mode = 'written', app.written.op = 'add', app.written.range = 1000, wrMem().carry)]")
        check('nach dem Neuladen: Kind A', r1 == ['any', '2,3,5,10', 'buttons', 'with'], str(r1))
        check('nach dem Neuladen: Kind B', r2 == ['with', '2,5,10', 'select', 'without'], str(r2))
        # ein neuer Mathe-Test hebt die Wahl der Lehrkraft auf (Übergang wieder aus dem Lernstand)
        await pg.evaluate(AS, a); await pg.evaluate("data.profiles[0].lastDiagM = Date.now() + 1000; saveData()")
        check('nach neuem Test: Kind A wieder aus dem Lernstand (ohne Übergang)', await pg.evaluate("curTen()") == 'without')

        # 8. Knopf „Ergebnis“ nur in Materialkiste und Unterricht
        await pg.evaluate("settings.allowResults = true")
        await pg.evaluate(AS, a)
        r_ueben = await pg.evaluate("resultsOn()")
        await pg.evaluate("kisteGo('calc')"); r_kiste = await pg.evaluate("resultsOn()")
        await pg.evaluate("setCtx('class')"); r_class = await pg.evaluate("resultsOn()")
        check('Ergebnis: nie beim Üben, in Materialkiste und Unterricht schon', (r_ueben, r_kiste, r_class) == (False, True, True), str((r_ueben, r_kiste, r_class)))
        await pg.evaluate("settings.allowResults = false")

        # 9. Uhr: Einrasten beim Loslassen
        snap = await pg.evaluate("""() => [[7, 29, 30], [7, 27, 30], [7, 47, 15], [7, 24, 5], [7, 23, 5], [11, 59, 30], [7, 23, 1]].map(([h, m, s]) => { const st = {h, m}; clockSnap(st, s); return dig(st.h, st.m); })""")
        check('Uhr: rastet nur knapp neben dem Schritt ein', snap == ['7:30', '7:27', '7:45', '7:25', '7:23', '0:00', '7:23'], str(snap))
        # Uhr im Unterricht: Ziehen bewegt den Minutenzeiger auf die Minute, auch bei „5 min“
        await pg.evaluate("setCtx('class'); app.mode = 'tclock'; Object.assign(app.tc, {h:8, m:0, step:5}); render()"); await pg.wait_for_timeout(200)
        box = await pg.evaluate("(() => { const r = document.querySelector('.drag-clock').getBoundingClientRect(); return [r.left + r.width/2, r.top + r.height/2, r.width/240]; })()")
        import math
        cx, cy, sc = box
        pt = lambda mins, rad: (cx + math.sin(mins*6*math.pi/180)*rad*sc, cy - math.cos(mins*6*math.pi/180)*rad*sc)
        await pg.mouse.move(*pt(0, 90)); await pg.mouse.down()
        for mm in (2, 4, 6, 7): await pg.mouse.move(*pt(mm, 90))
        mid = await pg.evaluate("app.tc.m")
        await pg.mouse.up(); await pg.wait_for_timeout(100)
        check('Uhr im Unterricht: Zeiger auf die Minute gezogen (8:07)', await pg.evaluate("dig(app.tc.h, app.tc.m)") == '8:07' and mid == 7, str(mid))
        await pg.screenshot(path='je_kind_uhr_unterricht.png')
        # Üben U4: auf 7 Minuten gezogen → bleibt 7 (2 Minuten daneben), auf 9 → rastet auf 10
        await pg.evaluate(AS, a)
        for target, expect in ((7, 7), (9, 10)):
            await pg.evaluate("() => { app.mode = 'read'; app.read.lvl = 'U4'; const it = clockSet(3, 10, 5, false); app.read.item = it; app.read.r = {h:3, m:0}; app.read.fb = null; renderRead(); }")
            await pg.wait_for_timeout(150)
            box = await pg.evaluate("(() => { const r = document.querySelector('.drag-clock').getBoundingClientRect(); return [r.left + r.width/2, r.top + r.height/2, r.width/240]; })()")
            cx, cy, sc = box
            await pg.mouse.move(*pt(0, 90)); await pg.mouse.down()
            for mm in range(1, target + 1): await pg.mouse.move(*pt(mm, 90))
            await pg.mouse.up(); await pg.wait_for_timeout(100)
            got = await pg.evaluate("app.read.r.m")
            check(f'Üben U4: auf {target} Minuten gezogen → {expect}', got == expect, str(got))

        # 10. Neue Stufe U4b
        u = await pg.evaluate("""() => { const its = Array.from({length:30}, (_, i) => CLOCK.U4b[i % 3]()); return {lv: U_LEVELS.join(' '), set: its.filter(x => x.type === 'clockset').every(x => x.step === 1 && x.target.m % 5), kern: its.some(x => x.kern), sheet: !!U_SHEETS.U4b, ich: !!U_INFO.U4b.kann}; }""")
        check('U4b: zwischen U4 und U5, Aufgaben auf die Minute, Blatt, Kann-Satz', u['lv'] == 'U1 U2 U3 U4 U4b U5 U6' and u['set'] and u['kern'] and u['sheet'] and u['ich'], json.dumps(u))
        await pg.evaluate("() => { app.mode = 'read'; app.read.lvl = 'U4b'; app.read.item = null; settings.subject = 'M'; render(); }"); await pg.wait_for_timeout(300)
        await pg.screenshot(path='je_kind_u4b.png')
        await br.close()
    print(f'{len(ERR)} FEHLER' if ERR else '0 FEHLER')

asyncio.run(main())
