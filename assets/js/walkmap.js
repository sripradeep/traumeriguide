// Walking map: an OpenStreetMap (Leaflet) map of the places in window.WALK_MAP,
// with category filter chips and a list sorted by walking time.
(function () {
  var data = window.WALK_MAP, el = document.getElementById('wm-map');
  if (!data || !el || !window.L) return;
  var home = data.home;
  var touch = window.matchMedia('(pointer: coarse)').matches;

  var map = L.map(el, {
    scrollWheelZoom: false,          // don't hijack page scrolling on desktop
    dragging: !touch,                // on phones, a tap first enables panning (see hint)
    zoomControl: !touch,             // phones pinch to zoom; the buttons would cover popups
    tap: false,
    zoomSnap: 0.5
  });
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
  }).addTo(map);

  // Phones: one-finger swipes keep scrolling the page until the guest taps the map.
  var wrap = el.parentNode;
  if (touch) {
    wrap.classList.add('wm-locked');
    map.on('click', function () {
      if (!map.dragging.enabled()) { map.dragging.enable(); wrap.classList.remove('wm-locked'); }
    });
  } else {
    wrap.classList.remove('wm-locked');
  }

  function directions(p) {
    return 'https://www.google.com/maps/dir/?api=1&travelmode=walking' +
      '&origin=' + encodeURIComponent(home.address) +
      '&destination=' + encodeURIComponent(p.name + ', ' + p.address);
  }
  function popup(p) {
    var box = document.createElement('div');
    box.className = 'wm-pop';
    var cat = document.createElement('div');
    cat.className = 'wm-pop-cat';
    cat.style.color = data.colors[p.cat] || '#475569';
    cat.textContent = p.kind || p.cat;
    var h = document.createElement('h5'); h.textContent = p.name;
    var walk = document.createElement('div'); walk.className = 'wm-pop-walk';
    walk.textContent = '~' + p.mins + ' min walk · ' + p.miles.toFixed(1) + ' mi' + (p.long ? ' · Longer walk' : '');
    var note = document.createElement('p'); note.textContent = p.note;
    var a = document.createElement('a');
    a.href = directions(p); a.target = '_blank'; a.rel = 'noopener';
    a.textContent = 'Walking directions →';
    [cat, h, walk, note, a].forEach(function (n) { if (n.textContent) box.appendChild(n); });
    return box;
  }

  var homeIcon = L.divIcon({
    className: 'wm-home', iconSize: [36, 36], iconAnchor: [18, 18],
    html: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/></svg>'
  });
  L.marker([home.lat, home.lng], { icon: homeIcon, zIndexOffset: 1000, title: home.name })
    .addTo(map).bindPopup('<div class="wm-pop"><h5>' + home.name + '</h5><p>' + home.address + '</p></div>');

  var markers = {};
  data.places.forEach(function (p) {
    var icon = L.divIcon({
      className: 'wm-pin', iconSize: [18, 18], iconAnchor: [9, 9],
      html: '<span style="background:' + (data.colors[p.cat] || '#475569') + '"></span>'
    });
    markers[p.id] = L.marker([p.lat, p.lng], { icon: icon, title: p.name, riseOnHover: true })
      .bindPopup(popup(p), { maxWidth: 260, autoPanPaddingTopLeft: [56, 12], autoPanPaddingBottomRight: [12, 12] });
    markers[p.id].place = p;
  });

  var chips = document.querySelectorAll('.wm-chip');
  var items = document.querySelectorAll('.wm-list li');
  function show(cat) {
    var pts = [[home.lat, home.lng]];
    data.places.forEach(function (p) {
      var on = !cat || p.cat === cat;
      if (on) { markers[p.id].addTo(map); pts.push([p.lat, p.lng]); }
      else { map.removeLayer(markers[p.id]); }
    });
    items.forEach(function (li) { li.hidden = !!cat && li.getAttribute('data-cat') !== cat; });
    chips.forEach(function (ch) { ch.classList.toggle('active', ch.getAttribute('data-cat') === (cat || '')); });
    map.closePopup();
    map.fitBounds(pts, { padding: [28, 28], maxZoom: 17 });
  }
  chips.forEach(function (ch) {
    ch.addEventListener('click', function () { show(ch.getAttribute('data-cat')); });
  });

  // List item: centre the map on the place and open its popup.
  document.querySelectorAll('.wm-list button').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var mk = markers[btn.getAttribute('data-id')];
      if (!map.hasLayer(mk)) mk.addTo(map);
      var r = el.getBoundingClientRect(), navH = (document.querySelector('.nav') || {}).offsetHeight || 0;
      if (r.top < navH || r.bottom > window.innerHeight) {
        window.scrollTo({ top: r.top + window.pageYOffset - navH - 12, behavior: 'smooth' });
      }
      map.setView(mk.getLatLng(), Math.max(map.getZoom(), 16));
      mk.openPopup();
    });
  });

  show('');
})();
