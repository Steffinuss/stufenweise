"""Anleitung als Seite der App (Arbeitspaket AN, Stefan 17.12.2026: „Es soll wirklich nur eine Quelle geben“).

Einzige Quelle ist docs/anleitung.md (mit den Bildern aus docs/bilder/). Daraus entsteht die statische Seite
anleitung/index.html (stufenweise.app/anleitung/) mit Inhaltsverzeichnis und Suche. Die App zeigt sie unter ⋯ → Anleitung.

  python3 tests/anleitung_seite.py --bauen    Seite und Bilder neu erzeugen (nach jeder Änderung an der Anleitung oder ihren Bildern)
  python3 tests/anleitung_seite.py            Test (im schnellen Lauf): Seite passt zur Quelle, Fenster in der App, Inhaltsverzeichnis,
                                              Suche, Bilder, ohne Internet

Bilder: WebP (Qualität 82), Name = Bildname + Prüfsumme der PNG-Datei. So bekommt ein geändertes Bild einen neuen Namen und
kommt nach einer Freigabe sicher an (der Offline-Baustein holt Bilder aus dem Zwischenspeicher). Keine Abhängigkeiten außer
Pillow (Bauen) und Playwright (Test). Lizenz: EUPL-1.2
"""
import hashlib, html, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'docs' / 'anleitung.md'
IMG_SRC = ROOT / 'docs' / 'bilder'
DST = ROOT / 'anleitung'
IMG_DST = DST / 'bilder'
GH = 'https://github.com/Steffinuss/stufenweise/blob/main/'
QUALITY = 82


# ---------------------------------------------------------------- Bilder
def img_name(png):
    """Name des WebP-Bilds: 02_pin.png → 02_pin.3fa9c1d2e4.webp (Prüfsumme über die PNG-Datei)."""
    h = hashlib.sha1((IMG_SRC / png).read_bytes()).hexdigest()[:10]
    return f'{png[:-4]}.{h}.webp'


def img_size(png):
    from PIL import Image
    with Image.open(IMG_SRC / png) as im:
        return im.size


# ---------------------------------------------------------------- Markdown (nur das, was die Anleitung braucht)
def slug(t, used):
    s = t.lower()
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss')):
        s = s.replace(a, b)
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-') or 'abschnitt'
    base, n = s, 2
    while s in used:
        s = f'{base}-{n}'; n += 1
    used.add(s)
    return s


def link_target(url):
    """Links aus docs/ für die Seite umschreiben. Rückgabe (href, extern)."""
    if url.startswith('https://stufenweise.app/'):
        return '../' + url[len('https://stufenweise.app/'):], True   # gleiche Adresse (auch in der Testversion richtig), neues Fenster: im Anleitungs-Fenster der App bliebe sonst die fremde Seite stehen
    if url.startswith('#'):
        return url, False
    if re.match(r'https?://', url):
        return url, True
    if url.startswith('../'):
        return GH + url[3:], True
    return GH + 'docs/' + url, True


def inline(t):
    t = html.escape(t, quote=False)
    def lnk(m):
        href, ext = link_target(html.unescape(m.group(2)))
        attr = ' target="_blank" rel="noopener"' if ext else ''
        return f'<a href="{html.escape(href)}"{attr}>{m.group(1)}</a>'
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lnk, t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    # kursiv nur bei *Wort* mit Leerzeichen/Anfang davor – das Gendersternchen (Schüler*innen) bleibt stehen
    t = re.sub(r'(^|[\s(„])\*(?=\S)([^*]+?)(?<=\S)\*(?=[\s.,;:)!?“]|$)', r'\1<em>\2</em>', t)
    return t


