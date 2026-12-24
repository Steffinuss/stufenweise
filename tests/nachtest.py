"""Nachtest und „Nächste Stufe probieren“ (24.12.2026): Jede offene Förderzone kommt im Nachtest vor (vorher fehlte das Einmaleins R7),
und „Nächste Stufe probieren“ startet für jede Stufe, die ein Test prüft (vorher brach es bei R7 und Z1–Z3 ab und zeigte die Übung „Zahlen“)."""
import asyncio, sys
from common import URL, launch
from playwright.async_api import async_playwright

RES = []
def chk(name, cond, info=''):
    RES.append(bool(cond)); print(('ok     ' if cond else 'FEHLER ') + f'[{name}] {info if not cond else ""}')

JS = r"""() => { const out = {plan:[], kurz:[], text:[]}, id = 'p-n'; setCtx('practice');
  for(const t of TEST_IDS){ const ks = testKeys(t);
    for(const k of ks){ const [ax, a] = k.split('|'); Object.assign(data, {profiles:[{id, name:'Kind A', created:1, updated:1, world:'HS'}], current:id, matrix:{}, mhist:{}});
      ks.slice(0, ks.indexOf(k)).filter(x => x[0] === ax && (ax !== 'M' || x.split('|')[1] === a)).forEach(x => setCell(id, x, {status:'erreicht', quelle:'test'})); setCell(id, k, {status:'nicht', quelle:'test'}); if(k === 'Z|Z3') setCell(id, 'R|R3', {status:'nicht', quelle:'test'});   /* Z3 kommt immer aus R3 */
      if(zoneCells(id, t).includes(k)){ const d = {subj:t, pid:id, re:true, res:{}, tested:[]}, g = TESTS[t].rePlan(d), seen = []; let x = g.next(), n = 0; while(!x.done && n++ < 40){ seen.push(x.value); d.res[x.value] = 'nicht'; x = g.next('nicht'); }
        if(!seen.includes(k) && !(k === 'Z|Z3' && seen.includes('R|R3'))) out.plan.push(k + ': ' + seen.join()); }
      quickTest(k); const h = document.querySelector('#stage').innerText; if(app.mode !== 'diag' || app.diag?.key !== k || !/Ein paar Aufgaben zu: \S/.test(h.replace(/\s+/g, ' '))) out.kurz.push(k + ' ' + app.mode); if(/undefined|NaN/.test(h)) out.text.push(k); app.diag = null; app.mode = 'home'; } }
  return out; }"""


async def main():
    async with async_playwright() as p:
        b = await launch(p); errs = []; pg = await b.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); await pg.goto(URL); await pg.wait_for_timeout(500)
        r = await pg.evaluate(JS)
        chk('Nachtest prüft jede offene Förderzone', not r['plan'], r['plan'][:8]); chk('Nächste Stufe probieren startet überall', not r['kurz'], r['kurz'][:8]); chk('Texte vollständig', not r['text'], r['text'][:8])
        chk('keine Fehler', not errs, errs[:3]); await b.close()
    print(f'{sum(RES)} ok, {len(RES) - sum(RES)} FEHLER'); sys.exit(0 if all(RES) else 1)

asyncio.run(main())
