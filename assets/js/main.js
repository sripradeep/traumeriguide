// Traumeri guide — small UI helpers
document.addEventListener('DOMContentLoaded', function () {
  var nav = document.querySelector('.nav');
  function navHeight() { return nav ? nav.offsetHeight : 0; }

  // Smooth-scroll handled via CSS html{scroll-behavior:smooth}, this just
  // accounts for the sticky nav height when jumping to an anchor.
  document.querySelectorAll('a[href^="#"]').forEach(function (link) {
    link.addEventListener('click', function (e) {
      var id = link.getAttribute('href').slice(1);
      var target = document.getElementById(id);
      if (!target) return;
      e.preventDefault();
      var top = target.getBoundingClientRect().top + window.pageYOffset - navHeight() - 12;
      window.scrollTo({ top: top, behavior: 'smooth' });
    });
  });

  // Photo placeholders: if a real image fails (or is missing), the
  // graceful fallback icon already sits behind it — just hide the broken img.
  document.querySelectorAll('.ph img').forEach(function (img) {
    img.addEventListener('error', function () {
      img.style.display = 'none';
    });
  });

  // Copy buttons (WiFi password).
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var text = btn.getAttribute('data-copy');
      var done = function () {
        btn.textContent = 'Copied';
        btn.classList.add('done');
        setTimeout(function () { btn.textContent = 'Copy'; btn.classList.remove('done'); }, 1800);
      };
      var fallback = function () {
        var ta = document.createElement('textarea');
        ta.value = text; ta.setAttribute('readonly', '');
        ta.style.position = 'absolute'; ta.style.left = '-9999px';
        document.body.appendChild(ta); ta.select();
        try { if (document.execCommand('copy')) done(); } catch (err) {}
        document.body.removeChild(ta);
      };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, fallback);
      } else {
        fallback();
      }
    });
  });

  // Direct links to a card: the link button copies "guide URL#card-id" so a host
  // can text a guest straight to, say, the hot tub card.
  function jumpTo(id, smooth) {
    var el = id && document.getElementById(id);
    if (!el) return;
    var top = el.getBoundingClientRect().top + window.pageYOffset - navHeight() - 12;
    window.scrollTo({ top: top, behavior: smooth ? 'smooth' : 'auto' });
    el.classList.remove('search-flash'); void el.offsetWidth; el.classList.add('search-flash');
  }
  function copyText(text, ok) {
    var fallback = function () {
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', '');
      ta.style.position = 'absolute'; ta.style.left = '-9999px';
      document.body.appendChild(ta); ta.select();
      try { if (document.execCommand('copy')) ok(); } catch (err) {}
      document.body.removeChild(ta);
    };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(ok, fallback);
    else fallback();
  }
  document.querySelectorAll('[data-link]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var url = location.href.split('#')[0] + '#' + btn.getAttribute('data-link');
      copyText(url, function () {
        btn.classList.add('done');
        btn.setAttribute('data-tip', 'Link copied');
        setTimeout(function () { btn.classList.remove('done'); btn.removeAttribute('data-tip'); }, 1800);
      });
    });
  });
  // Opening a guide with #card-id: land just below the sticky header and highlight the card.
  if (location.hash.length > 1) {
    var hashId = decodeURIComponent(location.hash.slice(1));
    setTimeout(function () { jumpTo(hashId, false); }, 60);
    window.addEventListener('load', function () { jumpTo(hashId, false); });
  }
  window.addEventListener('hashchange', function () { jumpTo(decodeURIComponent(location.hash.slice(1)), true); });

  // Retractable header: slides away while scrolling down, comes back on any scroll up.
  if (nav) {
    var lastY = window.pageYOffset, ticking = false;
    var onScroll = function () {
      var y = window.pageYOffset, dy = y - lastY;
      if (document.documentElement.classList.contains('search-open')) { lastY = y; return; }
      if (y <= navHeight() + 40) nav.classList.remove('nav-hidden');      // near the top: always show
      else if (dy > 6) nav.classList.add('nav-hidden');                   // scrolling down
      else if (dy < -6) nav.classList.remove('nav-hidden');               // scrolling up
      if (Math.abs(dy) > 6) lastY = y;
      ticking = false;
    };
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; window.requestAnimationFrame(onScroll); }
    }, { passive: true });
    // Keyboard users tabbing into the header should always see it.
    nav.addEventListener('focusin', function () { nav.classList.remove('nav-hidden'); });
  }

  // Highlight the menu item for the section on screen, and keep it in view
  // in the swipeable phone menu.
  var links = Array.prototype.slice.call(document.querySelectorAll('.navlinks a[href^="#"]'));
  var sections = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
  if (!links.length) return;
  var current = null;
  function update() {
    var line = navHeight() + 80, idx = 0;
    sections.forEach(function (s, i) { if (s && s.getBoundingClientRect().top <= line) idx = i; });
    if (current === idx) return;
    current = idx;
    links.forEach(function (a, i) { a.classList.toggle('active', i === idx); });
    var bar = links[idx].parentNode, a = links[idx];
    if (bar.scrollWidth > bar.clientWidth) {
      bar.scrollTo({ left: a.offsetLeft - bar.clientWidth / 2 + a.offsetWidth / 2, behavior: 'smooth' });
    }
  }
  window.addEventListener('scroll', update, { passive: true });
  update();
});
