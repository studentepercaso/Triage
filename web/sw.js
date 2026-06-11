// Bump CACHE_NAME ad ogni rilascio per invalidare la cache della app shell.
const CACHE_VERSION = "v3-20260611";
const CACHE_NAME = `consulto-vet-shell-${CACHE_VERSION}`;
const APP_SHELL = ["./", "./index.html", "./styles.css", "./app.js", "./app-config.js", "./manifest.webmanifest", "./icons/app-icon.svg"];
// asset critici della shell: servono SEMPRE l'ultima versione quando online (network-first)
const SHELL_RE = /\.(?:html|js|css)(?:$|\?)|app-config\.js$|\/$/i;

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then((cache) => cache.addAll(APP_SHELL))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) => Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))))
      .then(() => self.clients.claim())
  );
});

function networkFirst(req) {
  return fetch(req)
    .then((res) => {
      if (res && res.ok) {
        const copy = res.clone();
        caches.open(CACHE_NAME).then((cache) => cache.put(req, copy));
      }
      return res;
    })
    .catch(() => caches.match(req));
}

function cacheFirst(req) {
  return caches.match(req).then((cached) => {
    const network = fetch(req)
      .then((res) => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(req, copy));
        }
        return res;
      })
      .catch(() => cached);
    return cached || network;
  });
}

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;

  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.startsWith("/api/")) return;

  // richieste con cache "no-store" (es. dataset fetchato da app.js): rispetta l'intento
  // di freschezza -> network-first, con fallback cache solo se offline
  if (req.cache === "no-store") {
    event.respondWith(networkFirst(req));
    return;
  }

  // app shell -> network-first (evita di servire app.js/css obsoleti); resto -> cache-first
  if (req.mode === "navigate" || SHELL_RE.test(url.pathname)) {
    event.respondWith(networkFirst(req));
  } else {
    event.respondWith(cacheFirst(req));
  }
});
