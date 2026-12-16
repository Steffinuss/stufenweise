"""Datum je Einzeltest und unvollständige Tests fortsetzen (Stefan 16.12.2026).
Anlass: Nach Mathe Teil 1 stand auch bei Teil 2 „zuletzt heute“ (ein Datum für ganz Mathe).
- Das Datum gilt nur für den Einzeltest (M1, M2, L, W, B1 …); ältere Daten: aus dem Verlauf der Testergebnisse.
- Ein abgebrochener Test heißt „unvollständig“; Antippen fragt „Fortsetzen“ oder „Neu beginnen“.
- Fortsetzen macht nach den schon getesteten Stufen weiter (keine Stufe doppelt) und endet wie ein ganzer Test.
Bildschirmfotos (iPad quer) nach STUFENWEISE_OUT: fortsetzen_auswahl.png, fortsetzen_frage.png."""
import asyncio, time
from playwright.async_api import async_playwright
from common import URL, launch

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

UA = 'Mozilla/5.0 (iPad; CPU OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
TODAY = time.strftime('%d.%m.%Y').lstrip('0').replace('.0', '.')
HOME = "setCtx('practice'); app.wz = {test:true, step:'tst'}; render()"
TXT = "[...document.querySelectorAll('[data-tstart]')].map(b => b.dataset.tstart + ': ' + b.querySelector('small').textContent)"

async def answer_until(pg, cells=None):
    """Mit „Weiß ich nicht“ weiter, bis `cells` Stufen getestet sind (None = bis zum Ende)."""
    for _ in range(300):
        st = await pg.evaluate("app.diag ? [app.diag.done, app.diag.tested.length] : [true, 0]")
        if st[0] or (cells is not None and st[1] >= cells): return st[1]
        await pg.evaluate("diagAnswer(true)")
    return -1

