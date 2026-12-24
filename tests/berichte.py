"""Berichte und Texte je Stufe (24.12.2026): Jede Stufe, die ein Test prüft, hat einen Ich-Satz (Lernlandkarte, Elterninfo) und einen Vorschlag für zu Hause;
keine leeren Punkte, keine doppelten Satzzeichen in ILEB-Text, Elterninfo, Wochenübersicht und Lernstandsbericht; ILEB nennt überall den Bildungsplan gleich;
Sicherung zusammenführen übernimmt auch Aufwärmen, Materialkiste und Fehlerzähler, ohne doppelt zu zählen."""
import asyncio, sys
from common import URL, launch
from playwright.async_api import async_playwright

RES = []
def chk(name, cond, info=''):
    RES.append(bool(cond)); print(('ok     ' if cond else 'FEHLER ') + f'[{name}] {info if not cond else ""}')

TEXTE = r"""() => { const bad = {ich:[], home:[], leer:[], punkt:[], bp:[], doppelt:[], schule:[]}, PK = /[?!…]\.(\s|$)|\.\.(\s|$)|undefined|NaN|\[object/;
  const doc = h => new DOMParser().parseFromString(h, 'text/html');
  for(const t of TEST_IDS) for(const k of testKeys(t)){ const [ax, a, b] = k.split('|');
    if(!/^\S.*[.?]$/.test(ichOf(k) || '')) bad.ich.push(k);
    const tip = ax === 'M' ? HOME_TIP['M' + a]?.[b] : HOME_TIP[a]; if(!/^[A-ZÄÖÜ].*[.?!…“]$/.test(tip || '')) bad.home.push(k); if(/Schulhaus|Klasse|Lernuhr|Zwanzigerfeld|Zehnerstange|Plättchen/.test(tip || '')) bad.schule.push(k);
    const id = newId('p-'), ks = testKeys(t), i = ks.indexOf(k); data.profiles = [{id, name:'Kind A', created:1, updated:1, world:'HS'}]; data.matrix = {}; data.mhist = {};
    ks.slice(0, i).filter(x => x[0] === ax && (ax !== 'M' || x.split('|')[1] === a)).forEach(x => setCell(id, x, {status:'erreicht', quelle:'test'})); setCell(id, k, {status:'nicht', quelle:'test', obs:[]});
    const rep = zoneReport(id, t); for(const [n, v] of Object.entries(rep.ileb || {})) if(typeof v === 'string' && PK.test(v)) bad.punkt.push(k + ' ' + n); for(const z of rep.zones) if(PK.test(z.why)) bad.punkt.push(k + ' why');
    if(rep.zones.length && !/^BP GENT 2022, /.test(rep.ileb.bp)) bad.bp.push(k + ' ' + rep.ileb.bp);
    for(const kind of ['parents', 'teacher', 'week', 'map']){ const d = doc(buildReport(id, kind).html); if([...d.querySelectorAll('li, .lk-txt')].some(e => !e.textContent.trim())) bad.leer.push(k + ' ' + kind); d.querySelectorAll('style').forEach(x => x.remove()); if(PK.test(d.body.textContent.replace(/_{3,}/g, ''))) bad.punkt.push(k + ' ' + kind); } }
  /* derselbe Satz für zwei Zahlenräume steht nur einmal da */
  const id = data.profiles[0].id; data.matrix = {}; for(const zr of [20, 100]) for(const l of N_LEVELS) setCell(id, `M|${zr}|${l}`, {status:'erreicht', quelle:'test'}); setCell(id, 'S|S1', {status:'nicht', quelle:'test'});
  const L = zoneReport(id, 'M').ileb.lernstand; if((L.match(/bestimmt Unterschiede/g) || []).length !== 1) bad.doppelt.push(L); return bad; }"""

MERGE = r"""() => { const id = 'p-x', src = {profiles:[{id, name:'Kind A', created:1, updated:5}], log:{[id]:[{ts:1, mode:'add', task:'1 + 1', ok:true}]}, warm:{[id]:[{date:7, res:[{key:'R|R1', ok:true}]}]}, kiste:{[id]:{calc:3}}, errs:{[id]:{add:{verzaehlt:2}}}};
  Object.assign(data, {profiles:[], current:null, log:{}, matrix:{}, mhist:{}, skips:{}, warm:{}, kiste:{}, errs:{}}); const imp = () => { pendingImport = {app:'stufenweise', data: structuredClone(src)}; applyImport('merge'); }; imp(); imp();
  return [data.profiles.length, data.log[id].length, data.warm[id]?.length, data.kiste[id]?.calc, data.errs[id]?.add?.verzaehlt, /^\d{4}-\d{2}-\d{2}$/.test(dayStamp()), dayStamp(new Date(2027, 0, 1, 0, 10))].join(); }"""


