"""Daten lesen T1–T5 (KC-F12, Stefans OK 22.12.2026, 19:18; BP GENT 2.1.4): Strichliste lesen und führen, Tabelle, Säulen, Diagramm mit Skala.
- Bild und Lösung passen zusammen: Striche und Säulen werden aus der Zeichnung nachgezählt; größte und kleinste Zahl sind eindeutig.
- T2 mit echtem Tippen, Vormachen löst jede Art richtig, typische Fehler stehen im Protokoll, eigener kurzer Test mit Vormachen,
  Lernstand/ILEB/Lernlandkarte, Blätter (Beispiel im Heft ausgefüllt), Heft-Kapitel; TR und TX gehören nicht zu T."""
import asyncio, sys
from common import URL, launch, FOKUS_AUS
from playwright.async_api import async_playwright

RES = []
def chk(name, cond, info=''):
    RES.append(bool(cond)); print(('ok     ' if cond else 'FEHLER ') + f'[{name}] {info if not cond else ""}')

GEN = r"""() => { const bad = new Set(), P = h => new DOMParser().parseFromString(h, 'text/html'); app.ctx = 'practice';
  const tally = svg => (svg.querySelector('path').getAttribute('d').match(/M/g) || []).length;
  const bars = d => { const svg = d.querySelector('svg.da-ch'), ls = [...svg.querySelectorAll('text[text-anchor=end]')].map(t => [+t.textContent, +t.getAttribute('y') - 6]).sort((a, b) => a[0] - b[0]), [v0, y0] = ls[0], [v1, y1] = ls[1];
    return [...svg.querySelectorAll('rect.da-bar')].map(r => (y0 - +r.getAttribute('y'))/(y0 - y1)*(v1 - v0)); };
  for(const w of ['GS', 'HS', 'BSS']){ settings.world = w; for(const l of T_LEVELS){ const G = AXES.T.items[l]; if(!G[0]().kern) bad.add(l + ' ohne Kern');
    G.forEach((g, gi) => { for(let i = 0; i < 150; i++){ freshNew(); const it = g(), n = l + '/' + gi + '/' + w, d = P(it.html || '');
      if(it.type === 'strich'){ if(it.cnt.some((c, k) => it.things.filter(t => t.k === k).length !== c || c < 1)) bad.add(n + ' Anzahl'); if(it.things.length > 15) bad.add(n + ' zu viele'); if(!it.cnt.some(c => c >= 5)) bad.add(n + ' kein Bündel');
        if(evalItem(it, {}, []) !== null || !evalItem(it, {n: [...it.cnt]}, []).ok || evalItem(it, {n: it.cnt.map(c => c + 1)}, []).ok) bad.add(n + ' Wertung'); continue; }
      if(it.type === 'input'){ if(!evalItem(it, {}, it.fields.map(String)).ok || evalItem(it, {}, [String(it.fields[0] + 7)]).ok || !(it.fields[0] > 0) || !Number.isInteger(it.fields[0])) bad.add(n + ' Wertung ' + it.fields[0]); }
      const rows = [...d.querySelectorAll('.da-tb tr:not(.hd)')], ai = rows.findIndex(r => r.classList.contains('ask'));
      if(l === 'T1'){ const v = rows.map(r => tally(r.querySelector('svg.da-tl'))); if(Math.max(...v) > 20 || Math.min(...v) < 1) bad.add(n + ' Zahlenraum'); if(it.type === 'input' ? v[ai] !== it.fields[0] : rows[v.indexOf(Math.max(...v))].querySelector('.da-w').textContent !== it.options[it.correct].a || v.filter(x => x === Math.max(...v)).length > 1) bad.add(n + ' Striche ≠ Lösung'); }
      if(l === 'T3'){ const col = [...d.querySelectorAll('.hd th')].findIndex(x => x.classList.contains('ask')), num = r => [...r.querySelectorAll('td')].map(x => +x.textContent); if(it.type === 'input'){ if(num(rows[ai])[Math.max(0, col - 1)] !== it.fields[0]) bad.add(n + ' Tabelle ≠ Lösung'); }
        else { const v = rows.map(r => num(r)[0]), z = /wenigsten/.test(it.q) ? Math.min(...v) : Math.max(...v); if(v.filter(x => x === z).length !== 1 || rows[v.indexOf(z)].querySelector('.da-w').textContent !== it.options[it.correct].a) bad.add(n + ' Auswahl'); } }
      if(l === 'T4' || l === 'T5'){ const v = bars(d), names = [...d.querySelectorAll('svg.da-ch text[text-anchor=middle]')].map(x => x.textContent), qs = [...it.prompt.matchAll(/„(.+?)“/g)].map(x => v[names.indexOf(x[1])]), want = qs.length === 2 ? qs[0] - qs[1] : qs[0];
        if(Math.abs(want - it.fields[0]) > .01) bad.add(n + ` Säule ${want} ≠ ${it.fields[0]}`); if(l === 'T4' && Math.max(...v) > 10.01) bad.add(n + ' über 10'); }
    } }); } }
  settings.world = 'HS'; return [...bad].slice(0, 12); }"""

