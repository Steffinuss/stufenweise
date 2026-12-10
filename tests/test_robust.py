"""Test robust (Stefan 10.12.2026, TR1–TR5): Ein Schüler rechnet 73 − 31 sicher, schreibt bei „10 = 4 + ?“ aber 14 und landete
im Arbeitsheft bei „Rechnen bis 10“ (Ergänzen bis 10, Plus bis 10 ab 1 + 1, Zehnerpartner).
Geprüft:
  A  Bausteine: Platzhalter erkennen, Formatfehler erkennen, schwerere Stufen, Widersprüche
  B  Seine Matrix (Bildschirmfoto 10.12.): Förderzonen an der Grenze (Ergänzen bis 1000, R3, Z3), Lücken in „Widersprüche – bitte prüfen“
  C  Gedachtes Kind „rechnet gut, liest Platzhalter falsch“ im ganzen Mathe-Test Teil 1: Zwillinge ohne Platzhalter, Befund Gleichheitszeichen,
     keine Förderzone unter dem sicheren Können
  D  Widerspruch im Test: R1 falsch, obwohl R4 erreicht → Nachprüfung, das bessere Ergebnis zählt
  E  Folgerichtiges Kind: keine Nachprüfung, keine Zwillinge (der Test wird für andere Kinder nicht länger)
  F  Arbeitsheft: Ergänzen bis 10 und Zehnerpartner nicht zweimal gleich
  G  TL1 Zahlenhaus bei Stufe III bis 10/20 · TL2 erste Rechen-Stufe erst mit Material · TL3 eine Rechnung nach der anderen"""
import asyncio, json, re
from common import URL, launch
from simlib import answer, math_skill
from playwright.async_api import async_playwright

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

KID = """(z) => { const id = newId('p-'); data.profiles.push({id, name:z.name, created:1, updated:1, world:'HS'}); selectProfile(id);
  for(const [k, st, q] of z.cells || []) setCell(id, k, {status:st, quelle:q || 'test', sum:''});
  saveData(); return id; }"""

# Matrix des Schülers vom 10.12.2026 (hell = abgeleitet)
SCHUELER = [['M|10|I', 'erreicht'], ['M|10|II', 'erreicht'], ['M|10|III', 'erreicht'], ['M|10|IV', 'nicht'],
            ['M|20|I', 'erreicht'], ['M|20|II', 'erreicht'], ['M|20|III', 'erreicht'],
            ['M|100|I', 'erreicht', 'abgeleitet'], ['M|100|II', 'erreicht', 'abgeleitet'], ['M|100|III', 'erreicht'],
            ['M|1000|I', 'erreicht', 'abgeleitet'], ['M|1000|II', 'erreicht', 'abgeleitet'], ['M|1000|III', 'erreicht'], ['M|1000|IV', 'teilweise'],
            ['R|R1', 'nicht'], ['R|R3', 'teilweise'], ['R|R4', 'teilweise'], ['R|R6', 'nicht'],
            ['Z|Z1', 'nicht'], ['Z|Z2', 'nicht'], ['Z|Z3', 'teilweise', 'abgeleitet'],
            ['S|S1', 'nicht'], ['S|S2', 'nicht'], ['U|U1', 'erreicht'], ['U|U2', 'nicht'],
            ['G|G1', 'erreicht', 'abgeleitet'], ['G|G2', 'erreicht'], ['G|G3', 'erreicht'], ['G|G4', 'erreicht'],
            ['H|H1', 'erreicht'], ['H|H2', 'erreicht'], ['H|H3', 'teilweise']]

# Antwort mit Platzhalter-Fehler: Felder mit Platzhalter bekommen a + b, alle anderen Felder stimmen (Zwillinge ohne Platzhalter auch)
PH_FILL = """(c) => { const it = app.diag.items[app.diag.idx], es = phEqs(it);
  if(it.type !== 'input' || !es.some(Boolean)) return false;
  const vals = it.fields.map((f, i) => !c ? f + 1 : es[i] ? es[i].a + es[i].b : f);
  const ins = [...document.querySelectorAll('#stage .dg-in, #controls .dg-in')];
  vals.forEach((v, i) => { ins[i].value = String(v); ins[i].dispatchEvent(new Event('input', {bubbles:true})); });
  diagAnswer(false); return true; }"""