# Protokoll: jede Art von Übung hat einen Namen, eigene Zeilen und steht in der Wochenübersicht; ältere Einträge werden umgestellt
LOG = r"""() => { const bad = [], id = 'p-l', now = Date.now(); Object.assign(data, {profiles:[{id, name:'Kind A', created:1, updated:1}], current:id, log:{}, matrix:{}, mhist:{}});
  const lv = [...L_LEVELS, ...W_LEVELS, ...TX_LEVELS, ...P_LEVELS, ...U_LEVELS, ...G_LEVELS, ...H_LEVELS, ...Z_LEVELS, ...Object.values(AXES).flatMap(a => a.levels), ...Object.keys(PRACT_INFO), 'LS', 'LX', 'WE'], modes = [...lv.map(l => [rdMode(l), l]), ...['add', 'sub', 'written', 'times', 'money', 'blitz', 'find', 'count'].map(m => [m, undefined])];
  for(const [mode, lvl] of modes){ const e = {ts: now - 60000, mode, lvl, task:'x', ok:true, tries:1, range:20, op:'add', row:2, dist:0, sub:'pay'}; data.log[id] = [e];
    if(!MODE_NAMES[mode]) bad.push('ohne Name: ' + mode); const S = statsSections(id); if(!S.some(s => s.title === MODE_NAMES[mode] && s.lines.length > 1)) bad.push('Protokoll: ' + mode + ' ' + (lvl || ''));
    const w = new DOMParser().parseFromString(buildReport(id, 'week').html, 'text/html'); const td = [...w.querySelectorAll('.wk-tab tbody td')].map(x => x.textContent); if(!td.length || /undefined/.test(td.join())) bad.push('Woche: ' + mode + ' ' + (lvl || '')); if(lvl && !['LS', 'LX', 'WE'].includes(lvl) && td.length && !td.at(-1)) bad.push('Woche ohne Stufe: ' + lvl); }
  data.log[id] = [{ts:1, mode:'read', lvl:'S3'}, {ts:2, mode:'read', lvl:'ME20'}, {ts:3, mode:'read', lvl:'L4'}]; migrateMatrix(); if(data.log[id].map(e => e.mode).join() !== 'stelle,ergaenz,read') bad.push('ältere Einträge');
  /* Nächste Stufe probieren: für jede Stufe, die ein Test prüft */
  for(const t of TEST_IDS) for(const k of testKeys(t)){ const [ax, a] = k.split('|'); if(ax === 'M' || ax === 'R' || ax === 'S') continue; app.mode = 'read'; app.read.lvl = a; if(activeZoneKey() !== k) bad.push('Zone ' + k); } app.mode = 'home';
  return [...new Set(bad)]; }"""


async def main():
    async with async_playwright() as p:
        b = await launch(p); errs = []; pg = await b.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); await pg.goto(URL); await pg.wait_for_timeout(500)
        r = await pg.evaluate(TEXTE)
        for k, n in (('ich', 'jede Stufe hat einen Ich-Satz'), ('home', 'jede Stufe hat einen Vorschlag für zu Hause'), ('schule', 'Vorschläge gehen ohne Schulmaterial'), ('leer', 'keine leeren Punkte'), ('punkt', 'keine doppelten Satzzeichen'), ('bp', 'Bildungsplan einheitlich'), ('doppelt', 'Lernstand nennt nichts doppelt')): chk(n, not r[k], r[k][:6])
        m = await pg.evaluate(MERGE); chk('Sicherung zusammenführen', m == '1,1,1,3,2,true,2027-01-01', m)
        l = await pg.evaluate(LOG); chk('Protokoll und Wochenübersicht kennen jede Übung', not l, l[:8])
        chk('keine Fehler', not errs, errs[:3]); await b.close()
    print(f'{sum(RES)} ok, {len(RES) - sum(RES)} FEHLER'); sys.exit(0 if all(RES) else 1)

asyncio.run(main())
