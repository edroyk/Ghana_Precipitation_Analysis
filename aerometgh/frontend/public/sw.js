const CACHE_NAME = 'aerometgh-v1'
const urlsToCache = [
  '/',
  '/login',
  '/dashboard',
  '/reports',
  '/reports/new',
]

// Install service worker
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      return cache.addAll(urlsToCache)
    })
  )
})

// Fetch from cache or network
self.addEventListener('fetch', (event) => {
  event.respondWith(
    caches.match(event.request).then((response) => {
      // Return cached version or fetch new
      return (
        response ||
        fetch(event.request).then((fetchResponse) => {
          // Cache API responses for offline access
          if (
            event.request.url.includes('/api/') &&
            event.request.method === 'GET'
          ) {
            return caches.open(CACHE_NAME).then((cache) => {
              cache.put(event.request, fetchResponse.clone())
              return fetchResponse
            })
          }
          return fetchResponse
        })
      )
    })
  )
})

// Clean up old caches
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames.map((cacheName) => {
          if (cacheName !== CACHE_NAME) {
            return caches.delete(cacheName)
          }
        })
      )
    })
  )
})
