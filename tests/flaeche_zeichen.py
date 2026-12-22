"""Gestaltung und Bedienung aus der Durchsicht DS5–DS10 (Stefan 22.12.2026):
- DS5: Aufgaben wachsen auf dem iPad bis 1,7-fach, nichts ist abgeschnitten, beim Prüfen springt nichts; am Handy bleibt alles wie bisher.
  Leiste: gewählter Eintrag und Startknopf sind immer zu sehen; leere Leiste verschwindet; „Schau zu“ steht nur einmal; Uhr: Zahlen über dem Zeiger.
- DS6/DS7: jede Kachel und jeder Leisten-Eintrag beim Üben hat ein gezeichnetes Bild (keine Schriftzeichen).
- DS8: „viertel vier / dreiviertel vier“ per Schalter. DS9: gleich klingende Schreibungen gelten. DS10: bei hängendem Netz startet die gespeicherte App."""
import asyncio, functools, http.server, threading, time
from common import URL, ROOT, FOKUS_AUS, launch
from playwright.async_api import async_playwright

ERR = []
def check(name, ok, info=''):
    print(('ok  ' if ok else 'ERR ') + f'[{name}] {info}')
    if not ok: ERR.append(name)

IPAD = dict(viewport={'width': 1148, 'height': 802}, has_touch=True, is_mobile=True)
MASS = """(() => { const w = document.querySelector('#stage .it-wrap'), s = document.querySelector('#stage').getBoundingClientRect(), k = [...w.children].map(c => +c.style.zoom || 1), e = [...w.querySelectorAll('button, svg, input')].map(x => x.getBoundingClientRect()).filter(r => r.width);
  return {z: Math.max(...k), unten: Math.round(s.bottom - Math.max(...e.map(r => r.bottom))), links: Math.round(Math.min(...e.map(r => r.left)) - s.left), rechts: Math.round(s.right - Math.max(...e.map(r => r.right))), mehr: w.scrollHeight - w.clientHeight, t: app.read.item.type}; })()"""

class Langsam(http.server.SimpleHTTPRequestHandler):
    warte = 0
    def do_GET(self):
        if Langsam.warte: time.sleep(Langsam.warte)
        try: super().do_GET()
        except (BrokenPipeError, ConnectionResetError): pass
    def log_message(self, *a): pass

