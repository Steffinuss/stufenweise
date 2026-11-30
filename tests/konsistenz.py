"""Konsistenz aller Arbeitsblätter (Backlog Z1, Abschlussrunde 30.11.2026, Stefan: „Überprüfe automatisiert alle Bereiche auf solche logischen Unstimmigkeiten“):
- Jedes Auswahlfeld im Blatt-Dialog ändert etwas am Blatt (mit festem Zufall gebaut). Felder, die nichts ändern, gehören weg.
- Jedes Blatt passt auf eine Seite: „Blatt füllen“, die größte angebotene Aufgabenzahl, „Große Aufgaben“, jeder Zahlenraum,
  bei Texte schreiben jeder Schritt (Backlog Z2: L11 mit 10 Aufgaben lief über 3 Seiten).
- Keine Aufgabe doppelt auf einem Blatt, keine leeren Block-Überschriften.
- Text-Blätter (L9, L12, W7–W11) haben kein Feld „Aufgaben“, dafür eine Text- bzw. Themenauswahl (Z3); der gewählte Text steht auf dem Blatt.
Ausführlich (LANG): alle Blätter außer Legeblättern."""
import asyncio, sys
from common import URL, launch
from playwright.async_api import async_playwright

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

SETUP = r"""() => {
  window.__seed = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  window.__R0 = Math.random;
  window.__det = f => { Math.random = __seed(4711); FRESH.used = new Set(); FRESH.recent = []; try { return f(); } finally { Math.random = __R0; } };
  window.__body = h => (h.split('<body>')[1] || h).replace(/<h1>[^]*?<\/h1>/g, '');
  window.__ctrls = () => [...document.querySelectorAll('#dlg-sheet .sheet-form select[id^="sh-"], #dlg-sheet .sheet-form input[type=checkbox][id^="sh-"]')]
    .filter(e => !['sh-kid', 'sh-sol'].includes(e.id))
    .map(e => e.tagName === 'SELECT' ? {id: e.id, type: 'sel', vals: [...e.options].map(o => o.value)} : {id: e.id, type: 'cb', vals: [true, false]});
  window.__base = (topic, zr) => ({...SHEET_BASE, pid: 'none', topic, zr, n: 'fill', sol: true, bart: {}, recent: [], texts: {}, wzr: 1000});
}"""

# Auswahlfelder: Ändert jeder Wert etwas? (Vergleich des ganzen Blatts mit festem Zufall, ohne Titel)
CTRLS = r"""([topic, zr]) => {
  const reset = () => { Object.assign(app.sheet, JSON.parse(JSON.stringify(__base(topic, zr)))); renderSheets(); };
  reset(); const ctrls = __ctrls(), out = {ctrls: ctrls.map(c => c.id), nothing: [], text: null, n: !!document.getElementById('sh-n')};
  for(const c of ctrls){
    const hs = new Set();
    for(const v of c.vals){ reset(); const el = document.getElementById(c.id); if(!el) continue; if(c.type === 'sel') el.value = v; else el.checked = v; sheetChange({target: el}); hs.add(__body(__det(() => buildSheet().html))); }
    if(hs.size < 2) out.nothing.push(c.id);
  }
  /* Text- bzw. Themenauswahl: der gewählte Text steht auf dem Blatt */
  const key = topic.split(':')[1];
  if(TEXT_LISTS[key]){ const L = TEXT_LISTS[key](), miss = [];
    for(const [id, name] of L){ reset(); app.sheet.texts = {[key]: id}; const h = __det(() => buildSheet().html);
      const want = topic === 'L:L7' ? TEXTS[+id].text.slice(0, 30) : topic === 'L:L8' ? `data-doc="${id}"` : name; if(!h.includes(topic === 'L:L8' ? want : escHtml(want))) miss.push(name); }
    out.text = {n: L.length, miss}; }
  reset(); return out; }"""

# ein Blatt bauen und wie in der Vorschau einpassen
FIT = r"""async ([topic, zr, opt]) => {
  Object.assign(app.sheet, JSON.parse(JSON.stringify({...__base(topic, zr), sol: false, ...opt})));
  app.sheetDoc = __det(() => buildSheet());
  const fr = document.createElement('iframe'); fr.style.cssText = 'position:fixed;left:-10000px;top:0;width:820px;height:1200px'; document.body.append(fr);
  const load = html => new Promise(r => { fr.onload = () => setTimeout(r, 30); fr.srcdoc = html; });
  for(let i = 0; i < 25; i++){ await load(app.sheetDoc.html); const G = app.sheetGen; if(!G || !G.fill || G.fitted) break; sheetFit(fr, () => {}); if(G.fitted) break; }
  fr.remove(); return app.sheetDoc.html; }"""

