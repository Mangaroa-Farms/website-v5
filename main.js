// Mangaroa Farms homepage wireframe v5: marquees, count-up, accordion, menu.
(function () {
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Mobile menu ---------- */
  var toggle = document.querySelector('.nav__toggle');
  var links = document.getElementById('primary-nav');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      var open = links.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
  }

  /* ---------- Marquees: loop right to left, pause on hover, drag or swipe ---------- */
  function Marquee(el) {
    var track = el.querySelector('.marquee__track');
    var originals = Array.prototype.slice.call(track.children);
    var speed = parseFloat(el.getAttribute('data-speed')) || 40; // px per second
    var draggable = el.hasAttribute('data-drag');
    var offset = 0, period = 0, last = 0, hovering = false, visible = true;
    var dragging = false, startX = 0, startOffset = 0, moved = 0;

    if (reduceMotion) { el.classList.add('is-static'); return; }

    function addClones() {
      var copy = originals.map(function (n) {
        var c = n.cloneNode(true);
        c.setAttribute('aria-hidden', 'true');
        c.querySelectorAll('a, button').forEach(function (a) { a.setAttribute('tabindex', '-1'); });
        return c;
      });
      copy.forEach(function (c) { track.appendChild(c); });
    }

    function measure() {
      var first = originals[0];
      var firstClone = track.children[originals.length];
      period = firstClone.offsetLeft - first.offsetLeft;
      if (period <= 0 || el.clientWidth === 0) return; // hidden or not laid out: nothing to loop
      // keep enough copies to cover the screen while looping
      while (track.scrollWidth < period + el.clientWidth + 50) {
        addClones();
      }
      offset = ((offset % period) + period) % period;
    }

    addClones();
    measure();
    window.addEventListener('resize', measure);
    window.addEventListener('load', measure);

    function render() { track.style.transform = 'translate3d(' + (-offset) + 'px,0,0)'; }

    function tick(t) {
      if (!last) last = t;
      var dt = Math.min((t - last) / 1000, 0.1);
      last = t;
      if (!hovering && !dragging && visible && period > 0) {
        offset = (offset + speed * dt) % period;
        render();
      }
      requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);

    el.addEventListener('mouseenter', function () { hovering = true; });
    el.addEventListener('mouseleave', function () { hovering = false; });
    el.addEventListener('focusin', function () { hovering = true; });
    el.addEventListener('focusout', function () { hovering = false; });

    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) { visible = entries[0].isIntersecting; }).observe(el);
    }

    if (draggable) {
      el.addEventListener('pointerdown', function (e) {
        if (e.pointerType === 'mouse' && e.button !== 0) return;
        dragging = true; moved = 0; startX = e.clientX; startOffset = offset;
      });
      window.addEventListener('pointermove', function (e) {
        if (!dragging) return;
        var dx = e.clientX - startX;
        moved = Math.max(moved, Math.abs(dx));
        if (moved > 4) el.classList.add('is-dragging');
        offset = (((startOffset - dx) % period) + period) % period;
        render();
      });
      function end() {
        if (!dragging) return;
        dragging = false;
        el.classList.remove('is-dragging');
        last = 0;
      }
      window.addEventListener('pointerup', end);
      window.addEventListener('pointercancel', end);
      // a drag should not count as a click on a card link
      el.addEventListener('click', function (e) {
        if (moved > 6) { e.preventDefault(); e.stopPropagation(); }
      }, true);
      el.addEventListener('dragstart', function (e) { e.preventDefault(); });
    }
  }
  document.querySelectorAll('[data-marquee]').forEach(function (el) { if (!el.hidden) new Marquee(el); });

  /* ---------- Drop in any day row: mouse drag to scroll (touch scrolls natively) ---------- */
  var row = document.querySelector('.dropin__row') || document.querySelector('.moodboard__row');
  if (row) {
    var down = false, sx = 0, sl = 0, dist = 0;
    row.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      down = true; dist = 0; sx = e.clientX; sl = row.scrollLeft;
      row.style.scrollSnapType = 'none';
    });
    window.addEventListener('pointermove', function (e) {
      if (!down) return;
      dist = Math.max(dist, Math.abs(e.clientX - sx));
      row.scrollLeft = sl - (e.clientX - sx);
    });
    window.addEventListener('pointerup', function () {
      if (!down) return;
      down = false; row.style.scrollSnapType = '';
    });
    row.addEventListener('click', function (e) { if (dist > 6) { e.preventDefault(); e.stopPropagation(); } }, true);
    row.addEventListener('dragstart', function (e) { e.preventDefault(); });
  }

  /* ---------- Impact numbers count up once when in view ---------- */
  var nums = document.querySelectorAll('[data-count]');
  function fmt(n) { return Math.round(n).toLocaleString('en-NZ'); }
  if (!reduceMotion && 'IntersectionObserver' in window && nums.length) {
    nums.forEach(function (n) { n.textContent = '0' + (n.getAttribute('data-suffix') || ''); });
    var io = new IntersectionObserver(function (entries) {
      if (!entries.some(function (en) { return en.isIntersecting; })) return;
      io.disconnect();
      var start = performance.now(), dur = 1500;
      function step(t) {
        var p = Math.min((t - start) / dur, 1);
        var eased = 1 - Math.pow(1 - p, 3);
        nums.forEach(function (n) {
          n.textContent = fmt(parseFloat(n.getAttribute('data-count')) * eased) + (n.getAttribute('data-suffix') || '');
        });
        if (p < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    }, { threshold: 0.4 });
    io.observe(document.querySelector('.impact__stats'));
  }

  /* ---------- FAQ accordion ---------- */
  document.querySelectorAll('.qa button').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var qa = btn.closest('.qa');
      var open = !qa.classList.contains('is-open');
      qa.classList.toggle('is-open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });

  /* ---------- Mock forms do nothing in the wireframe ---------- */
  document.querySelectorAll('[data-mock-form]').forEach(function (f) {
    f.addEventListener('submit', function (e) { e.preventDefault(); });
  });
})();

// v5 multi-page additions: Explore dropdown (tap/keyboard) and the homepage banner.
(function () {
  document.querySelectorAll('.nav__drop').forEach(function (d) {
    var b = d.querySelector('.nav__drop-btn');
    var menu = d.querySelector('.nav__drop-menu');
    var items = menu ? Array.prototype.slice.call(menu.querySelectorAll('a')) : [];
    b.setAttribute('aria-haspopup', 'true');
    function setOpen(open) {
      d.classList.toggle('is-open', open);
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    }
    b.addEventListener('click', function () { setOpen(!d.classList.contains('is-open')); });
    document.addEventListener('click', function (e) { if (!d.contains(e.target)) setOpen(false); });

    /* Desktop pointer: open on hover with a forgiving close delay */
    var hoverable = window.matchMedia('(hover: hover) and (min-width: 901px)');
    var closeT;
    d.addEventListener('pointerenter', function () { if (!hoverable.matches) return; clearTimeout(closeT); setOpen(true); });
    d.addEventListener('pointerleave', function () { if (!hoverable.matches) return; closeT = setTimeout(function () { setOpen(false); }, 220); });

    /* Keyboard: ArrowDown from the button enters the menu; arrows cycle; Home/End jump; Escape closes */
    b.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); setOpen(true); if (items[0]) items[0].focus(); }
    });
    d.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { setOpen(false); b.focus(); return; }
      if (!d.classList.contains('is-open') || !items.length) return;
      var i = items.indexOf(document.activeElement);
      if (e.key === 'ArrowDown') { e.preventDefault(); (items[i + 1] || items[0]).focus(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); (i <= 0 ? b : items[i - 1]).focus(); }
      else if (e.key === 'Home') { e.preventDefault(); items[0].focus(); }
      else if (e.key === 'End') { e.preventDefault(); items[items.length - 1].focus(); }
    });

    /* Close when focus leaves the whole dropdown (tabbing past the end) */
    d.addEventListener('focusout', function (e) {
      if (e.relatedTarget && !d.contains(e.relatedTarget)) setOpen(false);
    });
  });

  document.querySelectorAll('[data-banner]').forEach(function (el) {
    var track = el.querySelector('.banner__track');
    var n = track.children.length, i = 0;
    var dots = el.querySelectorAll('.banner__dots i');
    function go(k) {
      i = (k + n) % n;
      track.style.transform = 'translateX(' + (-100 * i) + '%)';
      dots.forEach(function (d, j) { d.classList.toggle('is-on', j === i); });
    }
    el.querySelector('.banner__arrow--prev').addEventListener('click', function () { go(i - 1); });
    el.querySelector('.banner__arrow--next').addEventListener('click', function () { go(i + 1); });
    var x0 = null;
    el.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    el.addEventListener('touchend', function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) go(i + (dx < 0 ? 1 : -1)); x0 = null; });
  });
})();