def md_to_html(md):
    """Gibt (Titel, Einleitung-HTML, Abschnitte) zurück; Abschnitt = dict(id, title, level, html)."""
    lines = md.split('\n')
    used, out, toc = set(), [], []
    title = ''
    i = 0

    def para_end(j):
        return j >= len(lines) or not lines[j].strip() or re.match(r'(#{1,3} |!\[|\||---\s*$|\s*(- |\d+\. ))', lines[j])

    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1; continue
        m = re.match(r'(#{1,3}) (.+)$', ln)
        if m:
            lvl, t = len(m.group(1)), m.group(2).strip()
            if lvl == 1:
                title = t
            else:
                sid = slug(t, used)
                toc.append({'id': sid, 'title': t, 'level': lvl})
                out.append(f'<h{lvl} id="{sid}">{inline(t)}</h{lvl}>')
            i += 1; continue
        m = re.match(r'!\[([^\]]*)\]\(bilder/([0-9a-z_]+\.png)\)\s*$', ln)
        if m:
            alt, png = m.group(1), m.group(2)
            w, h = img_size(png)
            out.append(f'<figure><img src="bilder/{img_name(png)}" width="{w}" height="{h}" alt="{html.escape(alt)}">'
                       f'<figcaption>{inline(alt)}</figcaption></figure>')
            i += 1; continue
        if re.match(r'---\s*$', ln):
            out.append('<hr>'); i += 1; continue
        if ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]); i += 1
            head, body = rows[0], [r for r in rows[1:] if not all(re.match(r':?-{3,}:?$', c) for c in r)]
            out.append('<div class="tbl"><table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head) + '</tr></thead><tbody>'
                       + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in body) + '</tbody></table></div>')
            continue
        if re.match(r'\s*(- |\d+\. )', ln):
            # Liste mit Unterlisten (Einrückung 2–4 Leerzeichen je Ebene)
            items = []   # (einrückung, art, text)
            while i < len(lines) and lines[i].strip():
                m2 = re.match(r'(\s*)(- |\d+\. )(.*)$', lines[i])
                if m2:
                    items.append([len(m2.group(1)), 'ol' if m2.group(2)[0].isdigit() else 'ul', m2.group(3)])
                elif items:
                    items[-1][2] += ' ' + lines[i].strip()   # Fortsetzungszeile
                i += 1
            html_list, stack = [], []   # stack: (einrückung, art)
            for ind, kind, text in items:
                while stack and ind < stack[-1][0]:
                    html_list.append(f'</li></{stack.pop()[1]}>')
                if stack and ind == stack[-1][0]:
                    if kind != stack[-1][1]:
                        html_list.append(f'</li></{stack.pop()[1]}><{kind}><li>'); stack.append((ind, kind))
                    else:
                        html_list.append('</li><li>')
                else:
                    html_list.append(f'<{kind}><li>'); stack.append((ind, kind))
                html_list.append(inline(text))
            while stack:
                html_list.append(f'</li></{stack.pop()[1]}>')
            out.append(''.join(html_list))
            continue
        buf = [ln.strip()]; i += 1
        while not para_end(i):
            buf.append(lines[i].strip()); i += 1
        out.append(f'<p>{inline(" ".join(buf))}</p>')
    return title, out, toc


# ---------------------------------------------------------------- Seite
LOGO = ('<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="4" y="26" width="10" height="9.5" rx="1.6" fill="#27834b"/>'
        '<rect x="15" y="26" width="10" height="9.5" rx="1.6" fill="#346bc3"/><rect x="15" y="15.5" width="10" height="9.5" rx="1.6" fill="#346bc3"/>'
        '<rect x="26" y="26" width="10" height="9.5" rx="1.6" fill="#c9414a"/><rect x="26" y="15.5" width="10" height="9.5" rx="1.6" fill="#c9414a"/>'
        '<rect x="26" y="5" width="10" height="9.5" rx="1.6" fill="#c9414a"/><path d="M2.5 37.8h35" stroke="#2b2930" stroke-width="2.2" stroke-linecap="round"/></svg>')

