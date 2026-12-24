"""Einstufung im Test (DS2–DS4, Stefan 22.12.2026):
- DS2: Bei Auswahlaufgaben gilt eine Stufe bei 3 von 3 oder 4 von 5 als erreicht; die erste Zusatzaufgabe ist dieselbe Art noch einmal, keine Aufgabe doppelt.
- DS3: W5 Merkstellen und U5 Zeitspannen werden nie abgeleitet, sondern selbst getestet; altes abgeleitetes „erreicht“ verschwindet beim Laden.
- DS4: höchstens zwei Stufen auf einmal nach oben; der nächste Test beginnt dort, wo das Kind steht.
- Simulation: Kinder, die 9 von 10 Aufgaben richtig lösen, landen deutlich öfter auf ihrer Stufe als vorher (L10: 21 %, L6: 35 %, U3: 43 %)."""
import asyncio, json
from common import URL, launch
from playwright.async_api import async_playwright

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

JS = r"""(() => { const o = {}, ev = evalItem, rd = renderDiag; renderDiag = () => {}; let can = () => true, P = 1, script = null, fest = false;   /* fest: „kann nicht“ heißt immer falsch, ohne Raten */
  evalItem = it => ({ok: script && script.length ? script.shift() : Math.random() < (can(app.diag.key) ? P : fest ? 0 : DIAG_CHOICE(it) ? 1/3 : .05), given:'1', obs:[]});
  const kid = (m = {}) => { const id = newId('p-'); data.profiles.push({id, name:'Kind A', created:1, updated:1, world:'HS'}); data.current = id; for(const [k, v] of Object.entries(m)) setCell(id, k, v); return id; };
  const run = (subj, f, p = 1) => { can = f; P = p; diagStart(subj); const d = app.diag, keys = []; let g = 0; while(!d.done && g++ < 200){ if(keys.at(-1) !== d.key) keys.push(d.key); diagAnswer(false); } return keys; };
  try {
    /* DS2: Fehler bei der zweiten Aufgabe, dann alles richtig */
    let id = kid(); can = () => true; script = [true, false, true, true, true]; diagStart('L'); const d = app.diag, k = d.key; for(let i = 0; i < 4; i++) diagAnswer(false);
    o.arten = d.items.map(x => x._dg); o.labels = d.items.map(x => x.label); o.nochDa = d.key === k; diagAnswer(false); o.erg = matrixOf(id)[k]; o.erg = [o.erg.status, o.erg.sum]; script = null;
    /* genug Aufgaben in jeder Stufe mit Auswahl */
    o.leer = []; for(const key of [...L_LEVELS.map(l => 'L|' + l), ...P_LEVELS.map(l => 'P|' + l), ...U_LEVELS.map(l => 'U|' + l), ...G_LEVELS.map(l => 'G|' + l), ...H_LEVELS.map(l => 'H|' + l)]){
      kid(); diagStart(key[0] === 'L' || key[0] === 'P' ? 'L' : 'M2'); const x = app.diag; x.key = key; freshNew(); x.items = cellGen(itemsFor(key)); x.answers = []; x.idx = 0; script = [true, false, true, true, true];
      const ch = x.items.slice(0, 2).some(DIAG_CHOICE); if(!ch){ script = null; continue; } let n = 0; const items = x.items; while(x.key === key && x.items === items && n++ < 9) diagAnswer(false); const c = x.tested.at(-1); if(c?.key !== key || c.status !== 'erreicht' || c.sum !== '4 von 5 richtig') o.leer.push([key, c?.status, c?.sum]); script = null; }
    /* DS3 */
    fest = true; id = kid(); o.wKeys = run('W', key => key !== 'W|W5'); fest = false; o.w5 = matrixOf(id)['W|W5']?.status + '/' + matrixOf(id)['W|W5']?.quelle; o.w6 = matrixOf(id)['W|W6']?.status; o.wzone = zoneCells(id, 'W'); o.wgap = zoneReport(id, 'W').gaps.length;
    id = kid(); o.uKeys = run('M2', key => key !== 'U|U5' && key[0] === 'U'); o.u5 = matrixOf(id)['U|U5']?.status + '/' + matrixOf(id)['U|U5']?.quelle; o.u6 = matrixOf(id)['U|U6']?.status;
    id = kid(); run('W', key => ['W|W1', 'W|W2'].includes(key)); o.w5ohne = matrixOf(id)['W|W5'] === undefined;
    /* DS4 */
    kid(); const lk = run('L', () => true).filter(x => x !== 'L|L11' && x[0] === 'L').map(x => L_LINE().indexOf(x.slice(2))); o.sprung = Math.max(...lk.slice(1).map((x, i) => x - lk[i])); o.lk = lk;
    kid({'L|L1':{status:'nicht', quelle:'test'}}); o.startL1 = run('L', () => false)[0]; kid(); o.startNeu = run('L', () => false)[0];
    kid({'L|L1':{status:'erreicht', quelle:'test'}, 'L|L2':{status:'erreicht', quelle:'test'}, 'L|L3':{status:'erreicht', quelle:'test'}, 'L|L4':{status:'erreicht', quelle:'test'}, 'L|L5':{status:'erreicht', quelle:'test'}, 'L|L6':{status:'nicht', quelle:'test'}}); o.startL6 = run('L', () => false)[0];
    /* Simulation */
    const sim = (subj, keys, n, f, N = 150) => { let ok = 0, hi = 0; for(let r = 0; r < N; r++){ const i = kid(); run(subj, f, .9); let h = 0; keys.forEach((x, j) => { if(isOk(matrixOf(i)[x]?.status)) h = j + 1; }); if(h === n) ok++; if(h > n) hi++; data.profiles = data.profiles.filter(p => p.id !== i); delete data.matrix[i]; } return [Math.round(100*ok/N), Math.round(100*hi/N)]; };
    const LL = L_LINE().map(l => 'L|' + l), UU = U_LINE().map(l => 'U|' + l), g = n => key => key[0] === 'P' || (LL.includes(key) ? LL.indexOf(key) < n : n >= 10);
    o.sim = {L6: sim('L', LL, 6, g(6)), L10: sim('L', LL, 10, g(10)), U3: sim('M2', UU, 3, key => UU.includes(key) && UU.indexOf(key) < 3)};
  } finally { evalItem = ev; renderDiag = rd; } return o; })()"""

