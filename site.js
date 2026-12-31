// Language switch: English / 한국어, remembered on this device.
(function () {
  var b = document.querySelector('.lang');
  if (!b) return;
  b.addEventListener('click', function () {
    var l = document.documentElement.dataset.lang === 'ko' ? 'en' : 'ko';
    document.documentElement.dataset.lang = l;
    document.documentElement.lang = l;
    document.title = document.querySelector('title').dataset[l];
    try { localStorage.setItem('yc-wf-lang', l); } catch (e) {}
  });
  document.documentElement.lang = document.documentElement.dataset.lang || 'en';
})();

// Count APK downloads in Google Analytics, which only counts common file types (like PDF) by itself.
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('a[href$=".apk"]');
  if (!a || typeof gtag !== 'function') return;
  gtag('event', 'file_download', { file_name: a.getAttribute('href').split('/').pop(), file_extension: 'apk', link_url: a.href, transport_type: 'beacon' });
});

// Top bar on phones: keep the current page's button in view.
(function () {
  var n = document.querySelector('.top nav'), a = n && n.querySelector('a.on');
  if (a) n.scrollLeft = a.offsetLeft - (n.clientWidth - a.offsetWidth) / 2;
})();

// The sun where the visitor is: worked out from the date and the time zone, like the Galaxy Watch face does (no location asked).
// The colours are the daylight ring's: night, sunrise, day, sunset.
var YC = (function () {
  var r = document.documentElement, zone = '';
  try { zone = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
  var PLACES = { 'Asia/Seoul': [37.6, 127], 'Asia/Tokyo': [35.7, 139.7], 'Asia/Shanghai': [31.2, 121.5], 'Asia/Hong_Kong': [22.3, 114.2], 'Asia/Taipei': [25, 121.5], 'Asia/Singapore': [1.4, 103.8],
    'Asia/Manila': [14.6, 121], 'Asia/Bangkok': [13.8, 100.5], 'Asia/Jakarta': [-6.2, 106.8], 'Asia/Kolkata': [22, 79], 'Asia/Calcutta': [22, 79], 'Asia/Dubai': [25.2, 55.3], 'Asia/Jerusalem': [31.8, 35.2],
    'Europe/London': [51.5, -.1], 'Europe/Dublin': [53.3, -6.3], 'Europe/Lisbon': [38.7, -9.1], 'Europe/Madrid': [40.4, -3.7], 'Europe/Paris': [48.9, 2.4], 'Europe/Amsterdam': [52.4, 4.9], 'Europe/Brussels': [50.8, 4.4],
    'Europe/Berlin': [51, 10], 'Europe/Zurich': [47.4, 8.5], 'Europe/Vienna': [48.2, 16.4], 'Europe/Prague': [50.1, 14.4], 'Europe/Rome': [41.9, 12.5], 'Europe/Copenhagen': [55.7, 12.6], 'Europe/Oslo': [59.9, 10.8],
    'Europe/Stockholm': [59.3, 18.1], 'Europe/Helsinki': [60.2, 24.9], 'Europe/Warsaw': [52.2, 21], 'Europe/Budapest': [47.5, 19], 'Europe/Athens': [38, 23.7], 'Europe/Istanbul': [41, 29], 'Europe/Kyiv': [50.5, 30.5], 'Europe/Moscow': [55.8, 37.6],
    'Africa/Johannesburg': [-26.2, 28], 'Africa/Cairo': [30, 31.2], 'Africa/Lagos': [6.5, 3.4], 'America/New_York': [40, -77], 'America/Detroit': [42.3, -83], 'America/Toronto': [43.7, -79.4], 'America/Chicago': [39, -91],
    'America/Denver': [39.7, -105], 'America/Phoenix': [33.4, -112], 'America/Los_Angeles': [37, -120], 'America/Vancouver': [49.3, -123.1], 'America/Anchorage': [61.2, -149.9], 'Pacific/Honolulu': [21.3, -157.9],
    'America/Mexico_City': [19.4, -99.1], 'America/Bogota': [4.7, -74.1], 'America/Sao_Paulo': [-23.6, -46.6], 'America/Argentina/Buenos_Aires': [-34.6, -58.4], 'America/Santiago': [-33.5, -70.7],
    'Australia/Sydney': [-33.9, 151.2], 'Australia/Melbourne': [-37.8, 145], 'Australia/Brisbane': [-27.5, 153], 'Australia/Perth': [-32, 115.9], 'Australia/Adelaide': [-34.9, 138.6], 'Pacific/Auckland': [-36.8, 174.8] };
  var COL = { night: ['#0f5cab', '#2f8fe6'], sunrise: ['#a870a8', '#ffaaff'], day: ['#a06c0c', '#c98a12'], sunset: ['#b0430c', '#ff5500'] };
  var api = { shift: 0, zone: zone, place: PLACES[zone] || null, now: function () { return new Date(Date.now() + api.shift); } };
  function sun(d) {                                     // [sunrise, sunset] in local hours
    var off = -d.getTimezoneOffset() / 60, p = PLACES[zone] || [35, off * 15], R = Math.PI / 180;
    var n = Math.round((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) - Date.UTC(d.getFullYear(), 0, 1)) / 864e5) + 1;
    var B = 2 * Math.PI * (n - 81) / 364, eot = (9.87 * Math.sin(2 * B) - 7.53 * Math.cos(B) - 1.5 * Math.sin(B)) / 60;
    var dec = Math.asin(.39795 * Math.cos(.98563 * R * (n - 173))), x = (Math.sin(-.833 * R) - Math.sin(p[0] * R) * Math.sin(dec)) / (Math.cos(p[0] * R) * Math.cos(dec));
    var half = Math.acos(Math.max(-1, Math.min(1, x))) / R / 15, noon = 12 + off - p[1] / 15 - eot;
    return [noon - half, noon + half];
  }
  api.update = function () {
    var d = api.now(), h = d.getHours() + d.getMinutes() / 60, s = sun(d); api.rise = s[0]; api.set = s[1];
    var ph = Math.abs(h - s[0]) <= .5 ? 'sunrise' : Math.abs(h - s[1]) <= .5 ? 'sunset' : h > s[0] && h < s[1] ? 'day' : 'night';
    if (ph === r.dataset.phase) return;
    r.dataset.phase = ph; r.dataset.dots = COL[ph][0]; r.style.setProperty('--trail', COL[ph][1]);
    dispatchEvent(new Event('yc-phase'));
  };
  api.update(); setInterval(api.update, 20000);
  return api;
})();

