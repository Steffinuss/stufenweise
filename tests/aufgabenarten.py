"""Backlog X (Stefan, 29.11.2026 nachts): Blätter abwechslungsreicher und in Stufen.
- Plus/Minus „Aufgaben“: jede Art allein auf dem Blatt, Erklärkasten oben, Stufe 1–3 (vorgegeben, fertig schreiben, ganz selbst schreiben)
- Sachaufgaben im Ablauf Frage – Rechnung (Kästchenfeld) – Antwort (Lineatur), Stufe 3 auch die Frage
- Taschenrechner-Blatt, Zählen in Schritten, Blöcke mit Auftrag einmal oben
- Deutsch L10–L12 (Üben/Test und Blätter), Heft-Bereiche Sachaufgaben und Taschenrechner"""
import asyncio, re
from common import URL, launch
from playwright.async_api import async_playwright

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

BUILD = """([t, o]) => { app.sheetMode = 'single'; Object.assign(app.sheet, {topic: t, n: 8, sol: false, gross: false, mat: true, draw: false, paket: 'einzeln', pstufe: 1}, o); return buildSheet().html; }"""

async def main():
    async with async_playwright() as p:
        br = await launch(p)
        pg = await br.new_page(viewport={'width': 1180, 'height': 820}); pg.on('pageerror', lambda e: (ERR.append('pageerror'), print('ERR', e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)
        await pg.evaluate("openSheets('none')"); await pg.wait_for_timeout(300)
        b = lambda t, o={}: pg.evaluate(BUILD, [t, o])
        # Blöcke: Auftrag einmal oben
        h = await b('M:plus', {'zr': 20})
        check('Blöcke: „Rechne.“ steht einmal als Block-Überschrift', h.count('class="ab-bh"') == 1 and '<span>Rechne.</span></div><div class="ab-body">' not in h, str(h.count('class="ab-bh"')))
        # Aufgabenarten in Stufen
        for paket, op in (('umkehr', 'plus'), ('zwerg', 'minus'), ('tausch', 'plus'), ('nachbar', 'plus'), ('paeckchen', 'plus')):
            rows = []
            for st in (1, 2, 3):
                h = await b(f'M:{op}', {'zr': 20, 'paket': paket, 'pstufe': st})
                body = h.split('<body>', 1)[1]
                rows.append(body.count('class="ab-box"'))
                if st == 1: check(f'{paket}: Erklärkasten oben, Titel mit Art', 'class="pk-erk"' in body and re.search(r'<h1>[^<]*: ', body) is not None)
            check(f'{paket}: höhere Stufe = mehr selbst schreiben', rows[0] < rows[1] <= rows[2], str(rows))
        # nie gemischt: alle Aufgaben einer Art
        h = await b('M:plus', {'zr': 20, 'paket': 'umkehr', 'pstufe': 1})
        check('Umkehraufgaben: jede Aufgabe hat Plus und Minus', all('+' in t and '−' in t for t in re.findall(r'<div class="pk-rows">(.*?)</div>', h)))
        # Sachaufgaben
        for st, want in ((1, ('Rechnung:', 'Antwort:', 'class="sx-a"')), (2, ('Rechnung:', 'Antwort:', 'ab-wline')), (3, ('Frage:', 'Rechnung:', 'Antwort:', 'ab-wline'))):
            h = await b('M:sach', {'zr': 20, 'sart': 'mix', 'pstufe': st})
            check(f'Sachaufgaben Stufe {st}: Frage – Rechnung – Antwort', all(w in h for w in want) and 'class="sx-karo"' in h, '')
            kar = re.findall(r'<div class="sx-karo">(.*?)</div>', h.split('<body>', 1)[-1])
            check(f'Sachaufgaben Stufe {st}: keine Kästen im Kästchenfeld, Beispiel Ziffer für Ziffer (Stefan 29.11. abends)', kar and not any('ab-box' in k for k in kar) and all('sx-kw' in k for k in kar), str(kar[:1])[:120])
        h = await b('M:unterschied', {'zr': 100})
        h = h.split('<body>', 1)[1]
        check('Unterschiede: keine Materialbilder, Sachaufgabe mit Kästchenfeld, Strahl-Ausschnitt', 'class="ab-bars"' not in h and 'class="sx-karo"' in h and 'ab-strip' in h)
        # Taschenrechner
        for tart in ('kennen', 'geld', 'rechnen', 'pruefen', 'alle'):
            h = await b('M:rechner', {'zr': 1000, 'tart': tart})
            check(f'Taschenrechner {tart}: Rechner oben, Aufgaben', 'tr-calc' in h and h.count('class="ab-task"') >= 2, str(h.count('class="ab-task"')))
        # Einmaleins-Aufgabenarten (X7)
        for e in ('kern', 'nachbar', 'tausch'):
            h = await b('M:einmaleins', {'eart': e, 'pstufe': 2})
            check(f'Einmaleins {e}: Erklärkasten, Titel mit Art', 'class="pk-erk"' in h and re.search(r'<h1>[^<]*· (Kern|Nachbar|Tausch)aufgaben', h) is not None)
        h = await b('M:einmaleins', {'eart': 'alle'})
        check('Einmaleins gemischt wie bisher (ohne Erklärkasten)', 'class="pk-erk"' not in h.split('<body>', 1)[1])
        # Zählen in Schritten: Reihen brechen nicht um, Strahl mit Sprüngen
        h = await b('M:zaehlen', {'zr': 100, 'zstep': 10})
        check('Zählen in 10er-Schritten: Block mit Strahl und Sprüngen, Reihen ohne Umbruch', 'Zähle in 10er-Schritten weiter.' in h and 'Q ' in h and 'ab-row seq' in h)
        # Deutsch L10–L12: Üben/Test-Aufgaben und Blätter
        r = await pg.evaluate("() => { const out = []; for(const l of ['L10', 'L11', 'L12']) for(let i = 0; i < 24; i++){ const it = READ[l][i % 3](); out.push([l, it.type, it.options.length, it.correct >= 0 && it.correct < it.options.length]); } return out; }")
        check('L10–L12: Aufgaben mit 3 Antworten und richtiger Lösung', all(x[1] == 'choice' and x[2] == 3 and x[3] for x in r), str([x for x in r if not (x[2] == 3 and x[3])][:3]))
        lv = await pg.evaluate("L_LEVELS.slice(-3).join()")
        check('Lesetest geht bis L12', lv == 'L10,L11,L12', lv)
        dup = await pg.evaluate("""() => { let bad = 0; for(let i = 0; i < 15; i++){ Object.assign(app.sheet, {topic:'L:L10', n:'fill', onlyGi:1}); const d = new DOMParser().parseFromString(buildSheet().html, 'text/html');
            const ws = [...d.querySelectorAll('.page:not(.sol) .ab-task .ab-lt b')].map(x => x.textContent); bad += ws.length - new Set(ws).size; } app.sheet.onlyGi = null; return bad; }""")
        check('L10: kein Wort zweimal auf einer Seite (Stefan 29.11.: zweimal „Zahnbürste“)', dup == 0, str(dup))
        h = await b('L:L11', {'n': 12})
        # lineRow setzt „ab-lrow lr-…“ (Lineatur-Klasse), daher nach dem Anfang der Klasse suchen
        check('L11: Mehrzahl und Vergangenheit auf der Lineatur statt im Kasten', len(re.findall(r'class="ab-lrow[ "]', h)) >= 3 and 'Mehrzahl' in h)
        for zr in (20, 100, 1000):
            fs = await pg.evaluate(f"() => {{ const out = []; for(let i = 0; i < 12; i++){{ const g = malGen({zr}); for(const m of g.body.matchAll(/font-size=\"([0-9.]+)\"[^>]*>([^<]+)</g)) out.push([+m[1], m[2].length]); }} return out; }}")
            check(f'Rechne und male bis {zr}: Schrift wird in kleinen Feldern kleiner', fs and min(x[0] for x in fs) >= 4.5 and all(x[0] <= 8.5 for x in fs), str(sorted(fs)[:3]))
        for t in ('L:L10', 'L:L11', 'L:L12'):
            h = await b(t)
            check(f'Blatt {t}', h.count('class="ab-task"') >= 1 and 'Stufenweise' in h)
        # Heft-Bereiche ohne Test
        bs = await pg.evaluate("heftBereiche('M').map(b => b.id + ':' + b.keys.length).filter(x => /^(SA|TR|SR):/.test(x)).join()")
        check('Heft „für einen Bereich“: Sachaufgaben (7), Taschenrechner (4), Schriftlich rechnen (7)', bs == 'SA:7,TR:4,SR:7', bs)
        # Schriftlich rechnen in Stufen (Stefan 29.11.: Ergänzen mit Erweitern)
        for st, want in ((1, 'sr-color'), (2, 'class="ab-col"'), (3, 'Schreibe untereinander.')):
            h = await b('M:schriftlich', {'wop': 'sub', 'ue': 'mit', 'wzr': 1000, 'pstufe': st, 'wart': 'rechnen'})
            body = h.split('<body>', 1)[1]
            check(f'Schriftlich Stufe {st}: Erklärkasten (Ergänzen) und passende Tafel', 'So rechnest du schriftlich minus mit Übertrag' in body and 'Von 8 bis 13 sind 5' in body and want in body)
        h = await b('M:schriftlich', {'wart': 'stellen', 'wzr': 1000, 'n': 9})
        body = h.split('<body>', 1)[1]
        check('Schriftlich: untereinander schreiben und rechnen (erst schreiben, dann schreiben + rechnen, eine Überschrift je Art)', 'Untereinander schreiben und rechnen' in h and 'Einer unter Einer' in body and body.count('Schreibe untereinander. Rechne schriftlich.') == 1, str(body.count('Schreibe untereinander. Rechne schriftlich.')))
        h = await b('M:schriftlich', {'wop': 'add', 'wzr': 1000, 'pstufe': 4, 'wart': 'rechnen'})
        body = h.split('<body>', 1)[1]
        check('Schriftlich Stufe 4: Expertenaufgaben mit fehlenden Ziffern', 'Expertenaufgaben: Ziffern fehlen' in body and body.count('class="sr-q"') >= 8)
        check('Schriftlich: Übertragszeile mit Kästchen in jeder Aufgabe', body.count('class="sr-cb"') >= 9)
        # X7: Geld, Zerlegen, Über 10, Uhr – neue Arten erscheinen auf den Blättern
        for t, o, want in (('M:geld', {'zr': 100, 'n': 24}, ['Kreise genau so viel Geld ein', 'Reicht das Geld?', 'Was ist teurer?']), ('M:zerlegen', {'zr': 20, 'n': 24}, ['Zahlenhaus', 'Schüttelbox']),
                           ('M:ueber10', {'zr': 20, 'n': 20, 'wop': 'mix'}, ['10 voll', 'Rechne erst bis 10']), ('U:U2', {'n': 24}, ['Verbinde Uhr und Uhrzeit.', 'Tagesablauf']),
                           ('L:L3', {'n': 24}, ['Welche Bilder fangen mit diesem Buchstaben an?', 'Verbinde Bild und Anfangsbuchstabe.']), ('W:W2', {'n': 24}, ['Verbinde Bilder, die gleich anfangen.']),
                           ('W:W1', {'n': 24}, ['Spure das Wort nach.', 'auswendig']), ('W:W5', {'n': 24}, ['Kreise die Merkstelle ein', 'Markiere die Merkstelle']), ('P:P1', {'n': 24}, ['Verbinde mit der passenden Zahl von Silben.']),
                           ('M:malen', {'zr': 20}, ['Male jedes Feld in der Farbe des Ergebnisses an.', '= <i style'])):
            h = await b(t, o)
            check(f'{t}: neue Arten {want[0][:25]} …', all(w in h for w in want), str([w for w in want if w not in h]))
        # Heft (Stefan 29.11. morgens): Arten nacheinander über mehrere Seiten; Beispiel auf der Einstiegsseite ganz ausgefüllt
        await pg.evaluate("() => { app.heft.items = []; Object.assign(app.heft, {weg:'bereich', bfach:'M', ber:'M|1000', von:'M|1000|IV', bis:'M|1000|V', pages:16}); openHeftZone('none'); app.heft.weg = 'bereich'; renderSheets(); }")
        await pg.wait_for_timeout(300); await pg.click('#hf-zone')
        await pg.wait_for_function("app.heft.items.length > 0 && !document.querySelector('#hf-zone').disabled", timeout=300000)
        it = await pg.evaluate("app.heft.items.map(i => ({k: i.kind, t: i.title, sx: i.html.includes('class=\"sx\"'), st: i.html.includes('ab-strip'), v: (i.html.match(/ab-bsp-v/g) || []).length + (i.html.match(/class=.ab-rw sx-kw.>/g) || []).length*4, intro: /So geht es:/.test(i.html)}))")
        u = [x for x in it if x['k'] == 'ueben' and x['t'].startswith('Unterschiede')]
        seq = ''.join('S' if x['sx'] and not x['st'] else 'Z' if x['st'] and not x['sx'] else 'M' for x in u)
        check('Heft: erst Sachaufgaben-Seiten, dann Zahlenstrahl-Seiten (keine gemischten Seiten)', re.fullmatch(r'S+Z+', seq) is not None, seq)
        e = [x for x in it if x['k'] == 'einstieg']
        check('Einstieg: „So geht es:“, Beispiel mit ausgefüllten Kästen', all(x['intro'] for x in e) and all(x['v'] >= 1 for x in e) and any(x['v'] >= 4 for x in e), str([(x['t'], x['v']) for x in e]))
        # X5: Plus-Kapitel enden mit Entdecken (Päckchen) und Anwenden (Sachaufgaben)
        await pg.evaluate("() => { app.heft.items = []; Object.assign(app.heft, {weg:'bereich', bfach:'M', ber:'R', von:'R|R2', bis:'R|R2', pages:12}); openHeftZone('none'); app.heft.weg = 'bereich'; renderSheets(); }")
        await pg.wait_for_timeout(300); await pg.click('#hf-zone')
        await pg.wait_for_function("app.heft.items.length > 0 && !document.querySelector('#hf-zone').disabled", timeout=300000)
        ti = await pg.evaluate("app.heft.items.filter(i => i.kind === 'ueben').map(i => i.title)")
        check('Heft: Plus-Kapitel mit „Entdecken“ (Päckchen) und „Anwenden“ (Sachaufgaben) am Ende', len(ti) >= 4 and 'Päckchen' in ti[-2] and 'Sachaufgaben' in ti[-1], str(ti[-3:]))
        await br.close()
    print('FEHLER' if ERR else 'alles ok', ERR)

asyncio.run(main())