// Respect reduced motion: pause the hero background film
(function () {
  var v = document.querySelector('video.hero__img');
  if (v && window.matchMedia('(prefers-reduced-motion: reduce)').matches) { v.pause(); v.removeAttribute('autoplay'); }
})();

/* ===== Motion layer (whisper) — conductor stagger · divider breathe · opening · moodboard drift ===== */
(function () {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  /* opening sequence */
  window.addEventListener('load', function () { document.body.classList.add('is-loaded'); });
  setTimeout(function () { document.body.classList.add('is-loaded'); }, 1800); /* safety if load stalls */

  /* conductor stagger: tag reveal children in reading order, one base beat (140ms) */
  var SEL = '.eyebrow, h2, .h-section, .chapterhead__line, .body-lg, .btn-row, .link-underline, .card4, .scard, .pcard, .stat--card, .qa, .intro2col__text p';
  document.querySelectorAll('section').forEach(function (sec) {
    if (sec.classList.contains('hero') || sec.classList.contains('wideband') || sec.classList.contains('chapterhero') || sec.classList.contains('moodboard')) return;
    var beat = 0;
    sec.querySelectorAll(SEL).forEach(function (el) {
      if (el.closest('[data-reveal]') && el.closest('[data-reveal]') !== el) return; /* no nesting */
      el.setAttribute('data-reveal', '');
      el.style.setProperty('--beat', Math.min(beat, 5));
      beat++;
    });
  });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { en.target.classList.toggle('is-in', en.isIntersecting); });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
  document.querySelectorAll('.chapterhero__title, .chapterhero__line').forEach(function (el, ) {
    el.setAttribute('data-reveal',''); el.style.setProperty('--beat', el.classList.contains('chapterhero__line') ? 1 : 0); io.observe(el);
  });
  document.querySelectorAll('[data-reveal]').forEach(function (el) { io.observe(el); });

  /* divider breathe: scrubbed by scroll, whisper 4%, reversible by construction */
  var bands = Array.prototype.slice.call(document.querySelectorAll('.wideband img, .chapterhero__bg'));
  var ticking = false;
  function breathe() {
    ticking = false;
    var vh = window.innerHeight;
    bands.forEach(function (img) {
      var r = img.parentElement.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      var p = 1 - Math.min(Math.max((r.top + r.height / 2) / vh, 0), 1); /* 0→1 through viewport */
      img.style.setProperty('--breathe', (1 + p * 0.04).toFixed(4));
    });
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(breathe); } }, { passive: true });
  breathe();

  /* moodboard drift: items drift vertically out of sync while dragging sideways */
  var mrow = document.querySelector('.moodboard__row');
  if (mrow) {
    var items = mrow.querySelectorAll('.mood__item');
    mrow.addEventListener('scroll', function () {
      requestAnimationFrame(function () {
        var x = mrow.scrollLeft;
        items.forEach(function (it, i) {
          var dir = i % 2 ? 1 : -1;
          it.style.transform = 'translateY(' + ((i % 2 ? 16 : 0) + dir * Math.sin(x / 260 + i) * 5).toFixed(1) + 'px)';
        });
      });
    }, { passive: true });
  }
})();
