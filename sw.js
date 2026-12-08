// Service worker for the guest guide. Built from assets/js/sw.template.js by
// build.py, which fills in the version and file list: edit the template, not sw.js.
//
// - The guide pages and their CSS/JS are saved on install, so the guide opens
//   with no signal.
// - Pages, CSS, JS, icons: network first (guests see updates), saved copy when offline.
// - Photos and fonts: saved copy first, so whatever a guest has already seen
//   works offline. Map tiles always come from the network.
var VERSION = '4285fac048c3';
var CORE = 'guide-core-' + VERSION;
var EXTRA = 'guide-extra';
var FILES = ["index.html", "casita/index.html", "casa/index.html", "casaverde/index.html", "assets/css/style.css", "assets/js/main.js", "assets/js/walkmap.js", "assets/js/pwa.js", "assets/js/search.js", "assets/vendor/leaflet/leaflet.js", "assets/vendor/leaflet/leaflet.css", "assets/icons/traumeri-192.png", "assets/icons/casaverde-192.png", "assets/icons/veedu-192.png", "assets/icons/casa-192.png", "assets/img/veedu-logo.svg"];
var EXTRA_LIMIT = 150;
// Map tiles aren't saved: OpenStreetMap asks apps not to store tiles in bulk.
var SKIP = /tile\.openstreetmap\.org/;

function key(url) {
  var u = new URL(url);
  if (u.origin === self.location.origin && u.pathname.endsWith('/')) u.pathname += 'index.html';
  u.hash = '';
  if (u.origin === self.location.origin) u.search = '';
  return u.href;
}

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(CORE).then(function (cache) {
    return cache.addAll(FILES.map(function (f) { return new URL(f, self.registration.scope).href; }));
  }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (names) {
    return Promise.all(names.filter(function (n) { return n.indexOf('guide-core-') === 0 && n !== CORE; })
      .map(function (n) { return caches.delete(n); }));
  }).then(function () { return self.clients.claim(); }));
});

function trim(cache) {
  return cache.keys().then(function (keys) {
    if (keys.length > EXTRA_LIMIT) return Promise.all(keys.slice(0, keys.length - EXTRA_LIMIT).map(function (k) { return cache.delete(k); }));
  });
}

function saveExtra(k, res) {
  if (!res || !(res.ok || res.type === 'opaque')) return;
  return caches.open(EXTRA).then(function (cache) {
    return cache.put(k, res).then(function () { return trim(cache); });
  }).catch(function () {});  // storage full: just don't save it
}

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET' || !/^https?:/.test(req.url) || SKIP.test(req.url)) return;
  var k = key(req.url);
  var sameOrigin = new URL(req.url).origin === self.location.origin;

  // Our own files (pages, CSS, JS, icons): network first, so an update shows up on
  // the next visit; the saved copy is used when there's no signal.
  if (req.mode === 'navigate' || sameOrigin) {
    e.respondWith(fetch(req).then(function (res) {
      if (res.ok) { var copy = res.clone(); caches.open(CORE).then(function (c) { c.put(k, copy); }); }
      return res;
    }).catch(function () {
      return caches.match(k).then(function (hit) { return hit || caches.match(new URL('index.html', self.registration.scope).href); });
    }));
    return;
  }

  e.respondWith(caches.match(k).then(function (hit) {
    var net = fetch(req).then(function (res) {
      if (!sameOrigin || !hit) saveExtra(k, res.clone());
      return res;
    });
    if (hit) { net.catch(function () {}); return hit; }
    return net;
  }));
});

// The page sends the photos it loaded before this worker took over, so they're saved too.
self.addEventListener('message', function (e) {
  var urls = (e.data && e.data.save) || [];
  e.waitUntil(caches.open(EXTRA).then(function (cache) {
    return Promise.all(urls.map(function (u) {
      var k = key(u);
      return cache.match(k).then(function (hit) {
        if (hit) return;
        var sameOrigin = new URL(u).origin === self.location.origin;
        return fetch(u, sameOrigin ? {} : { mode: 'no-cors' }).then(function (res) { return saveExtra(k, res); }).catch(function () {});
      });
    }));
  }));
});