async def main():
    async with async_playwright() as p:
        br = await launch(p); ctx = await br.new_context(**IPAD); pg = await ctx.new_page()
        pg.on('pageerror', lambda e: (ERR.append('pageerror'), print('ERR [pageerror]', e)))
        await pg.goto(URL); await pg.wait_for_timeout(500)
        # ---- DS5: Fläche
        zs, bad = {}, []
        for lvl in ['U1', 'U3', 'U4', 'G1', 'G3', 'Z1', 'Z3', 'L1', 'L2', 'L4', 'L5', 'L6', 'L7', 'L9', 'P1', 'P4', 'W1', 'W3', 'W6', 'A1', 'AS', 'V1', 'V4', 'O4']:
            for i in range(3):
                await pg.evaluate(f"setCtx('practice'); app.wz = null; app.mode = 'read'; app.read.lvl = '{lvl}'; app.read.item = null; render()"); await pg.wait_for_timeout(90)
                m = await pg.evaluate(MASS); zs.setdefault(lvl, []).append(m['z'])
                if m['z'] > 1.7 or m['z'] > 1 and (m['unten'] < 4 or m['links'] < -1 or m['rechts'] < -1 or m['mehr'] > 2): bad.append((lvl, m))
        check('DS5: nichts abgeschnitten', not bad, bad[:3])
        gross = [l for l in ['U3', 'L1', 'L4', 'P1', 'P4', 'W3'] if min(zs[l]) < 1.2]
        check('DS5: Aufgaben deutlich größer', not gross, {l: zs[l] for l in ['U3', 'L4', 'W3', 'L7']})
        await pg.evaluate("app.read.lvl = 'L4'; app.read.item = null; render()"); await pg.wait_for_timeout(150)
        POS = "(() => { const r = document.querySelector('#stage .it-wrap svg').getBoundingClientRect(); return [r.left, r.top, r.width].map(Math.round); })()"
        a = await pg.evaluate(POS); await pg.evaluate("document.querySelectorAll('[data-dgc]')[app.read.item.correct].click()"); await pg.wait_for_timeout(100); b = await pg.evaluate(POS)
        await pg.evaluate("document.querySelector('#r-check').click()"); await pg.wait_for_timeout(200); c = await pg.evaluate(POS)
        check('DS5: beim Antippen und Prüfen springt nichts', max(abs(x - y) for x, y in zip(a, b)) <= 1 and max(abs(x - y) for x, y in zip(a, c)) <= 1, [a, b, c])
        await ctx.close()
        # ---- Leiste
        for h in (802, 740):
            c2 = await br.new_context(viewport={'width': 1148 if h == 802 else 1080, 'height': h}, has_touch=True, is_mobile=True); pg = await c2.new_page(); await pg.add_init_script(FOKUS_AUS); await pg.goto(URL); await pg.wait_for_timeout(400)
            SICHT = "(() => { const r = document.querySelector('.rail').getBoundingClientRect(), b = document.querySelector('#modes [aria-pressed=true]:not([data-subj])')?.getBoundingClientRect(), h = document.querySelector('#btn-home').getBoundingClientRect(); return b ? [b.top >= h.bottom - 2, b.bottom <= r.bottom + 1, h.top >= -2] : null; })()"
            for sj, lvl in (('M', 'G1'), ('M', 'U1'), ('D', 'P2'), ('D', 'A6'), ('D', 'W11'), ('D', 'L1')):
                await pg.evaluate(f"setCtx('practice'); settings.subject = '{sj}'; app.wz = null; app.mode = 'read'; app.read.lvl = '{lvl}'; app.read.item = null; render()"); await pg.wait_for_timeout(150)
                v = await pg.evaluate(SICHT); check(f'Leiste {h}px {lvl}: gewählter Eintrag und Startknopf sichtbar', v == [True, True, True], v)
            await pg.evaluate("setCtx('class'); app.mode = 'tsatz'; render()"); await pg.wait_for_timeout(150); v = await pg.evaluate(SICHT); check(f'Leiste {h}px Satz-Baukasten sichtbar', v == [True, True, True], v)
            if h == 740: break
            await pg.evaluate("app.ctx = null; app.mode = 'home'; app.wz = null; render()"); await pg.wait_for_timeout(120)
            check('Startseite: leere Leiste ausgeblendet', await pg.evaluate("getComputedStyle(document.querySelector('.rail')).display") == 'none')
            # ---- Auswahl, Runde, Tischbilder (Stefan 22.12.2026, 15:58 und 16:00)
            await pg.evaluate("data.current = null; setCtx('practice'); settings.subject = 'D'; app.wz = null; app.mode = 'read'; app.read.lvl = 'L5'; app.read.item = mkChoice({kern:true, layout:'col', icon:'Tasse', prompt:'Welches Wort passt zum Bild?', label:'x', w:'Tasse'}, ['Tasse', 'Tasche', 'Kasse'].map(plainWordOpt)); render()"); await pg.wait_for_timeout(200)
            STIL = "(() => { const c = getComputedStyle(document.querySelector('[data-dgc][aria-pressed=true]')); return [c.backgroundColor, c.outlineStyle, /inset/.test(c.boxShadow)]; })()"
            await pg.evaluate("document.querySelectorAll('[data-dgc]')[app.read.item.correct].click()"); await pg.wait_for_timeout(350); v1 = await pg.evaluate(STIL)
            await pg.evaluate("document.querySelector('#r-check').click()"); await pg.wait_for_timeout(350); v2 = await pg.evaluate(STIL)
            check('Auswahl: hellblau, Rahmen innen, bleibt nach „Richtig“ gleich', v1 == ['rgb(227, 237, 249)', 'none', True] and v2 == v1, [v1, v2])
            await pg.evaluate("app.round.res = [true, true, false]; roundBar()"); await pg.evaluate("document.querySelector('#modes [data-lvl=L6]').click()"); await pg.wait_for_timeout(200)
            v = await pg.evaluate("[app.read.lvl, app.round.res.length, document.querySelectorAll('.workspace > .round-bar i.ok').length]"); check('Leiste: andere Aufgabenart beginnt eine neue Runde', v == ['L6', 0, 0], v)
            await pg.evaluate("settings.subject = 'M'; app.read.lvl = 'H2'; app.read.item = null; render(); app.round.res = [true, true]; roundBar(); document.querySelector('[data-rlvl=H3]')?.click()"); await pg.wait_for_timeout(200)
            v = await pg.evaluate("[app.read.lvl, app.round.res.length]"); check('Stufen oben: Wechsel beginnt eine neue Runde', v == ['H3', 0], v)
            v = await pg.evaluate("""(() => { const bad = [], d = document.createElement('div'); document.body.append(d);
              for(const o of Object.keys(SCENE_OBJ)) for(const pos of SCENE_U[o]?.[1] ? [] : ['auf', 'neben']){ d.innerHTML = tableScene(pos, o); const s = d.querySelector('svg'), g = s.lastElementChild.getBoundingClientRect(), k = s.getBoundingClientRect().height/84, u = (g.bottom - s.getBoundingClientRect().top)/k, soll = pos === 'auf' ? 41 : 79.5; if(!SCENE_U[o] || Math.abs(u - soll) > 2.2) bad.push([o, pos, +u.toFixed(1)]); }
              d.remove(); return bad; })()"""); check('Tischbilder: jedes Ding steht auf Platte oder Boden', not v, v)
            # ---- DS6 Kacheln
            t = await pg.evaluate("""(() => { const o = []; data.current = null; app.ctx = 'practice'; for(const s of ['M', 'D']){ app.mode = 'home'; app.wz = {step:'area', subj:s, guest:true}; render(); document.querySelectorAll('.wz-tile').forEach(e => { if(!e.querySelector('b svg') || e.querySelector('b').textContent.match(/[¶▦≡✦◷⚖▣≣≈]/)) o.push(e.textContent); }); }
              for(const [s, l] of [['M', 'G1'], ['D', 'L1'], ['D', 'W1'], ['D', 'P1']]){ settings.subject = s; app.wz = null; app.mode = 'read'; app.read.lvl = l; app.read.item = null; render(); document.querySelectorAll('#modes [data-mode] > b').forEach(e => { if(!e.querySelector('svg')) o.push('Leiste ' + e.parentNode.textContent); }); }
              return {o, dop: Object.values(TILE_ILL).length - new Set(Object.values(TILE_ILL)).size, n: Object.keys(TILE_ILL).length}; })()""")
            check('DS6: jede Kachel gezeichnet, jede anders', not t['o'] and t['dop'] == 0 and t['n'] >= 40, t)
            k = await pg.evaluate("""(() => { const o = []; for(const k of [...MATH_RAIL.map(m => ({mode:m})), ...['L4', 'W5', 'P3', 'U4b', 'G2', 'H5', 'Z2', 'LS', 'WE', 'S3'].map(l => ({mode:'read', lvl:l}))]){ const s = kidOffer('L|L4', {offer:{text:'x', set:k}}).sym; if(!/^<svg/.test(s)) o.push(k); } return o; })()""")
            check('DS6: Karte „Für dich“ mit Bild', not k, k)
            d = await pg.evaluate("""(async () => { app.read.seen = new Set(); settings.vormachen = 'on'; settings.subject = 'D'; app.wz = null; app.mode = 'read'; app.read.lvl = 'L4'; app.read.item = null; render(); await new Promise(r => setTimeout(r, 200)); const x = [app.read.demo, (document.body.innerText.match(/Schau zu/g) || []).length]; settings.vormachen = 'off'; return x; })()""")
            check('„Schau zu“ steht nur einmal', d == [True, 1], d)
            u = await pg.evaluate("clockSvg(3, 30)"); check('Uhr: Zahlen liegen über den Zeigern', u.index('stroke="#2f5ea8"') < u.index('<text') and 'paint-order="stroke"' in u)
            # ---- DS8, DS9
            v = await pg.evaluate("""(() => { const a = [timeWords(3, 15), timeWords(3, 45)]; settings.viertelOst = true; const b = [timeWords(3, 15), timeWords(3, 45), timeWords(12, 45), timeWords(3, 30)], o = []; for(let i = 0; i < 60; i++) for(const g of CLOCK.U3){ const it = g(), t = JSON.stringify([it.text, it.prompt, (it.options || []).map(x => x.a)]); if(/Viertel (nach|vor)/.test(t)) o.push(t); if(it.options && new Set(it.options.map(x => x.a)).size !== it.options.length) o.push('doppelt ' + t); } const bl = Array.from({length:20}, () => U_SHEETS.U3.gens.map(g => { const r = g(); return r.text + r.a; }).join()).join(); settings.viertelOst = false; return {a, b, o: o.slice(0, 3), bl: /Viertel (nach|vor)/.test(bl)}; })()""")
            check('DS8: beide Sprechweisen', v['a'] == ['Viertel nach 3', 'Viertel vor 4'] and v['b'] == ['viertel 4', 'dreiviertel 4', 'dreiviertel 1', 'halb 4'] and not v['o'] and not v['bl'], v)
            w = await pg.evaluate("""(() => { const T = (g, t, c) => evalItem({type:'write', target:t, ...(c ? {check:c} : {})}, {text:g}, []).ok; return {ja: [['Saife','Seife'],['Naase','Nase'],['Hoose','Hose'],['Pilts','Pilz'],['Oile','Eule'],['Schtuhl','Stuhl'],['Kese','Käse'],['Fogl','Vogel']].filter(([g, t]) => !T(g, t)), nein: [['Hase','Hose'],['Rose','Hose'],['Pil','Pilz'],['Sofe','Seife']].filter(([g, t]) => T(g, t)), merk: T('Tase', 'Tasse', 'ci')}; })()""")
            check('DS9: gleich klingend gilt, falsch bleibt falsch, Merkstellen genau', w == {'ja': [], 'nein': [], 'merk': False}, w)
            await c2.close()
        # ---- Handy unverändert
        c3 = await br.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True); pg = await c3.new_page(); await pg.goto(URL); await pg.wait_for_timeout(400)
        await pg.evaluate("setCtx('practice'); app.wz = null; app.mode = 'read'; app.read.lvl = 'L4'; app.read.item = null; render()"); await pg.wait_for_timeout(150)
        check('Handy: Aufgaben nicht vergrößert', (await pg.evaluate(MASS))['z'] <= 1); await c3.close()
        # ---- DS10: hängendes Netz
        srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Langsam, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start(); U = f'http://localhost:{srv.server_port}/index.html'
        c4 = await br.new_context(); pg = await c4.new_page(); await pg.goto(U); await pg.wait_for_function("navigator.serviceWorker.controller", timeout=20000); await pg.wait_for_timeout(1500); await pg.reload(); await pg.wait_for_timeout(800); await pg.close()
        Langsam.warte = 15; pg = await c4.new_page(); t0 = time.time()
        try: await pg.goto(U, timeout=30000, wait_until='domcontentloaded'); dt = time.time() - t0
        except Exception as e: dt = 99; print(str(e)[:120])
        check('DS10: hängendes WLAN – gespeicherte App nach rund 3 Sekunden', dt < 8 and await pg.evaluate("typeof APP_VERSION === 'string'"), f'{dt:.1f} s')
        Langsam.warte = 0; await br.close(); srv.shutdown()
    print('FEHLER:' if ERR else 'ALLES OK', ERR or '')
    raise SystemExit(1 if ERR else 0)

asyncio.run(main())
