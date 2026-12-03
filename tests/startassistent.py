"""Startassistent (Stefan 03.12.2026, Ausnahme vom Cut): Beim ersten Start fragt Stufenweise einmal
„Wofür ist dieses Gerät?“ – Tafel (nur Unterricht), Lehrergerät (alles), Schülergerät (Üben, Testen, Materialkiste; PIN Pflicht).
Auch Geräte mit Daten sehen den Assistenten einmal. Die Rolle geht nicht mit Sicherung oder QR-Umzug."""
import asyncio, json
from playwright.async_api import async_playwright
from common import URL, launch

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

async def neu(br, vorher=None):
    ctx = await br.new_context(viewport={'width': 1180, 'height': 820})
    if vorher: await ctx.add_init_script(vorher)
    pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(URL); await pg.wait_for_timeout(400)
    return ctx, pg, errs

async def main():
    async with async_playwright() as p:
        br = await launch(p, rolle=None)
        # 1 Neues Gerät → Assistent; Lehrergerät → alles wie bisher
        ctx, pg, errs = await neu(br)
        h = await pg.inner_text('#stage h2')
        n = await pg.locator('[data-role]').count()
        check('neues Gerät: Assistent mit drei Rollen', h.startswith('Wofür') and n == 3, f'{h} / {n}')
        await pg.click('[data-role=lehrer]'); await pg.wait_for_timeout(200)
        r = await pg.evaluate("[JSON.parse(localStorage.getItem('stufenweise.settings')).role, document.querySelectorAll('.ctx-tile').length, !!document.querySelector('[data-ctx=class]')]")
        check('Lehrergerät: gespeichert, vier Kacheln mit Unterricht', r == ['lehrer', 4, True], str(r))
        await pg.reload(); await pg.wait_for_timeout(300)
        check('Lehrergerät: nach Neuladen kein Assistent', await pg.locator('[data-role]').count() == 0 and await pg.locator('[data-ctx=practice]').count() == 1)
        # Projektseite: dezenter Link unten auf dem ersten Bildschirm, Seite mit „Zur App“
        check('Link „Was ist Stufenweise?“ auf dem Lehrergerät', await pg.locator('.home-links a[href="projekt/"]').count() == 1)
        pj = await ctx.new_page(); pjerr = []; pj.on('pageerror', lambda e: pjerr.append(str(e)))
        await pj.goto(URL.replace('index.html', '') + 'projekt/'); await pj.wait_for_timeout(300)
        r = await pj.evaluate("[document.title, !!document.querySelector('a.btn[href=\"../\"]'), ['app','idee','offen','wer','mitmachen'].every(id => document.getElementById(id)), document.documentElement.scrollWidth <= innerWidth]")
        check('Projektseite: Titel, Zur App, alle Abschnitte, keine Überbreite', r[0].startswith('Was ist Stufenweise') and all(r[1:]), str(r))
        check('Projektseite verlinkt „Unterstützen“', await pj.locator('a[href="../unterstuetzen.html"]').count() == 2)
        await pj.goto(URL.replace('index.html', '') + 'unterstuetzen.html'); await pj.wait_for_timeout(200)
        r = await pj.evaluate("[document.title, document.body.innerText.includes('bitte prüfen'), !!document.querySelector('a.btn[href=\"./\"]')]")
        check('Unterstützen: Titel, ohne Markierung, Zur App', r == ['Stufenweise unterstützen', False, True], str(r))
        check('Projektseite ohne Fehler', not pjerr, '; '.join(pjerr[:3])); await pj.close()
        # Rolle ändern über die Einstellungen, Abbrechen
        await pg.click('#btn-more'); await pg.click('#btn-settings'); await pg.wait_for_timeout(150)
        st = await pg.inner_text('#role-state')
        check('Einstellungen zeigen die Rolle', st.startswith('Lehrergerät'), st)
        await pg.click('#role-change'); await pg.wait_for_timeout(150)
        check('Rolle ändern öffnet den Assistenten mit Abbrechen', await pg.locator('[data-role]').count() == 3 and await pg.locator('[data-role-cancel]').count() == 1)
        await pg.click('[data-role-cancel]'); await pg.wait_for_timeout(150)
        check('Abbrechen: Rolle bleibt', await pg.evaluate("settings.role") == 'lehrer' and await pg.locator('[data-ctx=class]').count() == 1)
        # Sicherung ohne Rolle
        r = await pg.evaluate("(() => { const q = qrPayload([], true); const s = JSON.stringify(q); return s.includes('\"role\"'); })()")
        check('QR-Umzug nimmt die Rolle nicht mit', r is False)
        check('keine Fehler (Lehrergerät)', not errs, '; '.join(errs[:3]))
        await ctx.close()

        # 2 Tafel: nur Unterricht, kein Weg zum Üben
        ctx, pg, errs = await neu(br)
        await pg.click('[data-role=tafel]'); await pg.wait_for_timeout(250)
        r = await pg.evaluate("[app.ctx, document.querySelectorAll('.ct-tile').length > 0, document.querySelectorAll('[data-ctx-reset]').length, getComputedStyle(document.querySelector('#btn-sheet')).display]")
        check('Tafel: Unterricht, kein „Üben“, kein Drucken', r[0] == 'class' and r[1] and r[2] == 0 and r[3] == 'none', str(r))
        await pg.click('.ct-tile'); await pg.wait_for_timeout(250)
        check('Tafel: auch in der Leiste kein „Üben“', await pg.locator('[data-ctx-reset]').count() == 0)
        await pg.reload(); await pg.wait_for_timeout(300)
        check('Tafel: startet direkt im Unterricht', await pg.evaluate("app.ctx") == 'class' and await pg.locator('[data-role]').count() == 0)
        await pg.evaluate("setCtx(null)"); await pg.wait_for_timeout(150)
        check('Tafel: setCtx(null) bleibt im Unterricht', await pg.evaluate("app.ctx") == 'class')
        check('keine Fehler (Tafel)', not errs, '; '.join(errs[:3]))
        await ctx.close()

        # 3 Schülergerät: PIN Pflicht, drei Kacheln
        ctx, pg, errs = await neu(br)
        await pg.click('[data-role=schueler]'); await pg.wait_for_timeout(200)
        check('Schülergerät ohne PIN: PIN festlegen', await pg.locator('#role-pin1').count() == 1)
        await pg.fill('#role-pin1', '1234'); await pg.fill('#role-pin2', '1243'); await pg.click('[data-role-pin]'); await pg.wait_for_timeout(150)
        check('verschiedene Eingaben: noch nicht gespeichert', await pg.evaluate("!settings.role && !settings.pin"))
        await pg.fill('#role-pin2', '1234'); await pg.click('[data-role-pin]'); await pg.wait_for_timeout(250)
        r = await pg.evaluate("[settings.role, settings.pin === pinHash('1234'), document.querySelectorAll('.ctx-tile').length, !!document.querySelector('[data-ctx=class]')]")
        check('Schülergerät: PIN gesetzt, drei Kacheln ohne Unterricht', r == ['schueler', True, 3, False], str(r))
        check('Schülergerät: kein Link zur Projektseite', await pg.locator('.home-links a').count() == 0 and await pg.locator('.home-links [data-legal]').count() == 1)
        await pg.evaluate("app.teacherUntil = 0"); await pg.click('#btn-more'); await pg.wait_for_timeout(100)
        vis = await pg.evaluate("[...document.querySelectorAll('#more-menu button')].filter(b => b.offsetParent).map(b => b.id)")
        check('Schülergerät: Menü nur Vollbild und Lehrkraft', vis == ['btn-full', 'btn-teacher'], str(vis))
        await pg.click('#btn-teacher'); await pg.wait_for_timeout(150)
        check('Schülergerät: „Lehrkraft“ fragt nach der PIN', await pg.evaluate("$('#dlg-pin').open"))
        for k in '1234': await pg.click(f'[data-pin="{k}"]')
        await pg.wait_for_timeout(150)
        vis = await pg.evaluate("[...document.querySelectorAll('#more-menu button')].filter(b => b.offsetParent).map(b => b.id)")
        check('Schülergerät: nach der PIN volles Menü', 'btn-settings' in vis and 'btn-stats' in vis and 'btn-teacher' not in vis, str(vis))
        await pg.click('#btn-settings'); await pg.wait_for_timeout(150)
        check('Schülergerät: PIN lässt sich nicht entfernen', await pg.evaluate("$('#dlg-settings').open && $('#pin-del').hidden && $('#startctx-row').hidden"))
        await pg.evaluate("$('#dlg-settings').close(); app.teacherUntil = 0"); await pg.click('[data-ctx-test]'); await pg.wait_for_timeout(150)
        check('Schülergerät: Testen braucht die PIN', await pg.evaluate("$('#dlg-pin').open"))
        check('keine Fehler (Schülergerät)', not errs, '; '.join(errs[:3]))
        await ctx.close()

        # 4 Gerät mit Daten und ohne Rolle (vor dem Update) → Assistent einmal, Hinweis auf Kinder
        alt = ("if(!sessionStorage.getItem('x')){sessionStorage.setItem('x',1);"
               "localStorage.setItem('stufenweise.settings', JSON.stringify({fokus:'on', startCtx:'class', v3:true, v4:true, v5:true}));"
               "localStorage.setItem('stufenweise.data', JSON.stringify({profiles:[{id:'k1', name:'Ali'}, {id:'k2', name:'Bea'}], current:null}));}")
        ctx, pg, errs = await neu(br, alt)
        h = await pg.inner_text('#stage')
        check('bestehendes Gerät: Assistent trotz „immer Unterricht“', await pg.locator('[data-role]').count() == 3 and 'sind 2 Kinder gespeichert' in h, h[:120].replace('\n', ' '))
        await pg.click('[data-role=lehrer]'); await pg.wait_for_timeout(200)
        check('bestehendes Lehrergerät: alte Starteinstellung gilt weiter', await pg.evaluate("app.ctx") == 'class')
        check('keine Fehler (Bestand)', not errs, '; '.join(errs[:3]))
        await ctx.close()
        await br.close()
    if ERR: print('ERR [startassistent]', ERR)

asyncio.run(main())