CSS = r'''
@font-face{font-family:"Stufenfibel";font-weight:400 600;src:url(../fonts/Stufenfibel-Regular.woff) format("woff");font-display:swap}
@font-face{font-family:"Stufenfibel";font-weight:700 900;src:url(../fonts/Stufenfibel-Bold.woff) format("woff");font-display:swap}
:root{--ink:#2b2930;--muted:#6b6672;--bg:#f2ede3;--paper:#fffdf8;--line:#e4dccb;--soft:#e9e2d3;--focus:#e8890c;--h:#c9414a;--z:#346bc3;--e:#27834b}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:76px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Stufenfibel",system-ui,-apple-system,"Segoe UI",Arial,sans-serif;font-size:17px;line-height:1.55}
a{color:var(--z)}
a:focus-visible,button:focus-visible,input:focus-visible{outline:3px solid var(--focus);outline-offset:2px}
.top{position:sticky;top:0;z-index:5;display:flex;align-items:center;gap:12px;padding:10px clamp(12px,2.5vw,28px);background:rgba(242,237,227,.95);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);margin-right:auto;min-width:0}
.brand svg{width:34px;height:34px;flex:none}.brand b{font-size:20px;white-space:nowrap}.brand span{color:var(--muted);font-weight:700;white-space:nowrap}
.btn{display:inline-flex;align-items:center;gap:6px;padding:9px 16px;border-radius:12px;background:#fff;color:var(--ink);font:inherit;font-weight:700;font-size:15px;text-decoration:none;border:0;box-shadow:0 1px 3px rgba(43,41,48,.12);cursor:pointer;white-space:nowrap}
.btn.primary{background:var(--ink);color:#fff}
.in-app .only-browser{display:none}
.in-app .top{display:none}
html.in-app{scroll-padding-top:14px}
.in-app nav.toc{top:14px;max-height:calc(100vh - 28px)}
.in-app .wrap{padding-top:14px}
.wrap{display:grid;grid-template-columns:290px minmax(0,1fr);gap:clamp(16px,3vw,40px);max-width:1240px;margin:0 auto;padding:18px clamp(10px,2.5vw,28px) 60px}
nav.toc{position:sticky;top:72px;align-self:start;max-height:calc(100vh - 88px);overflow:auto;-webkit-overflow-scrolling:touch;background:var(--paper);border-radius:18px;padding:14px 12px 14px 14px}
.search{position:relative;margin:0 0 10px}
.search input{width:100%;font:inherit;font-size:16px;padding:9px 34px 9px 12px;border:2px solid var(--line);border-radius:12px;background:#fff;color:var(--ink)}
.search input:focus{border-color:var(--focus);outline:none}
.search input::-webkit-search-cancel-button,.search input::-webkit-search-decoration{-webkit-appearance:none;appearance:none;display:none}
.search button{position:absolute;right:6px;top:50%;transform:translateY(-50%);border:0;background:none;font-size:20px;color:var(--muted);cursor:pointer;padding:2px 6px}
.hits{margin:0 0 10px;font-size:15px}
.hits p{margin:4px 2px;color:var(--muted)}
.hits a{display:block;padding:6px 8px;border-radius:10px;text-decoration:none;color:var(--ink)}
.hits a:hover,.hits a:focus{background:var(--soft)}
.hits small{display:block;color:var(--muted);line-height:1.35}
.toc ol{list-style:none;margin:0;padding:0}
.toc li a{display:block;padding:5px 8px;border-radius:10px;text-decoration:none;color:var(--ink);font-size:15px;line-height:1.3}
.toc li a:hover,.toc li a.on{background:var(--soft)}
.toc li.l2>a{font-weight:700;margin-top:4px}
.toc li.l3>a{padding-left:20px;color:#4a4652;font-size:14.5px}
details.toc-m{display:none}
main{min-width:0}
.card{background:var(--paper);border-radius:22px;padding:clamp(18px,3.2vw,40px)}
h1{font-size:clamp(28px,4vw,40px);line-height:1.12;margin:0 0 12px}
h2{font-size:clamp(23px,2.8vw,29px);line-height:1.2;margin:2.2em 0 .5em;padding-top:.6em;border-top:2px solid var(--line)}
h3{font-size:20px;line-height:1.25;margin:1.6em 0 .4em}
h2:first-of-type{border-top:0;padding-top:0}
p,li{max-width:46em}
ul,ol{padding-left:1.4em}
li{margin:.25em 0}
strong{font-weight:700}
figure{margin:1.2em 0 1.4em}
figure img{display:block;width:100%;max-width:820px;height:auto;border-radius:14px;border:1px solid var(--line);background:var(--bg)}
figcaption{font-size:14.5px;color:var(--muted);margin-top:6px;max-width:820px}
.tbl{overflow-x:auto;margin:1em 0}
table{border-collapse:collapse;font-size:15.5px;min-width:480px}
th,td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}
th{background:var(--soft)}
hr{border:0;border-top:2px solid var(--line);margin:2em 0 1em}
mark{background:#ffd98a;color:inherit;border-radius:3px;padding:0 1px}
.up{position:fixed;right:18px;bottom:18px;z-index:6;width:48px;height:48px;border-radius:50%;border:0;background:var(--ink);color:#fff;font-size:22px;box-shadow:0 4px 14px rgba(43,41,48,.25);cursor:pointer;opacity:0;pointer-events:none;transition:opacity .2s}
.up.show{opacity:.9;pointer-events:auto}
.foot{color:var(--muted);font-size:14px;text-align:center;margin-top:18px}
@media (max-width:900px){
  .wrap{grid-template-columns:minmax(0,1fr)}
  nav.toc{display:none}
  details.toc-m{display:block;background:var(--paper);border-radius:18px;padding:10px 14px;margin:0 0 14px}
  details.toc-m summary{font-weight:700;cursor:pointer;padding:4px 0}
  details.toc-m nav.toc{display:block;position:static;max-height:none;padding:8px 0 0;background:none}
  .brand span{display:none}
}
@media (max-width:560px){.top button.btn{display:none}.brand b{font-size:18px}}
@media print{
  .top,nav.toc,details.toc-m,.up{display:none!important}
  body{background:#fff;font-size:11pt}
  .wrap{display:block;padding:0}
  .card{padding:0}
  figure{break-inside:avoid}
  figure img{max-width:150mm}
  h2,h3{break-after:avoid}
}
'''

