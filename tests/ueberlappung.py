"""Kein Text liegt auf einem anderen (Komplettcheck 24.12.2026): alle Übungen mit jeder Aufgabenart auf dem iPad, Pläne und Tabellen (L8)
zusätzlich am Mac, hochkant und am Handy, dazu die Lernlandkarte mit vollem Lernstand. Vorher lag beim Stundenplan die letzte Spalte unter
den Antworten, und am Handy lagen die Sätze der Lernlandkarte übereinander."""
import asyncio, sys
from common import URL, launch
from playwright.async_api import async_playwright

ERR = []
VP = {'iPad': (1148, 802), 'iPad Safari': (1080, 740), 'Mac': (1280, 832), 'hochkant': (810, 1080), 'Handy': (390, 844)}
OVER = r"""() => { const vis = e => e.checkVisibility({opacityProperty:true, visibilityProperty:true}), tb = [], out = [];
  const clip = e => { let c = {l:0, t:0, r:innerWidth, b:innerHeight}; for(let p = e; p && p !== document.documentElement; p = p.parentElement){ const s = getComputedStyle(p); if(p instanceof SVGElement || !/(auto|scroll|hidden|clip)/.test(s.overflowX + s.overflowY)) continue; const q = p.getBoundingClientRect(); c = {l:Math.max(c.l, q.left), t:Math.max(c.t, q.top), r:Math.min(c.r, q.right), b:Math.min(c.b, q.bottom)}; } return c; };
  const tw = document.createTreeWalker(document.querySelector('#stage'), NodeFilter.SHOW_TEXT); let n;
  while(n = tw.nextNode()){ const e = n.parentElement; if(!n.textContent.trim() || !vis(e)) continue; const g = document.createRange(); g.selectNodeContents(n); const c = clip(e);
    for(const q of g.getClientRects()){ const m = q.height*.18, r = {l:Math.max(q.left, c.l), r:Math.min(q.right, c.r), t:Math.max(q.top + m, c.t), b:Math.min(q.bottom - m, c.b)}; if(r.r - r.l > 3 && r.b - r.t > 3) tb.push([e, r, n.textContent.trim().slice(0, 24)]); } }
  for(let i = 0; i < tb.length; i++) for(let j = i + 1; j < tb.length; j++){ const [e, a, x] = tb[i], [f, b, y] = tb[j]; if(e !== f && Math.min(a.r, b.r) - Math.max(a.l, b.l) > 3 && Math.min(a.b, b.b) - Math.max(a.t, b.t) > 3) out.push(`„${x}“ auf „${y}“`); }
  return out.slice(0, 3); }"""
KIND = r"""w => { const id = newId('p-'); data.profiles = [{id, name:'Kind A', created:1, updated:1, world:w}]; data.current = id; settings.vormachen = 'off'; setCtx('practice'); }"""
ZEIG = r"""([l, i]) => { const bank = [...(PRACT_ITEMS[l] || READ[l] || PHON[l] || WRITE[l] || CLOCK[l] || G_ITEMS[l] || H_ITEMS[l] || Z_ITEMS[l] || AXES[l[0]]?.items[l] || [])]; if(i >= bank.length) return false;
  settings.subject = subjOfLvl(l) || 'M'; Object.assign(app.read, {lvl:l, item:null, demo:false}); app.mode = 'read'; render(); const it = bank[i](); if(!it) return true; Object.assign(app.read, {item:it, sel:null, val:'', fb:null, tries:0}); render(); return true; }"""

async def main():
    async with async_playwright() as p:
        br = await launch(p)
        for name, (w, h) in VP.items():
            cx = await br.new_context(viewport={'width': w, 'height': h}, has_touch=name != 'Mac', is_mobile=name == 'Handy'); pg = await cx.new_page()
            pg.on('pageerror', lambda e: ERR.append('pageerror ' + str(e)[:160])); await pg.goto(URL); await pg.wait_for_timeout(500)
            lv = await pg.evaluate("[...L_LEVELS, ...W_LEVELS, ...P_LEVELS, ...U_LEVELS, ...G_LEVELS, ...H_LEVELS, ...Z_LEVELS, ...A_LEVELS, ...T_LEVELS, ...Object.keys(PRACT_ITEMS)]") if name == 'iPad' else ['L8']
            bad, n = {}, 0
            for welt in ['HS', 'BSS'] if name != 'iPad' else ['HS']:
                await pg.evaluate(KIND, welt)
                for l in lv:
                    for i in range(40):
                        ok = True
                        for _ in range(12 if l == 'L8' else 1):
                            try: ok = await pg.evaluate(ZEIG, [l, i])
                            except Exception as e: bad.setdefault(f'{l}/{i}', 'JS ' + str(e)[:120]); break
                            if not ok: break
                            await pg.wait_for_timeout(25); n += 1; o = await pg.evaluate(OVER)
                            if o: bad.setdefault(f'{l}/{i}', o[0])
                        if not ok: break
            await pg.evaluate("() => { const id = data.current; for(const t of TEST_IDS) testKeys(t).forEach((k, i, a) => setCell(id, k, {status: i < a.length*.6 ? 'erreicht' : 'nicht', quelle:'test'})); app.mode = 'map'; render(); }"); await pg.wait_for_timeout(200)
            o = await pg.evaluate(OVER)
            if o: bad['Lernlandkarte'] = o[0]
            print(('ok     ' if not bad else 'FEHLER ') + f'[{name}] {n} Aufgaben' + ('' if not bad else ' ' + str(dict(list(bad.items())[:6])))); ERR.extend(bad)
            await cx.close()
        # Anzeigegröße 120 %: Basis liegt nicht unter den Knöpfen
        for name, (w, h) in {'iPad Safari': VP['iPad Safari'], 'Mac': (1200, 760)}.items():
            pg = await br.new_page(viewport={'width': w, 'height': h}); await pg.goto(URL); await pg.wait_for_timeout(400); await pg.evaluate(KIND, 'HS'); await pg.evaluate("() => { settings.uiSize = '120'; saveSettings(); applyUiSize(); settings.subject = 'B'; }")
            bad = await pg.evaluate(r"""async () => { const bad = []; for(const l of B_ZONE_ORDER.map(k => k.split('|')[1])) for(let i = 0; i < 4; i++){ Object.assign(app.read, {lvl:l, item:null, demo:false}); app.mode = 'read'; render(); await new Promise(r => setTimeout(r, 60));
              const c = Math.min(...[...document.querySelectorAll('#controls button')].map(b => b.getBoundingClientRect().top)), u = Math.max(...[...document.querySelectorAll('#stage .it-wrap button, #stage .it-wrap svg')].map(b => b.getBoundingClientRect().bottom)); if(u > c + 1) bad.push(`${l} ${Math.round(u - c)} px`); } return [...new Set(bad)]; }""")
            print(('ok     ' if not bad else 'FEHLER ') + f'[{name}, 120 %] Basis über den Knöpfen ' + str(bad[:4] or '')); ERR.extend(bad); await pg.close()
        await br.close()
    print('FEHLER: ' + ', '.join(ERR[:12]) if ERR else 'alles ok'); sys.exit(1 if ERR else 0)

asyncio.run(main())
