/* Taurra offline fallback service worker.
   Caches the branded offline page on install and serves it when a page navigation fails.
   Bump CACHE_VERSION to ship a new offline page. The offline page URL arrives as ?offline=<url>. */
var CACHE_VERSION = 'taurra-offline-v1';
var OFFLINE_URL = new URL(self.location.href).searchParams.get('offline');

self.addEventListener('install', function (event) {
  event.waitUntil(
    caches.open(CACHE_VERSION).then(function (cache) {
      return OFFLINE_URL ? cache.add(new Request(OFFLINE_URL, { cache: 'reload' })) : null;
    }).then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener('activate', function (event) {
  event.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (k) {
        return k.indexOf('taurra-offline-') === 0 && k !== CACHE_VERSION;
      }).map(function (k) { return caches.delete(k); }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener('fetch', function (event) {
  if (event.request.mode !== 'navigate' || !OFFLINE_URL) return;
  event.respondWith(
    fetch(event.request).catch(function () {
      return caches.open(CACHE_VERSION).then(function (cache) { return cache.match(OFFLINE_URL); });
    })
  );
});