JS = r'''
(function(){
  'use strict';
  var inApp = false;
  try{ inApp = window.self !== window.top; }catch(e){ inApp = true; }
  if(inApp) document.documentElement.classList.add('in-app');
  // Esc schließt das Fenster in der App
  document.addEventListener('keydown', function(e){ if(e.key === 'Escape' && inApp){ try{ parent.postMessage('stufenweise:anleitung-schliessen', location.origin); }catch(x){} } });
  // zum Abschnitt springen, den die App nennt (ohne Gleiten); Bilder, die erst danach laden, verschieben ihn nicht mehr
  var ziel = null, stop = function(){ ziel = null; };
  ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(function(t){ addEventListener(t, stop, {passive:true}); });
  function hin(){ var h = ziel && document.getElementById(ziel), r = document.documentElement; if(!h) return; r.style.scrollBehavior = 'auto'; h.scrollIntoView(); r.style.scrollBehavior = ''; }
  function springe(id){ ziel = id; if(!id) return scrollTo(0, 0); hin(); [150, 500, 1200].forEach(function(t){ setTimeout(hin, t); }); setTimeout(stop, 1300); }
  if(inApp){
    addEventListener('message', function(e){ if(e.origin === location.origin && e.data && e.data.anleitung !== undefined) springe(e.data.anleitung); });
    if(location.hash.length > 1) springe(location.hash.slice(1));
  }
  // nach oben
  var up = document.getElementById('up');
  addEventListener('scroll', function(){ up.classList.toggle('show', scrollY > 600); }, {passive:true});
  up.addEventListener('click', function(){ scrollTo({top:0, behavior:'smooth'}); });
  // Inhaltsverzeichnis: aktuellen Abschnitt markieren; im kleinen Inhaltsverzeichnis nach dem Tippen zuklappen
  var heads = [].slice.call(document.querySelectorAll('main h2[id], main h3[id]'));
  function mark(){
    var cur = null;
    for(var i = 0; i < heads.length; i++){ if(heads[i].getBoundingClientRect().top < 120) cur = heads[i].id; else break; }
    [].forEach.call(document.querySelectorAll('.toc a'), function(a){ a.classList.toggle('on', a.getAttribute('href') === '#' + cur); });
  }
  addEventListener('scroll', mark, {passive:true}); mark();
  [].forEach.call(document.querySelectorAll('details.toc-m a'), function(a){ a.addEventListener('click', function(){ a.closest('details').open = false; }); });
  // Suche: Abschnitte mit dem Suchwort, Treffer markieren
  var secs = [], cur = null;
  heads.forEach(function(h, i){
    var nodes = [], n = h.nextElementSibling;
    while(n && !(n.matches && n.matches('h2[id], h3[id]'))){ nodes.push(n); n = n.nextElementSibling; }
    secs.push({h:h, nodes:nodes, text:(h.textContent + ' ' + nodes.map(function(x){ return x.textContent; }).join(' '))});
  });
  function norm(s){ return s.toLowerCase(); }
  function unmark(){ [].forEach.call(document.querySelectorAll('main mark'), function(m){ var t = document.createTextNode(m.textContent); m.parentNode.replaceChild(t, m); t.parentNode.normalize(); }); }
  function markIn(el, q){
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), list = [], t;
    while((t = w.nextNode())) list.push(t);
    var first = null;
    list.forEach(function(node){
      var s = node.nodeValue, low = norm(s), i = low.indexOf(q);
      if(i < 0) return;
      var frag = document.createDocumentFragment(), last = 0;
      while(i >= 0){
        frag.appendChild(document.createTextNode(s.slice(last, i)));
        var m = document.createElement('mark'); m.textContent = s.slice(i, i + q.length); frag.appendChild(m); first = first || m;
        last = i + q.length; i = low.indexOf(q, last);
      }
      frag.appendChild(document.createTextNode(s.slice(last)));
      node.parentNode.replaceChild(frag, node);
    });
    return first;
  }
  var inputs = [].slice.call(document.querySelectorAll('.search input'));
  function search(q){
    q = norm(q.trim());
    inputs.forEach(function(inp){ if(norm(inp.value.trim()) !== q) inp.value = q ? inp.value : ''; });
    [].forEach.call(document.querySelectorAll('.hits'), function(box){
      if(q.length < 2){ box.innerHTML = ''; box.hidden = true; return; }
      var res = secs.filter(function(s){ return norm(s.text).indexOf(q) >= 0; });
      box.hidden = false;
      box.innerHTML = res.length ? '<p>' + res.length + (res.length === 1 ? ' Abschnitt' : ' Abschnitte') + ':</p>' : '<p>Nichts gefunden.</p>';
      res.slice(0, 40).forEach(function(s){
        var a = document.createElement('a'); a.href = '#' + s.h.id; a.setAttribute('data-hit', '');
        var t = s.text.replace(/\s+/g, ' '), i = norm(t).indexOf(q), a0 = Math.max(0, i - 36), a1 = Math.min(t.length, i + q.length + 48);
        if(a0 > 0){ var sp = t.indexOf(' ', a0); if(sp > -1 && sp < i) a0 = sp + 1; }
        if(a1 < t.length){ var sp2 = t.lastIndexOf(' ', a1); if(sp2 > i + q.length) a1 = sp2; }
        var snip = (a0 > 0 ? '… ' : '') + t.slice(a0, a1) + (a1 < t.length ? ' …' : '');
        a.innerHTML = '<span></span><small></small>'; a.firstChild.textContent = s.h.textContent; a.lastChild.textContent = snip;
        a.addEventListener('click', function(e){
          e.preventDefault(); unmark();
          var first = null; [s.h].concat(s.nodes).forEach(function(n){ var m = markIn(n, q); first = first || m; });
          var d = a.closest('details'); if(d) d.open = false;
          (first || s.h).scrollIntoView({block:'center', behavior:'smooth'});
          history.replaceState(null, '', '#' + s.h.id);
        });
        box.appendChild(a);
      });
    });
  }
  inputs.forEach(function(inp){
    inp.addEventListener('input', function(){ inputs.forEach(function(o){ if(o !== inp) o.value = inp.value; }); search(inp.value); if(!inp.value.trim()) unmark(); });
    inp.addEventListener('keydown', function(e){ if(e.key === 'Enter'){ var h = inp.closest('nav, details').querySelector('[data-hit]'); if(h) h.click(); } });
  });
  [].forEach.call(document.querySelectorAll('.search button'), function(b){ b.addEventListener('click', function(){ inputs.forEach(function(i){ i.value = ''; }); search(''); unmark(); }); });
})();
'''


