/* Stufenweise – Offline-Baustein (Service Worker)
   Die App holt sich immer zuerst die neueste Fassung aus dem Netz. Nur wenn kein Internet da ist,
   kommt die zuletzt gespeicherte Fassung aus dem Zwischenspeicher. Es werden keine Kinderdaten gespeichert:
   Die liegen weiter nur im Browser (localStorage). Lizenz: EUPL-1.2 */
const CACHE = 'stufenweise-v1';
const SHELL = ['./', './index.html', './manifest.webmanifest', './version.json', './icon-192.png', './icon-512.png', './apple-touch-icon.png', './vendor/html2canvas.min.js'];   /* html2canvas: PDF auf iPad/iPhone auch offline (Backlog W) */

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(SHELL.map(u => c.add(new Request(u, {cache: 'reload'})).catch(() => null)))));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith('stufenweise-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

/* Ohne Netz: Nur die App selbst fällt auf die gespeicherte index.html zurück. Andere Seiten (Anleitung, Projektseite, Impressum),
   die noch nie geöffnet wurden, zeigen einen kurzen Hinweis – sonst stünde die ganze App im Anleitungs-Fenster (Arbeitspaket AN, 17.12.2026). */
const ROOT_PATH = new URL('./', self.location).pathname;
const isApp = url => url.pathname === ROOT_PATH || url.pathname === ROOT_PATH + 'index.html';
const offlinePage = () => new Response('<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Ohne Internet</title></head>'
  + '<body style="margin:0;padding:32px 20px;background:#f2ede3;color:#2b2930;font:18px/1.5 system-ui,-apple-system,Arial,sans-serif;text-align:center">'
  + '<h1 style="font-size:24px">Diese Seite ist ohne Internet noch nicht gespeichert.</h1>'
  + '<p>Öffne sie einmal mit Internet. Danach geht sie auch ohne Internet.</p><p><a href="' + ROOT_PATH + '" target="_top" style="color:#346bc3">Zur App</a></p></body></html>',
  {headers: {'Content-Type': 'text/html; charset=utf-8'}});

self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if(req.method !== 'GET' || url.origin !== self.location.origin) return;
  const isPage = req.mode === 'navigate' || /\.(html|json|webmanifest)$/.test(url.pathname) || url.pathname.endsWith('/');
  /* Versionsprüfung (version.json?t=…): nie aus dem Zwischenspeicher beantworten. Sonst meldet eine App, deren erste Anfrage
     nach dem Aufwachen scheitert, mit der alten gespeicherten Datei „ist aktuell“ (Stefan 18.12.2026: zweite offene Testversion
     fand die neue Version nicht, Cmd-R schon). Schlägt sie fehl, sagt die App „konnte nicht prüfen“. */
  if(url.pathname.endsWith('/version.json') && url.search) return;
  if(isPage){
    // Netz zuerst, damit Updates sofort ankommen; ohne Netz die gespeicherte Fassung.
    // cache:'no-cache': beim Server nachfragen, statt eine bis zu 10 Minuten alte Kopie aus dem Browser-Zwischenspeicher zu nehmen
    // (GitHub Pages schickt max-age=600). Seitenaufrufe (navigate) lassen sich nicht umbauen – dafür eigene Anfrage, ohne Weiterleitung.
    const net = req.mode === 'navigate'
      ? fetch(url.href, {cache: 'no-cache', credentials: 'same-origin'}).then(r => r.redirected ? fetch(req) : r)
      : fetch(new Request(req, {cache: 'no-cache'}));
    const saved = net.then(res => {
      if(res.ok){ const copy = res.clone(); return caches.open(CACHE).then(c => c.put(new Request(url.pathname), copy)).catch(() => {}).then(() => res); }   /* erst zeigen, wenn die Seite ganz da ist */
      return res;
    });
    e.waitUntil(saved.catch(() => {}));
    /* Schlechtes WLAN (DS10, 22.12.2026): Antwortet das Netz nicht innerhalb von 3 Sekunden, startet die gespeicherte App; die neue Fassung
       lädt im Hintergrund weiter. Beim Aktualisieren von Hand (?v=…) wartet sie 20 Sekunden. */
    const slow = new Promise((_, no) => setTimeout(no, url.searchParams.has('v') ? 20000 : 3000, new Error('langsam')));
    const first = req.mode === 'navigate' && isApp(url) ? caches.match('./index.html').then(c => c || caches.match('./')).then(c => c ? Promise.race([saved, slow]) : saved) : saved;
    e.respondWith(first.catch(async () => (await caches.match(new Request(url.pathname)))
      || (req.mode === 'navigate' && (isApp(url) ? (await caches.match('./index.html') || await caches.match('./')) : offlinePage()))
      || Response.error()));
    return;
  }
  // Bilder und Ähnliches: aus dem Zwischenspeicher, sonst aus dem Netz
  e.respondWith(caches.match(req).then(r => r || fetch(req).then(res => {
    if(res.ok){ const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)).catch(() => {}); }
    return res;
  })));
});