TEST = r"""() => { const run = (name, ok) => { const id = newId('p-'); data.profiles.push({id, name, created:1, updated:1, world:'HS'}); data.current = id; const demo = [], ev = evalItem; evalItem = () => ({ok: ok(app.diag.key, app.diag.answers.length), given:'', obs:[]});
    try { diagStart('T'); const seq = []; let g = 0; while(app.diag && !app.diag.done && g++ < 60){ const d = app.diag; if(seq.at(-1) !== d.key) seq.push(d.key); if(d.items[d.idx].demo){ demo.push(d.key); d.idx++; d.dm = null; } diagAnswer(false); }
      const m = matrixOf(id), rep = zoneReport(id, 'T'); return {seq: seq.map(k => k.slice(2)).join(), demo: demo.length, n: app.diag.nItems, m: T_KEYS.map(k => ({erreicht:'+', teilweise:'t', nicht:'-'})[m[k]?.status] || '.').join(''), z: rep.zones.map(z => z.key).join(), il: rep.ileb, map: mapRoutes(id).some(r => r.title === 'Daten'), id, html: subjectHtml(id, 'T', rep).length}; } finally { evalItem = ev; clearTimeout(app.diag?.timer); app.diag = null; app.mode = 'home'; } };
  const A = run('Kind A', () => true), B = run('Kind B', k => k !== 'T|T3'), C = run('Kind C', (k, n) => k !== 'T|T2' || n === 0);
  return {A, B, C, ch: testChoices(data.profiles.find(x => x.id === A.id)).find(c => c.sj === 'M').tests.map(t => t.l), sheet: sheetOk(zoneToSheet('T|T3')), tr: [testOfKey('TR|TR1'), testOfKey('TX|W7'), testOfKey('T|T1'), subjOfLvl('T3')].map(x => x || '-').join(),
    zone: guideZones(B.id, 'M').join(), kid: kidOffer('T|T3').title + (kidOffer('T|T3').sym ? '*' : ''), row: heftRow('T|T4').join()}; }"""