def toc_html(toc):
    li = ''.join(f'<li class="l{t["level"]}"><a href="#{t["id"]}">{inline(t["title"])}</a></li>' for t in toc)
    search = ('<div class="search" role="search"><input type="search" placeholder="Suchen, z. B. PIN" aria-label="In der Anleitung suchen" '
              'autocomplete="off" enterkeyhint="search"><button type="button" aria-label="Suche leeren">×</button></div><div class="hits" hidden></div>')
    return f'{search}<ol>{li}</ol>'


def build_html():
    md = SRC.read_text(encoding='utf-8')
    title, body, toc = md_to_html(md)
    toc_block = toc_html(toc)
    return f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Anleitung – Stufenweise</title>
<meta name="description" content="Anleitung mit Bildern für Stufenweise, die kostenlose Lern-App für den Förderschwerpunkt geistige Entwicklung.">
<meta name="theme-color" content="#f2ede3"><link rel="icon" href="../icon-192.png"><link rel="apple-touch-icon" href="../apple-touch-icon.png">
<!-- NICHT VON HAND ÄNDERN. Erzeugt aus docs/anleitung.md mit: python3 tests/anleitung_seite.py --bauen (Arbeitspaket AN, 17.12.2026).
     Einzige Quelle ist docs/anleitung.md; der Test anleitung_seite meldet, wenn diese Seite nicht mehr dazu passt. -->
