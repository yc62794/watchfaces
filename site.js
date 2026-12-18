// Language switch: English / 한국어, remembered on this device.
(function () {
  var b = document.querySelector('.lang');
  if (!b) return;
  b.addEventListener('click', function () {
    var l = document.documentElement.dataset.lang === 'ko' ? 'en' : 'ko';
    document.documentElement.dataset.lang = l;
    document.documentElement.lang = l;
    try { localStorage.setItem('yc-wf-lang', l); } catch (e) {}
  });
  document.documentElement.lang = document.documentElement.dataset.lang || 'en';
})();
