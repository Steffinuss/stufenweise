"""Vorgemachte Beispiele im Arbeitsheft und weitere Fehler aus DS1 (Durchsicht 22.12.2026):
- Jede Aufgabenart jedes Blatts in allen Einstellungen: Im Beispiel ist kein Kasten leer, nichts steht doppelt („halb halb“, „3 Uhr Uhr“),
  im Kasten steht nur das, was hineingehört (nicht „A = 12“ oder „Zug:“), die Rechnungen stimmen, bei „Zeichne die Zeiger“ sind Zeiger da.
- „Stimmt das?“ ohne Sätze, die doch stimmen; Zeitformen mit „Jetzt“; Satzanfänge am Ende eindeutig; Kassenbon mit Rückgeld.
- Startseite Mathe mit Zehnerpartner; keine zwei Lese-Kacheln mit gleichem Namen; gewähltes Werkzeug mit sichtbarem Bild; Zerlegung am Handy ganz sichtbar."""
import asyncio
from common import URL, launch
from playwright.async_api import async_playwright

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

BSP = r"""(() => {
  const S0 = JSON.stringify(app.sheet), bad = new Map(), note = (k, x) => { if(!bad.has(k)) bad.set(k, x.slice(0, 160)); }; let n = 0, boxes = 0, uhr = 0;
  const sets = {M:M_SHEETS, L:R_SHEETS, U:U_SHEETS, G:G_SHEETS, H:H_SHEETS, W:W_SHEETS, ...SHEET_SETS};
  const V = {einmaleins:['alle', 'kern', 'nachbar', 'tausch'].map(eart => ({eart})), rechner:['alle', 'kennen', 'rechnen', 'geld', 'pruefen'].map(tart => ({tart})), stellenwert:[{}, {swS3:true}],
    schriftlich:[{wart:'rechnen'}, {wart:'stellen'}], geld:['euro', 'cent10', 'cent1'].map(gcent => ({gcent})), plus:Object.keys(PK_NAMES).map(paket => ({paket})), minus:Object.keys(PK_NAMES).map(paket => ({paket}))};
  const val = (a, o, b) => o === '+' ? a + b : o === '−' ? a - b : a*b;
  for(const [sj, defs] of Object.entries(sets)){ if(sj === 'B') continue;
    for(const [key, def] of Object.entries(defs)){ if(!def.gens) continue;
      for(const zr of sj === 'M' ? [10, 20, 100, 1000] : [100]) for(const v of V[key] && sj === 'M' ? V[key] : [{}]) for(const pstufe of sj === 'M' || sj === 'W' ? [1, 2, 3] : [1]) for(const mat of sj === 'M' ? [true, false] : [true]){
        Object.assign(app.sheet, JSON.parse(S0), {topic:`${sj}:${key}`, zr, mat, draw:false, mstrich:'gezeigt', ue:'egal', pstufe, stufe:0, ...v});
        const gs = def.gensFor ? def.gensFor(app.sheet) : def.gens;
        gs.forEach((f, gi) => { for(let i = 0; i < 3; i++){ FRESH.used = new Set(); const r = f(sj === 'M' ? zr : null), w = document.createElement('div'), id = `${sj}:${key}#${gi} ${zr} ${JSON.stringify(v)} ${pstufe}`; n++;
          w.innerHTML = abPick(`<div class="ab-task"><div class="ab-ins">${r.text}</div><div class="ab-body">${r.body}</div></div>`.replace(/§EK:\w+§/g, ''), true); const t = w.firstChild, zeichne = /^Zeichne die Zeiger/.test(r.text), z0 = t.querySelector('.ab-body svg')?.innerHTML.length;
          bspFill(t, r.a);
          t.querySelectorAll('.ab-box, .tr-k.leer, .hb-gap, .ab-circle').forEach(b => { boxes++; const x = b.textContent.trim(); if(!x) note(id + ' leer', t.textContent); if(b.matches('.ab-box') && /[:=;]|\s/.test(x)) note(id + ' Kasten „' + x + '“', t.textContent); });
          const tx = [...t.querySelectorAll('.ab-body p, .ab-body .ab-row, .ab-body .ab-sent')].map(e => e.textContent.replace(/\s+/g, ' ').trim());
          for(const l of tx){ if(/(^|\s)(halb|Uhr|Viertel|cm|€|Minuten) ?\2(\s|$)/.test(l)) note(id + ' doppelt', l);
            let m = l.match(/^(\d+) ([+−·]) (\d+) = (\d+)$/); if(m && !/Stimmt das/.test(r.text) && val(+m[1], m[2], +m[3]) !== +m[4]) note(id + ' falsch', l);
            m = l.match(/^(\d+) = (\d+) ([+−·]) (\d+)$/); if(m && val(+m[2], m[3], +m[4]) !== +m[1]) note(id + ' falsch', l); }
          if(zeichne){ uhr++; if(t.querySelector('.ab-body svg').innerHTML.length <= z0) note(id + ' ohne Zeiger', r.text); } } }); } } }
  Object.assign(app.sheet, JSON.parse(S0)); return {n, boxes, uhr, bad:[...bad].map(x => x.join(' → '))}; })()"""