// The dot-matrix background. Without WebGL the page simply has none.
(function () {
  var bg = document.querySelector('.dots');
  if (!bg || !window.PaperShaders) return;
  var P = window.PaperShaders, c = P.getShaderColorFromString;
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  try {
    var m = new P.ShaderMount(bg.firstElementChild, P.ditheringFragmentShader, {
      u_colorBack: c('#00000000'), u_colorFront: c(document.documentElement.dataset.dots || '#a06c0c'), u_shape: P.DitheringShapes.warp, u_type: P.DitheringTypes['8x8'], u_pxSize: 8, u_scale: 1.1,
      u_fit: 0, u_rotation: 0, u_offsetX: 0, u_offsetY: 0, u_originX: .5, u_originY: .5, u_worldWidth: 0, u_worldHeight: 0
    }, { alpha: true }, still ? 0 : .35, 9000, 1);
    bg.classList.add('ready');
    var cur = c(document.documentElement.dataset.dots || '#a06c0c');
    addEventListener('yc-phase', function () {   // glide to the new colour
      var a = cur, b = c(document.documentElement.dataset.dots), t0 = performance.now();
      (function step(t) {
        var k = Math.max(0, Math.min(1, (t - t0) / 1200));
        cur = a.map(function (v, i) { return v + (b[i] - v) * k; });
        m.setUniforms({ u_colorFront: cur });
        if (k < 1) requestAnimationFrame(step);
      })(t0);
    });
  } catch (e) {}
})();

// Videos: play while they are on screen, unless the visitor pressed pause or asks for reduced motion.
document.querySelectorAll('.vid').forEach(function (box) {
  var v = box.querySelector('video'), b = box.querySelector('button'), seen = !window.IntersectionObserver;
  var want = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  function go() { if (want && seen) { var p = v.play(); if (p) p.catch(function () { if (v.paused && seen) { want = false; show(); } }); } else v.pause(); show(); }
  function show() { b.classList.toggle('off', !want); }
  b.addEventListener('click', function () { want = !want; go(); });
  b.hidden = false;
  if (!seen) new IntersectionObserver(function (x) { seen = x[x.length - 1].isIntersecting; go(); }).observe(v);
  go();
});

// How it's made: the screen follows the stage in the middle of the window.
(function () {
  var st = [].slice.call(document.querySelectorAll('.stage'));
  if (!st.length) return;
  document.documentElement.classList.add('js');
  var dial = document.querySelector('.dial'), scr = document.querySelectorAll('.scr'), now = 0, due = false;
  function run() {
    due = false;
    var small = innerWidth <= 820, mid = innerHeight * (small ? .72 : .53);
    var a = st[0].parentNode.getBoundingClientRect(), n = 0;
    st.forEach(function (s, i) { if (s.getBoundingClientRect().top <= mid) n = i; });
    var p = Math.max(0, Math.min(1, (mid - a.top) / a.height));
    dial.style.setProperty('--p', (p * 100).toFixed(1) + '%');
    if (n === now) return;
    st[now].classList.remove('on'); scr[now].classList.remove('on');
    st[n].classList.add('on'); scr[n].classList.add('on');
    dial.dataset.shape = st[n].dataset.shape; now = n;
  }
  function ask() { if (!due) { due = true; requestAnimationFrame(run); } }
  addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); run();
})();

// Pixel trail behind the page, following the pointer.
/* Pixel trail. MIT, from fancy (src/fancy/components/background/pixel-trail.tsx), Copyright (c) 2024 Daniel Petho
   Changed here: the grid lines up with the background dots, and fast moves are filled in so the trail has no holes. */
