"""Wortarten mit Montessori-Zeichen (Arbeitspaket WA, Stefan 21.12.2026): eindeutige Zuordnung der Sätze, Tafel (Satz-Baukasten),
Üben A1–A6 (Antippen, Ziehen, Rückmeldung, Vormachen), Wortarten-Test mit Lernstand und ILEB, Arbeitsblätter, Legeblatt, Heft, L11."""
import asyncio, sys
from common import URL, launch, FOKUS_AUS
from playwright.async_api import async_playwright

RES = []
def chk(name, cond, info=''):
    RES.append(bool(cond)); print(('ok     ' if cond else 'FEHLER ') + f'[{name}] {info if not cond else ""}')


async def drag(pg, src, dst):
    a, b = await pg.locator(src).bounding_box(), await pg.locator(dst).bounding_box()
    x0, y0, x1, y1 = a['x'] + a['width']/2, a['y'] + a['height']/2, b['x'] + b['width']/2, b['y'] + b['height']/2
    await pg.mouse.move(x0, y0); await pg.mouse.down()
    for k in range(1, 9): await pg.mouse.move(x0 + (x1 - x0)*k/8, y0 + (y1 - y0)*k/8)
    await pg.mouse.up(); await pg.wait_for_timeout(450)


async def main():
    async with async_playwright() as p:
        b = await launch(p); errs = []
        pg = await b.new_page(viewport={'width': 1366, 'height': 768}); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)

        # 1 Zuordnung
        r = await pg.evaluate("""() => { const S = t => (waTag(t) || ['?']).map(k => k || '-').join('');
          return {own: WA_SENT.filter(x => !waTag(x.t)).map(x => x.t),
            ja: ['Am Morgen fahre ich mit dem Bus zur Schule.', 'Der kleine Hund schläft auf dem Sofa.', 'Das Auto ist rot.', 'Nach der Arbeit trinkt Lea eine Tasse Tee.'].map(S),
            nein: ['Ich räume auf.', 'Mia lacht laut.', 'Tom zieht seine Jacke an.', 'Wir kaufen Milch und Brötchen ein.', 'Morgen früh fahren wir mit dem Zug in die Stadt.', 'Das ist ein Hund.', 'Xaver zwirbelt den Bart.', ''].filter(t => waTag(t)),
            pool: ['GS', 'HS', 'BSS'].map(w => { settings.world = w; return Math.min(waPool('NV', {hi:5}).length, waPool('RN', {lo:4, hi:7}).length, waPool('A', {act:false}).length, waPool('NVRA', {hi:5}).length, ...['kurz', 'mittel', 'lang'].map(l => tsWaBank(l).length)); })}; }""")
        chk('eigene Sätze eindeutig', not r['own'], r['own'])
        chk('Zuordnung', r['ja'] == ['-NV--RN-N', 'RANV-RN', 'RNVA', '-RNVNRNN'], r['ja'])
        chk('nicht eindeutig → nicht geprüft', not r['nein'], r['nein'])
        chk('genug Sätze je Themenwelt', min(r['pool']) >= 8, r['pool'])

        # 2 Tafel
        await pg.click("[data-ctx='class']"); await pg.click(".wz-body [data-ctool='tsatz']"); await pg.wait_for_timeout(250)
        await pg.evaluate("app.ts.len = 'lang'; tsSet('Am Morgen fahre ich mit dem Bus zur Schule.'); render()")
        SZ = "[...document.querySelectorAll('#stage .ts-line .ts-card, #stage .wa-t')].map(x => { const r = x.getBoundingClientRect(); return Math.round(r.width) + 'x' + Math.round(r.height); }).join()"
        await pg.click('#ts-sol'); await pg.wait_for_timeout(100); aus = await pg.evaluate(SZ)
        chk('ausgeschaltet: nichts von Wortarten außer dem Schalter', await pg.locator('.wa-board, [data-watool]').count() == 0 and await pg.get_attribute('#ts-wa', 'aria-pressed') == 'false')
        await pg.click('#ts-wa'); await pg.wait_for_timeout(150)
        chk('Wortkarten bleiben gleich groß', aus and aus == await pg.evaluate(SZ), aus)
        chk('vier Zeichen', await pg.locator('.wa-board [data-wat]').count() == 4)
        await pg.click("[data-waw='1']"); await pg.click("[data-waw='6']"); await pg.click("[data-wat='V']"); await pg.click("[data-waw='3']"); await pg.click('#ts-wacheck')
        chk('falsches Zeichen rot', await pg.evaluate("[...document.querySelectorAll('.wa-w.fb-no')].map(x => x.dataset.waw).join()") == '3')
        await pg.click('#ts-waundo'); await drag(pg, "[data-wat='V']", "[data-waw='2']")
        chk('Zurück und Ziehen', await pg.evaluate("JSON.stringify(app.ts.waM)") == '{"1":"N","2":"V","6":"N"}', await pg.evaluate("JSON.stringify(app.ts.waM)"))
        await pg.click('#ts-wacheck'); chk('fehlende werden gezählt', '2 Zeichen fehlen' in await pg.evaluate("document.body.innerText"))
        await pg.click("[data-watool='R']"); await pg.click("[data-watool='A']"); await pg.wait_for_timeout(100)
        chk('Lehrkraft wählt Zeichen', await pg.evaluate("waTools().join('')") == 'NV' and await pg.locator('.wa-board [data-wat]').count() == 2)
        await pg.click("[data-wat='N']"); await pg.click("[data-waw='8']"); await pg.click('#ts-wacheck')
        chk('alles richtig', 'Alle Zeichen stimmen' in await pg.evaluate("document.body.innerText"))
        await pg.click('#ts-new'); await pg.click('#ts-sol'); await pg.wait_for_timeout(100)
        chk('nächster Satz gleich mit Zeichen und eindeutig', await pg.evaluate("!!document.querySelector('.wa-board') && !!waTag(app.ts.text)"))
        await pg.evaluate("tsSet('Ich räume auf.'); render()"); await pg.click('#ts-sol'); await pg.wait_for_timeout(100)
        chk('nicht eindeutiger Satz: frei, ohne Prüfen', await pg.locator('#ts-wacheck').count() == 0 and await pg.locator('#ts-wasol').count() == 0 and 'prüft die App nicht' in await pg.evaluate("document.body.innerText"))
        await pg.click('#ts-wa'); chk('Schalter: ganz aus', await pg.locator('.wa-board, [data-watool]').count() == 0 and await pg.locator('.ts-card.in').count() == 3)
        await pg.click('#ts-wa'); await pg.click("[data-watool='N']"); await pg.click("[data-watool='V']"); await pg.wait_for_timeout(100)
        chk('letztes Zeichen abgewählt = ganz aus', await pg.evaluate("!settings.tsWa && waTools().length === 4") and await pg.locator('.wa-board').count() == 0)

        # 3 Üben
        ctx = await b.new_context(viewport={'width': 1180, 'height': 820}, is_mobile=True, has_touch=True); ip = await ctx.new_page(); ip.on('pageerror', lambda e: errs.append(str(e)))
        await ip.add_init_script(FOKUS_AUS); await ip.goto(URL); await ip.wait_for_timeout(500)
        bad = await ip.evaluate("""() => { const bad = []; app.ctx = 'practice';
          for(const w of ['GS', 'HS', 'BSS']){ settings.world = w; for(const l of A_LEVELS){ const G = AXES.A.items[l]; if(G.length < 3) bad.push(l + ' < 3 Arten'); if(!G[0]().kern) bad.push(l + ' ohne kern');
            G.forEach((g, gi) => { for(let i = 0; i < 40; i++){ freshNew(); const it = g(); if(it.type !== 'mark') continue;
              if(it.words.length !== it.ks.length) bad.push(l + gi + ' Länge'); const sol = waSolve(it); if(!Object.keys(sol).length) bad.push(l + gi + ' leer: ' + it.label);
              if(!evalItem(it, {m: sol}, []).ok) bad.push(l + gi + ' Lösung falsch: ' + it.label); if(evalItem(it, {}, []) !== null) bad.push(l + gi + ' leer zählt');
              if(it.list && new Set(it.words).size !== 6) bad.push(l + gi + ' doppelt: ' + it.words); } }); } }
          return [...new Set(bad)].slice(0, 10); }""")
        chk('Aufgaben A1–A6 lösbar', not bad, bad)
        await ip.evaluate("setCtx('practice'); settings.subject = 'D'; app.mode = 'read'; Object.assign(app.read, {lvl:'A3', item: waItem('NV', 'Der kleine Hund bellt.'), r:{}, fb:null, tries:0, demo:false}); render()"); await ip.wait_for_timeout(200)
        chk('Leiste: Gruppe Wortarten', await ip.locator("#modes [data-lvl^='A']").count() == 7)
        await ip.tap("#stage [data-waw='0']"); await ip.tap('#r-check'); await ip.wait_for_timeout(150)
        chk('Hinweis zum falschen Zeichen', 'Nomen schreibt man groß' in await ip.evaluate("document.body.innerText"))
        await ip.tap("#stage [data-waw='0']"); await ip.tap("#stage [data-waw='2']"); await ip.tap("#stage [data-wat='V']"); await ip.tap("#stage [data-waw='3']"); await ip.tap('#r-check'); await ip.wait_for_timeout(150)
        chk('richtig nach Verbesserung', await ip.evaluate("app.read.fb?.ok === true") and await ip.evaluate("(data.log.guest || []).at(-1)?.mode") in ('wortart', None))
        size = await ip.evaluate("""() => { const o = []; for(const t of ['Eine kleine Maus läuft durch das Haus.', 'Der Hausmeister repariert mit dem Hammer den Stuhl.']){ Object.assign(app.read, {item: waItem('NVRA', t), r:{}, fb:null}); renderRead(); const w = document.querySelector('.it-wrap'), sm = [...document.querySelectorAll('.wa-w,.wa-b')].some(x => { const b = x.getBoundingClientRect(); return b.width < 40 || b.height < 40; }); o.push(w.scrollHeight - w.clientHeight > 2 || sm); } return o; }""")
        chk('passt auf die Fläche, Ziele groß genug', size == [False, False], size)

        # 3b Schreibweise GROSS/klein und Sortieren (Stefan 21.12.2026, 18:41)
        r = await ip.evaluate("""() => { settings.vormachen = 'off'; const R = app.read, out = {}, solve = () => { readSolve(R); readCheck(); }, go = l => { Object.assign(R, {lvl: l, item:null, streak:0, miss:0}); render(); };
          const text = () => document.querySelector('.wa-line, .bz')?.innerText || '';
          go('A6'); out.start = !R.item.cs; for(let i = 0; i < 5; i++){ if(i) readNew(); solve(); }
          out.g = waCsOf(waMem()); let up = 0, low = 0, back = 0, notes = 0;
          for(let i = 0; i < 15; i++){ waMem().ok = 0; readNew(); const w = R.item.words.join(' '); if(w === w.toUpperCase() && !w.includes('ß')) up++; if(document.querySelector('.wa-note')) notes++; solve(); if(text().replace(/\\s+/g, ' ').trim() === R.item.orig.join(' ')) back++; }
          out.up = up; out.notes = notes; out.back = back;
          Object.assign(waMem(), {cs:2, ok:0}); for(let i = 0; i < 15; i++){ readNew(); const w = R.item.words.join(' '); if(w === w.toLowerCase()) low++; } out.low = low;
          for(let i = 0; i < 3; i++){ readNew(); R.r.m = {0: R.item.ks[0] === 'V' ? 'N' : 'V'}; readCheck(); } out.down = waCsOf(waMem()); out.tip = !document.body.innerText.includes('Nomen schreibt man groß');
          Object.assign(waMem(), {csFix:'n', cs:0, ok:0}); for(let i = 0; i < 6; i++){ readNew(); solve(); } out.fix = waCsOf(waMem()); waMem().csFix = null;
          const names = new Set(); let bad = []; for(const c of ['n', 'g', 'k']) for(const n of [2, 3, 4]) for(let i = 0; i < 40; i++){ const it = waSortItem(n, c), r = {place: it.things.map(t => t.box)}; it.things.forEach(t => names.add(t.a)); if(!evalItem(it, r, []).ok || it.boxes.length !== n || new Set(it.things.map(t => t.box)).size !== n || new Set(it.things.map(t => t.a.toLowerCase())).size !== it.things.length) bad.push(it.label); }
          out.bad = bad.slice(0, 3); const lc = l => l.map(w => w.toLowerCase()), S = WA_SORT, N = new Set(lc(S.N)); out.dop = [...S.V, ...S.Vi, ...S.A, ...S.R].filter(w => N.has(w)); out.heikel = [...names].filter(w => /^(essen|lesen|laufen|trinken|schreiben|kochen|spielen|fliegen|laut|alt|süß|klein|rot|blau|sucht)$/i.test(w));
          go('AS'); const ns = []; for(let i = 0; i < 22; i++){ if(i) readNew(); ns.push(R.item.boxes.length + R.item.cs); solve(); } out.ns = [...new Set(ns)].join(); 
          const p = {id:'p-wa', name:'Kind A', created:1, updated:1, world:'HS'}; data.profiles.push(p); data.current = p.id; go('AS'); for(let i = 0; i < 5; i++){ if(i) readNew(); solve(); } out.save = p.ladder?.['wa|AS']?.n; out.log = data.log[p.id].at(-1).mode + '|' + data.log[p.id].at(-1).lvl; out.gast = waMem('AS').n;
          out.stat = document.querySelectorAll('[data-wast]').length; data.current = null; data.profiles.pop(); delete data.log[p.id]; go('A3'); return out; }""")
        chk('Steigerung normal → GROSS', r['start'] and r['g'] == 'g', r)
        chk('alles GROSS mit Hinweis, nach der Lösung richtig geschrieben', r['up'] == 15 and r['notes'] == 15 and r['back'] == 15, r)
        chk('alles klein', r['low'] == 15, r)
        chk('nach 3 Fehlern zurück, Hinweis ohne „schreibt man groß“', r['down'] == 'g' and r['tip'], r)
        chk('festgelegte Schrift bleibt', r['fix'] == 'n', r)
        chk('Sortieren lösbar, Wörter eindeutig', not r['bad'] and not r['dop'] and not r['heikel'], r)
        chk('Sortieren: 2 → 3 → 4 Kisten → GROSS → klein', r['ns'] == '2n,3n,4n,4g,4k', r['ns'])
        chk('je Kind gemerkt und im Protokoll', r['save'] == 3 and r['log'] == 'wortart|AS' and r['stat'] == 2, r)
        await ip.evaluate("Object.assign(app.read, {lvl:'AS', item: waSortItem(3, 'k'), r:{}, fb:null, tries:0}); render()"); await ip.wait_for_timeout(200)
        box = await ip.evaluate("app.read.item.things.map(t => t.box)")
        await ip.tap("#stage [data-bzt='0']"); await ip.tap(f"#stage [data-bzb='{(box[0] + 1) % 3}']")
        for i in range(1, len(box)): await ip.tap(f"#stage [data-bzt='{i}']"); await ip.tap(f"#stage [data-bzb='{box[i]}']")
        await ip.tap('#r-check'); await ip.wait_for_timeout(200)
        chk('falsch einsortiert: rot mit Hinweis', await ip.locator('#stage .bz-small.fb-no').count() == 1 and 'rote Wort' in await ip.evaluate("document.body.innerText"))
        await drag(ip, "#stage [data-bzd='t0']", f"#stage [data-bzdrop='box{box[0]}']"); await ip.tap('#r-check'); await ip.wait_for_timeout(200)
        chk('Ziehen in die richtige Kiste', await ip.evaluate("app.read.fb?.ok === true"))
        await ip.evaluate("settings.vormachen = 'on'; Object.assign(app.read, {item: waSortItem(2), r:{}, fb:null}); rdDemoStart(); renderRead()")
        await ip.wait_for_function("app.read.demoEnd === true", timeout=30000); chk('Vormachen sortiert alles', await ip.evaluate("evalItem(app.read.item, app.read.r, []).ok"))

        chk('Wortliste auf dem Blatt darf umbrechen (Große Aufgaben)', await ip.evaluate("['N', 'V', 'A'].every(k => /<\\/span> <span>/.test(JSON.stringify(waCirc(k)).replace(/\\\\/g, '')))"))
        # 4 Vormachen
        await ip.evaluate("settings.vormachen = 'on'; Object.assign(app.read, {lvl:'A3', item: waItem('NV', 'Der Hund bellt.'), r:{}, fb:null}); rdDemoStart(); renderRead()")
        await ip.wait_for_function("app.read.demoEnd === true", timeout=20000)
        chk('Vormachen setzt alle Zeichen', await ip.evaluate("JSON.stringify(app.read.r.m)") == '{"1":"N","2":"V"}')

        # 5 Test, Lernstand, ILEB, Lernlandkarte
        r = await ip.evaluate("""() => { const run = (name, ok) => { const id = newId('p-'); data.profiles.push({id, name, created:1, updated:1, world:'HS'}); data.current = id;
              const ev = evalItem; evalItem = () => ({ok: ok(app.diag.key), given:'', obs:[]}); try { diagStart('A'); const seq = []; let g = 0; while(app.diag && !app.diag.done && g++ < 60){ if(seq.at(-1) !== app.diag.key) seq.push(app.diag.key); diagAnswer(false); } const m = matrixOf(id), rep = zoneReport(id, 'A');
                return {seq: seq.map(k => k.slice(2)).join(), n: app.diag.nItems, m: A_KEYS.map(k => ({erreicht: m[k]?.quelle === 'abgeleitet' ? 'a' : '+', teilweise:'t', nicht:'-'})[m[k]?.status] || '.').join(''), z: rep.zones.map(z => z.key).join(), il: rep.ileb, map: mapRoutes(id).some(r => r.title === 'Wortarten'), id}; } finally { evalItem = ev; app.diag = null; app.mode = 'home'; } };
          const A = run('Kind A', () => true), B = run('Kind B', k => k !== 'A|A3' && k !== 'A|A2'), C = run('Kind C', k => k !== 'A|A5');
          const st = p => testChoices(data.profiles.find(x => x.id === p)).find(c => c.sj === 'D').tests.map(t => t.l + (t.wait ? '!' : ''));
          const w0 = st(A.id); setCell(B.id, 'L|L4', {status:'nicht', quelle:'test'}); delete matrixOf(B.id)['A|A1']; delete matrixOf(B.id)['A|A2']; delete matrixOf(B.id)['A|A3']; const w1 = st(B.id);
          return {A, B, C, w0, w1, html: subjectHtml(C.id, 'A', zoneReport(C.id, 'A')).length > 500, sheet: sheetOk(zoneToSheet('A|A5'))}; }""")
        chk('Test: alles gelingt', r['A']['seq'] == 'A3,A4,A5,A6' and r['A']['m'] == 'aa++++' and r['A']['z'] == '', r['A'])
        chk('Test: A3 gelingt nicht', r['B']['seq'] == 'A3,A1,A2' and r['B']['m'] == '+--...' and r['B']['z'] == 'A|A2', r['B'])
        chk('Test: Adjektiv offen', r['C']['seq'] == 'A3,A4,A5' and r['C']['z'] == 'A|A5' and '2.1.4.3' in r['C']['il']['bp'] and 'Am Material' in r['C']['il']['massnahmen'], r['C'])
        chk('Test ist kurz', max(r[k]['n'] for k in 'ABC') <= 14, [r[k]['n'] for k in 'ABC'])
        chk('Lernlandkarte', r['A']['map'])
        # Satz in GROSS (Stefan 21.12.2026): zählt nicht, Beobachtung im Lernstand/ILEB, Üben beginnt in GROSS
        g = await ip.evaluate("""() => { const run = (name, ok) => { const id = newId('p-'); data.profiles.push({id, name, created:1, updated:1, world:'HS'}); data.current = id; const gross = [];
              const ev = evalItem; evalItem = it => { if(it.waGross) gross.push([app.diag.key, it.words.join(' ') === it.words.join(' ').toUpperCase(), !!it.kern]); return {ok: ok(app.diag.key, it), given:'', obs:[]}; };
              try { diagStart('A'); let gi = 0; while(app.diag && !app.diag.done && gi++ < 60) diagAnswer(false); const m = matrixOf(id), rep = zoneReport(id, 'A'), html = subjectHtml(id, 'A', rep);
                return {gross: gross.map(x => x.join(':')).join(), st: ['A1', 'A3'].map(l => m['A|' + l]?.status + '/' + m['A|' + l]?.sum).join(), gz: rep.waGz.join(), box: html.includes('Beobachtung: Wortarten'), il: rep.ileb?.lernstand.includes('Großschreibung') || false, cs: [waCsOf(waMem('A3')), waCsOf(waMem('A2'))].join(), id}; } finally { evalItem = ev; app.diag = null; app.mode = 'home'; data.current = null; } };
          return {D: run('Kind D', (k, it) => !it.waGross), E: run('Kind E', () => true), F: run('Kind F', (k, it) => !it.waGross && k !== 'A|A3' && k !== 'A|A5')}; }""")
        chk('Test: nach A3 ein Satz in GROSS, zählt nicht', g['D']['gross'] == 'A|A3:true:false', g['D'])
        chk('GROSS nicht gelöst: Wertung bleibt, Beobachtung, Üben beginnt in GROSS', 'erreicht/2 von 2' in g['D']['st'] and g['D']['gz'] == 'A3' and g['D']['box'] and g['D']['cs'] == 'g,n', g['D'])
        chk('GROSS gelöst: keine Beobachtung', g['E']['gross'] == 'A|A3:true:false' and g['E']['gz'] == '' and not g['E']['box'] and g['E']['cs'] == 'n,n', g['E'])
        chk('A3 nicht, A1 erreicht: GROSS bei A1, ILEB-Satz', g['F']['gross'] == 'A|A1:true:false' and g['F']['gz'] == 'A1' and g['F']['il'], g['F'])
        chk('Testauswahl: gesperrt nur ohne L4', r['w0'][-1] == 'Wortarten-Test' and r['w1'][-1] == 'Wortarten-Test!', [r['w0'], r['w1']])
        chk('Lernstand und Blatt zur Förderzone', r['html'] and r['sheet'])

        # 6 L11: alle Nomen in der Lösung, Begriffe wie im Bildungsplan
        r = await pg.evaluate("""() => { const S = new Set(); for(let i = 0; i < 80; i++){ const g = R_SHEETS.L11.gens[2](); S.add(g.text + '|' + g.a); } return {n: G_NOMEN.map(x => waNouns(x[0]).join(', ')), S: [...S], tu: document.documentElement.innerHTML.includes('Tuw' + 'ort')}; }""")
        chk('L11: Lösung nennt alle Nomen', r['n'][0] == 'Bus, Ampel' and all('alle Nomen' in x for x in r['S']) and any(x.endswith('|Bus, Ampel') for x in r['S']), r)
        chk('Tunwort statt Tuwort', not r['tu'])

        # 7 Blätter, Legeblatt, Heft
        r = await pg.evaluate("""() => { app.ctx = 'practice'; const bad = []; for(const k of A_LEVELS) for(const o of [{}, {bw:true}, {gross:true}, {lin:'haus'}]){ Object.assign(app.sheet, {topic:'A:' + k, n:6, sol:true, pid:'none', bw:false, gross:false, lin:'auto', ...o}); const d = buildSheet(); if(d.n < 4 || /undefined|NaN|null/.test(d.html.replace(/<(style|script)[^]*?<\\/\\1>/g, ''))) bad.push(k + JSON.stringify(o)); }
          const l = legeSheet('wzeichen').html; if((l.match(/class="wa-sym"/g) || []).length !== 44) bad.push('Legeblatt'); return bad; }""")
        chk('Blätter A1–A6 und Zeichen zum Ausschneiden', not r, r)
        r = await pg.evaluate("""async () => { const it = await heftPages('none', [{kind:'einstieg', t:{topic:'A:A3'}, ch:0, o:{onlyGi:0}}, {kind:'ueben', t:{topic:'A:A6'}, ch:1, o:{onlyGi:0}}, {kind:'kann', t:{topic:'A:A4'}, ch:2}]);
          const d = new DOMParser().parseFromString(it[0].html, 'text/html'), e = d.querySelector('.ab-bsp .wa-p'); return {n: it.length, over: it.filter(x => x.over).map(x => x.title), sym: e?.querySelectorAll('.wa-sym').length, back: heftBackFor({key:'A|A1', t:{topic:'A:A1'}}), help: HEFT_HELP.wa.html().includes('Tunwort'), ber: heftBereiche('D').find(x => x.id === 'A')?.keys.length}; }""")
        chk('Heft: Beispiel mit Zeichen, passt, Rückseite', r['n'] == 3 and not r['over'] and (r['sym'] or 0) >= 2 and r['back'] == 'wa' and r['help'] and r['ber'] == 6, r)
        chk('keine Fehler', not errs, errs)
        await b.close()
    print(f'{sum(RES)} von {len(RES)} ok'); sys.exit(0 if all(RES) else 1)

asyncio.run(main())
