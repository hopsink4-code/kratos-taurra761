/* Taurra — GSAP scroll layer (COMPONENTS.md section 9). PDP (main-product.liquid) + homepage, contact and remaining pages (theme.liquid, every template but product/password/gift_card/advertorials).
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

  /* Mobile: hide the buy-box ATC (visibility, layout kept) while the sticky bar overlaps it,
     so only ONE accent button is ever on screen. IntersectionObserver watches the buy-box ATC
     against the strip of viewport the sticky bar occupies. */
  function initStickyOverlap() {
    var sticky = document.querySelector('sticky-atc');
    var atc = document.querySelector('.atc-button.main-product-atc') || document.querySelector('.atc-button');
    if (!sticky || !atc || !('IntersectionObserver' in window)) return;
    var io = null, inStrip = false;
    var stickyShown = function () { return sticky.getBoundingClientRect().top < window.innerHeight - 2; };
    var apply = function () { atc.classList.toggle('is-sticky-covered', inStrip && stickyShown()); };
    var watch = function () {
      if (io) io.disconnect();
      var strip = Math.ceil(sticky.getBoundingClientRect().height) || 80;
      var inset = Math.max(window.innerHeight - strip, 0);
      io = new IntersectionObserver(function (es) { inStrip = es[es.length - 1].isIntersecting; apply(); },
        { rootMargin: '-' + inset + 'px 0px 0px 0px' });
      io.observe(atc);
    };
    watch();
    window.addEventListener('resize', watch);
    window.addEventListener('scroll', apply, { passive: true });
  }

  /* Header: surface + hairline layer fades in (opacity only, CSS) once the first section (hero) is scrolled past.
     No hero on the PDP header (Shrine already paints it opaque), so it starts solid there. */
  function initHeader() {
    var hdr = document.querySelector('.section-header');
    var first = document.querySelector('#MainContent > .shopify-section');
    if (!hdr) return;
    if (!document.querySelector('[id$="__taurra_hero_v2"]') || !first || !('IntersectionObserver' in window)) {
      hdr.classList.add('dr-solid');
      return;
    }
    var h = Math.round(hdr.getBoundingClientRect().height) || 0;
    new IntersectionObserver(function (es) {
      hdr.classList.toggle('dr-solid', !es[es.length - 1].isIntersecting);
    }, { rootMargin: '-' + h + 'px 0px 0px 0px' }).observe(first);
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
    taurra_shades: { head: '.tsd__badge, .tsd__heading', items: '.tsd__card, .tsd__price, .tsd__foot' },
    taurra_testi_teaser: { head: '.ttt__badge, .ttt__heading, .ttt__all', items: '.ttt__card' },
    taurra_ritual_teaser: { head: '.trt__badge, .trt__heading', items: '.trt__step, .trt__cta' },
    taurra_homecmp_pro: { head: '.tcp__title, .tcp__subtitle', items: '.tcp__card' },
    contact_helpsearch: { head: '.hs-box', items: '.qc' },
    contact_track: { head: '.track-order-form .center > *', items: '.track-order-form .field, .track-order-form .contact__button' },
    contact_form: { head: '', items: '.tcc-card' },
    contact_faq17: { head: '.faq17-eyebrow, .faq17-title, .faq17-sub, .faq17-tabs', items: '.faq17-item' },
    contact_emailcapture: { head: '.ec-eyebrow, .ec-title, .ec-sub', items: '#taurra-email-capture form, .ec-note' },
    'main-collection-product-grid': { head: '', items: '.grid__item' },
    main: { head: '.template-search__header, .template-404 > *', items: '.template-search .grid__item' },
    'related-products': { head: 'h2', items: '.card-wrapper, .grid__item' }
  };

  function boot(gsap, ScrollTrigger) {
    gsap.registerPlugin(ScrollTrigger);
    var trig = [];
    Object.keys(MAP).forEach(function (key) {
      var sec = document.querySelector('#MainContent > [id$="__' + key + '"]');
      if (!sec) return;
      var cfg = MAP[key];
      var head = cfg.head ? Array.prototype.slice.call(sec.querySelectorAll(cfg.head)) : [];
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

  /* Gallery badges (BEST SELLER / 5,000+) show only on the packshot slide; hidden elsewhere.
     Sets data-badge-hidden on .product__media-wrapper, read by base.css. */
  function initBadges() {
    var queued = false;
    function sync() {
      queued = false;
      var wrap = document.querySelector('.product__media-wrapper');
      var list = wrap && wrap.querySelector('.product__media-list');
      if (!list) return;
      var slides = list.querySelectorAll('.product__media-item');
      var box = list.getBoundingClientRect();
      var mid = box.left + box.width / 2;
      var active = list.querySelector('.product__media-item.is-active');
      for (var i = 0; list.scrollWidth > list.clientWidth + 1 && i < slides.length; i++) {
        var r = slides[i].getBoundingClientRect();
        if (r.width && r.left <= mid && r.right > mid) { active = slides[i]; break; }
      }
      var img = active && active.querySelector('img');
      var src = img ? (img.currentSrc || img.src || '') : '';
      var show = src ? src.indexOf('final-01-hero') !== -1 : (active && slides[1] === active);
      var val = show ? 'false' : 'true';
      if (wrap.getAttribute('data-badge-hidden') !== val) wrap.setAttribute('data-badge-hidden', val);
    }
    function queue() {
      if (queued) return;
      queued = true;
      requestAnimationFrame(sync);
    }
    // scroll does not bubble: capture on document survives gallery re-renders
    document.addEventListener('scroll', function (e) {
      var t = e.target;
      if (t && t.classList && t.classList.contains('product__media-list')) queue();
    }, { capture: true, passive: true });
    document.addEventListener('click', queue, true);
    document.addEventListener('shopify:section:load', queue);
    document.addEventListener('variant:change', queue);
    document.addEventListener('change', queue, true);
    window.addEventListener('pageshow', queue);
    window.addEventListener('load', queue);
    window.addEventListener('resize', queue);
    var root = document.querySelector('main') || document.body;
    new MutationObserver(queue).observe(root, {
      childList: true, subtree: true, attributes: true, attributeFilter: ['class', 'src']
    });
    sync();
  }

  function init() {
    initStepper();
    initStickyOverlap();
    initHeader();
    initBadges();
    if (reduce) return;
    var base = 'https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/';
    load(base + 'gsap.min.js', function () {
      load(base + 'ScrollTrigger.min.js', function () { boot(window.gsap, window.ScrollTrigger); });
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