(function () {
  var root = document.querySelector('[data-pixel-trail]');
  if (!root) return;
  var size = +root.dataset.size || 16, fade = +root.dataset.fade || 500, cells = [], cols = 0, rows = 0, ox = 0, oy = 0, last = null;
  var grid = document.createElement('div'); grid.className = 'oc-trail__grid'; root.appendChild(grid);
  function build() {
    var w = root.clientWidth, h = root.clientHeight;
    ox = (w / 2) % size - size; oy = (h / 2) % size - size;
    grid.style.transform = 'translate(' + ox + 'px,' + oy + 'px)';
    var c = Math.ceil((w - ox) / size), n = Math.ceil((h - oy) / size);
    if (c === cols && n === rows) return;
    cols = c; rows = n; cells = []; grid.textContent = '';
    grid.style.gridTemplateColumns = 'repeat(' + cols + ', ' + size + 'px)'; grid.style.gridAutoRows = size + 'px';
    var frag = document.createDocumentFragment();
    for (var i = 0; i < cols * rows; i++) { var d = document.createElement('div'); d.className = 'oc-trail__px'; frag.appendChild(d); cells.push(d); }
    grid.appendChild(frag);
  }
  function light(px, py) {
    var x = Math.floor((px - ox) / size), y = Math.floor((py - oy) / size), el = x >= 0 && x < cols && cells[y * cols + x];
    if (!el) return;
    if (el._a) el._a.cancel();
    el._a = el.animate([{ opacity: 1 }, { opacity: 0 }], { duration: fade, easing: 'ease-in-out' });
  }
  function hit(e) {
    var x = e.clientX, y = e.clientY, from = last && e.timeStamp - last.t < 120 ? last : { x: x, y: y };
    var n = Math.max(1, Math.ceil(Math.max(Math.abs(x - from.x), Math.abs(y - from.y)) / size));
    for (var i = 1; i <= n; i++) light(from.x + (x - from.x) * i / n, from.y + (y - from.y) * i / n);
    last = { x: x, y: y, t: e.timeStamp };
  }
  build();
  if (window.ResizeObserver) new ResizeObserver(build).observe(root); else addEventListener('resize', build);
  document.body.addEventListener('pointermove', hit);
})();

