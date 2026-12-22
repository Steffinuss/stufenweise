"""Versionsnummern mit Vorab-Versionen (Abschlussrunde, Stefan 30.11.2026: Beta als 1.0.0-beta.1):
- Update-Hinweis vergleicht nach SemVer: 0.45.0 < 1.0.0-beta.1 < 1.0.0-beta.2 < 1.0.0-beta.10 < 1.0.0 < 1.0.1;
  Testversionen hängen eine vierte Stelle an (1.1.0.2612011200 > 1.0.0-beta.1).
- Release-Text (.github/scripts/release_notes.py) sortiert genauso und findet Abschnitte „## 1.0.0-beta.1 – Datum“."""
import asyncio, sys, pathlib
from playwright.async_api import async_playwright
from common import URL, launch, ROOT
sys.path.insert(0, str(ROOT / '.github' / 'scripts'))
import release_notes  # noqa: E402

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

KETTE = ['0.45.0', '1.0.0-beta.1', '1.0.0-beta.2', '1.0.0-beta.10', '1.0.0-rc.1', '1.0.0', '1.0.1', '1.1.0.2612011200']

async def main():
    async with async_playwright() as p:
        br = await launch(p); pg = await br.new_page()
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(300)
        bad = await pg.evaluate("""k => { const out = []; for(let i = 0; i < k.length; i++) for(let j = 0; j < k.length; j++){ const want = i > j, got = verNewer(k[i], k[j]); if(want !== got) out.push(`${k[i]} > ${k[j]}: ${got}`); } return out; }""", KETTE)
        check('verNewer nach SemVer (Kette)', not bad, '; '.join(bad[:5]))
        r = await pg.evaluate("[verNewer('1.0.0-beta.1 · 30.11.2026', '0.45.0 · 29.11.2026'), verNewer('1.0.0-beta.2', '1.0.0-beta.1 · 30.11.2026'), verNewer('1.0.0-beta.1', '1.0.0-beta.1')]")
        check('mit Datum hinter der Nummer, gleiche Version nicht neuer', r == [True, True, False], str(r))
        check('keine Fehler auf der Seite', not errs, '; '.join(errs[:3]))
        await br.close()
    # 22.12.2026: version.json war mit 0.49.0/0.50.0 leer (Hinweis „Neue Version“ blieb aus, Release-Lauf brach ab)
    import json, re
    try: vj = json.loads((ROOT / 'version.json').read_text(encoding='utf-8'))
    except Exception as e: vj = {'fehler': str(e)}
    av = re.search(r"const APP_VERSION = '([^ ']+) · ([^']+)'", (ROOT / 'index.html').read_text(encoding='utf-8'))
    check('version.json lesbar und gleich APP_VERSION', av and vj.get('version') == av.group(1) and vj.get('date') == av.group(2), f'{vj} / {av and av.groups()}')
    s = sorted(KETTE[:-1], key=release_notes.ver)
    check('release_notes sortiert nach SemVer', s == KETTE[:-1], str(s))
    tmp = pathlib.Path('changelog_probe.md')
    tmp.write_text('# Änderungen\n\n## Unveröffentlicht\n\n## 1.0.0-beta.2 – 01.12.2026\n\nB2\n\n## 1.0.0-beta.1 – 30.11.2026\n\nB1\n\n## 0.45.0 – 29.11.2026\n\nalt\n', encoding='utf-8')
    n = release_notes.notes('1.0.0-beta.2', '1.0.0-beta.1', str(tmp))
    check('Release-Text beta.2 nur mit seinem Abschnitt', 'B2' in n and 'B1' not in n and 'alt' not in n, n.replace('\n', ' ')[:80])
    n = release_notes.notes('1.0.0-beta.1', '0.45.0', str(tmp))
    check('Release-Text beta.1 ohne 0.45.0', 'B1' in n and 'alt' not in n and 'B2' not in n, n.replace('\n', ' ')[:80])
    tmp.unlink()
    if ERR: print('ERR [versionen]', ERR)

asyncio.run(main())
