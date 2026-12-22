"""Abschlussrunde 30.11.2026 (Backlog Y und Z4/Z5):
- Texte schreiben W7–W11: Blätter in drei Schritten (Lücken, Satzanfänge, frei mit Plan und Checkliste), je Themenwelt, eine Seite,
  Zeilen bis zum Ende der Aufgabe in der gewählten Lineatur, Themenauswahl.
- Übungen in der App (kein Test): jede Stufe liefert Auswahlaufgaben mit genau einer richtigen Antwort; Stufen in der Leiste.
- Heft „für einen Bereich“: Deutsch → „Texte schreiben“, Schritte steigen im Kapitel, PDF-Seitenzahl stimmt.
- Zahlbegriff-Kapitel enden mit „Anwenden“ (Sachaufgaben).
- Fortsetzungsgeschichten nach Themenwelt (Grundstufe: Meerschweinchen, Hauptstufe: Pausenkiosk); neue Texte für GS und HS.
- P2 mit Silbenbögen; „(undefined)“ im L8-Protokoll behoben."""
import asyncio, re
from playwright.async_api import async_playwright
from common import URL, launch, FOKUS_AUS

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

FIT = """async ([topic, opt]) => {
  Object.assign(app.sheet, {...SHEET_BASE, pid:'none', topic, n:'fill', sol:true, texts:{}, ...opt});
  app.sheetDoc = buildSheet();
  const fr = document.createElement('iframe'); fr.style.cssText = 'position:fixed;left:-10000px;top:0;width:820px;height:1200px'; document.body.append(fr);
  const load = html => new Promise(r => { fr.onload = () => setTimeout(r, 30); fr.srcdoc = html; });
  for(let i = 0; i < 25; i++){ await load(app.sheetDoc.html); const G = app.sheetGen; if(!G || !G.fill || G.fitted) break; sheetFit(fr, () => {}); if(G.fitted) break; }
  fr.remove(); return app.sheetDoc.html; }"""

async def pdf_pages(br, html):
    d = await br.new_page(); await d.set_content(html); await d.wait_for_timeout(400)
    pdf = await d.pdf(prefer_css_page_size=True, print_background=True); await d.close()
    return len(re.findall(rb'/Type\s*/Page[^s]', pdf))

