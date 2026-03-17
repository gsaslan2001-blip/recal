const CACHE_NAME = 'recall-minimal-v1';
const urlsToCache = [
  '/',
  '/index.html',
  '/index.tsx',
  '/manifest.json',
  // Important icons
  'https://cdn-icons-png.flaticon.com/512/2995/2995496.png'
];

// Install event - cache core static assets
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then((cache) => {
        return cache.addAll(urlsToCache);
      })
      .then(() => self.skipWaiting())
  );
});

// Activate event - clean up old caches
self.addEventListener('activate', (event) => {
  const cacheWhitelist = [CACHE_NAME];
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames.map((cacheName) => {
          if (cacheWhitelist.indexOf(cacheName) === -1) {
            return caches.delete(cacheName);
          }
        })
      );
    }).then(() => self.clients.claim())
  );
});

// Fetch event - Stale-While-Revalidate for CDNs, Cache-First for static
self.addEventListener('fetch', (event) => {
  const requestUrl = new URL(event.request.url);

  // List of CDNs used in the app
  const externalCDNs = [
    'aistudiocdn.com',        // React, Lucide
    'cdn.tailwindcss.com',    // Styling
    'fonts.googleapis.com',   // Fonts
    'fonts.gstatic.com',      // Font files
    'cdn-icons-png.flaticon.com' // Icons
  ];

  // Check if the request is for one of our external dependencies
  if (externalCDNs.includes(requestUrl.hostname)) {
    event.respondWith(
      caches.open(CACHE_NAME).then((cache) => {
        return cache.match(event.request).then((cachedResponse) => {
          // Return cached response immediately if available, but also update it in background
          const fetchPromise = fetch(event.request)
            .then((networkResponse) => {
              // Check if we received a valid response
              if(networkResponse && networkResponse.status === 200 && networkResponse.type === 'basic' || networkResponse.type === 'cors') {
                 cache.put(event.request, networkResponse.clone());
              }
              return networkResponse;
            })
            .catch(() => {
               // Network failed, just return what we have (handled by cachedResponse return)
            });
          
          return cachedResponse || fetchPromise;
        });
      })
    );
    return;
  }

  // Standard handling for app files
  event.respondWith(
    caches.match(event.request)
      .then((response) => {
        if (response) {
          return response;
        }
        return fetch(event.request);
      })
  );
});