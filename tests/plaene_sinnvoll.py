"""Erzeugte Inhalte ergeben Sinn (Stefan, 26.11.2026: Stundenplan „Montag nur Deutsch, Dienstag nur Mathe“, „Klasse 2a“ in der Hauptstufe).
- Stundenplan: nicht jeden Tag dasselbe Fach in derselben Stunde, Klasse und Fächer passend zur Stufe (Hauptstufe: AES, Technik, WBO …),
  Sport als Doppelstunde, Antwort „Wie oft ist … in der Woche?“ stimmt
- „Stimmt das?“: als falsch gemeinte Sätze sind wirklich falsch (nicht „Mit dem Messer kann man Papier schneiden“)
- Was steht (Kerze, Tasse, Glas …), steht nicht unter dem Tisch
- Angebot mit Packung, „Hier ist ein Punkt.“ (Stefan 14.12.2026)
- Fahrplan: Schulbeginn endet auf 0 oder 5, genau ein Bus ist der letzte pünktliche (Stefan 16.12.2026)"""
import asyncio
from common import URL, launch
from playwright.async_api import async_playwright

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

async def main():
    async with async_playwright() as p:
        br = await launch(p); pg = await br.new_page()
        pg.on('pageerror', lambda e: (ERR.append('pageerror'), print('ERR [pageerror]', e)))
        await pg.goto(URL); await pg.wait_for_timeout(400)
        r = await pg.evaluate("""() => { const out = {}, keep = settings.world;
            for(const w of ['GS', 'HS']){ settings.world = w; const res = [];
              for(let k = 0; k < 40; k++){ const d = docTimetable(), doc = new DOMParser().parseFromString(d.html, 'text/html');
                const rows = [...doc.querySelectorAll('tbody tr')].map(tr => [...tr.querySelectorAll('td')].map(td => td.textContent));
                const cls = doc.querySelector('.dc-h').textContent, cols = rows[0].length;
                const sameCol = [...Array(cols).keys()].some(h => rows.every(r => r[h] === rows[0][h]));
                const sport = rows.filter(r => r.join(',').includes('Sport,Sport')).length === 1;
                const q = d.qs.find(x => /Wie oft ist/.test(x[1])), f = q[1].match(/Wie oft ist (\\S+)/)[1], c = rows.flat().filter(x => x === f).length;
                res.push({sameCol, cls, sport, countOk: q[2][0] === `${c}-mal`, subj: [...new Set(rows.flat())]}); }
              out[w] = res; }
            settings.world = keep;
            const yn = []; for(let k = 0; k < 400; k++){ const [s, yes, n] = factSentence(); if(!yes) yn.push([s, n]); }
            const badYn = yn.filter(([s, n]) => (TOOL_ALSO[n] || []).some(a => s.includes(`kann man ${a}.`)) || /(Mütze ist nass|Kerze ist dunkel|Pizza ist eckig)/.test(s)).map(x => x[0]);
            const steht = Object.keys(SCENE_OBJ).filter(o => SCENE_OBJ[o] === 'steht'), under = [];
            for(const o of steht) for(let k = 0; k < 30; k++) if(scenePos(o) === 'unter') under.push(o);
            return {out, badYn: [...new Set(badYn)], under: [...new Set(under)]}; }""")
        for w in ['GS', 'HS']:
            res = r['out'][w]
            check(f'{w}: kein Fach jeden Tag in derselben Stunde', not any(x['sameCol'] for x in res), str(sum(x['sameCol'] for x in res)))
            check(f'{w}: Sport als Doppelstunde an einem Tag', all(x['sport'] for x in res))
            check(f'{w}: „Wie oft …?“ richtig gezählt', all(x['countOk'] for x in res))
            nums = {int(''.join(ch for ch in x['cls'] if ch.isdigit())) for x in res}
            subj = set().union(*[set(x['subj']) for x in res])
            if w == 'GS':
                check('GS: Klassen 1–4', nums <= {1, 2, 3, 4}, str(nums))
                check('GS: Fächer der Grundstufe', subj <= {'Deutsch', 'Mathe', 'Sachunterricht', 'Musik', 'Kunst', 'Sport', 'Religion'}, str(subj))
            else:
                check('HS: Klassen 5–9', nums <= {5, 6, 7, 8, 9}, str(nums))
                check('HS: Fächer der Hauptstufe (mit AES, Technik, WBO)', {'AES', 'Technik', 'WBO'} <= subj and 'Sachunterricht' not in subj, str(subj))
        check('„Stimmt das?“: falsche Sätze sind wirklich falsch', not r['badYn'], str(r['badYn'][:5]))
        check('Was steht, steht nicht unter dem Tisch', not r['under'], str(r['under']))
        # Stefan 14.12.2026: Angebote nennen die Packung (Saft in Flaschen), keine Frage „bei einem Stück“; „Hier ist ein Punkt.“ statt „Hier sind 1 Punkte.“
        o = await pg.evaluate("""() => { const out = []; for(const w of ['GS', 'HS', 'BSS']){ settings.world = w; for(let i = 0; i < 40; i++){ const d = docOffer(); out.push([d.html.includes('dc-unit'), d.qs.map(q => q[1]).join(' | ')]); } } return out; }""")
        check('Angebot: Packung auf dem Zettel, keine Frage nach „Stück“', all(u and 'Stück' not in q for u, q in o), str([q for u, q in o if not u or 'Stück' in q][:3]))
        tw = await pg.evaluate("[fmtTwin({kern:true}, {a:1, b:10}).prompt, fmtTwin({kern:true}, {a:4, b:10}).prompt]")
        check('Zwilling: Einzahl bei 1 Punkt', tw[0].startswith('Hier ist ein Punkt.') and tw[1].startswith('Hier sind 4 Punkte.'), str(tw))
        # Komplettcheck 24.12.2026: Plus und Minus mit 1 („Lege einen orangen Punkt dazu“, nicht „1 orange Punkte“)
        ein = await pg.evaluate("""() => { const out = []; setCtx('practice'); app.range = 10; for(const [m, a, b] of [['add', 9, 1], ['add', 7, 2], ['sub', 9, 1], ['sub', 9, 2]]){ app.mode = m; app.tasks[m] = blankTask(); app.range = 10; for(let i = 0; i < 400; i++){ startRandom(); if(task().b === b) break; } out.push([m, task().b, document.querySelector('#prompt').textContent]); } return out; }""")
        check('Plus und Minus: Einzahl bei 1', all(('einen' in t) == (b == 1) and ' 1 ' not in t for _, b, t in ein) and [b for _, b, _ in ein] == [1, 2, 1, 2], str(ein))
        # Stefan 16.12.2026: „Du musst um 7:28 in der Schule sein“ ist unrealistisch → Schulbeginn auf 0 oder 5; Antwort eindeutig
        bus = await pg.evaluate(r"""() => { const out = []; for(let i = 0; i < 200; i++){ const d = docBus(), doc = new DOMParser().parseFromString(d.html, 'text/html');
            const rows = [...doc.querySelectorAll('tbody tr')], cells = r => [...r.querySelectorAll('td')].map(td => td.textContent), min = t => { const [h, m] = t.split(':'); return +h*60 + +m; };
            const dep = cells(rows[0]), arr = cells(rows[rows.length - 1]).map(min), q = d.qs.find(x => /in der Schule sein/.test(x[1]));
            const t = q[1].match(/um (\d+:\d+) in der Schule/)[1], dl = min(t), ok = arr.map((a, k) => a <= dl ? k : -1).filter(k => k >= 0);
            const last = ok[ok.length - 1], right = `der Bus um ${dep[last]}`;
            out.push({t, five: dl % 5 === 0, right: q[2][0] === right, gap: arr[last] <= dl - 2 && (arr[last + 1] ?? 1e9) >= dl + 3}); } return out; }""")
        check('Fahrplan: Schulbeginn endet auf 0 oder 5', all(x['five'] for x in bus), str([x['t'] for x in bus if not x['five']][:5]))
        check('Fahrplan: richtige Antwort ist der letzte pünktliche Bus', all(x['right'] and x['gap'] for x in bus), str([x for x in bus if not (x['right'] and x['gap'])][:3]))
        print('Fehler:', ERR or 'keine')
        await br.close()
        if ERR: raise SystemExit(1)

asyncio.run(main())
