"""Üben in Blöcken (KC-F1, Stefan 22.12.2026, 20:55): Stufen mit mehreren Aufgabenarten mischen nicht.
- Jede Art der Tabelle BLK ist vollständig (jeder Baustein genau einmal) und liefert Aufgaben mit Lösung; genug verschiedene Aufgaben je Art.
- Eine Runde = eine Art; nach 5 gleich richtigen kommt mit der nächsten Runde die nächste Art, nach der letzten von vorn; vor jeder neuen Art wird vorgemacht.
- „Schwerer“ erst, wenn alle Arten dran waren; Falsches zählt nicht; Stand bleibt je Kind (auch nach dem Neuladen); Art oben wählbar; ohne Runden sofortiger Wechsel."""
import asyncio, sys
from common import URL, launch, FOKUS_AUS
from playwright.async_api import async_playwright

RES = []
def chk(name, cond, info=''):
    RES.append(bool(cond)); print(('ok     ' if cond else 'FEHLER ') + f'[{name}] {info if not cond else ""}')

BANK = r"""() => { const bad = []; app.ctx = 'practice'; const few = {};
  for(const [l, arts] of Object.entries(BLK)){
    const axB = AXES[l[0]]?.items[l], bank = BLK_BANK[l] || WRITE_UEBEN[l] || [...(PRACT_ITEMS[l] || READ[l] || PHON[l] || WRITE[l] || CLOCK[l] || G_ITEMS[l] || H_ITEMS[l] || Z_ITEMS[l] || axB || []), ...(WRITE_PRACTICE[l] || [])];
    const all = arts.flatMap(a => a[1]).sort((a, b) => a - b).join(); if(all !== [...bank.keys()].join()) bad.push(`${l}: Bausteine ${all} statt ${[...bank.keys()].join()}`);
    if(new Set(arts.map(a => a[0])).size !== arts.length || arts.some(a => a[0].length > 24)) bad.push(l + ' Namen');
    arts.forEach(([n, g]) => { const s = new Set(); for(let i = 0; i < 400; i++){ freshNew(); const it = bank[pick(g)](); if(!it.label && !it.prompt) bad.push(l + ' ' + n + ' leer'); s.add(blkSig(it)); } if(s.size < 9) few[l + ' ' + n] = s.size; });
  }
  return {bad, few}; }"""

# eine Stufe durchspielen: n Aufgaben, alles richtig (oder nach ok(i)); Rückgabe: Folge der Arten, Vormachen, Rundenende
PLAY = r"""([l, n, okEvery]) => { const R = app.read, ev = evalItem; let i = 0; const seq = [], demo = [], ends = [];
  evalItem = () => ({ok: okEvery !== 'nie', given:'x', obs:[]});
  try { clearTimeout(app.demoT); setCtx('practice'); app.mode = 'read'; R.seen = new Set(); roundNew(); Object.assign(R, {lvl:l, item:null, demo:false, streak:0, miss:0}); render();
    if(!R.item) readNew();
    for(; i < n; i++){
      if(R.demo){ demo.push(BLK[l][blkMem(l).art][0]); clearTimeout(app.demoT); R.demo = false; R.nextGi = R.gi; R.nextArt = rdArtKey(R.item); readNew(); if(R.demo) demo.push('doppelt'); }
      seq.push(blkMem(l).art + (BLK[l][blkMem(l).art][1].includes(R.item._gi) ? '' : '!' + R.item._gi));
      if(+document.querySelector('[data-blk]')?.value !== blkMem(l).art) demo.push('Auswahl oben zeigt andere Art');
      readCheck(); if(app.round.res.length >= roundLen() && roundOn()){ clearTimeout(app.round.timer); roundEnd(); const e = document.querySelector('.round-end'); ends.push([...e.querySelectorAll('[data-round]')].map(b => b.dataset.round).join('+') + '|' + (e.querySelector('.pm-nextround')?.textContent || '')); e.querySelector('[data-round=again]').click(); }
      else { skipMark(); readNew(); }
    }
    return {seq: seq.join(' '), demo, ends, mem: {...blkMem(l)}, lad: curProfile()?.ladder?.['blk|' + l]}; } finally { evalItem = ev; clearTimeout(app.demoT); clearTimeout(app.round.timer); } }"""


