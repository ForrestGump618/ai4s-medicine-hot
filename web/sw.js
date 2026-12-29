/* Network-first tiny service worker: fresh Pages snapshots when online,
   a readable cached copy when offline. All routes are hash routes. */
const CACHE = 'ai4s-medicine-v21';

self.addEventListener('install', (event) => {
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    for (const key of await caches.keys()) if (key.startsWith('ai4s-medicine-') && key !== CACHE) await caches.delete(key);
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
    const cache = await caches.open(CACHE);
    const cached = await cache.match(req);
    // Stale-while-revalidate for the app shell/assets: returning from another
    // site paints instantly from cache, while a background refresh keeps the
    // next visit current. Data is handled separately by the app's versioned
    // IndexedDB layer and is intentionally excluded above.
    const refresh = (async () => {
      const fresh = await fetch(req, { cache: 'no-store' });
      if (fresh && fresh.ok) cache.put(req, fresh.clone()).catch(() => {});
      return fresh;
    })();
    if (cached) {
      refresh.catch(() => {});
      return cached;
    }
    try {
      return await refresh;
    } catch (err) {
      if (req.mode === 'navigate') {
        const shell = await cache.match(new URL('./index.html', self.location.href).href);
        if (shell) return shell;
      }
      throw err;
    }
  })());
});
