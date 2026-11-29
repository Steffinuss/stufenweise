"""Vorschau: Pinch-to-Zoom mit Trackpad/Touchscreen (Stefan 29.11.2026)
- Trackpad in Chrome = wheel mit ctrlKey: vergrößert, Inhalt bleibt unter dem Zeiger, seitlicher Bildlauf möglich
- Doppelklick bei Zoom: zurück auf die Ausgangsgröße
- Satz bleibt gleich (Breite des Inhalts ändert sich nicht), Druck unverändert (--uz nur @media screen)
- L10 „Schwierige Wörter verstehen“: Satz, Wort und Antworten in einer Schriftgröße"""
import asyncio
from playwright.async_api import async_playwright
from common import URL, launch  # noqa: E402

ERR = []
def check(name, ok, info=''):
    print('ok ' if ok else 'ERR', f'[{name}]', info)
    if not ok: ERR.append(name)

async def main():
    async with async_playwright() as p:
        b = await launch(p)
        pg = await b.new_page(viewport={'width': 1180, 'height': 820}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(400)
        await pg.evaluate("openSheets()"); await pg.wait_for_timeout(300)
        await pg.evaluate("app.sheet.topic='L:L10'; renderSheets()"); await pg.wait_for_timeout(1200)
        fr = pg.frame_locator('#sh-frame')
        st = "() => { const d = document.querySelector('#sh-frame').contentDocument, w = d.defaultView; return {z: new DOMMatrix(w.getComputedStyle(d.body).transform).a, bw: d.body.offsetWidth, sx: w.scrollX, sy: w.scrollY, ox: d.documentElement.scrollWidth > d.documentElement.clientWidth + 5}; }"
        s0 = await pg.evaluate(st)
        box = await pg.locator('#sh-frame').bounding_box()
        cx, cy = box['x'] + box['width']*.6, box['y'] + 300
        await pg.mouse.move(cx, cy)
        # Inhalt unter dem Zeiger vorher
        def pt(x, y): return f"() => {{ const d = document.querySelector('#sh-frame').contentDocument, w = d.defaultView, z = new DOMMatrix(w.getComputedStyle(d.body).transform).a; return [(w.scrollX + {x})/z, (w.scrollY + {y})/z]; }}"
        p0 = await pg.evaluate(pt(cx - box['x'], cy - box['y']))
        await pg.keyboard.down('Control')
        for _ in range(4): await pg.mouse.wheel(0, -40); await pg.wait_for_timeout(60)
        await pg.keyboard.up('Control'); await pg.wait_for_timeout(200)
        s1 = await pg.evaluate(st)
        p1 = await pg.evaluate(pt(cx - box['x'], cy - box['y']))
        check('Trackpad-Pinch vergrößert', s1['z'] > s0['z']*1.5, f"{s0['z']:.3f} → {s1['z']:.3f}")
        check('Satz bleibt gleich (Breite des Inhalts)', abs(s1['bw'] - s0['bw']) < 2, f"{s0['bw']} / {s1['bw']}")
        check('seitlicher Bildlauf beim Zoom', s1['ox'])
        check('Inhalt bleibt unter dem Zeiger', abs(p1[0] - p0[0]) < 6 and abs(p1[1] - p0[1]) < 6, f'{p0} → {p1}')
        await pg.keyboard.down('Control')
        for _ in range(20): await pg.mouse.wheel(0, 200)
        await pg.keyboard.up('Control'); await pg.wait_for_timeout(200)
        s2 = await pg.evaluate(st)
        check('kleiner als Ausgangsgröße geht nicht', abs(s2['z'] - s0['z']) < .002, f"{s2['z']:.3f}")
        await pg.keyboard.down('Control'); await pg.mouse.wheel(0, -120); await pg.keyboard.up('Control'); await pg.wait_for_timeout(150)
        await pg.mouse.dblclick(cx, cy); await pg.wait_for_timeout(200)
        s3 = await pg.evaluate(st)
        check('Doppelklick: zurück auf 100 %', abs(s3['z'] - s0['z']) < .002 and not s3['ox'], f"{s3['z']:.3f}")
        # Druck: Regel nur für den Bildschirm
        css = await pg.evaluate("[...document.querySelector('#sh-frame').contentDocument.querySelectorAll('style')].map(s => s.textContent).join('')")
        check('Zoom nur auf dem Bildschirm (@media screen)', '@media screen{html{overflow-x:hidden}html.pz' in css)
        # L10: eine Schriftgröße
        fs = await pg.evaluate("""() => { const d = document.querySelector('#sh-frame').contentDocument, w = d.defaultView, out = new Set();
            for(const el of d.querySelectorAll('.l10 p, .l10 p b, .l10-opts span, .l10-bank span')) out.add(w.getComputedStyle(el).fontSize); return [...out]; }""")
        check('L10: Satz, Wort und Antworten in einer Schriftgröße', len(fs) == 1, str(fs))
        check('keine Fehler auf der Seite', not errs, str(errs[:2]))
        await b.close()
    print('FEHLER' if ERR else 'alles ok', ERR)

asyncio.run(main())
