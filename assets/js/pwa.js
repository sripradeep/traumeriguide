// Offline support and the "save to home screen" tip.
(function () {
  var root = document.currentScript.src.replace(/assets\/js\/pwa\.js.*$/, '');

  if ('serviceWorker' in navigator && location.protocol !== 'file:') {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register(root + 'sw.js').then(function () {
        return navigator.serviceWorker.ready;
      }).then(function (reg) {
        // Save the photos already on screen (loaded before the worker was running).
        var urls = performance.getEntriesByType('resource')
          .filter(function (r) { return r.initiatorType === 'img' || r.initiatorType === 'css' || r.initiatorType === 'link'; })
          .map(function (r) { return r.name; });
        if (reg.active && urls.length) reg.active.postMessage({ save: urls });
      }).catch(function () {});
    });
  }

  var box = document.querySelector('.qc-save');
  if (!box) return;
  var standalone = window.matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  var dismissed = false;
  try { dismissed = localStorage.getItem('guide-save-tip') === 'hidden'; } catch (e) {}
  if (standalone || dismissed) return;

  var ua = navigator.userAgent;
  var ios = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var help = box.querySelector('.qc-save-help');
  help.querySelector(ios ? '.android' : '.ios').remove();
  box.hidden = false;

  var installEvent = null;
  window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); installEvent = e; });
  window.addEventListener('appinstalled', function () { box.hidden = true; });

  box.querySelector('.qc-save-btn').addEventListener('click', function () {
    if (installEvent) {
      installEvent.prompt();
      installEvent.userChoice.then(function (c) { if (c.outcome === 'accepted') box.hidden = true; });
      installEvent = null;
      return;
    }
    help.hidden = !help.hidden;
  });
  box.querySelector('.qc-save-close').addEventListener('click', function () {
    box.hidden = true;
    try { localStorage.setItem('guide-save-tip', 'hidden'); } catch (e) {}
  });
})();
