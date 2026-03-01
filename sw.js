const CACHE_NAME = 'ms-practical-v1';

// We use a Network-First strategy. 
// It always checks Cloudflare for your newest files (so you never need to reinstall).
// If you are offline, it loads the saved version from the phone's cache.

self.addEventListener('fetch', (event) => {
    event.respondWith(
        fetch(event.request)
            .then((networkResponse) => {
                return caches.open(CACHE_NAME).then((cache) => {
                    // Update the cache with the newest version silently
                    cache.put(event.request, networkResponse.clone());
                    return networkResponse;
                });
            })
            .catch(() => {
                // If phone is offline, serve from cache
                return caches.match(event.request);
            })
    );
});