// Face pages: the live clock. The middle is the face itself: Time 2, Round 2 and Dot Matrix are the faces' own drawing code, built
// for the web, and the Galaxy Watch one is drawn from its own layout file. The ring, sun, minute dot and comet are drawn
// round it here.
(function () {
  var cv = document.querySelector('.screen-live'); if (!cv) return;
  var face = cv.dataset.face, gw = face === 'gw', NW = gw ? 480 : face === 'r2' ? 260 : 200, NH = gw ? 480 : face === 'r2' ? 260 : 228, K = gw ? 2 : 5, dm = face === 'dm';
  var X0 = gw ? 29 : face === 'r2' ? 17 : dm ? 0 : 16, Y0 = face === 't2' ? 14 : X0, CW = NW - 2 * X0, CH = NH - 2 * Y0;    // the part of the face inside its ring
  var root = document.documentElement, still = matchMedia('(prefers-reduced-motion: reduce)').matches, g = cv.getContext('2d'), seen = true;
  cv.width = CW * K; cv.height = CH * K;

  // --- the look
  var LOOKS = ['dots', 'scan', 'bold', 'round'], picks = document.querySelectorAll('.looks button'), has = [].map.call(picks, function (b) { return b.dataset.look; });
  var look = has.indexOf(root.dataset.look) >= 0 ? root.dataset.look : face === 'dm' ? 'dots' : 'scan';
  function show() { picks.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.look === look); }); }
  picks.forEach(function (b) { b.addEventListener('click', function () {
    look = root.dataset.look = b.dataset.look; show(); draw();
    try { localStorage.setItem('yc-wf-look', look); } catch (e) {}
  }); });
  show();

  // --- the modes: which ring, and 12 or 24-hour digits. The daylight ring is a 24-hour dial and the battery ring a 12-hour one,
  // so picking a ring also picks the digits that go with it; the digits can still be changed after that. On Dot Matrix it is the
  // meter beside the time instead, which has nothing to do with the digits.
  var ring = 'day', h12 = false, modes = document.querySelectorAll('.modes button'), hkey = dm ? 'yc-wf-clock-dm' : 'yc-wf-clock', rkey = dm ? 'yc-wf-meter' : 'yc-wf-ring';
  if (dm) try { h12 = /h1[12]/.test(new Intl.DateTimeFormat(navigator.language, { hour: 'numeric' }).resolvedOptions().hourCycle); } catch (e) {}   // as the visitor's device has it
  try { if (localStorage.getItem(rkey) === 'batt') { ring = 'batt'; if (!dm) h12 = true; } var hs = localStorage.getItem(hkey); if (hs) h12 = hs === '12'; } catch (e) {}
  function showModes() { modes.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.ring ? b.dataset.ring === ring : (b.dataset.clock === '12') === h12); }); }
  modes.forEach(function (b) { b.addEventListener('click', function () {
    if (b.dataset.ring) { ring = b.dataset.ring; if (!dm) h12 = ring === 'batt'; } else h12 = b.dataset.clock === '12';
    showModes(); draw(); edge();
    try { localStorage.setItem(rkey, ring); localStorage.setItem(hkey, h12 ? '12' : '24'); } catch (e) {}
  }); });
  showModes();

  // --- what the watch would know
  var us = /^en-US/.test(navigator.language || '') && /^(America|Pacific)/.test(YC.zone), power = 82, shown = 82, batt = 82, wx = null, steps = 0, push = 0;
  try { steps = +sessionStorage.getItem('yc-steps') || 0; } catch (e) {}
  // battery: drains while you move, and charges again when you stop.
  // steps: how far the pointer and the page have moved. Heart rate: goes up while you move, and calms down again.
  function walk(px) { px = Math.min(400, px); steps += px / 10; push = Math.min(88, push + px / 90); power = Math.max(3, power - px / 600); rest = 0; }
  document.body.addEventListener('pointermove', function (e) { walk(Math.hypot(e.movementX || 0, e.movementY || 0)); });
  var sy = scrollY; addEventListener('scroll', function () { walk(Math.abs(scrollY - sy)); sy = scrollY; }, { passive: true });
  var rest = 0; setInterval(function () { push *= .94; if (++rest > 1) power = Math.min(100, power + 1); try { sessionStorage.setItem('yc-steps', Math.floor(steps)); } catch (e) {} }, 1000);
  function stepText(n) { n = Math.floor(n); return n < 1000 ? '' + n : n < 10000 ? Math.floor(n / 1000) + '.' + Math.floor(n % 1000 / 100) + 'K' : Math.min(99, Math.floor(n / 1000)) + 'K'; }
  // weather for the main city of the visitor's time zone (no location asked), from Open-Meteo like the watch; kept for 30 minutes
  (function () {
    var p = YC.place, old = null; if (window.YC_SAMPLE_WX) { wx = window.YC_SAMPLE_WX; return; } if (!p) return;
    try { old = JSON.parse(sessionStorage.getItem('yc-wx')); } catch (e) {}
    if (old && Date.now() - old.at < 18e5) { wx = old; return; }
    fetch('https://api.open-meteo.com/v1/forecast?latitude=' + p[0] + '&longitude=' + p[1] + '&current=temperature_2m,weather_code').then(function (r) { return r.json(); }).then(function (r) {
      wx = { t: r.current.temperature_2m, code: r.current.weather_code, at: Date.now() }; try { sessionStorage.setItem('yc-wx', JSON.stringify(wx)); } catch (e) {}
    }).catch(function () {});
  })();
  function sky(c, day) {   // [Pebble icon, words, Galaxy Watch condition]
    if (c <= 1) return [day ? 2 : 3, c ? 'Fair' : 'Clear', 1]; if (c === 2) return [day ? 4 : 5, 'P. cloudy', 14]; if (c === 3) return [6, 'Cloudy', 2];
    if (c === 45 || c === 48) return [7, 'Fog', 3]; if (c >= 51 && c <= 57) return [8, 'Drizzle', 12]; if (c >= 61 && c <= 67 || c >= 80 && c <= 82) return [8, 'Rain', 6];
    if (c >= 71 && c <= 77 || c === 85 || c === 86) return [9, 'Snow', 7]; if (c >= 95) return [10, 'Storm', 9]; return [1, '', 0];
  }
  function two(n) { return (n < 10 ? '0' : '') + n; }
  function state() {
    var d = YC.now(), h = d.getHours(), m = d.getMinutes(), hf = h + m / 60, s = { d: d, h: h, m: m };
    s.sky = { night: 0, sunrise: 1, day: 2, sunset: 3 }[root.dataset.phase]; s.day = hf >= YC.rise && hf < YC.set;
    s.moon = (((d - Date.UTC(2000, 0, 6, 18, 14)) / 864e5 / 29.530588) % 1 + 1) % 1;
    s.hh = two(h12 ? h % 12 || 12 : h); s.ampm = h12 ? (h < 12 ? 1 : 2) : 0; s.bpm = Math.round(62 + push + Math.sin(d / 7000) * 2);
    s.w = wx ? sky(wx.code, s.day) : [1, '', 0]; s.temp = wx ? Math.round(us ? wx.t * 1.8 + 32 : wx.t) : '';
    s.mon = d.toLocaleString('en-US', { month: 'short' }); s.wd = d.toLocaleString('en-US', { weekday: 'short' });
    s.ms = d.getSeconds() * 1000 + (still ? 0 : d.getMilliseconds());
    return s;
  }

  // The made-up calendar of the Pebble faces: something on now, something coming up, and something later, wherever you are in the day.
  var cal = face === 't2' || face === 'r2';
  function events(h) { var o = Math.floor(h); return [[o, o + 1.3], [o + 1.5, o + 2.5], [o + 4, o + 5.5]]; }

  // The digits slide up when they change, like on the watch. -> how far, 0..1000; old = what was there before.
  var was = '', old = '', from = -1e9, SLIDE = dm ? 560 : 500;
  function turn(s) {
    var key = s.hh + ' ' + two(s.m), now = performance.now();
    if (key !== was) { if (was && !still) { from = now; old = was; } was = key; }
    return now - from < SLIDE ? 1000 - Math.pow(1 - (now - from) / SLIDE, 2) * 1000 | 0 : 1000;
  }
  function sliding() { return performance.now() - from < SLIDE + 60; }

  var draw = function () {};
  if (gw) {
    Promise.all(window.YCGW.fonts.map(function (f) { var x = new FontFace(f, 'url(assets/live/' + f + '.woff2)'); return x.load().then(function (l) { document.fonts.add(l); }); })).then(function () {
      var X = function (f, size, c, t, x, y, w, h, al) {
        g.font = size + 'px ' + f; g.fillStyle = c; g.textAlign = 'left'; var m = g.measureText(t), a = m.fontBoundingBoxAscent, b = m.fontBoundingBoxDescent;
        g.fillText(t, al === 'CENTER' ? x + (w - m.width) / 2 : al === 'END' ? x + w - m.width : x, y + (h - a - b) / 2 + a);
      };
      // the big digits, while they change: each one that differs moves up and out of its row, and the new one follows
      var D = function (f, size, c, t, x, y, w, h, al) {
        var o = y > 200 ? old.slice(3) : old.slice(0, 2);        // minutes are the lower row
        if (slid >= 1000 || !/^yc_clock_(scan|dots|bold)$/.test(f) || o === t) return X(f, size, c, t, x, y, w, h, al);
        g.font = size + 'px ' + f; var cw = g.measureText('0').width, up = h * slid / 1000;
        g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip();
        for (var i = 0; i < 2; i++) { var dx = x + w / 2 + (i - 1) * cw;
          if (o[i] === t[i]) X(f, size, c, t[i], dx, y, cw, h, 'CENTER');
          else { X(f, size, c, o[i], dx, y - up, cw, h, 'CENTER'); X(f, size, c, t[i], dx, y + h - up, cw, h, 'CENTER'); } }
        g.restore();
      }, slid = 1000;
      draw = function () {
        var s = state(), L = look; slid = turn(s); g.setTransform(K, 0, 0, K, -X0 * K, -Y0 * K); g.clearRect(0, 0, 480, 480);
        window.YCGW(g, { H: s.hh, M: two(s.m), IS_24_HOUR_MODE: !h12, AMPM_STATE: s.h < 12 ? 0 : 1, BATTERY_PERCENT: batt, HEART_RATE: s.bpm,
          STEP_COUNT: Math.floor(steps), MONTH_S: s.mon, DAY: s.d.getDate(), DAY_OF_WEEK_S: s.wd, WEATHER_IS_AVAILABLE: !!wx, WEATHER_CONDITION: s.w[2],
          WEATHER_IS_DAY: s.day, WEATHER_TEMPERATURE: s.temp }, L, D);
      };
      start();
    }).catch(function () {});
  } else {
    var none = new Proxy({}, { get: function () { return function () { return 0; }; } });
    fetch('assets/live/' + face + '.wasm?v=5').then(function (r) { return r.arrayBuffer(); }).then(function (b) { return WebAssembly.instantiate(b, { wasi_snapshot_preview1: none }); }).then(function (r) {
      var x = r.instance.exports, off = document.createElement('canvas'), o, px, enc = new TextEncoder();
      off.width = NW; off.height = NH; o = off.getContext('2d'); px = o.createImageData(NW, NH); if (x._initialize) x._initialize();
      g.imageSmoothingEnabled = false;
      draw = function () {
        var s = state(), zone = YC.zone === 'Asia/Seoul' ? 'America/New_York' : 'Asia/Seoul', prog = turn(s);
        var z = new Intl.DateTimeFormat('en-GB', { timeZone: zone, hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).format(s.d).split(':');
        if (h12) z[0] = two(z[0] % 12 || 12);
        var nx = cal && ring === 'day' ? Math.floor(events(s.h)[1][0]) % 24 : -1;                                  // top row: the next event, at half past; the battery with the battery ring
        var m = new Uint8Array(x.memory.buffer), at = x.input();
        [s.hh, two(s.m), stepText(steps), '' + s.bpm, zone === 'Asia/Seoul' ? 'SEL' : 'NYC', z[0], z[1], '' + s.temp, s.w[1], s.mon, s.wd, '' + s.d.getDate(),
          [s.d.getMonth(), s.d.getDay(), s.d.getDate(), Math.floor(steps), wx ? Math.round(wx.t) : 0, us ? 1 : 0].join(' '), nx < 0 ? '' : two(h12 ? nx % 12 || 12 : nx) + ':30', nx + (root.dataset.lang === 'ko' ? ' 1' : ' 0'), old].forEach(function (t, i) { m.fill(0, at + i * 24, at + i * 24 + 24); m.set(enc.encode(t).subarray(0, 23), at + i * 24); });
        // (Time 2: its own sun and minute dot go to the bottom, where they are cut off; the top is cut less, a Korean event starts high up)
        x.draw(LOOKS.indexOf(look), face === 't2' ? 6 : s.h, face === 't2' ? 30 : s.m, s.ampm, batt, -1, s.sky, Math.round(s.moon * 65536), wx ? s.w[0] : 1, dm && ring === 'batt' ? -1 : Math.round(YC.rise * 60), Math.round(YC.set * 60), prog);
        var f = new Uint8Array(x.memory.buffer, x.frame(), NW * NH), p = px.data;
        for (var i = 0, k = 0; i < f.length; i++, k += 4) { var v = f[i]; p[k] = (v >> 4 & 3) * 85; p[k + 1] = (v >> 2 & 3) * 85; p[k + 2] = (v & 3) * 85; var x2 = i % NW, y2 = i / NW | 0, r2 = (x2 - 129.5) * (x2 - 129.5) + (y2 - 129.5) * (y2 - 129.5);
          p[k + 3] = v !== 192 && (face === 'r2' ? r2 < 12544 : x2 >= X0 && y2 >= Y0 && x2 < NW - X0 && y2 < NH - X0) ? 255 : 0; }
        o.putImageData(px, 0, 0); g.clearRect(0, 0, cv.width, cv.height); g.drawImage(off, X0, Y0, CW, CH, 0, 0, CW * K, CH * K);
      };
      start();
    }).catch(function () {});
  }
  // --- round the face
  var ec = document.querySelector('.live canvas.edge'), box = ec, e = ec.getContext('2d'), W = 0, H = 0, pts = [], len = [], N = 2880;
  var IN = gw ? { ring: 28, dot: 14, comet: 14, sun: 14 } : { ring: 26, dot: 26, comet: 41, sun: 26 }, round = gw || face === 'r2', Z = 1;    // Z: smaller on small screens
  // a clock angle (turns from the top) -> where a hand at that angle crosses the rounded track, "inset" px in from the edge
  function at(turn, inset) {
    inset *= Z; var w = W / 2 - inset, h = H / 2 - inset, R = round ? Math.min(W, H) / 2 : 66 * Z;
    var r = Math.min(w, h, Math.max(8, R - inset)), a = turn * 2 * Math.PI, dx = Math.sin(a), dy = -Math.cos(a);
    var k = Math.min(w / Math.max(1e-6, Math.abs(dx)), h / Math.max(1e-6, Math.abs(dy))), x = dx * k, y = dy * k, cx = w - r, cy = h - r;
    if (Math.abs(x) > cx && Math.abs(y) > cy) {
      var ox = Math.sign(x) * cx, oy = Math.sign(y) * cy, b = dx * ox + dy * oy, q = b * b - (ox * ox + oy * oy - r * r);
      k = b + Math.sqrt(Math.max(0, q)); x = dx * k; y = dy * k;
    }
    return [W / 2 + x, H / 2 + y];
  }
  function size() {
    W = box.clientWidth; H = box.clientHeight; Z = Math.max(.62, Math.min(1, Math.min(W, H) / 540)); var d = Math.min(2, devicePixelRatio || 1);
    ec.width = W * d; ec.height = H * d; e.setTransform(d, 0, 0, d, 0, 0); pts = []; len = [0];           // the comet's track, with the distance along it
    for (var i = 0; i <= N; i++) { pts.push(at(i / N, IN.comet)); if (i) len.push(len[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])); }
  }
  function span(t0, t1, col, inset) {                   // part of the ring, in turns from the top
    e.strokeStyle = col; e.beginPath();
    for (var n = Math.max(2, Math.ceil((t1 - t0) * 1440)), i = 0; i <= n; i++) { var p = at(t0 + (t1 - t0) * i / n, inset || IN.ring); e.lineTo(p[0], p[1]); }
    e.stroke();
  }
  function dial(h) { return ring === 'batt' ? h / 12 : (h - 12) / 24; }      // battery ring: 12 hours; daylight ring: 24, noon at the top
  function arc(h0, h1, col, inset) { span(dial(h0), dial(h1), col, inset); }
  function charge(v) {                                  // the faces' battery colours: green, to yellow at 30 %, to red at 10 %
    var G = gw ? [40, 225, 0] : [0, 255, 0], Y = gw ? [245, 200, 0] : [255, 255, 0], R = [255, 0, 0], a = v >= 30 ? G : Y, b = v >= 30 ? Y : R, t = v >= 70 ? 0 : v >= 30 ? (70 - v) / 40 : Math.min(1, (30 - v) / 20);
    return 'rgb(' + a.map(function (c, i) { c = c + (b[i] - c) * t; return gw ? Math.round(c) : Math.floor(c / 64) * 85; }) + ')';
  }
  function edge() {
    shown = still ? power : shown + (power - shown) * .08; batt = Math.round(shown);
    if (dm) return;                                     // no ring: its meter is part of the face
    var s = state(), m = s.m + s.ms / 6e4, h = s.h + m / 60, p, i;
    function minute() {                                   // on the ring, with a dark edge, on top of the sun (Pebble); outside the ring (Galaxy Watch)
      p = at(m / 60, IN.dot);
      if (!gw) { e.fillStyle = '#1a1a1c'; e.beginPath(); e.arc(p[0], p[1], 10 * Z, 0, 7); e.fill(); }
      e.fillStyle = '#fff'; e.beginPath(); e.arc(p[0], p[1], (gw ? 6 : 7) * Z, 0, 7); e.fill();
    }
    e.clearRect(0, 0, W, H); e.lineWidth = 6 * Z; e.lineJoin = 'round';
    if (ring === 'batt') {                               // the used part stays as a gray ring: the faces' Background ring option
      span(0, 1, gw ? 'rgba(255,255,255,.17)' : '#555'); span(0, shown / 100, charge(batt)); } else {
    arc(YC.set, YC.rise + 24, '#0055aa'); arc(YC.rise, YC.set, '#ffaa00'); arc(YC.rise - .5, YC.rise + .5, '#ffaaff'); arc(YC.set - .5, YC.set + .5, '#ff5500'); }
    if (cal) { e.lineWidth = 3.5 * Z; events(h).forEach(function (v) { arc(v[0], v[1] - .06, '#00ffff', 34); }); }        // (the watch leaves out what has passed; here the sun always sits on an event)
    // seconds comet: dots behind the hand, evenly spaced along the edge (three rows on the Galaxy Watch)
    var f = s.ms / 6e4 * N, k = Math.floor(f), L = len[k] + (len[Math.min(N, k + 1)] - len[k]) * (f - k), T = len[N], tail = Math.min(420, T * (round ? .2 : .16)), gap = (gw ? 7 : 8) * Z;
    for (i = gw ? -gap : 0; i < tail; i += gap) {          // (on the Galaxy Watch the middle row is one dot ahead)
      var q = (L - i + T) % T, lo = 0, hi = N; while (hi - lo > 1) { var md = lo + hi >> 1; if (len[md] <= q) lo = md; else hi = md; }
      var u = (q - len[lo]) / (len[hi] - len[lo] || 1), dx = pts[hi][0] - pts[lo][0], dy = pts[hi][1] - pts[lo][1], n = Math.hypot(dx, dy) || 1, x = pts[lo][0] + dx * u, y = pts[lo][1] + dy * u;
      e.fillStyle = 'rgba(255,255,255,' + ((gw ? .75 : 1) * (1 - Math.max(0, i) / tail)).toFixed(2) + ')'; e.beginPath();
      if (gw) { for (var c = -1; c < 2; c++) if (i >= 0 || !c) { e.moveTo(x - dy / n * c * 6 * Z + 2 * Z, y + dx / n * c * 6 * Z); e.arc(x - dy / n * c * 6 * Z, y + dx / n * c * 6 * Z, 2 * Z, 0, 7); } }
      else e.arc(x, y, (i ? 2.4 : 4) * Z, 0, 7);
      e.fill();
    }
    if (gw) minute();
    p = at(dial(h), IN.sun); e.fillStyle = '#1a1a1c'; e.beginPath(); e.arc(p[0], p[1], (gw ? 14 : 19) * Z, 0, 7); e.fill();
    if (s.day) {
      e.fillStyle = e.strokeStyle = gw ? '#ffaa00' : '#ffff00'; e.lineWidth = (gw ? 2 : 3) * Z; var z = (gw ? .78 : 1) * Z; e.beginPath(); e.arc(p[0], p[1], 8 * z, 0, 7); e.fill();
      for (i = 0; i < 8; i++) { var a = i * Math.PI / 4; e.beginPath(); e.moveTo(p[0] + 11.5 * z * Math.cos(a), p[1] + 11.5 * z * Math.sin(a)); e.lineTo(p[0] + 15.5 * z * Math.cos(a), p[1] + 15.5 * z * Math.sin(a)); e.stroke(); }
    } else for (var R = Math.round((gw ? 10 : 12) * Z), o = -R; o < R; o++) {       // the moon in its real phase, row by row
      var w = Math.sqrt(R * R - (o + .5) * (o + .5)), t = Math.cos(2 * Math.PI * s.moon) * w; e.fillStyle = '#555'; e.fillRect(p[0] - w, p[1] + o, 2 * w, 1.4); e.fillStyle = '#fff';
      if (s.moon < .5) e.fillRect(p[0] + t, p[1] + o, w - t, 1.4); else e.fillRect(p[0] - w, p[1] + o, w - t, 1.4);
    }
    if (!gw) minute();
  }
  if (window.ResizeObserver) new ResizeObserver(function () { size(); edge(); }).observe(box); else addEventListener('resize', size);
  size(); edge();
  function start() {
    draw(); cv.classList.add('ready');
    if (window.IntersectionObserver) new IntersectionObserver(function (x) { seen = x[0].isIntersecting; }).observe(box);
    var a = 0, b = 0;
    (function loop(t) {
      if (seen && t - a > (still ? 990 : 30)) { a = t; edge(); }
      if (seen && t - b > (dm || sliding() ? 40 : 100)) { b = t; draw(); }
      requestAnimationFrame(loop);
    })(0);
  }
})();

