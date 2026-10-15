/* Taurra — GSAP scroll layer (COMPONENTS.md section 9). PDP only (loaded from main-product.liquid).
   Section entrance: fade + 12px rise, ScrollTrigger start 'top 88%', once. Card grids stagger 70ms.
   Hero (main product section) never animates. Transform/opacity only. Off under prefers-reduced-motion. */
(function () {
  'use strict';
  if (window.__taurraMotion) return;
  window.__taurraMotion = true;

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* PDP quantity stepper: minus disabled at qty 1 (no removal on PDP) */
  function initStepper() {
    document.querySelectorAll('quantity-input.main-quantity').forEach(function (q) {
      var input = q.querySelector('input');
      var minus = q.querySelector('button[name="minus"]');
      if (!input || !minus) return;
      var sync = function () {
        var off = parseInt(input.value, 10) <= 1;
        minus.classList.toggle('is-disabled', off);
        minus.setAttribute('aria-disabled', off ? 'true' : 'false');
      };
      q.addEventListener('change', sync);
      q.addEventListener('click', function () { setTimeout(sync, 0); });
      sync();
    });
  }

  /* [section id suffix] -> { head: selectors animated together, items: card selector staggered } */
  var MAP = {
    taurra_problem: { head: '.tpr__label, .tpr__heading, .tpr__text', items: '.tpr__chip' },
    taurra_hotspot: { head: '[class*="hotspot-badge"], [class*="hotspot-heading"]', items: '[class*="hotspot-stage"], [class*="hotspot-row"]' },
    taurra_face_reviews: { head: '.tfr__badge, .tfr__heading, .tfr__subheading', items: '.tfr__card' },
    taurra_ugc_gallery: { head: '.tug__badge, .tug__heading, .tug__subheading', items: '.tug__tile' },
    taurra_ritual: { head: '.trt__badge, .trt__heading', items: '.trt__step, .trt__tip' },
    taurra_cmp_pro: { head: '.tcp__badge, .tcp__title, .tcp__subtitle', items: '.tcp__card' },
    taurra_moneyback: { head: '[class*="moneyback-badge"], [class*="moneyback-headline"], [class*="moneyback-body"]', items: '[class*="moneyback-card"]' },
    'related-products': { head: 'h2', items: '.card-wrapper, .grid__item' }
  };

  function boot(gsap, ScrollTrigger) {
    gsap.registerPlugin(ScrollTrigger);
    var trig = [];
    Object.keys(MAP).forEach(function (key) {
      var sec = document.querySelector('#MainContent > [id$="__' + key + '"]');
      if (!sec) return;
      var cfg = MAP[key];
      var head = Array.prototype.slice.call(sec.querySelectorAll(cfg.head));
      var items = Array.prototype.slice.call(sec.querySelectorAll(cfg.items));
      var targets = head.concat(items);
      if (!targets.length) return;
      var tl = gsap.timeline({
        scrollTrigger: { trigger: sec, start: 'top 88%', once: true },
        defaults: { duration: 0.4, ease: 'power3.out', clearProps: 'transform,opacity' }
      });
      if (head.length) tl.from(head, { opacity: 0, y: 12, stagger: 0.07 });
      if (items.length) tl.from(items, { opacity: 0, y: 12, stagger: 0.07 }, head.length ? '<0.1' : 0);
      trig.push(tl.scrollTrigger);
    });
    window.addEventListener('pagehide', function () { trig.forEach(function (t) { t && t.kill(); }); });
  }

  function load(src, cb) {
    var s = document.createElement('script');
    s.src = src; s.async = true; s.onload = cb;
    document.head.appendChild(s);
  }

  function init() {
    initStepper();
    if (reduce) return;
    var base = 'https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/';
    load(base + 'gsap.min.js', function () {
      load(base + 'ScrollTrigger.min.js', function () { boot(window.gsap, window.ScrollTrigger); });
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
