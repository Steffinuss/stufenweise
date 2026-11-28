"""Rückmeldung Stefan 28.11.2026: Meldungen (schwarz hinterlegt, „Toast“) lagen hinter offenen Fenstern (Einstellungen, Material drucken).
Jetzt stehen sie im obersten offenen Fenster und sind sichtbar – auch wenn das Fenster erst nach der Meldung aufgeht; nach dem Schließen
wandert eine noch sichtbare Meldung zurück."""
import asyncio
from common import URL, launch
from playwright.async_api import async_playwright

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

VIS = """(() => { const t = document.querySelector('.toast'); if(!t) return 'keine'; const r = t.getBoundingClientRect(); t.style.pointerEvents = 'auto';   /* nur zum Prüfen */
  const e = document.elementFromPoint(r.left + r.width/2, r.top + r.height/2); t.style.pointerEvents = ''; return e && (e === t || t.contains(e)) ? 'sichtbar' : 'verdeckt'; })()"""

async def main():
    async with async_playwright() as p:
        br = await launch(p)
        pg = await br.new_page(viewport={'width': 1180, 'height': 820}); pg.on('pageerror', lambda e: (ERR.append('pageerror'), print('ERR', e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)
        await pg.evaluate("toast('Meldung vorher')")
        await pg.evaluate("app.sheetMode = 'single'; openSheets('none')"); await pg.wait_for_timeout(800)
        check('Fenster geht nach der Meldung auf: Meldung sichtbar', await pg.evaluate(VIS) == 'sichtbar', await pg.evaluate(VIS))
        await pg.evaluate("toast('Meldung im Fenster')"); await pg.wait_for_timeout(100)
        check('Meldung im offenen Fenster sichtbar', await pg.evaluate(VIS) == 'sichtbar' and await pg.evaluate("!!document.querySelector('#dlg-sheet > .toast')"))
        await pg.evaluate("$('#dlg-sheet').close()"); await pg.wait_for_timeout(100)
        check('Nach dem Schließen: Meldung wieder sichtbar', await pg.evaluate(VIS) == 'sichtbar', await pg.evaluate(VIS))
        await pg.wait_for_timeout(2800)
        check('Meldung verschwindet wie bisher', await pg.evaluate(VIS) == 'keine')
        await br.close()
    print('FEHLER' if ERR else 'alles ok', ERR)

asyncio.run(main())
