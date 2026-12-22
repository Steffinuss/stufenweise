"""Themenwelten GS/HS/BSS (Backlog TW1–TW9, 04.12.2026):
TW2 Protokoll-Beschriftung passt zur gezogenen Sachaufgabe; TW4 Blatt ohne Kind nimmt die Einstellung,
nicht die Welt des zuletzt gewählten Kindes; TW5 Sachaufgaben- und Geld-Blatt je Welt; TW9 glaubwürdige Mengen;
TW1 Beschriftungen. (Blitzlesen und Satz-Baukasten je Welt: tafel_rueckmeldung.py)"""
import asyncio, pathlib
from common import URL, launch, ROOT
from playwright.async_api import async_playwright

RES = []
def chk(name, cond, info=''):
    RES.append(cond); print(('ok ' if cond else 'FEHLER ') + f' [{name}] {info}')


async def main():
    src = (ROOT / 'index.html').read_text(encoding='utf-8')
    chk('TW9: kein Regal mit 1000 Schrauben', 'In ein Regal passen 1000 Schrauben' not in src and 'In einen Karton passen 10 Muttern' not in src)
    chk('TW1: keine Versprechen „Wörter“/„Bilder“', 'Themenwelt: Wörter, Texte und Sachaufgaben' not in src and 'Themenwelt (Bilder und Texte)' not in src
        and 'Themenwelt für Wörter und Texte.' not in src)
    doc = (ROOT / 'docs' / 'anleitung.md').read_text(encoding='utf-8')
    chk('TW1: Anleitung nennt Allgemein → Start', 'in den Einstellungen (Hilfen)' not in doc and 'Einstellungen → Allgemein → Start' in doc)
    async with async_playwright() as p:
        b = await launch(p)
        pg = await b.new_page()
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(600)

        # TW4: Kind mit BSS ist gewählt, Einstellung GS → Blatt ohne Kind = GS (Haus-Lineatur), Blatt für das Kind = BSS
        r = await pg.evaluate("""(()=>{ data.profiles.push({id:'tw4', name:'Ben', world:'BSS'}); data.current = 'tw4'; settings.world = 'GS';
          const S = app.sheet; S.topic = 'W:W6'; S.lin = 'auto'; S.n = 4; S.sol = false;
          S.pid = 'none'; const ohne = buildSheet().html, wOhne = world(); S.pid = 'tw4'; const mit = buildSheet().html; S.pid = 'none';
          const lin = h => [...new Set([...h.matchAll(/class="ab-(?:wline lin|lrow lr)-(\\w+)"/g)].map(m => m[1]))].join();
          return {ohne: lin(ohne), mit: lin(mit), ohneHaus: lin(ohne) === 'haus', mitEins: lin(mit) === 'eins', nachher: world(), wOhne,
                  lin: linFor('auto', 'none')}; })()""")
        chk('TW4: Blatt ohne Kind nimmt die Einstellung (GS → Haus)', r['ohneHaus'], str(r))
        chk('TW4: Blatt für das BSS-Kind bleibt eine Linie', r['mitEins'], str(r))
        chk('TW4: außerhalb des Blatts gilt weiter das gewählte Kind', r['nachher'] == 'BSS', str(r))
        # Dialog: Text-Listen nach der Einstellung (L7: nur GS-Texte), nicht nach dem gewählten Kind
        r = await pg.evaluate("""(()=>{ app.sheet.pid = 'none'; app.sheet.topic = 'L:L7'; app.sheetMode = 'single';
          document.querySelector('#dlg-sheet').showModal(); renderSheets();
          const opts = [...document.querySelectorAll('#sh-text option')].length - 1; app.sheetNoKid = true; const gs = TEXT_LISTS.L7().length; app.sheetNoKid = false;
          document.querySelector('#dlg-sheet').close(); return {opts, gs, bss: TEXT_LISTS.L7().length}; })()""")
        chk('TW4: Blatt-Dialog zeigt die Texte der Einstellung', r['opts'] == r['gs'] and r['gs'] != r['bss'], str(r))

        # TW5: Sachaufgaben- und Geld-Blatt je Welt
        r = await pg.evaluate("""(()=>{ const out = {}; data.current = null; app.sheet.pid = 'none';
          for(const w of ['GS', 'HS', 'BSS']){ settings.world = w; let t = '';
            for(const [topic, zr] of [['M:sach', 100], ['M:sach', 1000], ['M:sach', 20], ['M:geld', 100], ['M:geld', 20]]) for(let i = 0; i < 12; i++){
              Object.assign(app.sheet, {topic, zr, n: 8, sol: false, sart: 'mix', pstufe: 1}); t += buildSheet().html.replace(/<[^>]+>/g, ' '); }
            out[w] = t; }
          return out; })()""")
        nur = {'GS': ['Murmeln', 'Kekse', 'Brezel', 'Malkasten', 'Knete'], 'HS': ['Jugendhaus', 'Kinokarte', 'Kopfhörer', 'Fotos'],
               'BSS': ['Werkstatt', 'Kantine', 'Kartons', 'Waschgang', 'Der Herd', 'Kaffee']}
        for w, t in r.items():
            eig = [x for x in nur[w] if x in t]
            fremd = [x for k, l in nur.items() if k != w for x in l if x in t]
            chk(f'TW5: {w} hat eigene Kontexte und keine fremden', len(eig) >= 3 and not fremd, f'eigene {eig}, fremde {fremd}')
        # gleiche Namen in Vergleichsaufgaben kommen nicht mehr vor
        r = await pg.evaluate("""(()=>{ let bad = 0; settings.world = 'BSS'; app.sheet.pstufe = 1;
          for(let i = 0; i < 300; i++){ const t = sxGen('vergleich', 100).body.replace(/<[^>]+>/g, ' ');
            const m = t.match(/^\\s*(\\w+) [^.]*\\. (\\w+) /); if(m && m[1] === m[2] && /^[A-Z]/.test(m[1]) && !['Der', 'Die', 'Das'].includes(m[1])) bad++; } return bad; })()""")
        chk('TW5: zwei verschiedene Namen beim Vergleichen', r == 0, str(r))
        # Einzahl (0.51.1): kein Ergebnis unter 2, sonst „Es sind noch 1 Fotos“; bei allen Übergangs-Einstellungen
        r = await pg.evaluate("""(()=>{ const bad = new Set(), ue0 = app.sheet.ue;
          for(const w of ['GS', 'HS', 'BSS']){ settings.world = w; for(const ue of ['egal', 'mit', 'ohne', ue0]){ app.sheet.ue = ue;
            for(const k of [...SX_KINDS, 'mix']) for(const zr of [10, 20, 100, 1000]) for(let i = 0; i < 60; i++){ const g = sxGen(k, zr), m = g.a?.match(/= (\\d+)\\./); if(m && +m[1] < 2) bad.add(k + ' ' + zr + ': ' + g.a); if(!m) bad.add('kein Ergebnis: ' + g.a); } } }
          app.sheet.ue = ue0; return [...bad].slice(0, 5); })()""")
        chk('Sachaufgaben: Ergebnis mindestens 2 (Einzahl)', not r, str(r))

        # TW2: Protokoll-Beschriftung passt zum Text
        r = await pg.evaluate("""(()=>{ let bad = []; data.current = null;
          for(const w of ['GS', 'HS', 'BSS']){ settings.world = w;
            for(let i = 0; i < 60; i++){ const a = R_ITEMS.R4[2](), c = R_ITEMS.R5[2]();
              if(/ €$/.test(a.label) !== /€/.test(a.text)) bad.push(a.label + ' | ' + a.text);
              if(/Rückgeld/.test(c.label) !== /Rückgeld/.test(c.text)) bad.push(c.label + ' | ' + c.text); } }
          return bad.slice(0, 3); })()""")
        chk('TW2: Beschriftung passt zur Sachaufgabe', not r, str(r))

        chk('keine Fehler', not errs, str(errs))
        await b.close()
    print('ERR', [] if all(RES) else ['siehe oben'])

asyncio.run(main())