async def main():
    async with async_playwright() as p:
        b = await launch(p); errs = []
        ctx = await b.new_context(viewport={'width': 1180, 'height': 820}, is_mobile=True, has_touch=True); pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.add_init_script(FOKUS_AUS); await pg.goto(URL); await pg.wait_for_timeout(500)
        r = await pg.evaluate(BANK); chk('jede Aufgabenart einmal zugeordnet', not r['bad'], r['bad']); chk('mindestens 9 verschiedene Aufgaben je Art', not r['few'], r['few'])

        await pg.evaluate("() => { const id = newId('p-'); data.profiles.push({id, name:'Kind A', created:1, updated:1, world:'HS'}); data.current = id; settings.vormachen = 'on'; saveData(); }")
        for l in await pg.evaluate("Object.keys(BLK)"):
            k = await pg.evaluate("l => BLK[l].length", l); n = 10*k + 3; x = await pg.evaluate(PLAY, [l, n, 'immer'])
            want = ' '.join(str((i//10) % k) for i in range(n)); names = await pg.evaluate("l => BLK[l].map(a => a[0])", l)
            chk(f'{l}: eine Runde je Art, dann von vorn', x['seq'] == want, x['seq'])
            chk(f'{l}: vor jeder Art einmal vorgemacht', x['demo'] == names, x['demo'])
            offen = [e for e in x['ends'][:k-1] if {'up', 'kurz'} & set(e.split('|')[0].split('+'))]
            chk(f'{l}: „Schwerer“ erst nach allen Arten', not offen and all(names[(i+1) % k] in e for i, e in enumerate(x['ends'])) and x['mem']['done'], x['ends'])
        x = await pg.evaluate(PLAY, ['Z2', 23, 'nie']); chk('Falsches zählt nicht: Art bleibt', len(set(x['seq'].split())) == 1 and x['mem']['ok'] <= 3, x)
        await pg.evaluate("() => { delete curProfile().ladder['blk|U1']; app.blkMem = {}; }")
        await pg.evaluate(PLAY, ['U1', 12, 'immer']); await pg.evaluate("saveData()"); cid = await pg.evaluate("data.current"); await pg.reload(); await pg.wait_for_timeout(400); await pg.evaluate("id => { data.current = id; }", cid)
        chk('Stand bleibt nach dem Neuladen', await pg.evaluate("(() => { const M = blkMem('U1'); return M.art === 1 && !M.done; })()"))

        # Auswahl oben, ohne Runden sofortiger Wechsel
        await pg.evaluate("() => { settings.vormachen = 'off'; settings.roundLen = 0; setCtx('practice'); app.mode = 'read'; Object.assign(app.read, {lvl:'U1', item:null}); render(); }"); await pg.wait_for_timeout(150)
        await pg.select_option('[data-blk]', '2'); await pg.wait_for_timeout(150)
        chk('Art oben wählen', await pg.evaluate("app.read.item.type") == 'clockset' and await pg.locator('[data-blk]').input_value() == '2')
        await pg.evaluate("() => { delete curProfile().ladder['blk|U1']; app.blkMem = {}; }")
        if await pg.evaluate("roundLen()") == 0:
            x = await pg.evaluate(PLAY, ['U1', 16, 'immer']); chk('ohne Runden: Wechsel nach 5 richtigen', x['seq'] == '0 0 0 0 0 1 1 1 1 1 2 2 2 2 2 0', x['seq'])
        else: chk('ohne Runden prüfbar', False)
        for vw, vh in ((1148, 802), (1200, 760), (390, 844)):
            await pg.set_viewport_size({'width': vw, 'height': vh}); bad = []
            for l in ('L11', 'U6', 'G2', 'H5', 'Z2', 'T3', 'W6'):
                o = await pg.evaluate("l => { app.mode = 'read'; Object.assign(app.read, {lvl:l, item:null, demo:false}); render(); const s = document.querySelector('[data-blk]')?.getBoundingClientRect(); return s && s.width > 40 && s.right <= innerWidth + 1 && document.documentElement.scrollWidth <= innerWidth + 1; }", l)
                if not o: bad.append(l)
            chk(f'Auswahl passt in {vw}×{vh}', not bad, bad)
        chk('keine Fehler', not errs, errs[:3]); await b.close()
    print(f'{sum(RES)} ok, {len(RES) - sum(RES)} FEHLER'); sys.exit(0 if all(RES) else 1)

asyncio.run(main())
