/* Conlee Fencing — concept site behaviour. No dependencies. */
(function () {
  'use strict';
  var d = document, w = window, root = d.documentElement;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var RM = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var store = function (k, v) { try { if (v === undefined) return sessionStorage.getItem(k); sessionStorage.setItem(k, v); } catch (e) { return null; } };

  /* ---------------------------------------------------------- brand + concept bar */
  var THEME = { iron: '#17191B', galv: '#1E2932', bronze: '#22211F' };
  function setBrand(b) {
    root.setAttribute('data-brand', b);
    $$('[data-brand-set]').forEach(function (x) { x.setAttribute('aria-pressed', String(x.getAttribute('data-brand-set') === b)); });
    var m = $('meta[name=theme-color]'); if (m) m.setAttribute('content', THEME[b]);
    try { localStorage.setItem('cf-brand', b); } catch (e) {}
    d.dispatchEvent(new CustomEvent('cf:brand', { detail: b }));
  }
  setBrand(root.getAttribute('data-brand') || 'iron');
  $$('[data-brand-set]').forEach(function (b) { b.addEventListener('click', function () { setBrand(b.getAttribute('data-brand-set')); }); });
  var dx = $('.demo-x');
  if (dx) dx.addEventListener('click', function () { root.classList.add('demo-off'); store('cf-demo', '0'); });

  /* ---------------------------------------------------------- header, mega menus */
  var hdr = $('.hdr'), mbar = $('.mbar'), hero = $('.hero, .phero');
  var onScroll = function () {
    var y = w.scrollY || 0;
    if (hdr) hdr.classList.toggle('is-stuck', y > 40);
    if (mbar) {
      var lim = hero ? hero.offsetTop + hero.offsetHeight - 200 : 400;
      var ftr = $('.ftr'), nearEnd = ftr && (ftr.getBoundingClientRect().top < w.innerHeight - 40);
      mbar.classList.toggle('is-on', y > lim && !nearEnd);
    }
  };
  w.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  var megaBtns = $$('.nav button.nav-a'), hoverT;
  function closeMegas(except) {
    megaBtns.forEach(function (b) {
      if (b === except) return;
      b.setAttribute('aria-expanded', 'false');
      var m = d.getElementById(b.getAttribute('aria-controls')); if (m) m.classList.remove('is-open');
    });
  }
  function openMega(b, on) {
    closeMegas(b);
    b.setAttribute('aria-expanded', String(on));
    var m = d.getElementById(b.getAttribute('aria-controls')); if (m) m.classList.toggle('is-open', on);
  }
  var fine = w.matchMedia && w.matchMedia('(hover: hover) and (pointer: fine)').matches;
  megaBtns.forEach(function (b) {
    var li = b.parentNode;
    b.addEventListener('click', function () { openMega(b, b.getAttribute('aria-expanded') !== 'true'); });
    if (fine) {
      li.addEventListener('mouseenter', function () { clearTimeout(hoverT); hoverT = setTimeout(function () { openMega(b, true); }, 90); });
      li.addEventListener('mouseleave', function () { clearTimeout(hoverT); hoverT = setTimeout(function () { openMega(b, false); }, 160); });
    }
    li.addEventListener('focusout', function (e) { if (!li.contains(e.relatedTarget)) openMega(b, false); });
  });
  d.addEventListener('click', function (e) { if (!e.target.closest('.nav')) closeMegas(); });
  d.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var open = megaBtns.filter(function (b) { return b.getAttribute('aria-expanded') === 'true'; })[0];
    if (open) { closeMegas(); open.focus(); }
  });

  /* ---------------------------------------------------------- drawer */
  var drawer = $('#drawer'), burger = $('.burger'), lastFocus;
  function focusables(el) { return $$('a[href],button:not([disabled]),summary,input,select,textarea', el).filter(function (x) { return x.offsetParent !== null; }); }
  function setDrawer(on) {
    if (!drawer) return;
    drawer.classList.toggle('is-open', on);
    drawer.setAttribute('aria-hidden', String(!on));
    burger.setAttribute('aria-expanded', String(on));
    d.body.classList.toggle('no-scroll', on);
    if (on) { lastFocus = d.activeElement; setTimeout(function () { var f = $('.drawer-x', drawer); if (f) f.focus(); }, 60); }
    else if (lastFocus) lastFocus.focus();
  }
  if (drawer && burger) {
    if ('inert' in drawer) drawer.inert = true;
    var setD = setDrawer;
    setDrawer = function (on) { if ('inert' in drawer) drawer.inert = !on; setD(on); };
    burger.addEventListener('click', function () { setDrawer(true); });
    $$('[data-close]', drawer).forEach(function (x) { x.addEventListener('click', function () { setDrawer(false); }); });
    drawer.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { setDrawer(false); return; }
      if (e.key !== 'Tab') return;
      var f = focusables($('.drawer-p', drawer)); if (!f.length) return;
      if (e.shiftKey && d.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && d.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    });
    w.addEventListener('resize', function () { if (w.innerWidth > 1100 && drawer.classList.contains('is-open')) setDrawer(false); });
  }

  /* ---------------------------------------------------------- hero reel */
  $$('[data-reel]').forEach(function (hero) {
    var slides = $$('.reel-s', hero), btns = $$('.reel-b', hero), cap = $('.reel-cap', hero), pp = $('.reel-pp', hero);
    if (!slides.length) return;
    var i = 0, t0 = 0, elapsed = 0, paused = RM, visible = true, raf;
    function load(n) {
      var im = $('img', slides[n]); if (!im || !im.dataset.src) return;
      if (im.dataset.srcset) im.srcset = im.dataset.srcset;
      im.src = im.dataset.src; im.removeAttribute('data-src'); im.removeAttribute('data-srcset');
    }
    function dur(n) { return (parseFloat(slides[n].dataset.dur) || 8) * 1000; }
    function show(n) {
      var prev = slides[i];
      i = (n + slides.length) % slides.length;
      load(i); load((i + 1) % slides.length);
      slides.forEach(function (s, k) {
        s.style.setProperty('--dur', (dur(k) / 1000 + 1.6) + 's');
        if (k === i) { s.classList.remove('is-run'); void s.offsetWidth; s.classList.add('is-on', 'is-run'); }
        else s.classList.remove('is-on');
      });
      if (prev && prev !== slides[i]) setTimeout(function () { if (!prev.classList.contains('is-on')) prev.classList.remove('is-run'); }, 1500);
      btns.forEach(function (b, k) { b.setAttribute('aria-current', String(k === i)); var bar = $('i', b); if (bar) bar.style.setProperty('--p', k < i ? 1 : 0); });
      if (cap) cap.innerHTML = '<strong>' + slides[i].dataset.title + '</strong>' + slides[i].dataset.cap;
      elapsed = 0; t0 = performance.now();
    }
    function tick(now) {
      if (!paused && visible && !d.hidden) {
        elapsed += now - t0;
        var p = Math.min(1, elapsed / dur(i));
        var bar = btns[i] && $('i', btns[i]); if (bar) bar.style.setProperty('--p', p.toFixed(4));
        if (p >= 1) show(i + 1);
      }
      t0 = now; raf = requestAnimationFrame(tick);
    }
    function setPaused(on) {
      paused = on; hero.classList.toggle('is-paused', on);
      if (pp) { pp.setAttribute('aria-pressed', String(on)); pp.setAttribute('aria-label', on ? 'Play photo reel' : 'Pause photo reel'); }
    }
    btns.forEach(function (b, k) { b.addEventListener('click', function () { show(k); }); });
    if (pp) pp.addEventListener('click', function () { setPaused(!paused); });
    if ('IntersectionObserver' in w) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; hero.classList.toggle('is-paused', paused || !visible); }).observe(hero);
    setPaused(paused); show(0); raf = requestAnimationFrame(function (n) { t0 = n; tick(n); });
  });

  /* ---------------------------------------------------------- reveal */
  var rv = $$('[data-rv]');
  if ('IntersectionObserver' in w && !RM) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
    rv.forEach(function (el) { io.observe(el); });
  } else rv.forEach(function (el) { el.classList.add('is-in'); });

  /* ---------------------------------------------------------- forms */
  function digits(v) { return (v || '').replace(/\D/g, ''); }
  function fieldOk(el) {
    var v = (el.value || '').trim();
    if (el.type === 'checkbox') return !el.required || el.checked;
    if (el.required && !v) return false;
    if (!v) return true;
    if (el.hasAttribute('data-phone')) { var n = digits(v); return n.length === 10 || (n.length === 11 && n[0] === '1'); }
    if (el.type === 'email') return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
    if (el.pattern) return new RegExp('^(?:' + el.pattern + ')$').test(v);
    return true;
  }
  function validate(scope) {
    var first = null;
    $$('input,select,textarea', scope).forEach(function (el) {
      if (el.type === 'radio' || el.type === 'hidden' || el.type === 'file' || el.closest('.hp') || el.disabled) return;
      if (el.offsetParent === null && !el.closest('.choice')) return;
      var f = el.closest('.field'), ok = fieldOk(el);
      if (f) f.classList.toggle('bad', !ok);
      el.setAttribute('aria-invalid', String(!ok));
      if (!ok && !first) first = el;
    });
    $$('fieldset[data-req]', scope).forEach(function (fs) {
      if (fs.offsetParent === null) return;
      var ok = !!$('input:checked', fs);
      fs.classList.toggle('bad', !ok);
      if (!ok && !first) first = $('input', fs);
    });
    if (first) { first.focus({ preventScroll: true }); first.scrollIntoView({ block: 'center', behavior: RM ? 'auto' : 'smooth' }); }
    return !first;
  }
  d.addEventListener('input', function (e) {
    var el = e.target, f = el.closest && el.closest('.field.bad');
    if (f && fieldOk(el)) { f.classList.remove('bad'); el.setAttribute('aria-invalid', 'false'); }
    var fs = el.closest && el.closest('fieldset.bad'); if (fs && el.checked) fs.classList.remove('bad');
    if (el.hasAttribute && el.hasAttribute('data-phone')) {
      var n = digits(el.value); if (n.length === 11 && n[0] === '1') n = n.slice(1);
      if (n.length === 10 && e.inputType !== 'deleteContentBackward') el.value = '(' + n.slice(0, 3) + ') ' + n.slice(3, 6) + '-' + n.slice(6);
    }
  });
  d.addEventListener('change', function (e) { var fs = e.target.closest && e.target.closest('fieldset.bad'); if (fs && e.target.checked) fs.classList.remove('bad'); });

  var DEMO = '<b>Request validated. Nothing was sent.</b>This is a concept site, so the form works but no inbox is connected. On the live site, an estimator would call within one business day to book your free on-site measure.';
  function send(form) {
    var fd = new FormData(form);
    return fetch(form.action, { method: 'POST', body: fd, headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json().catch(function () { return { ok: true, delivered: false, offline: true }; }); })
      .catch(function () { return { ok: true, delivered: false, offline: true }; });
  }
  $$('form[data-form]').forEach(function (form) {
    var t = $('input[name=_t]', form); if (t) t.value = String(Date.now());
    if (form.hasAttribute('data-wiz')) return;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = $('.form-msg', form), b = $('button[type=submit]', form);
      if (!validate(form)) { if (msg) { msg.className = 'form-msg err'; msg.innerHTML = '<b>Please check the highlighted fields.</b>'; } return; }
      if (b) { b.classList.add('is-busy'); b.disabled = true; }
      send(form).then(function (res) {
        if (b) { b.classList.remove('is-busy'); b.disabled = false; }
        if (!msg) return;
        if (res && res.ok === false) { msg.className = 'form-msg err'; msg.innerHTML = '<b>Something needs a second look.</b>' + (res.message || 'Please check the form and try again.'); return; }
        msg.className = 'form-msg info';
        msg.innerHTML = DEMO;
        if (form.hasAttribute('data-quick')) {
          var keep = {}; ['name', 'phone', 'zip', 'project'].forEach(function (k) { var el = form.elements[k]; if (el) keep[k] = el.value; });
          store('cf-quick', JSON.stringify(keep));
          var est = $('a[href*="estimate/"]', form.closest('section') || d) || $('a[href*="estimate/"]');
          if (est) msg.innerHTML += '<br><a class="link" style="margin-top:8px" href="' + est.getAttribute('href').split('?')[0] + '">Add project details to your request<svg class="ico" aria-hidden="true"><use href="#i-arrow"/></svg></a>';
        }
        msg.focus && msg.setAttribute('tabindex', '-1'); msg.focus();
      });
    });
  });

  /* ---------------------------------------------------------- ZIP check */
  $$('[data-zip]').forEach(function (zip) {
    var f = zip.closest('.field'), zo = f && $('.zipout', f);
    if (!zo) return;
    zip.addEventListener('input', function () {
      var v = zip.value.replace(/\D/g, '').slice(0, 5); if (zip.value !== v) zip.value = v;
      if (v.length < 5) { zo.className = 'zipout'; zo.innerHTML = ''; return; }
      var p = +v.slice(0, 3), ok = (p >= 750 && p <= 753) || (p >= 760 && p <= 762);
      zo.className = 'zipout ' + (ok ? 'ok' : 'no');
      zo.innerHTML = ok ? '<svg class="ico" aria-hidden="true"><use href="#i-check-c"/></svg><span>' + v + ' is in our service area. On-site estimates there are free.</span>'
        : '<svg class="ico" aria-hidden="true"><use href="#i-info"/></svg><span>' + v + ' is outside our usual area. Send a request anyway: we travel for larger and commercial projects.</span>';
    });
  });

  /* ---------------------------------------------------------- URL prefill (contact topic) */
  (function () {
    var t = new URLSearchParams(location.search).get('topic'), sel = t && $('form[data-form] select[name=topic]');
    if (sel && $('option[value="' + t + '"]', sel)) sel.value = t;
  })();

  /* ---------------------------------------------------------- fence renderer (designer, wizard preview) */
  var STAINS = { natural: ['Natural cedar', '#C8935F'], cedar: ['Cedar tone', '#B06A38'], redwood: ['Redwood', '#8A4530'], walnut: ['Dark walnut', '#5B3E2A'], driftwood: ['Driftwood gray', '#8F8A82'], black: ['Semi-solid black', '#2B2C2D'] };
  var COLORS = {
    wood: STAINS, modern: STAINS,
    metal: { black: ['Satin black', '#1F2224'], bronze: ['Bronze', '#4B3D30'], white: ['White', '#ECEAE4'] },
    vinyl: { white: ['White', '#F6F5F1'], tan: ['Tan', '#E1D3B8'], gray: ['Pebble gray', '#C7C6C0'] },
    chain: { galv: ['Galvanized', '#A3A9AD'], black: ['Black vinyl-coated', '#2A2D30'], green: ['Green vinyl-coated', '#2F4A3A'] }
  };
  var STYLES = {
    bob: ['wood', 'Board-on-board cedar'], sbs: ['wood', 'Side-by-side cedar'], shadow: ['wood', 'Shadowbox cedar'],
    horiz: ['modern', 'Horizontal cedar'], slat: ['modern', 'Horizontal slat (gapped)'], steelframe: ['modern', 'Steel-framed horizontal'],
    'orn-flat': ['metal', 'Ornamental, flat top'], 'orn-spear': ['metal', 'Ornamental, spear top'], puppy: ['metal', 'Ornamental, pool & pet'],
    vinyl: ['vinyl', 'Vinyl privacy'], 'vinyl-semi': ['vinyl', 'Vinyl, lattice top'], 'vinyl-picket': ['vinyl', 'Vinyl picket'],
    chain: ['chain', 'Chain link'], 'chain-slat': ['chain', 'Chain link with privacy slats']
  };
  var GATES = { none: 'No gate in this run', walk: '4 ft walk gate', double: '10 ft double drive gate' };
  function shade(hex, a) {
    var n = parseInt(hex.slice(1), 16), r = n >> 16, g = (n >> 8) & 255, b = n & 255;
    var f = function (c) { return Math.max(0, Math.min(255, Math.round(a < 0 ? c * (1 + a) : c + (255 - c) * a))); };
    return '#' + ((1 << 24) + (f(r) << 16) + (f(g) << 8) + f(b)).toString(16).slice(1);
  }
  function R(x, y, wd, h, fill, extra) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + Math.max(0, wd).toFixed(1) + '" height="' + Math.max(0, h).toFixed(1) + '" fill="' + fill + '"' + (extra || '') + '/>'; }
  function P(dd, fill, extra) { return '<path d="' + dd + '" fill="' + fill + '"' + (extra || '') + '/>'; }
  var uid = 0;

  function renderFence(o) {
    o = o || {};
    var st = STYLES[o.style] ? o.style : 'bob', fam = STYLES[st][0];
    var pal = COLORS[fam], ck = pal[o.color] ? o.color : Object.keys(pal)[0], C = pal[ck][1];
    var H = [4, 5, 6, 8].indexOf(+o.height) > -1 ? +o.height : 6;
    var gate = GATES[o.gate] ? o.gate : 'none';
    var woodV = fam === 'wood', cap = woodV && !!o.cap, kick = woodV && !!o.kick;
    var id = 'f' + (++uid);
    var FT = 34, G = 352, X0 = 92, RUN = 24, X1 = X0 + RUN * FT, top = G - H * FT;
    var D = shade(C, -0.32), Lt = shade(C, 0.12), M = shade(C, -0.14);
    var dark = fam === 'metal' || fam === 'chain' ? C : '#1F2224';
    var s = '';
    // scene
    s += '<defs><linearGradient id="' + id + 'sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9EEF0"/><stop offset="1" stop-color="#F7F4EE"/></linearGradient>'
      + '<pattern id="' + id + 'soil" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><line x1="0" y1="0" x2="0" y2="12" stroke="#B9AD96" stroke-width="1" opacity=".5"/></pattern>'
      + '<pattern id="' + id + 'mesh" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M0 3.5L3.5 0L7 3.5L3.5 7Z" fill="none" stroke="' + C + '" stroke-width=".8"/></pattern>'
      + '<clipPath id="' + id + 'c"><rect x="0" y="0" width="1000" height="' + G + '"/></clipPath></defs>';
    s += R(0, 0, 1000, G, 'url(#' + id + 'sky)') + R(0, G, 1000, 148, '#E8E1D3') + R(0, G, 1000, 148, 'url(#' + id + 'soil)');
    // layout: list of [kind, x0, x1]
    var segs = [], gw = gate === 'walk' ? 4 : gate === 'double' ? 10 : 0;
    var spacing = (fam === 'modern' || H === 8) ? 6 : 8;
    function fenceSpan(a, b) { var n = Math.max(1, Math.round((b - a) / spacing)), wd = (b - a) / n; for (var k = 0; k < n; k++) segs.push(['f', a + k * wd, a + (k + 1) * wd]); }
    if (gw) { var gl = gate === 'walk' ? 14 : 7; fenceSpan(0, gl); segs.push(['g', gl, gl + gw]); fenceSpan(gl + gw, RUN); }
    else fenceSpan(0, RUN);
    var posts = []; segs.forEach(function (g) { posts.push(g[1]); }); posts.push(RUN);
    var px = function (ft) { return X0 + ft * FT; };
    // footings (ghost, below grade)
    posts.forEach(function (p, k) {
      var x = px(p), isG = segs.some(function (g) { return g[0] === 'g' && (g[1] === p || g[2] === p); });
      var fw = isG ? 16 : 13, depth = (isG ? 4 : 3) * FT;
      s += P('M' + (x - fw) + ' ' + G + 'V' + (G + depth - 10) + 'Q' + (x - fw - 2) + ' ' + (G + depth) + ' ' + x + ' ' + (G + depth) + 'Q' + (x + fw + 2) + ' ' + (G + depth) + ' ' + (x + fw) + ' ' + (G + depth - 10) + 'V' + G + 'Z', '#D3CABB', ' stroke="#9C9282" stroke-width=".8" stroke-dasharray="3 3"');
      s += R(x - 3, G, 6, depth - 8, '#7D858A', ' opacity=".8"');
    });
    // infill per span
    function infill(a, b, isGate) {
      var x0 = px(a), x1 = px(b), out = '';
      if (isGate) { x0 += 4; x1 -= 4; }
      var t = top + (cap ? 15 : 0), bot = G - (fam === 'chain' || fam === 'metal' ? 0 : 2);
      if (fam === 'wood') {
        var pw = 5.5 / 12 * FT, x;
        if (st === 'sbs') { for (x = x0; x < x1 - .5; x += pw + .4) out += picket(x, Math.min(pw, x1 - x), t, bot, C, D, !cap); }
        else if (st === 'bob') {
          for (x = x0; x < x1 - .5; x += pw * 1.6) out += picket(x, Math.min(pw, x1 - x), t, bot, M, D, !cap);
          for (x = x0 + pw * 1.05; x < x1 - .5; x += pw * 1.6) out += picket(x, Math.min(pw, x1 - x), t, bot, C, D, !cap);
        } else {
          for (x = x0; x < x1 - .5; x += pw * 2) out += picket(x, Math.min(pw, x1 - x), t, bot, M, D, !cap);
          out += railsW(x0, x1, t, bot, shade(C, -0.42));
          for (x = x0 + pw; x < x1 - .5; x += pw * 2) out += picket(x, Math.min(pw, x1 - x), t, bot, C, D, !cap);
        }
        if (kick) out += R(x0, G - 0.46 * FT, x1 - x0, 0.46 * FT, '#7E6E55', ' stroke="#5E513E" stroke-width=".6"');
        if (cap) out += R(x0 - (isGate ? 0 : 3), top, x1 - x0 + (isGate ? 0 : 6), 5, D) + R(x0, top + 5, x1 - x0, 10, M, ' stroke="' + D + '" stroke-width=".6"');
      } else if (fam === 'modern') {
        var bh = (st === 'slat' ? 3.5 : 5.5) / 12 * FT, gap = st === 'slat' ? 0.75 / 12 * FT : 0.5, y;
        var fx0 = x0, fx1 = x1, ft = top, fb = G - 2;
        if (st === 'steelframe') { out += R(x0, top, x1 - x0, G - 2 - top, 'none', ' stroke="#1F2224" stroke-width="6"'); fx0 += 7; fx1 -= 7; ft += 7; fb -= 7; gap = 1.6; }
        for (y = ft; y + bh <= fb + .1; y += bh + gap) out += R(fx0, y, fx1 - fx0, bh, (Math.round((y - ft) / (bh + gap)) % 3 === 1) ? M : C, ' stroke="' + D + '" stroke-width=".5"');
        if (st !== 'steelframe' && !isGate) out += R((x0 + x1) / 2 - 2.5, top, 5, G - 2 - top, D, ' opacity=".55"');
      } else if (fam === 'metal') {
        var pk = 4.5 / 12 * FT, spear = st === 'orn-spear', rt = spear ? top + 0.33 * FT : top, xx;
        out += R(x0, rt, x1 - x0, 4, C) + R(x0, rt + 0.42 * FT, x1 - x0, 4, C) + R(x0, G - 0.5 * FT, x1 - x0, 4, C);
        for (xx = x0 + pk / 2; xx < x1 - 1; xx += pk) {
          out += R(xx - 1.1, spear ? top + 4 : rt, 2.2, G - 4 - (spear ? top + 4 : rt), C);
          if (spear) out += P('M' + (xx - 3) + ' ' + (top + 5) + 'L' + xx + ' ' + (top - 3) + 'L' + (xx + 3) + ' ' + (top + 5) + 'Z', C);
          if (st === 'puppy') out += R(xx + pk / 2 - 1, G - 1.25 * FT, 2, 1.25 * FT - 4, C);
        }
        if (st === 'puppy') out += R(x0, G - 1.3 * FT, x1 - x0, 3, C);
      } else if (fam === 'vinyl') {
        var ws = shade(C, -0.2), lat = st === 'vinyl-semi' ? FT : 0;
        if (st === 'vinyl-picket') {
          out += R(x0, top + 0.45 * FT, x1 - x0, 5, C, ' stroke="' + ws + '"') + R(x0, G - 0.75 * FT, x1 - x0, 5, C, ' stroke="' + ws + '"');
          for (var px2 = x0 + 3; px2 + 3 / 12 * FT < x1; px2 += 6 / 12 * FT) { var pw2 = 3 / 12 * FT; out += P('M' + px2 + ' ' + (top + 6) + 'L' + (px2 + pw2 / 2) + ' ' + top + 'L' + (px2 + pw2) + ' ' + (top + 6) + 'V' + (G - 4) + 'H' + px2 + 'Z', C, ' stroke="' + ws + '" stroke-width=".7"'); }
        } else {
          out += R(x0, top + lat, x1 - x0, G - 2 - top - lat, C, ' stroke="' + ws + '"');
          for (var vx = x0 + 6 / 12 * FT; vx < x1 - 2; vx += 6 / 12 * FT) out += '<line x1="' + vx.toFixed(1) + '" y1="' + (top + lat + 6) + '" x2="' + vx.toFixed(1) + '" y2="' + (G - 8) + '" stroke="' + ws + '" stroke-width=".6"/>';
          out += R(x0, top + lat, x1 - x0, 6, C, ' stroke="' + ws + '"') + R(x0, G - 8, x1 - x0, 6, C, ' stroke="' + ws + '"');
          if (lat) {
            var cid = id + 'l' + Math.round(x0), l = '';
            for (var lx = x0 - FT; lx < x1 + FT; lx += 9) l += '<path d="M' + lx + ' ' + (top + lat) + 'L' + (lx + lat) + ' ' + top + 'M' + lx + ' ' + top + 'L' + (lx + lat) + ' ' + (top + lat) + '" stroke="' + ws + '" stroke-width="1.6"/>';
            out += '<clipPath id="' + cid + '"><rect x="' + x0 + '" y="' + top + '" width="' + (x1 - x0) + '" height="' + lat + '"/></clipPath><g clip-path="url(#' + cid + ')">' + l + '</g>' + R(x0, top, x1 - x0, lat, 'none', ' stroke="' + ws + '"') + R(x0, top - 2, x1 - x0, 5, C, ' stroke="' + ws + '"');
          }
        }
      } else {
        out += R(x0, top + 3, x1 - x0, G - top - 5, 'url(#' + id + 'mesh)');
        if (st === 'chain-slat') for (var sx = x0 + 1; sx < x1 - 2; sx += 6) out += R(sx, top + 4, 4.4, G - top - 7, shade(C, C === '#A3A9AD' ? -0.45 : 0.08), ' opacity=".94"');
        if (!isGate) out += R(x0 - 4, top - 1, x1 - x0 + 8, 4, C);
        out += '<line x1="' + x0 + '" y1="' + (G - 3) + '" x2="' + x1 + '" y2="' + (G - 3) + '" stroke="' + C + '" stroke-width="1.2"/>';
      }
      return out;
    }
    function picket(x, wd, t, b, fill, stroke, dog) {
      if (dog) return P('M' + x.toFixed(1) + ' ' + (t + 3.5) + 'L' + (x + 2.6).toFixed(1) + ' ' + t + 'H' + (x + wd - 2.6).toFixed(1) + 'L' + (x + wd).toFixed(1) + ' ' + (t + 3.5) + 'V' + b + 'H' + x.toFixed(1) + 'Z', fill, ' stroke="' + stroke + '" stroke-width=".5"');
      return R(x, t, wd, b - t, fill, ' stroke="' + stroke + '" stroke-width=".5"');
    }
    function railsW(x0, x1, t, b, fill) { var o2 = '', n = H > 6 ? 4 : 3; for (var k = 0; k < n; k++) o2 += R(x0, t + 8 + k * ((b - t - 30) / (n - 1)), x1 - x0, 0.29 * FT, fill); return o2; }
    function gateHw(g) {
      var a = px(g[1]) + 4, b = px(g[2]) - 4, out = '', hc = '#1A1B1C';
      var leaves = gate === 'double' ? [[a, (a + b) / 2 - 2, 'L'], [(a + b) / 2 + 2, b, 'R']] : [[a, b, 'L']];
      leaves.forEach(function (lf) {
        var x0 = lf[0], x1 = lf[1], hx = lf[2] === 'L' ? x0 : x1, lx = lf[2] === 'L' ? x1 : x0;
        if (fam === 'metal' || fam === 'chain') {
          out += R(x0, top + (fam === 'chain' ? 1 : 0), x1 - x0, G - 6 - top, 'none', ' stroke="' + C + '" stroke-width="4"');
          if (fam === 'chain') out += '<line x1="' + x0 + '" y1="' + (G - 6) + '" x2="' + x1 + '" y2="' + (top + 2) + '" stroke="' + C + '" stroke-width="2.6"/>';
        }
        [0.18, 0.8].forEach(function (f) { var y = top + (G - top) * f; out += R(lf[2] === 'L' ? hx - 2 : hx - (fam === 'wood' || fam === 'modern' ? 30 : 8), y, fam === 'wood' || fam === 'modern' ? 32 : 10, 5, hc); });
        if (lf[2] === 'L' || gate === 'walk') out += R(lf[2] === 'L' ? lx - 12 : lx + 2, top + (G - top) * 0.42, 10, 12, hc) + R(lf[2] === 'L' ? lx - 9 : lx + 5, top + (G - top) * 0.42 + 12, 3, 20, hc);
      });
      if (gate === 'double') out += R((a + b) / 2 - 1.5, G - 0.9 * FT, 3, 0.9 * FT + 6, hc);
      return out;
    }
    segs.forEach(function (g) { s += infill(g[1], g[2], g[0] === 'g'); if (g[0] === 'g') s += gateHw(g); });
    // visible posts
    var postC = fam === 'vinyl' ? C : (fam === 'metal' || fam === 'chain') ? C : '#1F2224';
    posts.forEach(function (p, k) {
      var x = px(p), isG = segs.some(function (g) { return g[0] === 'g' && (g[1] === p || g[2] === p); }), end = k === 0 || k === posts.length - 1;
      if (fam === 'wood') {
        if (isG || end) { var ww = 0.5 * FT; s += R(x - ww / 2, top - (cap ? 0 : 6), ww, G - top + (cap ? 0 : 6), shade(C, -0.24), ' stroke="' + D + '" stroke-width=".6"') + (cap ? '' : R(x - ww / 2 - 2, top - 9, ww + 4, 4, D)); }
      } else if (fam === 'modern') {
        if (st !== 'steelframe' || isG || end) s += R(x - 3.5, top - 3, 7, G - top + 3, postC);
      } else if (fam === 'vinyl') {
        var vw = 5 / 12 * FT, ws2 = shade(C, -0.2);
        s += R(x - vw / 2, top - 4, vw, G - top + 4, C, ' stroke="' + ws2 + '"') + P('M' + (x - vw / 2 - 2) + ' ' + (top - 4) + 'L' + x + ' ' + (top - 12) + 'L' + (x + vw / 2 + 2) + ' ' + (top - 4) + 'Z', C, ' stroke="' + ws2 + '"');
      } else if (fam === 'metal') {
        var mw = isG ? 9 : 6.5; s += R(x - mw / 2, top - 4, mw, G - top + 4, C) + R(x - mw / 2 - 1.5, top - 8, mw + 3, 4.5, C);
      } else {
        var cw = isG || end ? 9 : 6.5; s += R(x - cw / 2, top - 6, cw, G - top + 6, C) + R(x - cw / 2 - 1, top - 9, cw + 2, 4, shade(C, -0.2));
      }
    });
    // grade line + dims
    s += '<line x1="40" y1="' + G + '" x2="985" y2="' + G + '" stroke="#3B3F42" stroke-width="1.6"/>';
    var mk = function (x, y) { return '<path d="M' + (x - 5) + ' ' + y + 'H' + (x + 5) + '" stroke="#B4622D" stroke-width="1.2"/>'; };
    s += '<g font-family="Plex Mono,ui-monospace,monospace" font-size="12" fill="#3B3F42" letter-spacing=".06em">'
      + '<line x1="54" y1="' + top + '" x2="54" y2="' + G + '" stroke="#B4622D" stroke-width="1.2"/>' + mk(54, top) + mk(54, G)
      + '<text x="44" y="' + ((top + G) / 2) + '" transform="rotate(-90 44 ' + ((top + G) / 2) + ')" text-anchor="middle" fill="#B4622D">' + H + '′-0″</text>'
      + '<text x="' + X0 + '" y="' + (G + 30 + 3 * FT) + '" opacity=".75">36″ BELLED FOOTINGS · ' + spacing + ' FT ON CENTER</text>'
      + '<text x="' + X1 + '" y="' + (G + 30 + 3 * FT) + '" text-anchor="end" opacity=".75">24 FT RUN · GOOD SIDE</text>'
      + '</g>';
    return '<svg viewBox="0 0 1000 ' + (G + 3 * FT + 44) + '" role="img" aria-label="Elevation drawing: ' + STYLES[st][1] + ', ' + H + ' feet, ' + pal[ck][0] + (gate !== 'none' ? ', ' + GATES[gate] : '') + '">' + s + '</svg>';
  }
  w.CFrender = renderFence;

  function designText(o) {
    var st = STYLES[o.style]; if (!st) return '';
    var pal = COLORS[st[0]], c = pal[o.color] || pal[Object.keys(pal)[0]];
    var bits = [st[1], (o.height || 6) + ' ft', c[0]];
    if (o.gate && o.gate !== 'none') bits.push(GATES[o.gate]);
    if (o.cap === '1' || o.cap === true) bits.push('cap & trim');
    if (o.kick === '1' || o.kick === true) bits.push('kickboard');
    return bits.join(', ');
  }

  /* ---------------------------------------------------------- designer */
  var NOTES = {
    bob: 'Board-on-board overlaps pickets so there are no gaps, even after cedar shrinks. It is the most-requested privacy fence in DFW and what most HOAs expect.',
    sbs: 'Side-by-side is the economical privacy option. Expect small gaps to open between pickets as cedar dries in its first summer.',
    shadow: 'Shadowbox looks the same from both sides and lets wind through, which makes it a good neighbor fence on open lots.',
    horiz: 'Long horizontal boards sag if posts are too far apart, so we set posts 6 ft on center and add a center stiffener in every bay.',
    slat: 'Gapped slats give a lighter, more architectural look with partial privacy. Gaps are held consistent with spacer blocks.',
    steelframe: 'Welded steel frames hold horizontal boards flat and square for the life of the fence. Our most durable modern option.',
    'orn-flat': 'Galvanized, powder-coated steel with a flat top rail: the clean, safe choice for front yards and pools.',
    'orn-spear': 'Spear tops add a classic estate look and deter climbing. Not recommended where children play against the fence.',
    puppy: 'Extra pickets between the bottom rails close gaps to keep small pets in. Pool configurations meet the 4-inch sphere rule.',
    vinyl: 'Vinyl privacy never needs stain. Lighter colors are best on west-facing runs where Texas sun heats the panels.',
    'vinyl-semi': 'A solid lower panel with a lattice top: privacy at eye level with a softer look from the street.',
    'vinyl-picket': 'Classic picket in maintenance-free vinyl, usually 3 to 4 ft for front yards.',
    chain: 'Fabric tensioned tight between galvanized terminal posts with a top rail and a bottom tension wire.',
    'chain-slat': 'Privacy slats woven into chain link add screening for side yards, equipment and dog runs.'
  };
  function specFor(o) {
    var st = STYLES[o.style] || STYLES.bob, fam = st[0], H = +o.height || 6;
    var sp = (fam === 'modern' || H === 8) ? '6 ft' : '8 ft';
    var rows = [['Posts', fam === 'vinyl' ? '5×5 vinyl over 2-3/8″ galvanized steel' : fam === 'metal' ? '2″ square steel, galvanized and powder-coated' : '2-3/8″ OD galvanized steel, schedule 40'], ['Spacing', fam === 'metal' || fam === 'vinyl' ? '6 ft or 8 ft panels' : sp + ' on center'], ['Footings', '36″ deep, 10″ diameter, belled and crowned']];
    if (fam === 'wood') rows.push(['Pickets', '5/8″ × 5-1/2″ western red cedar'], ['Rails', (H > 6 ? 'Four' : 'Three') + ' 2×4 cedar rails, bracketed to the posts']);
    if (fam === 'modern') rows.push(['Boards', o.style === 'slat' ? '1×4 cedar with 3/4″ spacers' : '1×6 cedar, tight-fit'], ['Stiffener', 'Center trim board in every bay']);
    if (fam === 'chain') rows.push(['Fabric', '9-gauge, 2″ mesh'], ['Top rail', '1-5/8″ with bottom tension wire']);
    if (fam === 'vinyl') rows.push(['Panels', 'Virgin vinyl, UV-stabilized']);
    if (fam === 'metal') rows.push(['Pickets', '5/8″ square at 3-7/8″ spacing']);
    rows.push(['Fasteners', fam === 'wood' || fam === 'modern' ? 'Ring-shank galvanized or stainless' : 'Stainless, tamper-resistant']);
    return rows;
  }
  $$('[data-viz]').forEach(function (form) {
    var stage = $('[data-viz-svg]', form), go = $('[data-viz-go]', form), note = $('[data-viz-note]', form), spec = $('[data-viz-spec]', form);
    var base = go ? go.getAttribute('href').split('?')[0] : '';
    function val(n) { var el = form.elements[n]; if (!el) return ''; if (el.type === 'checkbox') return el.checked ? '1' : ''; return el.value; }
    function fam() { return val('fam') || 'wood'; }
    function sync(changed) {
      var f = fam();
      $$('[data-fam]', form).forEach(function (el) {
        var on = el.getAttribute('data-fam').split(' ').indexOf(f) > -1;
        el.hidden = !on;
        var inp = $('input', el); if (inp) inp.disabled = !on;
      });
      ['style', 'color'].forEach(function (n) {
        var checked = $('input[name=' + n + ']:checked:not(:disabled)', form);
        if (!checked) { var first = $('input[name=' + n + ']:not(:disabled)', form); if (first) first.checked = true; }
      });
      var wood = f === 'wood';
      ['cap', 'kick'].forEach(function (n) { var el = form.elements[n]; if (el) { el.disabled = !wood; if (!wood) el.checked = false; } });
      var o = { style: val('style'), color: val('color'), height: val('height'), gate: val('gate'), cap: val('cap'), kick: val('kick') };
      stage.innerHTML = renderFence(o);
      var st = STYLES[o.style], pal = COLORS[st[0]];
      var out = { style: st[1], height: o.height + ' ft', color: (pal[o.color] || pal[Object.keys(pal)[0]])[0], gate: GATES[o.gate] };
      $$('[data-o]', form).forEach(function (el) { el.textContent = out[el.getAttribute('data-o')] || ''; });
      if (note) note.textContent = NOTES[o.style] || '';
      if (spec) spec.innerHTML = specFor(o).map(function (r) { return '<div><dt>' + r[0] + '</dt><dd>' + r[1] + '</dd></div>'; }).join('');
      if (go) {
        var q = ['style', 'color', 'height', 'gate', 'cap', 'kick'].filter(function (k) { return o[k]; }).map(function (k) { return k + '=' + encodeURIComponent(o[k]); }).join('&');
        go.setAttribute('href', base + '?' + q);
      }
      if (w.history && history.replaceState && changed) history.replaceState(null, '', location.pathname + '?' + ['fam=' + f].concat(['style', 'color', 'height', 'gate', 'cap', 'kick'].filter(function (k) { return o[k]; }).map(function (k) { return k + '=' + o[k]; })).join('&'));
    }
    // restore from URL
    var qs = new URLSearchParams(location.search);
    if (qs.get('style') && STYLES[qs.get('style')]) {
      var fm = STYLES[qs.get('style')][0], fi = $('input[name=fam][value="' + fm + '"]', form); if (fi) fi.checked = true;
      sync(false);
      ['style', 'color', 'height', 'gate'].forEach(function (k) { var v = qs.get(k); if (!v) return; var el = $('input[name=' + k + '][value="' + v + '"]:not(:disabled)', form); if (el) el.checked = true; });
      ['cap', 'kick'].forEach(function (k) { var el = form.elements[k]; if (el && !el.disabled) el.checked = qs.get(k) === '1'; });
    }
    form.addEventListener('change', function (e) {
      if (e.target.name === 'fam') { var c = $('input[name=color]:checked', form); if (c) c.checked = false; var s2 = $('input[name=style]:checked', form); if (s2) s2.checked = false; }
      sync(true);
    });
    form.addEventListener('submit', function (e) { e.preventDefault(); });
    var rs = $('[data-viz-reset]', form);
    if (rs) rs.addEventListener('click', function () { form.reset(); sync(true); });
    sync(false);
  });

  /* ---------------------------------------------------------- estimate wizard */
  $$('form[data-wiz]').forEach(function (form) {
    var panes = $$('.wiz-pane[data-step]', form).filter(function (p) { return p.getAttribute('data-step') !== 'done'; });
    var done = $('.wiz-pane[data-step=done]', form), lis = $$('.wiz-steps li', form), cnt = $('[data-count]', form);
    var cur = 0, bBack = $('[data-back]', form), bNext = $('[data-next]', form), bSub = $('.wiz-nav button[type=submit]', form);
    function go(n, focus) {
      cur = Math.max(0, Math.min(panes.length - 1, n));
      panes.forEach(function (p, k) { p.classList.toggle('on', k === cur); });
      if (bBack) bBack.style.visibility = cur === 0 ? 'hidden' : 'visible';
      if (bNext) bNext.hidden = cur === panes.length - 1;
      if (bSub) bSub.hidden = cur !== panes.length - 1;
      lis.forEach(function (li, k) { li.classList.toggle('on', k === cur); li.classList.toggle('done', k < cur); if (k === cur) li.setAttribute('aria-current', 'step'); else li.removeAttribute('aria-current'); });
      if (cnt) cnt.textContent = 'Step ' + (cur + 1) + ' of ' + panes.length;
      if (focus) { var h = $('h2', panes[cur]); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); } var top = form.getBoundingClientRect().top + w.scrollY - 110; if (w.scrollY > top) w.scrollTo({ top: top, behavior: RM ? 'auto' : 'smooth' }); }
    }
    if (bNext) bNext.addEventListener('click', function () { if (validate(panes[cur])) go(cur + 1, true); });
    if (bBack) bBack.addEventListener('click', function () { go(cur - 1, true); });
    var comNote = $('.com-note', form);
    form.addEventListener('change', function (e) {
      if (e.target.name === 'visit_day') { var wins = $('[data-wins]', form); if (wins) wins.hidden = e.target.value === 'call'; }
      if (comNote && (e.target.name === 'project' || e.target.name === 'property')) {
        var pj = $('input[name=project]:checked', form), pr = $('input[name=property]:checked', form);
        comNote.hidden = !((pj && pj.value === 'Commercial project') || (pr && pr.value === 'Business'));
      }
    });
    // summary
    function label(el) {
      if (el.dataset.l) return el.dataset.l;
      var c = el.closest('.choice'); var b = c && $('b', c);
      return b ? b.textContent.trim() : el.value;
    }
    function summary() {
      $$('[data-sum]', form).forEach(function (dd) {
        var names = dd.getAttribute('data-sum').split(' '), parts = [];
        names.forEach(function (n) {
          $$('[name="' + n + '"]', form).forEach(function (el) {
            if (el.type === 'radio' || el.type === 'checkbox') { if (el.checked && !el.disabled) parts.push(label(el)); }
            else if (el.tagName === 'SELECT') { if (el.value) parts.push(el.options[el.selectedIndex].text); }
            else if (el.type !== 'file' && el.value.trim()) parts.push(el.value.trim());
          });
        });
        dd.textContent = parts.length ? parts.join(', ') : dd.getAttribute('data-empty') || 'Not chosen yet';
        dd.classList.toggle('empty', !parts.length);
      });
    }
    form.addEventListener('input', summary); form.addEventListener('change', summary);
    // days
    var days = $('[data-days]', form);
    if (days) {
      var dt = new Date(), html = '', n = 0, DN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], MN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
      dt.setDate(dt.getDate() + 1);
      while (n < 10) {
        var wd = dt.getDay();
        if (wd !== 0) {
          var iso = dt.getFullYear() + '-' + String(dt.getMonth() + 1).padStart(2, '0') + '-' + String(dt.getDate()).padStart(2, '0');
          var lbl = DN[wd] + ', ' + MN[dt.getMonth()] + ' ' + dt.getDate();
          html += '<label class="choice day"><input type="radio" name="visit_day" value="' + iso + '" data-l="' + lbl + '"><span><small>' + DN[wd] + '</small><b>' + dt.getDate() + '</b><small>' + MN[dt.getMonth()] + '</small></span></label>';
          n++;
        }
        dt.setDate(dt.getDate() + 1);
      }
      days.innerHTML = html;
    }
    // files
    $$('.drop', form).forEach(function (dr) {
      var inp = $('input[type=file]', dr), list = dr.parentNode.querySelector('.drop-list'), err = dr.parentNode.querySelector('.err');
      ['dragenter', 'dragover'].forEach(function (ev) { dr.addEventListener(ev, function () { dr.classList.add('is-over'); }); });
      ['dragleave', 'drop'].forEach(function (ev) { dr.addEventListener(ev, function () { dr.classList.remove('is-over'); }); });
      inp.addEventListener('change', function () {
        var files = Array.prototype.slice.call(inp.files || []), bad = '';
        if (files.length > 8) bad = 'Please choose up to 8 photos.';
        files.forEach(function (f) { if (f.size > 10 * 1024 * 1024) bad = f.name + ' is over 10 MB.'; });
        var f2 = dr.closest('.field'); if (f2) f2.classList.toggle('bad', !!bad); if (err && bad) err.textContent = bad;
        if (bad) { inp.value = ''; files = []; }
        if (list) list.innerHTML = files.map(function (f) { return '<li>' + f.name.replace(/[<>&"]/g, '') + ' · ' + Math.max(1, Math.round(f.size / 1024)) + ' KB</li>'; }).join('');
      });
    });
    // prefill: designer params and quick form
    var qs = new URLSearchParams(location.search), design = {};
    ['style', 'color', 'height', 'gate', 'cap', 'kick'].forEach(function (k) { if (qs.get(k)) design[k] = qs.get(k); });
    if (design.style && STYLES[design.style]) {
      var famMap = { wood: 'Wood privacy', modern: 'Horizontal / modern', metal: 'Ornamental steel', vinyl: 'Vinyl', chain: 'Chain link' };
      var m = $('input[name=material][value="' + famMap[STYLES[design.style][0]] + '"]', form); if (m) m.checked = true;
      var h = $('input[name=height][value="' + (design.height || 6) + ' ft"]', form); if (h) h.checked = true;
      var g = design.gate === 'walk' ? '1' : design.gate === 'double' ? '1' : '';
      if (g) { var gi = $('input[name=gates][value="' + g + '"]', form); if (gi) gi.checked = true; }
      if (design.gate === 'double') { var dg = form.elements.drive_gate; if (dg) dg.checked = true; }
      var hid = form.elements.design; if (hid) hid.value = designText(design);
      var pv = $('[data-design-preview]', form);
      if (pv) { pv.hidden = false; var sv = $('[data-design-svg]', pv); if (sv) sv.innerHTML = renderFence(design); var tx = $('[data-design-text]', pv); if (tx) tx.textContent = designText(design); }
      var pr = $('input[name=project][value="New fence"]', form); if (pr && !$('input[name=project]:checked', form)) pr.checked = true;
    }
    try {
      var qk = JSON.parse(store('cf-quick') || 'null');
      if (qk) {
        ['name', 'phone', 'zip'].forEach(function (k) { var el = form.elements[k]; if (el && qk[k] && !el.value) { el.value = qk[k]; if (k === 'zip') el.dispatchEvent(new Event('input', { bubbles: true })); } });
        var map = { 'New fence': 'New fence', 'Replace my fence': 'Replace a fence', 'Gate or gate opener': 'Gate or opener', 'Repair or storm damage': 'Repair or storm damage', 'Cedar staining': 'Staining', 'Pool fence': 'New fence', 'Commercial project': 'New fence' };
        var pj = $('input[name=project][value="' + (map[qk.project] || '') + '"]', form); if (pj && !$('input[name=project]:checked', form)) pj.checked = true;
      }
    } catch (e) {}
    var q2 = qs.get('project'); if (q2) { var pj2 = $('input[name=project][value="' + q2 + '"]', form); if (pj2) pj2.checked = true; }
    summary(); go(0, false);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (cur < panes.length - 1) { if (validate(panes[cur])) go(cur + 1, true); return; }
      if (!validate(panes[cur])) return;
      var b = $('button[type=submit]', form); if (b) { b.classList.add('is-busy'); b.disabled = true; }
      send(form).then(function (res) {
        if (b) { b.classList.remove('is-busy'); b.disabled = false; }
        if (res && res.ok === false) { var msg = $('.form-msg', panes[cur]); if (msg) { msg.className = 'form-msg err'; msg.innerHTML = '<b>Something needs a second look.</b>' + (res.message || 'Please check the form and try again.'); } return; }
        panes.forEach(function (p) { p.classList.remove('on'); });
        lis.forEach(function (li) { li.classList.add('done'); li.classList.remove('on'); });
        var nav = $('.wiz-steps', form); if (nav) nav.hidden = true;
        var wn = $('.wiz-nav', form); if (wn) wn.hidden = true;
        if (done) {
          var ref = $('[data-ref]', done); if (ref) ref.textContent = 'CF-' + String(new Date().getFullYear()).slice(2) + '-' + String(Math.floor(1000 + Math.random() * 9000));
          var nm = $('[data-first]', done), nv = (form.elements.name && form.elements.name.value.trim().split(' ')[0]) || ''; if (nm) nm.textContent = nv ? ', ' + nv : '';
          done.classList.add('on'); var h2 = $('h2', done); if (h2) { h2.setAttribute('tabindex', '-1'); h2.focus({ preventScroll: true }); }
          w.scrollTo({ top: form.getBoundingClientRect().top + w.scrollY - 120, behavior: RM ? 'auto' : 'smooth' });
        }
        store('cf-quick', '');
      });
    });
  });

  /* ---------------------------------------------------------- gallery + lightbox */
  $$('[data-gal]').forEach(function (wrap) {
    var chips = $$('[data-f]', wrap), items = $$('.gi', wrap), empty = $('.gal-empty', wrap), lb = $('dialog.lb'), cur = 0;
    var cnt = $('[data-gal-count]', wrap);
    function apply(f) {
      var n = 0;
      chips.forEach(function (c) { c.setAttribute('aria-pressed', String(c.getAttribute('data-f') === f)); });
      items.forEach(function (it) { var on = f === 'all' || (' ' + it.getAttribute('data-cat') + ' ').indexOf(' ' + f + ' ') > -1; it.hidden = !on; if (on) n++; });
      if (empty) empty.style.display = n ? 'none' : 'block';
      if (cnt) cnt.textContent = n + (n === 1 ? ' project' : ' projects');
    }
    chips.forEach(function (c) { c.addEventListener('click', function () { apply(c.getAttribute('data-f')); }); });
    apply((new URLSearchParams(location.search)).get('f') || 'all');
    if (!lb || !lb.showModal) return;
    var lbImg = $('.lb-img', lb), lbB = $('.lb-body', lb);
    function vis() { return items.filter(function (it) { return !it.hidden; }); }
    function open(it) {
      var v = vis(); cur = v.indexOf(it);
      var im = $('img', it).cloneNode(); im.removeAttribute('loading'); im.sizes = '(max-width:860px) 94vw, 62vw'; im.alt = it.getAttribute('data-alt') || '';
      lbImg.innerHTML = ''; lbImg.appendChild(im);
      var tpl = $('template', it); lbB.innerHTML = tpl ? tpl.innerHTML : '';
      $('[data-lb-n]', lb).textContent = (cur + 1) + ' / ' + v.length;
      if (!lb.open) lb.showModal();
    }
    items.forEach(function (it) { it.addEventListener('click', function () { open(it); }); });
    $('.lb-x', lb).addEventListener('click', function () { lb.close(); });
    $('[data-lb-prev]', lb).addEventListener('click', function () { var v = vis(); open(v[(cur - 1 + v.length) % v.length]); });
    $('[data-lb-next]', lb).addEventListener('click', function () { var v = vis(); open(v[(cur + 1) % v.length]); });
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
    lb.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') $('[data-lb-prev]', lb).click(); if (e.key === 'ArrowRight') $('[data-lb-next]', lb).click(); });
    lb.addEventListener('close', function () { var v = vis(); if (v[cur]) v[cur].focus(); });
  });

  /* ---------------------------------------------------------- before / after */
  $$('[data-ba]').forEach(function (ba) {
    var r = $('input[type=range]', ba);
    var set = function () { ba.style.setProperty('--pos', r.value + '%'); r.setAttribute('aria-valuetext', r.value + '% before'); };
    r.addEventListener('input', set); set();
  });

  /* ---------------------------------------------------------- financing */
  $$('[data-calc]').forEach(function (c) {
    var amt = $('input[name=amount]', c), ao = $('[data-amt]', c);
    var fmt = function (n, dec) { return '$' + n.toLocaleString('en-US', { minimumFractionDigits: dec || 0, maximumFractionDigits: dec || 0 }); };
    function calc() {
      var A = +amt.value, p = $('input[name=plan]:checked', c), apr = +p.getAttribute('data-apr'), n = +p.getAttribute('data-term'), sac = p.hasAttribute('data-sac');
      var pay = apr === 0 ? A / n : A * (apr / 1200) / (1 - Math.pow(1 + apr / 1200, -n));
      ao.textContent = fmt(A);
      amt.setAttribute('aria-valuetext', fmt(A));
      var set = function (k, v) { var el = $('[data-' + k + ']', c); if (el) el.textContent = v; };
      set('pay', fmt(Math.ceil(pay)));
      set('term', n + ' months');
      set('apr', apr === 0 ? (sac ? '0% if paid in full in 12 months' : '0%') : apr.toFixed(2) + '% APR');
      set('total', fmt(pay * n, 0));
      set('plan-note', sac ? 'Same-as-cash: interest is deferred, not waived. Pay the full balance within 12 months to avoid it.' : 'Fixed rate and fixed payment. No prepayment penalty.');
    }
    c.addEventListener('input', calc); c.addEventListener('change', calc); calc();
  });

  /* ---------------------------------------------------------- reviews filter */
  $$('[data-rvf]').forEach(function (wrap) {
    var chips = $$('[data-f]', wrap), items = $$('.rv', wrap);
    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        var f = c.getAttribute('data-f');
        chips.forEach(function (x) { x.setAttribute('aria-pressed', String(x === c)); });
        items.forEach(function (it) { it.hidden = !(f === 'all' || it.getAttribute('data-t') === f); });
      });
    });
  });

  /* ---------------------------------------------------------- tabs */
  $$('.tabs').forEach(function (t) {
    var tabs = $$('[role=tab]', t);
    function sel(tab, focus) {
      tabs.forEach(function (x) {
        var on = x === tab; x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1;
        var p = d.getElementById(x.getAttribute('aria-controls')); if (p) p.hidden = !on;
      });
      if (focus) tab.focus();
    }
    tabs.forEach(function (x, k) {
      x.addEventListener('click', function () { sel(x); });
      x.addEventListener('keydown', function (e) {
        var n = e.key === 'ArrowRight' ? k + 1 : e.key === 'ArrowLeft' ? k - 1 : e.key === 'Home' ? 0 : e.key === 'End' ? tabs.length - 1 : null;
        if (n === null) return; e.preventDefault(); sel(tabs[(n + tabs.length) % tabs.length], true);
      });
    });
  });

  /* ---------------------------------------------------------- toc scrollspy */
  var toc = $$('.toc a[href^="#"]');
  if (toc.length && 'IntersectionObserver' in w) {
    var heads = toc.map(function (a) { return d.getElementById(a.getAttribute('href').slice(1)); }).filter(Boolean);
    var spy = new IntersectionObserver(function () {
      var y = 140, curH = heads[0];
      heads.forEach(function (h) { if (h.getBoundingClientRect().top < y) curH = h; });
      toc.forEach(function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + curH.id); });
    }, { rootMargin: '-120px 0px -60% 0px', threshold: [0, 1] });
    heads.forEach(function (h) { spy.observe(h); });
    w.addEventListener('scroll', function () {
      var y = 140, curH = heads[0];
      heads.forEach(function (h) { if (h.getBoundingClientRect().top < y) curH = h; });
      toc.forEach(function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + curH.id); });
    }, { passive: true });
  }

  /* ---------------------------------------------------------- service area map */
  $$('[data-map-list] [data-city]').forEach(function (li) {
    var c = li.getAttribute('data-city'), dot = $('.map .city[data-city="' + c + '"]');
    if (!dot) return;
    var on = function (v) { li.classList.toggle('is-hot', v); dot.classList.toggle('is-hot', v); };
    li.addEventListener('mouseenter', function () { on(true); }); li.addEventListener('mouseleave', function () { on(false); });
    li.addEventListener('focusin', function () { on(true); }); li.addEventListener('focusout', function () { on(false); });
  });
})();
