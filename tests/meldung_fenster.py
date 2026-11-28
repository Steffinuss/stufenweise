"""Rückmeldung Stefan 28.11.2026: Meldungen (schwarz hinterlegt, „Toast“) lagen hinter offenen Fenstern (Einstellungen, Material drucken).
Seit 0.44.3 ist die Meldung ein Popover in der obersten Ebene: sichtbar über offenen Fenstern, auch wenn das Fenster erst danach aufgeht,
und nicht mehr am Fensterrand abgeschnitten (0.44.2 setzte sie ins Fenster, Safari schnitt sie dort ab)."""
import asyncio, io
from PIL import Image
from common import URL, launch
from playwright.async_api import async_playwright

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

RECT = "(() => { const t = document.querySelector('.toast'); if(!t) return null; const r = t.getBoundingClientRect(); return [r.left, r.top, r.width, r.height, innerWidth, innerHeight]; })()"

async def vis(pg):
    """Sichtbar = Meldung ganz im Bild und an allen vier Ecken (6 px nach innen) und in der Mitte dunkel wie die Meldung, nicht hell wie ein Fenster
    davor. (elementFromPoint geht nicht: Chrome nimmt außerhalb eines offenen Fensters alles aus der Treffer-Prüfung.)"""
    r = await pg.evaluate(RECT)
    if not r: return 'keine'
    x, y, w, h, W, H = r
    if x < 0 or y < 0 or x + w > W or y + h > H: return 'abgeschnitten'
    img = Image.open(io.BytesIO(await pg.screenshot())).convert('L')
    pts = [(x + 6, y + 6), (x + w - 6, y + 6), (x + 6, y + h - 6), (x + w - 6, y + h - 6), (x + 3, y + h/2)]
    return 'sichtbar' if all(img.getpixel((int(a), int(b))) < 90 for a, b in pts) else 'verdeckt'


async def main():
    async with async_playwright() as p:
        br = await launch(p)
        pg = await br.new_page(viewport={'width': 1180, 'height': 820}); pg.on('pageerror', lambda e: (ERR.append('pageerror'), print('ERR', e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)
        await pg.evaluate("toast('Meldung vorher')")
        await pg.evaluate("app.sheetMode = 'single'; openSheets('none')"); await pg.wait_for_timeout(800)
        check('Fenster geht nach der Meldung auf: Meldung sichtbar', await vis(pg) == 'sichtbar', await vis(pg))
        await pg.evaluate("toast('Meldung im Fenster')"); await pg.wait_for_timeout(100)
        check('Meldung im offenen Fenster ganz sichtbar (unten nicht abgeschnitten)', await vis(pg) == 'sichtbar', await vis(pg))
        await pg.evaluate("toast('Eine sehr lange Meldung, die auf einem schmalen Bildschirm umbrechen muss und trotzdem ganz zu sehen sein soll, auch unten.')"); await pg.wait_for_timeout(100)
        check('Lange Meldung ganz sichtbar', await vis(pg) == 'sichtbar', await vis(pg))
        await pg.evaluate("$('#dlg-sheet').close()"); await pg.wait_for_timeout(100)
        check('Nach dem Schließen: Meldung wieder sichtbar', await vis(pg) == 'sichtbar', await vis(pg))
        await pg.wait_for_timeout(2800)
        check('Meldung verschwindet wie bisher', await vis(pg) == 'keine')
        await br.close()
    print('FEHLER' if ERR else 'alles ok', ERR)

asyncio.run(main())