<style>{CSS}</style></head>
<body>
<header class="top"><a class="brand" href="#" aria-label="Anleitung – nach oben">{LOGO}<b>Stufenweise</b><span>· Anleitung</span></a>
<button class="btn only-browser" type="button" onclick="print()">Drucken</button><a class="btn primary only-browser" href="../">← Zur App</a></header>
<div class="wrap">
<nav class="toc" aria-label="Inhalt">{toc_block}</nav>
<main>
<details class="toc-m"><summary>Inhalt und Suche</summary><nav class="toc" aria-label="Inhalt">{toc_block}</nav></details>
<article class="card">
<h1>{inline(title)}</h1>
{chr(10).join(body)}
</article>
<p class="foot">Stufenweise · Anleitung unter CC BY-SA 4.0 · Stefan Hackl</p>
</main>
</div>
<button class="up" id="up" type="button" aria-label="Nach oben">↑</button>
<script>{JS}</script>
</body></html>
'''


def used_pngs():
    return sorted(set(re.findall(r'\]\(bilder/([0-9a-z_]+\.png)\)', SRC.read_text(encoding='utf-8'))))


def bauen():
    from PIL import Image
    IMG_DST.mkdir(parents=True, exist_ok=True)
    want = {img_name(p): p for p in used_pngs()}
    for f in IMG_DST.iterdir():
        if f.name not in want:
            f.unlink(); print('entfernt:', f.name)
    for name, png in want.items():
        if not (IMG_DST / name).exists():
            with Image.open(IMG_SRC / png) as im:
                im.convert('RGB').save(IMG_DST / name, 'WEBP', quality=QUALITY, method=6)
            print('Bild:', name)
    (DST / 'index.html').write_text(build_html(), encoding='utf-8')
    kb = sum(f.stat().st_size for f in IMG_DST.iterdir()) / 1024
    print(f'anleitung/index.html geschrieben ({len(want)} Bilder, {kb:.0f} KB)')


def pruefen_dateien():
    """Passt die gebaute Seite zur Quelle? Gibt Fehlerliste zurück."""
    errs = []
    page = DST / 'index.html'
    if not page.exists():
        return ['anleitung/index.html fehlt – bitte „python3 tests/anleitung_seite.py --bauen“']
    if page.read_text(encoding='utf-8') != build_html():
        errs.append('anleitung/index.html passt nicht zu docs/anleitung.md – bitte „python3 tests/anleitung_seite.py --bauen“')
    want = {img_name(p) for p in used_pngs()}
    have = {f.name for f in IMG_DST.iterdir()} if IMG_DST.exists() else set()
    if want - have:
        errs.append(f'Bilder fehlen in anleitung/bilder: {sorted(want - have)}')
    if have - want:
        errs.append(f'Alte Bilder in anleitung/bilder: {sorted(have - want)}')
    for png in used_pngs():
        if not (IMG_SRC / png).exists():
            errs.append(f'docs/bilder/{png} fehlt')
    return errs


# ---------------------------------------------------------------- Test im Browser
async def browser_test():
    import asyncio, json
    from playwright.async_api import async_playwright
    from common import URL, launch
    errs = []
    md = SRC.read_text(encoding='utf-8')
    n_h2 = len(re.findall(r'^## ', md, re.M)); n_h3 = len(re.findall(r'^### ', md, re.M))
    async with async_playwright() as p:
        b = await launch(p, args=['--no-sandbox'])
        ctx = await b.new_context(viewport={'width': 1180, 'height': 820}, has_touch=True)
        pg = await ctx.new_page()
        perr = []; pg.on('pageerror', lambda e: perr.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(700)
        # alte Hilfe-Texte sind weg (eine Quelle)
        if await pg.locator('#help-content').count():
            errs.append('#help-content gibt es noch')
        # ⋯ → Anleitung
        await pg.click('#btn-more'); await pg.click('#btn-help')
        await pg.wait_for_timeout(300)
        if not await pg.locator('#dlg-help[open]').count():
            errs.append('Fenster Anleitung öffnet sich nicht')
        fr = pg.frame_locator('#help-frame')
        await fr.locator('h1').wait_for(timeout=8000)
        frame = pg.frame(url=re.compile(r'/anleitung/'))
        info = await frame.evaluate('''() => ({h1: document.querySelector('h1').textContent, h2: document.querySelectorAll('main h2[id]').length,
            h3: document.querySelectorAll('main h3[id]').length, toc: document.querySelectorAll('nav.toc')[0].querySelectorAll('li a').length,
            inApp: document.documentElement.classList.contains('in-app'), zurApp: getComputedStyle(document.querySelector('a.only-browser')).display,
            ids: [...document.querySelectorAll('[id]')].map(e => e.id), links: [...document.querySelectorAll('main a[href^="#"]')].map(a => a.getAttribute('href').slice(1)),
            ext: [...document.querySelectorAll('main a')].filter(a => !a.getAttribute('href').startsWith('#') && a.target !== '_blank').map(a => a.href),
            raw: [...document.querySelectorAll('main p, main li, main td')].filter(e => /\\*\\*|\\]\\(|!\\[/.test(e.textContent)).map(e => e.textContent.slice(0, 80)),
            font: getComputedStyle(document.body).fontFamily})''')
        print('Seite:', json.dumps({k: v for k, v in info.items() if k not in ('ids', 'links')}, ensure_ascii=False))
        if info['h2'] != n_h2 or info['h3'] != n_h3:
            errs.append(f'Überschriften: {info["h2"]}/{info["h3"]} statt {n_h2}/{n_h3}')
        if info['toc'] != n_h2 + n_h3:
            errs.append(f'Inhaltsverzeichnis hat {info["toc"]} Einträge statt {n_h2 + n_h3}')
        if not info['inApp'] or info['zurApp'] != 'none':
            errs.append('In der App muss „Zur App“/„Drucken“ ausgeblendet sein')
        if len(set(info['ids'])) != len(info['ids']):
            errs.append('doppelte ids')
        bad = [l for l in info['links'] if l not in info['ids']]
        if bad: errs.append(f'Sprungmarken ohne Ziel: {bad}')
        if info['ext']: errs.append(f'Externe Links ohne neues Fenster: {info["ext"]}')
        if info['raw']: errs.append(f'Markdown nicht umgesetzt: {info["raw"][:3]}')
        # alle Bilder geladen
        await frame.evaluate("Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })))")
        imgs = await frame.evaluate("[...document.images].map(i => [i.getAttribute('src'), i.naturalWidth])")
        if len(imgs) != len(used_pngs()): errs.append(f'{len(imgs)} Bilder statt {len(used_pngs())}')
        nok = [s for s, w in imgs if not w]
        if nok: errs.append(f'Bilder laden nicht: {nok}')
        # Inhaltsverzeichnis: Sprung zu einem Abschnitt
        target = await frame.evaluate("document.querySelectorAll('nav.toc')[0].querySelectorAll('li.l2 a')[5].getAttribute('href')")
        await frame.evaluate(f"document.querySelectorAll('nav.toc')[0].querySelector('a[href=\"{target}\"]').click()"); await pg.wait_for_timeout(2200)
        top = await frame.evaluate(f"document.querySelector('{target}').getBoundingClientRect().top")
        if not (-5 < top < 160): errs.append(f'Sprung zu {target} landet bei {top:.0f} px')
        # Suche
        await frame.fill('nav.toc >> nth=0 >> input', 'QR-Code'); await pg.wait_for_timeout(300)
        hits = await frame.evaluate("document.querySelectorAll('nav.toc')[0].querySelectorAll('[data-hit]').length")
        if hits < 1: errs.append('Suche „QR-Code“ findet nichts')
        await frame.evaluate("document.querySelectorAll('nav.toc')[0].querySelector('[data-hit]').click()"); await pg.wait_for_timeout(1200)
        marks = await frame.evaluate("document.querySelectorAll('main mark').length")
        if marks < 1: errs.append('Suche markiert nichts')
        await frame.fill('nav.toc >> nth=0 >> input', 'xyzxyz'); await pg.wait_for_timeout(200)
        if 'Nichts gefunden' not in await frame.evaluate("document.querySelector('.hits').textContent"):
            errs.append('Suche ohne Treffer sagt nichts')
        await frame.fill('nav.toc >> nth=0 >> input', ''); await pg.wait_for_timeout(200)
        await pg.screenshot(path='anleitung_fenster.png')
        # Esc in der Seite schließt das Fenster
        await frame.press('body', 'Escape'); await pg.wait_for_timeout(300)
        if await pg.locator('#dlg-help[open]').count(): errs.append('Esc in der Anleitung schließt das Fenster nicht')
        # ohne Internet: einmal geöffnet → kommt aus dem Zwischenspeicher
        await pg.wait_for_timeout(800)
        sw = await pg.evaluate("navigator.serviceWorker && navigator.serviceWorker.controller ? 1 : 0")
        if sw:
            await ctx.set_offline(True)
            await pg.evaluate("$('#help-frame').src = 'about:blank'"); await pg.wait_for_timeout(200)
            await pg.click('#btn-more'); await pg.click('#btn-help'); await pg.wait_for_timeout(300)
            await pg.evaluate("$('#help-frame').src = 'anleitung/'")
            try:
                await fr.locator('h1').wait_for(timeout=6000)
                frame = pg.frame(url=re.compile(r'/anleitung/'))
                await frame.evaluate("Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })))")
                off = await frame.evaluate("[document.querySelector('h1').textContent, [...document.images].filter(i => !i.naturalWidth).length]")
                print('ohne Internet:', off)
                if off[1]: errs.append(f'ohne Internet fehlen {off[1]} Bilder')
            except Exception as e:
                errs.append(f'ohne Internet keine Anleitung ({e})')
            await ctx.set_offline(False)
        else:
            print('Hinweis: kein Service Worker aktiv – Offline-Teil übersprungen')
        await ctx.close()
        # ohne Internet und nie geöffnet: Hinweis statt App im Fenster
        ctx2 = await b.new_context(viewport={'width': 1180, 'height': 820})
        pg2 = await ctx2.new_page(); pg2.on('pageerror', lambda e: perr.append(str(e)))
        await pg2.goto(URL); await pg2.wait_for_timeout(500)
        ok = await pg2.evaluate("navigator.serviceWorker.ready.then(() => 1)"); await pg2.reload(); await pg2.wait_for_timeout(800)
        if ok and await pg2.evaluate("navigator.serviceWorker.controller ? 1 : 0"):
            await ctx2.set_offline(True)
            await pg2.click('#btn-more'); await pg2.click('#btn-help'); await pg2.wait_for_timeout(1500)
            f2 = pg2.frame(url=re.compile(r'/anleitung/'))
            txt = await f2.evaluate("document.body.innerText") if f2 else ''
            app = await f2.evaluate("!!document.querySelector('#stage')") if f2 else False
            print('nie geöffnet, ohne Internet:', txt[:90].replace('\n', ' '))
            if app: errs.append('Ohne Internet erscheint die App im Anleitungs-Fenster')
            if 'ohne Internet' not in txt: errs.append('Ohne Internet fehlt der Hinweis')
            await ctx2.set_offline(False)
        await ctx2.close()
        # Sprungziele (D2, 22.12.2026): jede Marke gibt es; Lernstand, Material drucken und Einstellungen öffnen beim passenden Abschnitt
        pg5 = await b.new_page(viewport={'width': 1180, 'height': 820}); pg5.on('pageerror', lambda e: perr.append(str(e)))
        await pg5.goto(URL); await pg5.wait_for_timeout(400)
        ziele = await pg5.evaluate("(() => { const o = []; const f = v => typeof v === 'string' ? o.push(v) : Object.values(v).forEach(f); f(HELP_AT); return [...new Set(o)]; })()")
        seite = AUS.read_text(encoding='utf-8') if 'AUS' in globals() else (ROOT / 'anleitung' / 'index.html').read_text(encoding='utf-8')
        fehlt = [z for z in ziele if f'id="{z}"' not in seite]
        if fehlt or len(ziele) < 10: errs.append(f'Sprungziele fehlen in der Anleitung: {fehlt}')
        for auf, dlg, ziel in (("setCtx('practice'); openStats()", 'dlg-stats', 'schritt-4-lernstand-ansehen'), ('openSheets()', 'dlg-sheet', 'schritt-6-arbeitsblaetter-drucken'), ("$('#dlg-settings').showModal(); showSetTab('math')", 'dlg-settings', 'mathe-einstellungen-was-wo-gilt')):
            await pg5.evaluate(auf); await pg5.wait_for_timeout(200); await pg5.click(f'#{dlg} [data-help]'); await pg5.wait_for_timeout(900)
            oben = await pg5.evaluate("id => document.querySelector('#help-frame').contentDocument.getElementById(id)?.getBoundingClientRect().top", ziel)
            print('Sprung', dlg, oben)
            if oben is None or not -5 <= oben <= 160: errs.append(f'{dlg}: Anleitung steht nicht bei „{ziel}“ ({oben})')
            await pg5.evaluate("document.querySelectorAll('dialog[open]').forEach(d => d.close())")
        await pg5.close()
        # Schülergerät: Kinder sehen „Anleitung“ nicht (wie bisher)
        pg3 = await (await launch(p, rolle='schueler', args=['--no-sandbox'])).new_page()
        await pg3.add_init_script("try{const k='stufenweise.settings',s=JSON.parse(localStorage.getItem(k)||'{}');s.pin='1234';localStorage.setItem(k,JSON.stringify(s))}catch(e){}")
        await pg3.goto(URL); await pg3.wait_for_timeout(600)
        vis = await pg3.evaluate("(b => b && getComputedStyle(b).display !== 'none' && !b.classList.contains('role-hide'))(document.querySelector('#btn-help'))")
        print('Schülergerät, Knopf Anleitung sichtbar:', vis)
        # Handy: kleines Inhaltsverzeichnis
        pg4 = await b.new_page(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
        await pg4.goto(URL.replace('index.html', '') + 'anleitung/'); await pg4.wait_for_timeout(500)
        mob = await pg4.evaluate("[getComputedStyle(document.querySelector('details.toc-m')).display, document.documentElement.scrollWidth <= innerWidth + 1, getComputedStyle(document.querySelector('a.only-browser')).display]")
        print('Handy:', mob)
        if mob[0] == 'none' or not mob[1] or mob[2] == 'none': errs.append(f'Handy-Ansicht: {mob}')
        await pg4.screenshot(path='anleitung_handy.png')
        await b.close()
    if perr: errs.append(f'JavaScript-Fehler: {perr[:3]}')
    return errs


if __name__ == '__main__':
    if '--bauen' in sys.argv:
        bauen(); sys.exit(0)
    import asyncio
    sys.path.insert(0, str(ROOT / 'tests'))
    errs = pruefen_dateien()
    if not errs:
        errs += asyncio.run(browser_test())
    for e in errs:
        print('ERR [anleitung]', e)
    print('0 FEHLER' if not errs else f'{len(errs)} FEHLER')
    sys.exit(1 if errs else 0)
