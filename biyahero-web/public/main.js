// byaHERO site interactions. The page works without this script: every
// panel and step is visible by default, and the script only adds tabs,
// step-by-step navigation, the fare demo and the lightbox.
(function () {
  'use strict';
  var doc = document.documentElement;
  doc.classList.remove('no-js');
  doc.classList.add('js');

  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };

  /* ---------- nav ---------- */
  var nav = $('.nav');
  var toggle = $('.nav__toggle');
  var links = $('#nav-links');
  function closeMenu() {
    links.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Open menu');
  }
  toggle.addEventListener('click', function () {
    var open = !links.classList.contains('is-open');
    links.classList.toggle('is-open', open);
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  });
  $$('a', links).forEach(function (a) { a.addEventListener('click', closeMenu); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenu(); });

  var onScroll = function () { nav.classList.toggle('is-scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // highlight the nav link for the section in view
  if ('IntersectionObserver' in window) {
    var navLinks = $$('.nav__links a[href^="#"]:not(.btn)');
    var byId = {};
    navLinks.forEach(function (a) { byId[a.getAttribute('href').slice(1)] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && byId[en.target.id]) {
          navLinks.forEach(function (a) { a.classList.remove('is-active'); });
          byId[en.target.id].classList.add('is-active');
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(byId).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
  }

  /* ---------- walkthrough: steps ---------- */
  $$('.panel').forEach(function (panel) {
    var steps = $$('.step', panel);
    var list = $('.steps', panel);
    if (steps.length === 1) panel.classList.add('panel--single');
    // explicit rows so the open step's body spans the button column without stretching it
    list.style.gridTemplateRows = 'repeat(' + steps.length + ', auto) 1fr';

    function open(i, focus) {
      steps.forEach(function (s, j) {
        var btn = $('.step__btn', s), body = $('.step__body', s);
        var on = i === j;
        btn.setAttribute('aria-expanded', String(on));
        body.hidden = !on;
      });
      if (focus) $('.step__btn', steps[i]).focus();
    }
    steps.forEach(function (s, i) {
      var btn = $('.step__btn', s), body = $('.step__body', s);
      var id = (panel.id + '-step-' + i);
      body.id = id;
      btn.setAttribute('aria-controls', id);
      btn.addEventListener('click', function () {
        var isOpen = btn.getAttribute('aria-expanded') === 'true';
        // on mobile an open step can be collapsed; on desktop one step is always shown
        if (isOpen && window.matchMedia('(max-width: 899px)').matches) {
          btn.setAttribute('aria-expanded', 'false');
          body.hidden = true;
          return;
        }
        open(i);
        if (window.matchMedia('(max-width: 899px)').matches) {
          btn.scrollIntoView({ block: 'start', behavior: 'smooth' });
        }
      });
      btn.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
          e.preventDefault();
          var n = (i + (e.key === 'ArrowDown' ? 1 : -1) + steps.length) % steps.length;
          open(n, true);
        }
      });
    });
    open(0);
  });

  /* ---------- walkthrough: role tabs ---------- */
  var tabs = $$('.tab');
  var panels = $$('.panel');
  function selectRole(role, focus) {
    tabs.forEach(function (t) {
      var on = t.dataset.role === role;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
    });
    panels.forEach(function (p) { p.hidden = p.dataset.role !== role; });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { selectRole(t.dataset.role); });
    t.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      e.preventDefault();
      selectRole(tabs[(i + d + tabs.length) % tabs.length].dataset.role, true);
    });
  });
  selectRole('commuter');
  $$('[data-goto]').forEach(function (a) {
    a.addEventListener('click', function () { selectRole(a.dataset.goto); });
  });

  /* ---------- lightbox ---------- */
  var box = $('#lightbox');
  var boxImg = $('#lightbox-img');
  var canDialog = box && typeof box.showModal === 'function';
  function zoom(src, alt, isPhone) {
    if (!canDialog) { window.open(src, '_blank', 'noopener'); return; }
    boxImg.src = src;
    boxImg.alt = alt || '';
    box.classList.toggle('is-phone', !!isPhone);
    box.showModal();
  }
  $$('.step__shot').forEach(function (fig) {
    var img = $('img', fig);
    fig.tabIndex = 0;
    fig.setAttribute('role', 'button');
    fig.setAttribute('aria-label', 'View full size: ' + img.alt);
    var go = function () { zoom(img.src, img.alt, !fig.classList.contains('step__shot--wide')); };
    fig.addEventListener('click', go);
    fig.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); }
    });
  });
  $$('[data-zoom]').forEach(function (b) {
    b.addEventListener('click', function () { zoom(b.dataset.zoom, b.dataset.alt, false); });
  });
  if (canDialog) {
    $('.lightbox__close').addEventListener('click', function () { box.close(); });
    box.addEventListener('click', function (e) { if (e.target === box) box.close(); });
    box.addEventListener('close', function () { boxImg.removeAttribute('src'); });
  }

  /* ---------- fare demo (sample values) ---------- */
  var FARE = 33, SEATS = 5, MIN = 100, CAP = 165;
  var peso = function (n) { return '\u20B1' + n; };
  var calc = $('#calc');
  if (calc) {
    var pax = 1;
    var paxOut = $('#pax'), total = $('#total'), note = $('#calc-note');
    var offer = $('#offer'), ask = $('#ask'), askMsg = $('#ask-msg');
    var minus = $('[data-pax="-1"]', calc), plus = $('[data-pax="1"]', calc);
    var type = function () { return $('input[name="type"]:checked', calc).value; };

    function render() {
      var t = type();
      $$('[data-show]', calc).forEach(function (el) { el.hidden = el.dataset.show !== t; });
      paxOut.textContent = pax;
      minus.disabled = pax <= 1;
      plus.disabled = pax >= SEATS;
      if (t === 'regular') {
        total.textContent = peso(FARE * pax);
        note.textContent = peso(FARE) + ' \u00D7 ' + pax + ' passenger' + (pax > 1 ? 's' : '') + ', from the fare matrix. The tricycle may pick up other passengers.';
      } else if (t === 'full') {
        total.textContent = peso(FARE * SEATS);
        note.textContent = SEATS + ' seats \u00D7 ' + peso(FARE) + '. The tricycle is yours, with no other passengers.';
      } else {
        var o = Number(offer.value);
        total.textContent = peso(o);
        note.textContent = 'Your offer stays between ' + peso(MIN) + ' and the ' + peso(CAP) + ' cap. Drivers can accept or counter within that range.';
        var a = Math.round(Number(ask.value));
        if (!ask.value || isNaN(a)) {
          askMsg.textContent = '';
          askMsg.className = 'ask__msg';
        } else if (a > CAP) {
          askMsg.textContent = peso(a) + ' is above the ' + peso(CAP) + ' cap. This isn\u2019t allowed, so you can report the body number to the TRU.';
          askMsg.className = 'ask__msg is-bad';
        } else if (a < MIN) {
          askMsg.textContent = peso(a) + ' is below the ' + peso(MIN) + ' minimum for a special trip.';
          askMsg.className = 'ask__msg is-bad';
        } else {
          askMsg.textContent = peso(a) + ' is within the allowed range.';
          askMsg.className = 'ask__msg is-ok';
        }
      }
    }
    $$('input[name="type"]', calc).forEach(function (r) { r.addEventListener('change', render); });
    minus.addEventListener('click', function () { pax = Math.max(1, pax - 1); render(); });
    plus.addEventListener('click', function () { pax = Math.min(SEATS, pax + 1); render(); });
    offer.addEventListener('input', render);
    ask.addEventListener('input', render);
    render();
  }
})();
