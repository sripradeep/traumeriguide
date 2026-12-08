// Search box for a home's guide. The index (window.GUIDE_SEARCH) is built into the
// page by build.py, so search works offline too.
(function () {
  var data = window.GUIDE_SEARCH, box = document.getElementById('search');
  if (!data || !box) return;
  var input = box.querySelector('input'), results = box.querySelector('.search-results'),
      label = box.querySelector('.search-label'), empty = box.querySelector('.search-empty'),
      opener = document.querySelector('.nav-search'), active = -1, shown = [];

  function norm(s) { return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[’']/g, ''); }
  data.forEach(function (e) { e._t = norm(e.t); e._all = norm([e.t, e.c, e.k, e.x].join(' ')); });

  function search(q) {
    // "tacos" also finds "taco": drop a plural s from longer words.
    var words = norm(q).split(/[^a-z0-9@.]+/).filter(Boolean)
      .map(function (w) { return w.length > 3 && /[^s]s$/.test(w) ? w.slice(0, -1) : w; });
    if (!words.length) return data.filter(function (e) { return e.s; });
    var out = [];
    data.forEach(function (e) {
      var score = 0;
      for (var i = 0; i < words.length; i++) {
        var w = words[i];
        if (e._all.indexOf(w) < 0) return;
        score += e._t.indexOf(w) === 0 ? 6 : (new RegExp('\\b' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).test(e._t) ? 4 : (e._t.indexOf(w) >= 0 ? 3 : 1));
      }
      if (e.s) score += 1;
      out.push({ e: e, score: score });
    });
    out.sort(function (a, b) { return b.score - a.score; });
    return out.slice(0, 25).map(function (r) { return r.e; });
  }

  function snippet(e, q) {
    var x = e.x || '', w = norm(q).split(/\s+/).filter(Boolean)[0];
    var at = w ? norm(x).indexOf(w) : -1;
    var start = at > 40 ? x.lastIndexOf(' ', at - 30) + 1 : 0;
    var s = x.slice(start, start + 110);
    return (start > 0 ? '…' : '') + s + (start + 110 < x.length ? '…' : '');
  }

  function render() {
    var q = input.value.trim();
    shown = search(q);
    label.textContent = q ? (shown.length ? shown.length + (shown.length === 1 ? ' result' : ' results') : '') : 'Popular';
    label.hidden = q && !shown.length;
    empty.hidden = !q || shown.length > 0;
    results.innerHTML = '';
    shown.forEach(function (e, i) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'search-hit'; b.setAttribute('role', 'option');
      var cat = document.createElement('span'); cat.className = 'search-cat'; cat.textContent = e.c;
      var t = document.createElement('b'); t.textContent = e.t;
      b.appendChild(cat); b.appendChild(t);
      if (e.x) { var sm = document.createElement('small'); sm.textContent = snippet(e, q); b.appendChild(sm); }
      b.addEventListener('click', function () { go(e); });
      b.addEventListener('mousemove', function () { setActive(i); });
      results.appendChild(b);
    });
    setActive(shown.length ? 0 : -1);
  }

  function setActive(i) {
    var hits = results.children;
    if (active >= 0 && hits[active]) hits[active].classList.remove('active');
    active = i;
    if (i >= 0 && hits[i]) { hits[i].classList.add('active'); hits[i].scrollIntoView({ block: 'nearest' }); }
  }

  function open() {
    box.hidden = false;
    document.documentElement.classList.add('search-open');
    render();
    setTimeout(function () { input.focus(); input.select(); }, 30);
  }
  function close() {
    box.hidden = true;
    document.documentElement.classList.remove('search-open');
    if (opener) opener.focus({ preventScroll: true });
  }

  function go(e) {
    close();
    if (e.h && /^(mailto|tel|sms):/.test(e.h)) { location.href = e.h; return; }
    if (e.b !== undefined) {
      var btn = document.querySelector('.wm-list button[data-id="' + e.b + '"]');
      if (btn) { btn.click(); flash(btn.closest('li')); }
      return;
    }
    var el = document.getElementById(e.h);
    if (!el) return;
    var navH = (document.querySelector('.nav') || {}).offsetHeight || 0;
    window.scrollTo({ top: el.getBoundingClientRect().top + window.pageYOffset - navH - 16, behavior: 'smooth' });
    flash(el);
  }
  function flash(el) {
    if (!el) return;
    el.classList.remove('search-flash'); void el.offsetWidth; el.classList.add('search-flash');
    setTimeout(function () { el.classList.remove('search-flash'); }, 2200);
  }

  if (opener) opener.addEventListener('click', open);
  box.querySelector('.search-close').addEventListener('click', close);
  box.addEventListener('click', function (ev) { if (ev.target === box) close(); });
  input.addEventListener('input', render);
  input.addEventListener('keydown', function (ev) {
    if (ev.key === 'ArrowDown') { ev.preventDefault(); setActive(Math.min(active + 1, shown.length - 1)); }
    else if (ev.key === 'ArrowUp') { ev.preventDefault(); setActive(Math.max(active - 1, 0)); }
    else if (ev.key === 'Enter') { ev.preventDefault(); if (shown[active]) go(shown[active]); }
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape' && !box.hidden) { close(); return; }
    var typing = /input|textarea|select/i.test((ev.target || {}).tagName || '');
    if (box.hidden && !typing && (ev.key === '/' || ((ev.metaKey || ev.ctrlKey) && ev.key.toLowerCase() === 'k'))) {
      ev.preventDefault(); open();
    }
  });
})();
