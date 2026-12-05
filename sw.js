const CACHE_NAME = 'in-touch-v8';
const APP_SHELL = [
  './index.html',
  './manifest.json',
  './icon-192.png',
  './icon-512.png',
  './apple-touch-icon.png',
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    // 'reload' skips the browser's own cache, which could otherwise hand a
    // new version of this worker the previous version of the page
    caches.open(CACHE_NAME).then((cache) =>
      cache.addAll(APP_SHELL.map((url) => new Request(url, { cache: 'reload' })))
    )
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

// The page itself comes from the network first, so an update shows the next
// time the app is opened; the saved copy is for when there's no connection.
// Icons and the manifest come from the cache first. Cross-origin requests
// (Firebase) are left alone: Firestore handles being offline itself.
self.addEventListener('fetch', (event) => {
  const request = event.request;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin || request.method !== 'GET') return;

  const fromNetwork = (options) =>
    fetch(request, options).then((res) => {
      if (res.ok) {
        const copy = res.clone();
        caches.open(CACHE_NAME).then((cache) => cache.put(request, copy));
      }
      return res;
    });

  if (request.mode === 'navigate') {
    event.respondWith(
      fromNetwork({ cache: 'no-cache' }).catch(() =>
        caches.match(request).then((cached) => cached || caches.match('./index.html'))
      )
    );
    return;
  }

  event.respondWith(caches.match(request).then((cached) => cached || fromNetwork()));
});