async def main():
    async with async_playwright() as p:
        br = await launch(p); pg = await br.new_page(viewport={'width': 1180, 'height': 900})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.add_init_script(FOKUS_AUS); await pg.goto(URL); await pg.wait_for_timeout(500)
        tree = await pg.evaluate("sheetTree().find(f => f.id === 'D').areas.find(a => a.name === 'Schreiben').items.map(x => x[0])")
        check('W7–W11 im Bereich Schreiben', all(f'W:W{k}' in tree for k in range(7, 12)), str(tree))

        # Blätter: jede Stufe, jeder Schritt, jede Welt: eine Seite, Zeilen in der Lineatur, Checkliste nur in Schritt 3
        doc = await br.new_page(viewport={'width': 794, 'height': 1123}); bad = []; n = 0
        for lv in ['W7', 'W8', 'W9', 'W10', 'W11']:
            for w in ['GS', 'HS', 'BSS']:
                ts = await pg.evaluate(f"settings.world = '{w}'; txwList('{lv}').map(x => [x.t, x.kind || 'text'])")
                for t, kind in ts:
                    for st in (1, 2, 3):
                        h = await pg.evaluate(FIT, [f'W:{lv}', {'pstufe': st, 'texts': {lv: t}}])
                        await doc.set_content(h); await doc.wait_for_timeout(80); n += 1
                        k = await doc.evaluate("""() => { const ps = [...document.querySelectorAll('.page:not(.sol)')], f = [...document.querySelectorAll('.tx-fill')];
                          return {pages: ps.length, over: ps.some(p => p.dataset.over), z: ps[0].dataset.fit || '', t: document.querySelector('.tx-t')?.textContent || '',
                            fill: f.map(x => x.className), whole: f.every(x => { const P = parseFloat(x.dataset.p)*96/25.4, G = x.classList.contains('lin-haus') ? 3*96/25.4 : 0, q = (x.clientHeight + G)/P; return Math.abs(q - Math.round(q)) < .05 && x.querySelectorAll(':scope > .ab-wline').length === Math.round(q); }),   /* Haus: nach dem letzten Haus kein Abstand (14.12.2026) */
                            check: !!document.querySelector('.tx-check'), box: document.querySelector('.ab-task').getBoundingClientRect().bottom, foot: document.querySelector('.hf-foot').getBoundingClientRect().top}; }""")
                        tag = f'{lv} {w} „{t}“ Schritt {st}'
                        if k['pages'] != 1 or k['over'] or (k['z'] and float(k['z']) < .97): bad.append(f"{tag}: {k['pages']} S., über {k['over']}, verkleinert {k['z']}")
                        if k['t'] != t: bad.append(f'{tag}: Thema fehlt')
                        if kind in ('text', 'edit', 'starts') and st > 1 and not k['fill']: bad.append(f'{tag}: keine Schreibzeilen')
                        if not k['whole']: bad.append(f'{tag}: halbe Zeile unten')
                        if (st == 3) != k['check'] and kind != 'form': bad.append(f'{tag}: Checkliste {k["check"]}')
        check(f'{n} Schreibblätter: eine Seite, Thema, ganze Zeilen, Checkliste in Schritt 3', not bad, '; '.join(bad[:5]))
        # Platzrechnung (Stefan 30.11. mittags): Satzanfänge und Lücken passen zum Mustertext, jede Lücke ist so breit wie ihr Wort in Handschrift
        bad = await pg.evaluate("""() => Object.entries(TXW).flatMap(([lv, L]) => L.filter(x => x.s && (x.kind || 'text') === 'text').flatMap(x => [
            ...x.f.map((f, i) => f.includes('…') && !txSlots(f, x.s[i]) ? `${lv} ${x.t}: „${f}“ passt nicht zu „${x.s[i]}“` : '').filter(Boolean),
            ...(x.f.length === x.s.length ? [] : [`${lv} ${x.t}: ${x.f.length} Satzanfänge, ${x.s.length} Teile`]),
            ...x.f.filter(f => f.startsWith('…')).map(f => `${lv} ${x.t}: Satzanfang „${f}“ beginnt mit einer Lücke`),   /* Stefan 01.12.: sonst muss man die Geschichte schon kennen */
            ...x.gap.filter(g => !x.s.some(p => p.includes(g))).map(g => `${lv} ${x.t}: Lücke „${g}“ fehlt im Text`)]))""")
        check('Satzanfänge und Lücken passen zum Mustertext', not bad, '; '.join(bad[:4]))
        h = await pg.evaluate(FIT, ['W:W10', {'pstufe': 1, 'lin': 'eins', 'texts': {'W10': 'Bewerbung um einen Ausbildungsplatz'}}])
        await doc.set_content(h); await doc.wait_for_timeout(100)
        w = await doc.evaluate("[...document.querySelectorAll('.tx-gaps .lt-gap')].map(g => Math.round(g.getBoundingClientRect().width*25.4/96))")
        check('Lücken so breit wie das Wort in Handschrift (Ausbildungsplatz ≥ 98 mm)', len(w) == 3 and max(w) >= 98, w)
        h = await pg.evaluate(FIT, ['W:W11', {'pstufe': 1, 'texts': {'W11': 'Fehler finden: E-Mail an den Betrieb'}}])
        await doc.set_content(h); await doc.wait_for_timeout(100)
        r = await doc.evaluate("[...document.querySelectorAll('.tx-row')].map(r => r.textContent.trim() + ':' + r.querySelectorAll('.ab-wline').length)")
        check('„Bis dann → Mit freundlichen Grüßen“ bekommt genug Zeilen', 'Bis dann →:1' in r and r[r.index('Bis dann →:1') + 1] == ':1', r)
        h = await pg.evaluate(FIT, ['W:W7', {'pstufe': 2, 'lin': 'zwei', 'texts': {'W7': 'Nachricht: Ich komme später'}}])
        await doc.set_content(h); await doc.wait_for_timeout(100)
        b = await doc.evaluate("(() => { const s = document.querySelector('.lr-zwei > .lt-s'), m = document.createElement('span'); m.style.cssText = 'display:inline-block;width:0;height:0'; s.append(m); return (m.getBoundingClientRect().top - s.closest('.ab-lrow').getBoundingClientRect().top)*25.4/96; })()")
        check('vorgegebener Text steht auf der Grundlinie der Lineatur (zwei Linien: 13,75 mm)', abs(b - 13.75) < .6, round(b, 2))
        h = await pg.evaluate(FIT, ['W:W9', {'pstufe': 2, 'lin': 'haus'}])
        check('Lineatur Haus auch in den Zeilen bis zum Ende', 'tx-fill lin-haus' in h)
        await pg.evaluate("settings.world = 'HS'")
        check('kein Feld „Aufgaben“ und keine „Großen Aufgaben“, dafür Thema und Schritt',
              await pg.evaluate("openSheets('none'); app.sheet.topic = 'W:W10'; renderSheets(); [!!document.getElementById('sh-n'), !!document.getElementById('sh-gross'), !!document.getElementById('sh-text'), !!document.getElementById('sh-pstufe')].join()") == 'false,false,true,true')
        await pg.evaluate("document.getElementById('dlg-sheet').close()")

        # Übungen in der App
        r = await pg.evaluate("""() => { const out = []; for(const lv of TX_LEVELS) for(const w of ['GS', 'HS', 'BSS']){ settings.world = w; for(let i = 0; i < 12; i++){ const it = WRITE[lv][i % WRITE[lv].length]();
            const os = it.options.map(o => o.a ?? o.t ?? ''); if(it.type !== 'choice' || os.length < 2 || new Set(os).size !== os.length || !(it.correct >= 0 && it.correct < os.length) || !it.html || !it.q) out.push(`${lv} ${w}: ${it.q} ${os.join(' | ')}`); } } return out; }""")
        check('Übungen W7–W11: Auswahl mit einer richtigen Antwort, Text daneben', not r, '; '.join(r[:3]))
        # „Welcher Satz kommt als Nächstes?“ (0.51.1): nur eine Antwort passt – andere Sätze des Textes nur an fester Stelle, nie der Gruß, sonst fremde Sätze
        r = await pg.evaluate("""() => { const bad = new Set(), T = Object.values(TXW).flat().filter(x => (x.kind || 'text') === 'text'), low = s => s.toLowerCase(), F = TXW_FREMD.map(low); let n = 0;
            for(const k of Object.keys(TXW_FEST)) if(!T.some(x => x.t === k)) bad.add('unbekannter Text ' + k);
            for(const x of T) for(const f of F) if(x.s.some(s => low(s) === f)) bad.add('fremder Satz im Text ' + x.t);
            for(const lv of TX_LEVELS) for(const w of ['GS', 'HS', 'BSS']){ settings.world = w; for(let i = 0; i < 400; i++){ const it = txwItem(lv, i % 4); if(!/als Nächstes/.test(it.q)) continue; n++;
              const x = T.find(y => it.label.includes('„' + y.t + '“')), os = it.options.map(o => o.a ?? o.t), ok = os[it.correct], j = x.s.indexOf(ok), wrong = os.filter(o => o !== ok);
              if(j < 1 || (x.reg && (j === x.s.length - 1 || TXW_GREET.test(ok)))) bad.add(`${x.t}: fragt „${ok}“`);
              if(os.length !== 3) bad.add(`${x.t}: ${os.length} Antworten`);
              for(const o of wrong) if(!F.includes(low(o)) && !((TXW_FEST[x.t] || []).includes(j) && low(o) === low(x.s[j + 1]))) bad.add(`${x.t}: „${o}“ könnte auch passen`); } }
            return [n, [...bad]]; }""")
        check(f'Nächster Satz: genau eine passende Antwort ({r[0]} Aufgaben)', r[0] > 200 and not r[1], '; '.join(r[1][:4]))
        # „Welches Wort fehlt?“ (0.51.2): kein zweites Wort, das auch passt (17 Uhr/18 Uhr); immer drei Antworten
        r = await pg.evaluate("""() => { const bad = new Set(), G = new Set(Object.values(TXW).flat().flatMap(x => x.gap || [])); let n = 0;
            for(const [k, v] of Object.entries(TXW_AUCH)) for(const w of [k, ...v]) if(!G.has(w)) bad.add('kein Lückenwort: ' + w);
            for(const lv of TX_LEVELS) for(const w of ['GS', 'HS', 'BSS']){ settings.world = w; for(let i = 0; i < 1200; i++){ const it = txwItem(lv, i % 4); if(!/Wort fehlt/.test(it.q)) continue; n++;
              const os = it.options.map(o => o.a ?? o.t), ok = os[it.correct], t = it.label; if(os.length !== 3) bad.add(`${t} ${ok}: ${os.length} Antworten`);
              if(/ Uhr$/.test(ok) && os.filter(o => / Uhr$/.test(o)).length > 1) bad.add(`${t}: zwei Uhrzeiten`);
              for(const o of os) if(o !== ok && (TXW_AUCH[ok] || []).includes(o)) bad.add(`${t}: ${ok}/${o}`); } }
            return [n, [...bad]]; }""")
        check(f'Lücke: nur ein Wort passt ({r[0]} Aufgaben)', r[0] > 1000 and not r[1], '; '.join(r[1][:4]))
        await pg.evaluate("settings.world = 'HS'; settings.subject = 'D'; data.profiles.push({id:'k1', name:'Mia'}); data.current = 'k1'; saveData(); setCtx('practice'); app.mode = 'read'; app.read.lvl = 'W8'; app.read.item = null; render()")
        await pg.wait_for_timeout(500)
        check('Übung W8 läuft in der App', await pg.locator('#stage .opt, #stage [data-opt], #stage button').count() >= 2)
        check('Leiste: Texte schreiben unter Schreiben', await pg.locator('[data-mode="read"][data-lvl="W10"]').count() >= 1)
        await pg.click('#stage [data-opt], #stage .opt') if await pg.locator('#stage [data-opt], #stage .opt').count() else None

        # Heft für einen Bereich: Texte schreiben
        await pg.evaluate("goHome(); app.heft.weg = 'bereich'; openSheets('none'); app.sheetMode = 'heft'; Object.assign(app.heft, {bfach:'D', ber:'TX', von:'TX|W7', bis:'TX|W9', welt:'HS', pages:24, off:{}, adj:{}}); renderHeft()")
        await pg.wait_for_timeout(400)
        ber = await pg.evaluate("heftBereiche('D').map(b => b.id)")
        check('Heft-Bereich „Texte schreiben“', 'TX' in ber, str(ber))
        await pg.click('#hf-zone'); await pg.wait_for_function("app.heft.book && app.heft.chapters?.[0]?.key === 'TX|W7' && !document.querySelector('#hf-zone')?.disabled", timeout=180000); await pg.wait_for_timeout(500)
        H = await pg.evaluate("({t: heftTotal(app.heft), ch: app.heft.chapters.map(c => c.key), lab: app.heft.items.filter(i => i.kind === 'ueben').map(i => i.title || ''), ein: app.heft.items.filter(i => i.kind === 'einstieg').length, fill: app.heft.items.filter(i => /tx-fill/.test(i.html || '')).length})")
        print(H)
        check('Texte-Heft: drei Kapitel, Schreibzeilen, kein „So geht es“ bei einem Text je Seite', H['ch'] == ['TX|W7', 'TX|W8', 'TX|W9'] and H['fill'] >= 3 and H['ein'] == 0, H)
        check('Schritte steigen im Kapitel', any('Lücken' in x for x in H['lab']) and any('frei' in x for x in H['lab']), H['lab'][:6])
        np = await pdf_pages(br, await pg.evaluate("buildHeft().html"))
        check('Texte-Heft: gedruckt 24 Seiten', np == 24, np)

        # Zahlbegriff-Kapitel enden mit „Anwenden“
        await pg.evaluate("Object.assign(app.heft, {bfach:'M', ber:'M|20', von:'M|20|I', bis:'M|20|II', pages:24, off:{}, adj:{}}); renderHeft()"); await pg.wait_for_timeout(300)
        await pg.click('#hf-zone'); await pg.wait_for_function("app.heft.book && app.heft.book.fach === 'M' && app.heft.chapters?.[0]?.key === 'M|20|I' && !document.querySelector('#hf-zone')?.disabled", timeout=180000); await pg.wait_for_timeout(500)
        A = await pg.evaluate("app.heft.chapters.map((c, ci) => { const u = app.heft.items.filter(i => i.ch === ci && i.kind === 'ueben'); return [u.length, u.at(-1)?.title || '', /sx-/.test(u.at(-1)?.html || '')]; })")
        check('Zahlbegriff-Kapitel: letzte Übungsseite „Anwenden“ mit Sachaufgaben', all(a[0] < 4 or ('(Anwenden)' in a[1] and a[2]) for a in A) and any(a[0] >= 4 for a in A), A)

        # Geschichten je Themenwelt, neue Texte
        st = await pg.evaluate("[heftStoryKeys('none', {welt:'GS'}), heftStoryKeys('none', {welt:'HS'}), heftStoryKeys('none', {welt:'BSS'})]")
        check('Fortsetzungsgeschichten je Themenwelt', st[0] == ['meerschwein', 'garten'] and 'kiosk' in st[1] and 'meerschwein' not in st[1] and 'kiosk' not in st[2], st)
        c = await pg.evaluate("Object.fromEntries(['GS', 'HS'].map(w => [w, [TEXTS, LONG, LONG2].map(L => L.filter(x => !x.w || x.w.includes(w)).length)]))")
        check('mehr Texte für Grund- und Hauptstufe', c['GS'][0] >= 20 and c['GS'][1] >= 10 and c['GS'][2] >= 2 and c['HS'][2] >= 2, c)
        bad = await pg.evaluate("""() => Object.entries(STORIES).flatMap(([k, s]) => s.parts.flatMap((pt, i) => [...pt.q.filter(q => q.length !== 4 || new Set(q.slice(1)).size !== 3).map(q => `${k} ${i}: ${q[0]}`), ...(pt.rf.length === 3 && pt.p.length === 3 && pt.schreib ? [] : [`${k} ${i}: Aufbau`])]))""")
        check('Geschichten: je Teil 3 Abschnitte, 3 Fragen mit 3 Antworten, richtig/falsch, Schreibauftrag', not bad, '; '.join(bad[:3]))

        # P2 mit Silbenbögen; L8 ohne „undefined“
        h = await pg.evaluate("(() => { let h = ''; for(let i = 0; i < 3; i++){ Object.assign(app.sheet, {...SHEET_BASE, topic:'P:P2', n:8}); h += buildSheet().html; } return h; })()")
        check('P2: Silben unter Silbenbögen', 'p2-s' in h)
        lab = await pg.evaluate("(() => { const out = []; for(let i = 0; i < 40; i++){ SERIES.key = null; const it = seriesItem('L8'); out.push(it.label); } return out.filter(l => /undefined/.test(l)); })()")
        check('L8-Protokoll ohne „undefined“', not lab, '; '.join(lab[:2]))
        check('keine Fehler auf der Seite', not errs, '; '.join(errs[:3]))
        await br.close()
    if ERR: print('ERR [texte_schreiben]', ERR)

asyncio.run(main())