/* Install guide: the address typed in a box goes into the commands, and each command has a Copy button.
   Nothing typed here leaves the page. */
(function () {
  var boxes = document.querySelectorAll('[data-addr]'), ok = {};
  if (!boxes.length) return;
  // written only when it changes, so a screen reader doesn't repeat it at every key
  function say(el, en, ko, cls) {
    document.querySelector('[data-addr="' + el.dataset.msg + '"]').setAttribute('aria-invalid', cls === 'bad');
    if (el.said === en + cls) return;
    el.said = en + cls; el.className = 'fillmsg ' + (cls || ''); el.innerHTML = en ? '<span class="en">' + en + '</span><span class="ko" lang="ko">' + ko + '</span>' : '';
  }
  function valid(v) {
    var p = /^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3}):(\d{2,5})$/.exec(v);
    return !!p && p.slice(1, 5).every(function (n) { return +n < 256; }) && +p[5] < 65536;
  }
  function update() {
    var val = {};
    boxes.forEach(function (b) { val[b.dataset.addr] = b.value.replace(/\s/g, ''); });
    boxes.forEach(function (b) {
      var k = b.dataset.addr, v = val[k], msg = document.querySelector('[data-msg="' + k + '"]');
      ok[k] = valid(v);
      if (k === 'conn' && ok[k] && v === val.pair) { ok[k] = false; say(msg, 'This is the IP address and port from step 4. Use the one on the watch\'s main Wireless debugging screen: the number after the colon is different.', '4단계의 IP 주소 및 포트와 같습니다. 시계의 무선 디버깅 첫 화면에 나오는 것을 입력하세요. 콜론 뒤의 숫자가 다릅니다.', 'bad'); }
      else if (ok[k]) say(msg, 'Good. Now you can copy the command below.', '좋습니다. 이제 아래 명령을 복사할 수 있습니다.', 'good');
      else if (v) say(msg, 'Not complete yet. It should look like ' + b.placeholder + ', with the colon.', '아직 완성되지 않았습니다. ' + b.placeholder + '처럼 콜론(:)까지 입력하세요.', document.activeElement === b ? '' : 'bad');
      else say(msg, 'The box is still empty: the gray number in it is only an example. The Copy button works after you type your own.', '아직 빈칸입니다. 회색 숫자는 예시입니다. 내 숫자를 입력하면 복사 버튼을 누를 수 있습니다.');
      document.querySelectorAll('[data-fill="' + k + '"]').forEach(function (m) { m.textContent = ok[k] ? v : b.placeholder; });
    });
    document.querySelectorAll('.cmdrow').forEach(function (r) { var m = r.querySelector('[data-fill]'); r.querySelector('.copy').disabled = !!m && !ok[m.dataset.fill]; });
  }
  boxes.forEach(function (b) { b.closest('.fill').hidden = false; b.addEventListener('input', update); b.addEventListener('blur', update); });
  var heard = document.body.appendChild(document.createElement('div')); heard.className = 'sr'; heard.setAttribute('role', 'status');   // says "Copied" to screen readers
  document.querySelectorAll('.cmdrow').forEach(function (r) {
    var b = r.querySelector('.copy'), code = r.querySelector('code'), was = b.innerHTML, t;
    if (!navigator.clipboard) return;
    b.hidden = false;
    b.addEventListener('click', function () {
      navigator.clipboard.writeText(code.textContent).then(function () {
        b.innerHTML = '<span class="en">Copied</span><span class="ko" lang="ko">복사됨</span>';
        heard.textContent = document.documentElement.lang === 'ko' ? '복사됨' : 'Copied';
      }, function () { getSelection().selectAllChildren(code); });      // not allowed to copy: select it instead
      clearTimeout(t); t = setTimeout(function () { b.innerHTML = was; heard.textContent = ''; }, 1800);
    });
  });
  update();
})();