async def main():
    async with async_playwright() as p:
        b = await launch(p)
        ctx = await b.new_context(viewport={'width': 1180, 'height': 820}, is_mobile=True, has_touch=True, user_agent=UA)
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: (ERR.append('pageerror'), print('ERR [pageerror]', e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)
        await pg.evaluate("""() => { const id = newId('p-'); data.profiles.push({id, name:'Kind A', created:1, updated:1, world:'HS'}); data.current = id;
            const p = data.profiles[0]; p.tstAt = {M2: new Date(2026, 10, 16).getTime()}; p.lastDiagM = Date.now();
            (data.matrix ||= {})[id] = {'U|U2': {status:'nicht', quelle:'test', date: p.tstAt.M2}}; saveData(); }""")
        # Teil 1 beginnen, nach 2 Stufen abbrechen
        await pg.evaluate("diagStart('M1')"); await pg.wait_for_timeout(100); await pg.evaluate("document.querySelector('#d-start').click()")
        n = await answer_until(pg, 2)
        first = await pg.evaluate("app.diag.tested.map(t => t.key)")
        await pg.evaluate("app.diag = null; goHome()")
        run = await pg.evaluate("curProfile().runs?.M1 && {n: curProfile().runs.M1.tested.length, m0: !!curProfile().runs.M1.m0, at: curProfile().tstAt?.M1 || 0}")
        check('Abbruch: Lauf gespeichert, kein Datum „vollständig“', n == 2 and run and run['n'] == 2 and run['m0'] and not run['at'], str(run))
        await pg.evaluate(HOME); await pg.wait_for_timeout(200)
        t = await pg.evaluate(TXT)
        check('Teil 1 „unvollständig“ mit heutigem Datum', any(x.startswith('M1: unvollständig · zuletzt ' + TODAY) for x in t), str(t))
        check('Teil 2 behält sein eigenes Datum (16.11.2026)', any(x == 'M2: gemacht · zuletzt 16.11.2026' or x.startswith('M2: noch nicht') for x in t) and not any(x.startswith('M2') and TODAY in x for x in t), str(t))
        check('Teil 1 orange markiert', await pg.evaluate("document.querySelector('[data-tstart=\"M1\"]').classList.contains('open')"))
        await pg.screenshot(path='fortsetzen_auswahl.png')
        # Antippen → Frage
        await pg.click('[data-tstart="M1"]'); await pg.wait_for_timeout(200)
        q = await pg.evaluate("[document.querySelector('.wz-body h2')?.textContent, !!document.querySelector('[data-tgo=\"M1\"]'), !!document.querySelector('[data-tnew=\"M1\"]')]")
        check('Antippen fragt: Fortsetzen oder Neu beginnen', q[0] == 'Mathe-Test Teil 1 ist unvollständig' and q[1] and q[2], str(q))
        await pg.screenshot(path='fortsetzen_frage.png')
        await pg.click('[data-tback]'); await pg.wait_for_timeout(150)
        check('„← andere Auswahl“ führt zurück', await pg.evaluate("!!document.querySelector('[data-tstart=\"M1\"]') && !app.wz.ask"))
        # Fortsetzen
        await pg.click('[data-tstart="M1"]'); await pg.wait_for_timeout(150); await pg.click('[data-tgo="M1"]'); await pg.wait_for_timeout(200)
        d = await pg.evaluate("[app.diag?.resumed, app.diag?.tested.length, app.diag?.key, app.diag?.part]")
        check('Fortsetzen: Teil 1 mit den 2 getesteten Stufen, nächste Stufe neu', d[0] and d[1] == 2 and d[2] not in first and d[3] == 1, f'{d} schon: {first}')
        await pg.evaluate("document.querySelector('#d-start').click()")
        await answer_until(pg)
        keys = await pg.evaluate("app.diag.tested.map(t => t.key)")
        check('Fortsetzen: keine Stufe doppelt getestet', len(keys) == len(set(keys)) and keys[:2] == first, str(keys))
        st = await pg.evaluate("[app.diag.done, !curProfile().runs?.M1, new Date(curProfile().tstAt.M1).toDateString() === new Date().toDateString()]")
        check('Test zu Ende: Lauf weg, Datum für Teil 1', all(st), str(st))
        await pg.evaluate("app.diag = null; goHome()"); await pg.evaluate(HOME); await pg.wait_for_timeout(150)
        t = await pg.evaluate(TXT)
        check('Nach dem Ende: Teil 1 „gemacht · zuletzt heute“, Teil 2 unverändert', f'M1: gemacht · zuletzt {TODAY}' in t and not any(x.startswith('M2') and TODAY in x for x in t), str(t))
        # Neu beginnen verwirft den Lauf
        await pg.evaluate("diagStart('M1')"); await pg.evaluate("document.querySelector('#d-start').click()"); await answer_until(pg, 1)
        await pg.evaluate("app.diag = null; goHome()"); await pg.evaluate(HOME); await pg.wait_for_timeout(150)
        await pg.click('[data-tstart="M1"]'); await pg.wait_for_timeout(150); await pg.click('[data-tnew="M1"]'); await pg.wait_for_timeout(150)
        st = await pg.evaluate("[app.diag?.resumed, app.diag?.tested.length, !curProfile().runs?.M1]")
        check('Neu beginnen: von vorn, alter Lauf verworfen', not st[0] and st[1] == 0 and st[2], str(st))
        await pg.evaluate("app.diag = null; goHome()")
        # Nachtest und Lese-Test: Nachtest legt keinen Lauf an; Lese-Test hat sein eigenes Datum
        await pg.evaluate("diagStart('M', true)"); await pg.evaluate("document.querySelector('#d-start')?.click()"); await answer_until(pg, 1)
        check('Nachtest legt keinen Lauf an', await pg.evaluate("!Object.keys(curProfile().runs || {}).some(k => k === 'M')"))
        await pg.evaluate("app.diag = null; goHome()")
        # Ältere Daten ohne tstAt: Datum aus dem Verlauf der Testergebnisse des Teils
        old = await pg.evaluate("""() => { const id = newId('p-'); data.profiles.push({id, name:'Kind B', created:1, updated:1, world:'HS', lastDiagM: Date.now()});
            data.mhist[id] = [{date: new Date(2026, 9, 5).getTime(), key:'M|20|III', status:'erreicht', quelle:'test'}, {date: new Date(2026, 10, 2).getTime(), key:'U|U2', status:'nicht', quelle:'test'}, {date: Date.now(), key:'M|20|IV', status:'erreicht', quelle:'re-diagnose'}];
            data.matrix[id] = {'M|20|III': {status:'erreicht', quelle:'test'}, 'U|U2': {status:'nicht', quelle:'test'}};
            const p = data.profiles.at(-1); return [tstDate(p, 'M1'), tstDate(p, 'M2')].map(x => new Date(x).toLocaleDateString('de-DE')); }""")
        check('Ältere Daten: Datum je Teil aus dem Verlauf (Nachtest zählt nicht)', old == ['5.10.2026', '2.11.2026'], str(old))
        print('Fehler:', ERR or 'keine')
        await b.close()
        if ERR: raise SystemExit(1)

asyncio.run(main())