MEASURE = r"""() => { const ps = [...document.querySelectorAll('.page:not(.sol):not(.hilfe):not(.bastel)')].filter(p => !p.classList.contains('leer'));
  const tasks = [...document.querySelectorAll('.ab-grid > .ab-task')].map(t => { const c = t.cloneNode(true); c.querySelector('.nr')?.remove(); return c.innerHTML.replace(/\s+/g, ' ').trim(); }).filter(t => t.length > 3);   /* mit Bildern vergleichen: gleicher Auftrag, andere Bilder ist keine doppelte Aufgabe */
  const dup = [...new Set(tasks.filter((t, i) => tasks.indexOf(t) !== i))];
  const empty = [...document.querySelectorAll('.ab-bh:not(.ab-bh-gap)')].filter(h => { const n = h.nextElementSibling; return !n || n.classList.contains('ab-bh'); }).length;
  return {pages: ps.length, over: ps.filter(p => p.dataset.over).length, tasks: tasks.length, dup: dup.slice(0, 2), empty}; }"""

# bewusst so (mit Grund)
NICHTS_OK = {
  ('W:WX', 'sh-n'): 'Anzahl hängt an den eigenen Wörtern der Lehrkraft (ohne eigene Wörter nur 4)',
}
MEHRSEITIG = {'H:HT'}   # ganzes Tausenderbuch: 10 Seiten

async def main():
    only = sys.argv[1:]
    async with async_playwright() as p:
        br = await launch(p); pg = await br.new_page(viewport={'width': 1180, 'height': 900})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)
        await pg.evaluate("openSheets()"); await pg.wait_for_timeout(300)
        await pg.evaluate(SETUP)
        topics = await pg.evaluate("sheetTree().flatMap(f => f.areas.flatMap(a => a.items.map(x => x[0]))).filter(t => !t.startsWith('K:'))")
        if only: topics = [t for t in topics if t in only]
        doc = await br.new_page(viewport={'width': 794, 'height': 1123})
        nothing, over, dups, empties, textbad, nbad = [], [], [], [], [], []
        for t in topics:
            zr = 100 if t in ('M:stellenwert', 'M:schriftlich') else 20
            r = await pg.evaluate(CTRLS, [t, zr])
            for c in r['nothing']:
                if (t, c) not in NICHTS_OK: nothing.append(f'{t} {c}')
            one = await pg.evaluate("t => !sheetNOk(t)", t)
            if one and r['n']: nbad.append(f'{t}: Feld „Aufgaben“ bei einem Text je Blatt')
            if r['text'] and r['text']['miss']: textbad.append(f"{t}: {r['text']['miss'][:2]}")
            if t.startswith(('L:L9', 'L:L12', 'W:W7', 'W:W8', 'W:W9', 'W:W10', 'W:W11')) and not r['text']: textbad.append(f'{t}: keine Text-/Themenauswahl')
            # Varianten zum Einpassen
            opts = [{}]
            if r['n']: opts.append({'n': 12})
            if 'sh-gross' in r['ctrls']: opts.append({'gross': True, 'bw': True})
            if 'sh-zr' in r['ctrls']: opts += [{'zr': z} for z in (10, 100, 1000)]
            if t.startswith('W:') and 'sh-pstufe' in r['ctrls']: opts += [{'pstufe': 1}, {'pstufe': 3}, {'pstufe': 2, 'lin': 'haus'}]
            for o in opts:
                h = await pg.evaluate(FIT, [t, o.get('zr', zr), o])
                await doc.set_content(h); await doc.wait_for_timeout(120)
                k = await doc.evaluate(MEASURE)
                tag = f'{t} {o}'
                if t not in MEHRSEITIG and (k['pages'] != 1 or k['over']): over.append(f"{tag}: {k['pages']} Seiten, über {k['over']}")
                if k['dup']: dups.append(f"{tag}: {[d[:80] for d in k['dup']]}")
                if k['empty']: empties.append(f"{tag}: {k['empty']}")
            print(t, 'Felder', len(r['ctrls']), 'Varianten', len(opts), flush=True)
        check(f'{len(topics)} Blätter: jedes Auswahlfeld ändert etwas', not nothing, '; '.join(nothing[:6]))
        check('kein Feld „Aufgaben“ bei Blättern mit einem Text', not nbad, '; '.join(nbad[:4]))
        check('Text- und Themenauswahl: vorhanden, gewählter Text steht auf dem Blatt', not textbad, '; '.join(textbad[:4]))
        check('jedes Blatt passt auf eine Seite (füllen, größte Zahl, groß, Zahlenraum, Schritte)', not over, '; '.join(over[:6]))
        check('keine doppelten Aufgaben', not dups, '; '.join(dups[:4]))
        check('keine leeren Block-Überschriften', not empties, '; '.join(empties[:4]))
        check('keine Fehler auf der Seite', not errs, '; '.join(errs[:3]))
        await br.close()
    if ERR: print('ERR [konsistenz]', ERR)

asyncio.run(main())
