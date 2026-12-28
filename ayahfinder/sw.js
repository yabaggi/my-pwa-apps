// Caches the app shell, words.json, quran.json and the online Quran text.
// Audio, tafsir and the local server's endpoints are never cached.
const CACHE = 'ayah-finder-v11';
const SHELL = ['./', 'index.html', 'app.html', 'read.html', 'manifest.json', 'icon.svg', 'words.json'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(SHELL.map(u => c.add(u).catch(() => {})))));
  self.skipWaiting();
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => clients.claim()));
});
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  const ok = u.origin === location.origin || u.hostname === 'api.alquran.cloud';
  if (e.request.method !== 'GET' || !ok || e.request.headers.has('range')) return;
  if (u.origin === location.origin && /\/(audio|tafsir)\/|\/(ping|transcribe)$/.test(u.pathname)) return;
  e.respondWith(
    caches.match(e.request).then(hit => {
      const net = fetch(e.request).then(r => {
        if (r.status === 200 && (r.type === 'basic' || r.type === 'cors'))
          caches.open(CACHE).then(c => c.put(e.request, r.clone()));
        return r;
      }).catch(() => hit);
      return hit || net;
    })
  );
});