async def main():
    async with async_playwright() as p:
        b = await launch(p); errs = []
        ctx = await b.new_context(viewport={'width': 1180, 'height': 820}, is_mobile=True, has_touch=True); pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.add_init_script(FOKUS_AUS); await pg.goto(URL); await pg.wait_for_timeout(500)
        bad = await pg.evaluate(GEN); chk('Bild und Lösung passen zusammen', not bad, bad)

        # Leiste, Stufen, Tippen in T2
        await pg.evaluate("settings.vormachen = 'off'; setCtx('practice'); settings.subject = 'M'; app.mode = 'number'; render()")
        await pg.tap('#modes [data-daten]'); await pg.wait_for_timeout(200)
        chk('Leiste und fünf Stufen', await pg.locator('#ranges [data-rlvl^=T]').count() == 5 and await pg.evaluate("app.read.lvl") == 'T1')
        await pg.tap("#ranges [data-rlvl='T2']"); await pg.wait_for_timeout(200)
        cnt = await pg.evaluate("app.read.item.cnt")
        for i, c in enumerate(cnt):
            for _ in range(c + (1 if i == 0 else 0)): await pg.tap(f"[data-dar='{i}']")
        await pg.tap("[data-dat='0']"); chk('Bild bekommt einen Haken', await pg.locator('.da-th.ab').count() == 1)
        await pg.tap('#r-check'); await pg.wait_for_timeout(100); chk('ein Strich zu viel: rot', await pg.locator('.da-row.fb-no').count() == 1 and not await pg.evaluate("app.read.fb.ok"))
        await pg.tap("[data-dam='0']"); await pg.tap('#r-check'); await pg.wait_for_timeout(100)
        chk('richtig nach Verbesserung, im Protokoll', await pg.evaluate("app.read.fb.ok && (data.log.guest || []).at(-1).mode === 'daten'"))
        obs = await pg.evaluate("""() => { const f = (l, g, v) => { for(let i = 0; i < 80; i++){ const it = AXES.T.items[l][g](), x = v(it.fields[0]); if(x > 0 && x !== it.fields[0]){ const o = evalItem(it, {}, [String(x)]).obs; if(o.length) return o[0]; } } return ''; };
          return [f('T1', 2, n => n - Math.floor(n/5)), f('T5', 0, n => n/10), f('T4', 0, n => n - 1)]; }""")
        chk('typische Fehler benannt', obs == ['Querstrich nicht mitgezählt', 'Linien gezählt, nicht die Zahlen am Rand gelesen', 'eine Linie daneben'], obs)

        # Größe und Platz auf iPad, Computer und Handy; Kinderschrift im Diagramm mindestens 14 px
        for vw, vh in ((1148, 802), (1200, 760), (390, 844)):
            await pg.set_viewport_size({'width': vw, 'height': vh}); r = await pg.evaluate("""async () => { const o = []; for(const l of T_LEVELS) for(let g = 0; g < AXES.T.items[l].length; g++) for(let k = 0; k < 3; k++){ Object.assign(app.read, {lvl:l, item:null, nextGi:g, r:{}, fb:null}); render(); await new Promise(r => setTimeout(r, 60));
              const w = document.querySelector('.it-wrap'), st = document.querySelector('#stage').getBoundingClientRect(), id = l + '/' + g; if(w.scrollWidth > w.clientWidth + 2) o.push(id + ' zu breit'); if(innerWidth > 700 && w.scrollHeight > w.clientHeight + 3) o.push(id + ' zu hoch');
              const sm = [...document.querySelectorAll('#stage .da-th, #stage .da-add, #stage .da-un')].filter(x => { const q = x.getBoundingClientRect(); return Math.min(q.width, q.height) < (innerWidth > 700 ? 44 : 40); }); if(sm.length) o.push(id + ' Ziel zu klein');
              const t = [...document.querySelectorAll('.da-ch text')].map(x => x.getBoundingClientRect().height); if(innerWidth > 700 && t.length && Math.min(...t) < 15) o.push(id + ' Schrift klein ' + Math.min(...t)); } return [...new Set(o)]; }""")
            chk(f'passt auf {vw}×{vh}', not r, r)
        await pg.set_viewport_size({'width': 1180, 'height': 820})

        # Vormachen
        await pg.evaluate("settings.vormachen = 'on'")
        for l, g in (('T1', 0), ('T2', 0), ('T4', 1)):
            await pg.evaluate(f"Object.assign(app.read, {{lvl:'{l}', item: AXES.T.items['{l}'][{g}](), r:{{}}, fb:null}}); rdDemoStart(); renderRead()")
            await pg.wait_for_function("app.read.demoEnd === true", timeout=30000)
            chk(f'Vormachen {l}', await pg.evaluate("evalItem(app.read.item, app.read.r, (app.read.r.vals || [])).ok"))

        # Test, Lernstand, ILEB
        await pg.evaluate("settings.vormachen = 'off'"); r = await pg.evaluate(TEST)
        chk('Test: alles gelingt', r['A']['seq'] == 'T1,T2,T3,T4,T5' and r['A']['m'] == '+++++' and r['A']['demo'] == 5 and r['A']['n'] == 10, r['A'])
        chk('Test: bei „nicht“ ist Schluss', r['B']['seq'] == 'T1,T2,T3' and r['B']['m'] == '++-..' and r['B']['z'] == 'T|T3' and 'T|T3' in r['zone'], [r['B'], r['zone']])
        chk('Test: eine von drei = teilweise, geht weiter', r['C']['m'] == '+t+++' and r['C']['z'] == 'T|T2', r['C'])
        chk('ILEB mit Bildungsplan und Material', '2.1.4' in r['B']['il']['bp'] and 'Am Material' in r['B']['il']['massnahmen'], r['B']['il'])
        chk('Lernlandkarte, Lernstand, Testauswahl, Blatt', r['A']['map'] and r['A']['html'] > 500 and any('Daten' in x for x in r['ch']) and r['sheet'], r)
        chk('TR und TX gehören nicht zu Daten', r['tr'] == '-,-,T,M', r['tr'])
        chk('Kindertitel und Bild, nächste Stufe', r['kid'] == 'Tabellen lesen*' and r['row'] == 'T|T5', [r['kid'], r['row']])
        # echter Ablauf mit Vormachen im Test
        await pg.evaluate("data.current = null; diagStart('T')"); await pg.wait_for_timeout(200); await pg.tap('#d-start')
        await pg.wait_for_function("app.diag.dm?.end === true", timeout=20000); chk('im Test wird die Lösung vorgemacht', await pg.evaluate("document.querySelector('#stage .dg-in').value === String(app.diag.items[0].fields[0])"))
        await pg.evaluate("document.querySelector('#d-go').click()"); await pg.wait_for_timeout(100); await pg.evaluate("document.querySelector('#stage .dg-in').value = String(app.diag.items[app.diag.idx].fields[0])"); await pg.tap('#d-next'); await pg.wait_for_timeout(100)
        chk('Antwort zählt', await pg.evaluate("app.diag.answers.length === 1 && app.diag.answers[0].ok")); await pg.evaluate("leaveMode(); data.current = null; app.mode = 'home'; render()")

        # Blätter und Beispiel im Heft
        r = await pg.evaluate("""() => { const bad = []; for(const w of ['GS', 'HS', 'BSS']){ settings.world = w; for(const [k, d] of Object.entries(T_SHEETS)) d.gens.forEach((g, gi) => { for(let i = 0; i < 25; i++){ freshNew(); const t = g(); if(!t.k || !t.a) bad.push(k + gi); if(/undefined|NaN|\\[object/.test(t.body + t.a)) bad.push(k + gi + ' Text'); } }); } settings.world = 'HS';
          const ex = {}; for(const [k, d] of Object.entries(T_SHEETS)){ const t = d.gens[0](), e = document.createElement('div'); e.innerHTML = '<div class="ab-body">' + t.body + '</div>'; bspFill(e, t.a); ex[k] = [e.querySelectorAll('.ab-bsp-v').length, e.querySelectorAll('[data-tally] svg').length, e.querySelectorAll('[data-dafill] rect[fill="#c9c9c9"]').length, !!e.querySelector('.ab-bsp-sol')]; } return {bad: [...new Set(bad)], ex}; }""")
        chk('Blätter ohne Lücken', not r['bad'], r['bad'])
        chk('Beispiel ausgefüllt', r['ex']['T1'] == [4, 0, 0, False] and r['ex']['T2'][:2] == [3, 3] and r['ex']['T4'][0] == 3 and r['ex']['T4M'][2] == 4, r['ex'])
        r = await pg.evaluate("""async () => { Object.assign(app.heft, {weg:'bereich', bfach:'M', ber:'T', von:'T|T1', bis:'T|T5', pages:16, welt:'HS'}); const P = heftPlan('none'); await heftMake('none'); const t = JSON.stringify(app.heft.items || []); return {ch: P.chapters.filter(c => c.pages).length, back: P.back, n: (app.heft.items || []).length, ok: t.includes('Säulendiagramm') && !t.includes('undefined')}; }""")
        chk('Heft mit Kapiteln „Daten“ und Nachguckseite', r['ch'] >= 4 and r['back'] == 'da' and r['n'] >= 12 and r['ok'], r)
        chk('keine Fehler', not errs, errs[:4]); await b.close()
    print(f'{sum(RES)}/{len(RES)} ok'); sys.exit(0 if all(RES) else 1)

asyncio.run(main())