async def main():
    async with async_playwright() as p:
        br = await launch(p); pg = await br.new_page()
        pg.on('pageerror', lambda e: (ERR.append('pageerror'), print('ERR [pageerror]', e)))
        await pg.goto(URL); await pg.wait_for_timeout(400)
        # altes abgeleitetes „erreicht“ (W5, U5) verschwindet beim Laden, selbst getestetes bleibt
        await pg.evaluate("""(() => { data.profiles = [{id:'a', name:'Kind A', created:1, updated:1}, {id:'b', name:'Kind B', created:1, updated:1}]; data.matrix = {a:{'W|W5':{status:'erreicht', quelle:'abgeleitet'}, 'U|U5':{status:'erreicht', quelle:'abgeleitet'}, 'W|W4':{status:'erreicht', quelle:'abgeleitet'}}, b:{'W|W5':{status:'erreicht', quelle:'test'}}}; saveData(); })()""")
        await pg.reload(); await pg.wait_for_timeout(400)
        m = await pg.evaluate("[Object.keys(data.matrix.a), Object.keys(data.matrix.b)]")
        check('DS3: abgeleitetes W5/U5 zurückgenommen, Rest bleibt', m == [['W|W4'], ['W|W5']], m)
        await pg.close(); pg = await (await br.new_context()).new_page()   # Simulation in einem leeren Fenster, nichts speichern
        await pg.add_init_script("Storage.prototype.setItem = function(){}"); await pg.goto(URL); await pg.wait_for_timeout(400)
        o = await pg.evaluate(JS)
        check('DS2: ein Fehler → zwei weitere Aufgaben, zuerst dieselbe Art', o['nochDa'] and len(o['arten']) == 5 and o['arten'][3] == o['arten'][1] and o['erg'] == ['erreicht', '4 von 5 richtig'], f"{o['arten']} {o['erg']}")
        check('DS2: keine Aufgabe doppelt', len(set(o['labels'])) == 5, o['labels'])
        check('DS2: 4 von 5 in allen Stufen mit Auswahl', not o['leer'], o['leer'][:4])
        check('DS3: W5 selbst getestet, nicht abgeleitet', o['w5'] == 'nicht/test' and o['w6'] == 'erreicht' and o['wzone'] == ['W|W5'] and o['wgap'] == 0, f"{o['wKeys']} W5 {o['w5']} W6 {o['w6']} Zone {o['wzone']} Widersprüche {o['wgap']}")
        check('DS3: U5 selbst getestet', 'U|U5' in o['uKeys'] and o['u5'].endswith('/test') and o['u6'] == 'erreicht', f"{o['uKeys']} U5 {o['u5']} U6 {o['u6']}")
        check('DS3: W5 erst, wenn W4 klappt', o['w5ohne'])
        check('DS4: höchstens zwei Stufen nach oben', o['sprung'] <= 2, o['lk'])
        check('DS4: Start, wo das Kind steht', o['startL1'] == 'L|L1' and o['startNeu'] == 'L|L4' and o['startL6'] == 'L|L6', [o['startL1'], o['startNeu'], o['startL6']])
        s = o['sim']
        check('Simulation: Einstufung trifft', s['L6'][0] >= 52 and s['L10'][0] >= 52 and s['U3'][0] >= 60 and max(x[1] for x in s.values()) <= 18, f'genau / zu hoch in %: {s}')
        await br.close()
    print('FEHLER:' if ERR else 'ALLES OK', ERR or '')
    raise SystemExit(1 if ERR else 0)

asyncio.run(main())