TXT = r"""(() => { const o = {};
  const wrong = ['Mit dem Messer kann man essen.', 'Mit der Uhr kann man telefonieren.', 'Mit dem Hammer kann man einen Nagel ziehen.', 'Mit der Zange kann man einen Nagel einschlagen.', 'Mit der Säge kann man Brot schneiden.', 'Mit der Tasse kann man essen.', 'Mit dem Handy kann man malen.', 'Mit dem Auto kann man telefonieren.'];
  o.fakt = []; for(let i = 0; i < 6000; i++){ const [s, yes] = factSentence(); if(!yes && wrong.includes(s)) o.fakt.push(s); }
  o.zeit = Array.from({length:200}, () => grammarItem('zeit').text).filter(t => /^Heute/.test(t)).length;
  o.bon = []; o.opt = []; const w0 = data.profiles;
  for(const w of ['GS', 'HS', 'BSS']){ data.profiles = [{id:'t', name:'Kind A', world:w}]; data.current = 't'; for(let i = 0; i < 1500; i++){ const d = docBon(), q = d.qs[1]; if(/^0,00/.test(q[2][0]) || /^-/.test(q[2][0])) o.bon.push(q[2][0]); for(const x of [d, docTag(), docOffer()]) for(const y of x.qs) if(y[2].length < 3) o.opt.push(x.title + ': ' + y[1]); } }
  data.profiles = w0; data.current = null;
  const g = {lvlOk: () => true}; o.lesen = homeAreasDeutsch(null, () => true)[0][1].map(x => x.label); o.mathe = homeAreasMath(null, () => true)[0][1].map(x => x.label); return o; })()"""

async def main():
    async with async_playwright() as p:
        br = await launch(p); pg = await br.new_page(viewport={'width': 1180, 'height': 820})
        pg.on('pageerror', lambda e: (ERR.append('pageerror'), print('ERR [pageerror]', e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)
        r = await pg.evaluate(BSP)
        check('Beispiele: Kästen gefüllt und richtig', not r['bad'] and r['n'] > 1000 and r['boxes'] > 1000 and r['uhr'] >= 12, f"{r['n']} Beispiele, {r['boxes']} Kästen, {r['uhr']} Uhren; {r['bad'][:12]}")
        t = await pg.evaluate(TXT)
        check('Stimmt das: keine falschen Sätze, die stimmen', not t['fakt'], t['fakt'][:3])
        check('Zeitform mit „Jetzt“', t['zeit'] == 0, t['zeit'])
        check('Kassenbon: immer Rückgeld', not t['bon'], t['bon'][:3])
        check('Einkaufen: immer drei Antworten', not t['opt'], sorted(set(t['opt']))[:3])
        check('Lese-Kacheln mit eigenem Namen', len(set(t['lesen'])) == len(t['lesen']), t['lesen'])
        check('Mathe-Startseite mit Zehnerpartner', 'Zehnerpartner' in t['mathe'], t['mathe'])
        s = await pg.evaluate("""(() => { const bad = []; let n = 0; const f = WRITE.W11; for(let i = 0; i < 300; i++){ for(const g of f){ const it = g(); if(/zum letzten Satz/.test(it.q || '')){ n++; if((it.options || []).some(o => /Danach/.test(o.a || o.h || o))) bad.push(JSON.stringify(it.options).slice(0, 120)); } } } return {n, bad}; })()""")
        check('Satzanfänge: „Danach“ nicht beim letzten Satz', s['n'] > 5 and not s['bad'], f"{s['n']} Aufgaben, {s['bad'][:1]}")
        await pg.evaluate("setCtx('class'); app.mode = 'tclock'; render()"); await pg.wait_for_timeout(300)
        bg = await pg.evaluate("(() => { const b = document.querySelector('#modes button[aria-pressed=true]'); return b && b.querySelector('.ct-sym') ? getComputedStyle(b).backgroundColor : null; })()")
        check('Gewähltes Werkzeug: heller Grund hinter der Zeichnung', bg == 'rgb(255, 255, 255)', bg)
        h = await br.new_page(viewport={'width': 390, 'height': 844}); await h.goto(URL); await h.wait_for_timeout(400)
        for i in range(3):
            await h.evaluate("setCtx('practice'); app.wz = null; app.mode = 'read'; app.read.lvl = 'Z3'; app.read.item = null; render()"); await h.wait_for_timeout(250)
            d = await h.evaluate("(() => { const e = document.querySelector('.it-ast'), r = e.getBoundingClientRect(); return {l: r.left, r: r.right, o: e.scrollWidth - e.clientWidth}; })()")
            check('Handy: Zerlegung ganz sichtbar', d['l'] >= 0 and d['r'] <= 390 and d['o'] <= 1, d)
        await br.close()
    print('FEHLER:' if ERR else 'ALLES OK', ERR or '')
    raise SystemExit(1 if ERR else 0)

asyncio.run(main())
