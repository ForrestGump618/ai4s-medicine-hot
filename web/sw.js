/* Network-first tiny service worker: fresh Pages snapshots when online,
   a readable cached copy when offline. All routes are hash routes. */
const CACHE = 'ai4s-medicine-v24';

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
  if (!url.href.startsWith(self.registration.scope)) return;
  // Live data is versioned and fetched directly; never let an offline cache
  // serve an older snapshot behind the page's back.
  if (url.pathname.includes('/data/')) return;
  // 只缓存当前子站。命中时立即响应，后台写入交给 waitUntil 保活。
  const bucket = caches.open(CACHE).catch(() => null);
  // 版本化的脚本和样式允许使用 HTTP 缓存，文档始终重新验证。
  const versioned = url.searchParams.has('v') && ['script','style'].includes(req.destination);
  const network = fetch(req, { cache: versioned ? 'default' : 'no-cache' });
  event.waitUntil(network.then(response => {
    if (!response.ok) return;
    const copy = response.clone();
    return bucket.then(cache => cache?.put(req, copy));
  }).catch(() => {}));
  event.respondWith((async () => {
    const cache = await bucket;
    const cached = await cache?.match(req).catch(() => null);
    // 页面优先取最新版，避免新旧布局混用。断网时仍可打开已保存的页面。
    if (cached && req.mode !== 'navigate') return cached;
    try { return await network; }
    catch (err) {
      if (cached) return cached;
      if (cache && req.mode === 'navigate') {
        const shell = await cache.match(self.registration.scope, { ignoreSearch: true })
          || await cache.match(new URL('./index.html', self.location.href).href);
        if (shell) return shell;
      }
      throw err;
    }
  })());
});