/* Side list: highlight the section being read, as on the portfolio */
(function () {
  var links = [].slice.call(document.querySelectorAll('.toc a')), bar = document.querySelector('.top'), wait = 0;
  if (!links.length) return;
  var secs = links.map(function (a) { return document.getElementById(a.hash.slice(1)); });
  function mark() {
    wait = 0;
    var line = bar.offsetHeight + 120, cur = 0;
    secs.forEach(function (s, i) { if (s.getBoundingClientRect().top <= line) cur = i; });
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) cur = secs.length - 1;
    links.forEach(function (a, i) { a.classList.toggle('on', i === cur); if (i === cur) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
  }
  function soon() { if (!wait) wait = requestAnimationFrame(mark); }
  addEventListener('scroll', soon, { passive: true }); addEventListener('resize', soon);
  mark();
})();

/* Links to a section: pictures and fonts that arrive late move the page, so aim again until it is still.
   Stops at once when the reader scrolls, taps, or types. */
(function () {
  var timer = 0;
  function stop() { clearInterval(timer); timer = 0; }
  function aim(fast) {      // fast: the page was opened at this section, so don't glide there
    var el = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    stop();
    if (!el) return;
    var last = -1, still = 0, from = Date.now();
    timer = setInterval(function () {
      var moving = Math.abs(scrollY - last) > 1, off = el.getBoundingClientRect().top - parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop);
      last = scrollY;
      if (Date.now() - from > 8000) return stop();
      if (moving && fast !== true) { still = 0; return; }
      if (Math.abs(off) > 2 && innerHeight + scrollY < document.documentElement.scrollHeight - 2) { el.scrollIntoView({ behavior: 'instant' }); last = scrollY; still = 0; return; }
      if (++still > 10 && document.readyState === 'complete') stop();
    }, 80);
  }
  ['wheel', 'touchstart', 'pointerdown', 'keydown'].forEach(function (e) { addEventListener(e, stop, { passive: true }); });
  document.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('a[href^="#"]'); if (a) setTimeout(aim, 0); });
  addEventListener('hashchange', aim);
  aim(true);
})();
