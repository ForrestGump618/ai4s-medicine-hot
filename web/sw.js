/* Network-first tiny service worker: fresh Pages snapshots when online,
   a readable cached copy when offline. All routes are hash routes. */
const CACHE = 'ai4s-medicine-v14';

self.addEventListener('install', (event) => {
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    for (const key of await caches.keys()) if (key !== CACHE) await caches.delete(key);
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  // Live data is versioned and fetched directly; never let an offline cache
  // serve an older snapshot behind the page's back.
  if (url.pathname.includes('/data/')) return;
  event.respondWith((async () => {
    try {
      // Bypass the browser HTTP cache so a fresh deployment is visible on the
      // next navigation instead of waiting for GitHub Pages' max-age window.
      const fresh = await fetch(req, { cache: 'no-store' });
      if (fresh && fresh.ok) {
        const copy = fresh.clone();
        const cache = await caches.open(CACHE);
        cache.put(req, copy).catch(() => {});
      }
      return fresh;
    } catch (err) {
      const cached = await caches.match(req);
      if (cached) return cached;
      if (req.mode === 'navigate') {
        const shell = await caches.match(new URL('./index.html', self.location.href).href);
        if (shell) return shell;
      }
      throw err;
    }
  })());
});