async def run_test(pg, subj, skill, ph=False, rk_ok=None, steps=120):
    """Ganzer Test. skill(key) → richtig? ph: Platzhalter falsch lesen. rk_ok: in der Nachprüfung richtig (überschreibt skill)."""
    await pg.wait_for_timeout(100)
    if await pg.locator('#d-start').count(): await pg.click('#d-start')
    seq = []
    for _ in range(steps):
        if await pg.evaluate("!app.diag || app.diag.done"): break
        info = await pg.evaluate("(()=>{const d=app.diag,it=d.items[d.idx];return {key:d.key,twin:!!it.twin,rk:!!d.rk,type:it.type}})()")
        ok = skill(info['key'])
        if info['rk'] and rk_ok is not None: ok = rk_ok
        if info['twin']: ok = True if ph else ok
        if ph and await pg.evaluate(PH_FILL, ok):
            seq.append(f"{info['key']}:P")
        else:
            await answer(pg, ok); seq.append(f"{info['key']}:{'T' if info['twin'] else ''}{'R' if info['rk'] else ''}{'+' if ok else '-'}")
        await pg.wait_for_timeout(40)
    return seq

MAT = "pid => Object.fromEntries(Object.entries(matrixOf(pid)).map(([k, v]) => [k, v.status + (v.quelle === 'abgeleitet' ? '*' : '')]))"

