"""Gemeinsame Einstellungen für die Testprogramme.

Umgebungsvariablen (alle optional):
  STUFENWEISE_URL   Adresse der App (Standard: http://localhost:8766/index.html)
  STUFENWEISE_OUT   Ordner für Bildschirmfotos und PDFs (Standard: tests/out)
  CHROME            Pfad zu Chrome/Chromium; sonst wird ein vorhandenes Chrome gesucht
"""
import os, pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = os.environ.get('STUFENWEISE_URL', 'http://localhost:8766/index.html')
OUT = pathlib.Path(os.environ.get('STUFENWEISE_OUT', ROOT / 'tests' / 'out'))
for sub in ('', 'lege', 'sheets', 'anleitung/final'):
    (OUT / sub).mkdir(parents=True, exist_ok=True)
os.chdir(OUT)  # alle Programme schreiben ihre Bilder relativ hierher


def _chrome():
    if os.environ.get('CHROME'):
        return os.environ['CHROME']
    for c in ('/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser',
              '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'):
        if os.path.exists(c):
            return c
    return shutil.which('google-chrome') or shutil.which('chromium')


# Startassistent (03.12.2026): Ohne festgelegte Geräte-Rolle fragt die App zuerst „Wofür ist dieses Gerät?“.
# launch() setzt deshalb in jedem neuen Fenster die Rolle „lehrer“ (alles wie bisher), solange keine Rolle gespeichert ist.
# Tests des Assistenten selbst rufen launch(p, rolle=None) auf.
# Vormachen in Mathe/Deutsch (Komplettcheck F2, 14.12.2026) ist für Kinder anfangs an; in den Tests aus, damit Aufgaben sofort bedienbar sind
# (eigener Test: tests/vormachen.py). Ohne Rolle (Startassistent) bleibt es beim Standard.
def rolle_js(rolle):
    return ("try{const k='stufenweise.settings',s=JSON.parse(localStorage.getItem(k)||'{}');"
            "if(s.role===undefined){s.role='%s';localStorage.setItem(k,JSON.stringify(s))}if(s.vormachen===undefined){s.vormachen='off';localStorage.setItem(k,JSON.stringify(s))}}catch(e){}" % rolle)


def _mit_rolle(browser, rolle):
    if not rolle:
        return browser
    js, nc, np_ = rolle_js(rolle), browser.new_context, browser.new_page

    async def new_context(*a, **k):
        ctx = await nc(*a, **k)
        await ctx.add_init_script(js)
        return ctx

    async def new_page(*a, **k):
        pg = await np_(*a, **k)
        await pg.add_init_script(js)
        return pg
    browser.new_context, browser.new_page = new_context, new_page
    return browser


async def launch(p, rolle='lehrer', **kw):
    """Startet Chrome über Playwright: erst ein vorhandenes Chrome, sonst den Browser von Playwright."""
    exe = _chrome()
    if exe:
        try:
            return _mit_rolle(await p.chromium.launch(executable_path=exe, **kw), rolle)
        except Exception:
            pass
    return _mit_rolle(await p.chromium.launch(**kw), rolle)


# Konzentrationsmodus (seit Backlog H Standard „an“) für Tests ausschalten, die die volle Oberfläche
# mit Leiste und Einstellleiste bedienen. Vor pg.goto(URL) mit pg.add_init_script(FOKUS_AUS) setzen.
FOKUS_AUS = ("try{const k='stufenweise.settings',s=JSON.parse(localStorage.getItem(k)||'{}');"
             "if(!s.fokus){s.fokus='off';localStorage.setItem(k,JSON.stringify(s))}}catch(e){}")