async def main():
    async with async_playwright() as p:
        br = await launch(p); pg = await br.new_page(viewport={'width': 1180, 'height': 900})
        pg.on('pageerror', lambda e: (ERR.append('pageerror'), print('ERR [pageerror]', e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)

        # ---------- A Bausteine ----------
        r = await pg.evaluate("""() => ({
          e1: fmtEq('4 + ? = 10'), e2: fmtEq('? + 4 = 10'), e3: fmtEq('17 = 10 + ?'), e4: fmtEq('8 = ? + 3'), e5: fmtEq('10 − ? = 4'), e6: fmtEq('4 + 6 = ?'),
          f1: fmtCheck({type:'input', text:'4 + ? = 10', fields:[6]}, ['14']), f2: fmtCheck({type:'input', text:'4 + ? = 10', fields:[6]}, ['7']),
          f3: fmtCheck({type:'input', text:'10 + 6 = ?     17 = 10 + ?', fieldLabels:['10 + 6', '17 = 10 + ?'], fields:[16, 7]}, ['16', '27']),
          f4: fmtCheck({type:'input', text:'10 + 6 = ?     17 = 10 + ?', fieldLabels:['10 + 6', '17 = 10 + ?'], fields:[16, 7]}, ['15', '27']),
          h1: harderOf('R|R1'), h2: harderOf('Z|Z1'), h3: harderOf('M|10|IV'), h4: harderOf('V|V1'), h5: harderOf('R|R7'),
          tw: fmtTwin({kern:true}, {a:4, b:10}) })""")
        check('A Platzhalter erkannt', r['e1'] == {'a': 4, 'b': 10, 'eq': '4 + ? = 10'} and r['e2']['a'] == 4 and r['e3'] == {'a': 10, 'b': 17, 'eq': '17 = 10 + ?'} and r['e4']['a'] == 3 and r['e5'] is None and r['e6'] is None, str(r)[:200])
        check('A Formatfehler 4 + ? = 10 → 14 erkannt, 7 nicht', r['f1'] and r['f1']['others'] and r['f2'] is None)
        check('A zwei Rechnungen: Fehler im zweiten Feld, erstes richtig/falsch', r['f3'] and r['f3']['i'] == 1 and r['f3']['others'] and r['f4'] and not r['f4']['others'])
        check('A schwerere Stufen', r['h1'][:2] == ['R|R2', 'R|R3'] and 'R|R7' not in r['h1'] and 'R|R3' in r['h2'] and 'M|10|V' in r['h3'] and 'M|1000|IV' in r['h3'] and r['h4'] == [] and r['h5'] == [], str(r['h3']))
        check('A Zwilling ohne Platzhalter', r['tw']['fields'] == [6] and '+ ?' not in r['tw']['prompt'] and '= ?' not in r['tw']['prompt'] and r['tw']['kern'] and r['tw'].get('svg'), r['tw']['prompt'])

        # ---------- B Matrix des Schülers ----------
        pid = await pg.evaluate(KID, {'name': 'Schueler', 'cells': SCHUELER})
        z = await pg.evaluate("pid => zoneCells(pid, 'M')", pid)
        rep = await pg.evaluate("pid => { const r = zoneReport(pid, 'M'); return {prio: r.zones.filter(z => z.prio).map(z => z.key), gaps: r.gaps.map(g => g.key)}; }", pid)
        check('B Förderzonen an der Grenze', rep['prio'] == ['M|1000|IV', 'R|R3', 'Z|Z3'], str(rep['prio']) + ' alle: ' + str(z))
        check('B keine Zone unter dem sicheren Können', not {'R|R1', 'Z|Z1', 'Z|Z2', 'M|10|IV'} & set(z), str(z))
        check('B Widersprüche gelistet', {'R|R1', 'Z|Z1', 'Z|Z2', 'M|10|IV'} <= set(rep['gaps']) and 'R|R3' not in rep['gaps'], str(rep['gaps']))
        await pg.evaluate("pid => { data.current = pid; openStats(); }", pid); await pg.wait_for_timeout(300)
        html = await pg.evaluate("$('#stats-body').innerHTML")
        check('B Lernstand zeigt „Widersprüche – bitte prüfen“ und gestrichelte Zellen', 'Widersprüche – bitte prüfen' in html and 'mx no wid' in html)
        await pg.evaluate("$('#dlg-stats').close()")
        # Heft folgt den Förderzonen: kein „Plus bis 10“ mehr
        hz = await pg.evaluate("pid => heftZones ? heftZones(pid).map(z => z.key || z) : null", pid) if await pg.evaluate("typeof heftZones === 'function'") else None
        if hz is not None: check('B Heft nimmt die Zonen an der Grenze', not {'R|R1', 'Z|Z1', 'M|10|IV'} & set(map(str, hz)), str(hz))

        # ---------- C Platzhalter-Kind im Mathe-Test Teil 1 ----------
        def ph_skill(key):
            a = key.split('|')
            if a[0] == 'M': return ['I', 'II', 'III', 'IV'].count(a[2]) > 0
            if a[0] == 'R': return int(a[1][1]) <= 5
            if a[0] == 'Z': return True
            if a[0] == 'S': return int(a[1][1]) <= 2
            return False
        pid = await pg.evaluate(KID, {'name': 'Platzhalter'})
        await pg.evaluate("diagStart('M1', false)")
        seq = await run_test(pg, 'M', ph_skill, ph=True)
        m = await pg.evaluate(MAT, pid)
        info = await pg.evaluate("""pid => { const m = matrixOf(pid), it = Object.values(m).flatMap(c => c.items || []);
          return {tw: it.filter(a => a.twin).length, nc: it.filter(a => a.nc).length, rk: it.filter(a => a.rk).length, bef: data.profiles.find(p => p.id === pid).befund || null,
            zones: zoneCells(pid, 'M'), ileb: zoneReport(pid, 'M').ileb}; }""", pid)
        print('   Ablauf:', ' '.join(seq))
        print('   Matrix:', json.dumps(m, ensure_ascii=False))
        check('C Zwillinge ohne Platzhalter kamen und zählen', info['tw'] >= 1 and info['nc'] == info['tw'], f"Zwillinge {info['tw']}, nicht gezählt {info['nc']}")
        check('C Stufe III bis 20 trotz „17 = 10 + ?“ erreicht', m.get('M|20|III') == 'erreicht', m.get('M|20|III'))
        check('C Rechnen an der Grenze (R6), nicht bei R1/R2', 'R|R6' in info['zones'] and not {'R|R1', 'R|R2', 'Z|Z1', 'Z|Z2'} & set(info['zones']), str(info['zones']))
        check('C keine Förderzone bis 20', not [k for k in info['zones'] if re.match(r'M\|(10|20)\|', k)], str(info['zones']))
        check('C Befund Gleichheitszeichen gespeichert', bool(info['bef'] and info['bef'].get('gz') and info['bef']['gz']['n'] >= 1 and info['bef']['gz']['twOk'] >= 1 and '→' in info['bef']['gz']['bsp'][0]), str(info['bef']))
        check('C ILEB nennt das Gleichheitszeichen', 'Gleichheitszeichen' in info['ileb']['ziel'] and 'Gleichheitszeichen' in info['ileb']['massnahmen'] and 'rechne aus' in info['ileb']['lernstand'])
        await pg.evaluate("pid => { data.current = pid; openStats(); }", pid); await pg.wait_for_timeout(300)
        html = await pg.evaluate("$('#stats-body').innerHTML")
        check('C Lernstand zeigt den Befund mit Arbeitsblatt', 'Besonderer Befund: Gleichheitszeichen' in html and 'data-sheetzone="M|10|III"' in html)
        await pg.click('[data-befund-del="gz"]'); await pg.wait_for_timeout(200)
        check('C Befund erledigt entfernt ihn', not await pg.evaluate("pid => !!data.profiles.find(p => p.id === pid).befund?.gz", pid))
        await pg.evaluate("$('#dlg-stats').close()")
        rep_html = await pg.evaluate("pid => { data.profiles.find(p => p.id === pid).befund = {gz:{date:Date.now(), n:2, tw:1, twOk:1, bsp:['10 = 4 + ? → 14']}}; return buildReport(pid, 'teacher').html; }", pid)
        check('C Lernstandsbericht nennt den Befund', 'Besonderer Befund: Gleichheitszeichen' in rep_html and '10 = 4 + ? → 14' in rep_html)

        # ---------- D Widerspruch im Test ----------
        for rk_ok, want in [(True, 'erreicht'), (False, 'nicht')]:
            pid = await pg.evaluate(KID, {'name': 'Wid', 'cells': [['R|R1', 'nicht'], ['R|R4', 'erreicht']]})
            await pg.evaluate("diagStart('M', true)")
            r1 = {'n': 0}
            def sk(key, r1=r1):
                if key == 'R|R1': return False
                return True
            seq = await run_test(pg, 'M', sk, rk_ok=rk_ok)
            c = await pg.evaluate("pid => matrixOf(pid)['R|R1']", pid)
            print('   Ablauf:', ' '.join(seq))
            check(f'D R1 nachgeprüft ({"richtig" if rk_ok else "wieder falsch"}) → {want}', c['status'] == want and any('nachgeprüft' in o for o in c['obs']) and 'nachgeprüft' in c['sum'], f"{c['status']} · {c['sum']}")
            if not rk_ok:
                g = await pg.evaluate("pid => zoneReport(pid, 'M').gaps.map(g => g.key)", pid)
                check('D bleibt der Widerspruch, steht R1 in der Liste und ist keine Zone', 'R|R1' in g and 'R|R1' not in await pg.evaluate("pid => zoneCells(pid, 'M')", pid), str(g))

        # ---------- E Folgerichtige Kinder: keine Nachprüfung, keine Zwillinge ----------
        for name, sk in [('Ben', math_skill({10: 5, 20: 5, 100: 2, 1000: 0}, 1, 2, 3)), ('Ida', math_skill({10: 5, 20: 3, 100: 0, 1000: 0}, 0, 2, 2)), ('Kai', math_skill({10: 5, 20: 5, 100: 5, 1000: 5}, 4, 6, 7))]:
            pid = await pg.evaluate(KID, {'name': name})
            await pg.evaluate("diagStart('M1', false)")
            seq = await run_test(pg, 'M', sk)
            n = await pg.evaluate("pid => { const it = Object.values(matrixOf(pid)).flatMap(c => c.items || []); return {rk: it.filter(a => a.rk).length, tw: it.filter(a => a.twin).length, bef: !!data.profiles.find(p => p.id === pid).befund}; }", pid)
            check(f'E {name}: keine Nachprüfung, keine Zwillinge, kein Befund', n == {'rk': 0, 'tw': 0, 'bef': False}, f'{n} · {len(seq)} Aufgaben')

        # ---------- F Arbeitsheft: keine gleichen Seiten ----------
        texts = """async ([topic, mat]) => { const T = {topic, zr:10}, o = {onlyGi:0, mat, stufe:0};
          const items = await heftPages('none', [{kind:'ueben', t:T, ch:0, o}, {kind:'ueben', t:T, ch:0, o}, {kind:'ueben', t:T, ch:0, o}]);
          return items.map(it => [...new DOMParser().parseFromString(it.html, 'text/html').querySelectorAll('.ab-task')].map(t => { const c = t.cloneNode(true); c.querySelector('.nr')?.remove(); return c.textContent.replace(/\\s+/g, ' ').trim(); }).join(' | ')); }"""
        # Zehnerpartner (9 Aufgaben) und Seiten mit Zehnerfeld (Karton für 10: 7 Aufgaben) haben zu wenig Vorrat; dort bleibt es bei leicht → schwer.
        for topic, mat, name in [('M:ergaenzen', False, 'Ergänzen bis 10 im Kopf')]:
            same = 0
            for _ in range(3):
                pages = await pg.evaluate(texts, [topic, mat])
                same += len(pages) - len(set(pages))
            check(f'F {name}: Heftseiten nicht gleich', same == 0, f'{same} gleiche Seiten in 3 Versuchen')
        # ---------- G TL1–TL3 (Stefan 10.12.2026, 14:41) ----------
        r = await pg.evaluate("() => [MATH.III(10)[0](), MATH.III(20)[0]()].map(x => ({h: x.house, f: x.fields, k: x.kern}))")
        check('G TL1 Zahlenhaus als Kernaufgabe bis 10 und 20', all(x['h'] and len(x['f']) == 1 and x['k'] for x in r) and r[1]['h']['a'] == 10, str(r))
        await pg.evaluate("diagStart('M1')"); await pg.wait_for_timeout(100); await pg.click('#d-start')
        await pg.evaluate("(()=>{const d=app.diag; d.key='M|10|III'; d.items=[MATH.III(10)[0]()]; d.idx=0; d.resp=null; d.answers=[]; renderDiag();})()")
        check('G TL1 Zahlenhaus mit einem Feld im Haus', await pg.evaluate("document.querySelectorAll('#stage .it-house .dg-in').length === 1 && document.querySelectorAll('#stage .dg-in').length === 1"))
        await pg.evaluate("(()=>{const d=app.diag; d.key='R|R2'; d.items=[R_ITEMS.R2[0](), R_ITEMS.R2[1]()]; d.idx=0; d.resp=null; d.answers=[]; renderDiag();})()")
        vis = await pg.evaluate("[...document.querySelectorAll('#stage .it-part')].map(x => !x.hidden)")
        f = await pg.evaluate("app.diag.items[0].fields")
        await pg.evaluate("v => { const i = document.querySelector('#stage .dg-in'); i.value = String(v); i.dispatchEvent(new Event('input', {bubbles:true})); diagAnswer(false); }", f[0])
        vis2 = await pg.evaluate("[...document.querySelectorAll('#stage .it-part')].map(x => !x.hidden)")
        n0 = await pg.evaluate("app.diag.answers.length")
        await pg.evaluate("v => { const i = document.querySelectorAll('#stage .dg-in')[1]; i.value = String(v); i.dispatchEvent(new Event('input', {bubbles:true})); diagAnswer(false); }", f[1])
        a = await pg.evaluate("app.diag.answers")
        check('G TL3 erst eine Rechnung, dann die zweite, gewertet als eine Aufgabe', vis == [True, False] and vis2 == [False, True] and n0 == 0 and len(a) == 1 and a[0]['ok'], f'{vis} {vis2} {n0} {a}')
        await pg.evaluate("app.diag = null; app.mode = 'number'; render()")
        # TL2: erste Rechen-Stufe des Tests: erst Material, dann im Kopf; weitere Stufen ohne Material vorneweg
        for name, rok, want in [('Rechnerin', True, ', im Kopf 2 von 2 richtig'), ('Anfaenger', False, 'im Kopf noch nicht geprüft')]:
            def sk(key, rok=rok):
                a = key.split('|')
                if a[0] == 'M': return a[2] in ('I', 'II', 'III') and int(a[1]) <= 100   # Start bei R4
                if a[0] == 'R': return rok and int(a[1][1]) <= 4
                return False
            pid = await pg.evaluate(KID, {'name': name})
            await pg.evaluate("diagStart('M1', false)")
            seq = await run_test(pg, 'M', sk)
            rs = await pg.evaluate("pid => { const h = (data.mhist[pid] || []).filter(e => e.key.startsWith('R|') && e.quelle === 'test'); return h.map(e => [e.key, e.status, e.sum]); }", pid)
            print('   R:', rs)
            first, rest = rs[0], rs[1:]
            check(f'G TL2 {name}: erste Rechen-Stufe mit Material vorneweg', want in first[2] and all('mit Material' not in x[2] or 'ohne Material' in x[2] for x in rest), str(first))
        await br.close()
    print('FEHLER:', ERR) if ERR else print('alles ok')

asyncio.run(main())
