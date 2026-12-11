// Shared behaviour: dropdown menus, mobile menu, hash-linked tabs, figure lightbox, blog TOC highlight.
(function () {
  // ---- Dropdowns ----
  var items = document.querySelectorAll('.nav-item');
  function closeAll(except) {
    items.forEach(function (it) {
      if (it !== except) { it.classList.remove('open'); var b = it.querySelector('button.nav-link'); if (b) b.setAttribute('aria-expanded', 'false'); }
    });
  }
  items.forEach(function (it) {
    var btn = it.querySelector('button.nav-link');
    if (!btn) return;
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = !it.classList.contains('open');
      closeAll(it);
      it.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    var hoverable = window.matchMedia('(hover: hover) and (min-width: 961px)');
    it.addEventListener('mouseenter', function () { if (hoverable.matches) { closeAll(it); it.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); } });
    it.addEventListener('mouseleave', function () { if (hoverable.matches) { it.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); } });
  });
  document.addEventListener('click', function () { closeAll(null); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(null); });

  var header = document.querySelector('.site-header');
  var toggle = document.querySelector('.menu-toggle');
  if (toggle) toggle.addEventListener('click', function (e) {
    e.stopPropagation();
    var open = !header.classList.contains('nav-open');
    header.classList.toggle('nav-open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.textContent = open ? 'Close' : 'Menu';
  });

  // ---- Tabs (hash-addressable: page.html#panel-id) ----
  document.querySelectorAll('[data-tabs]').forEach(function (tabs) {
    var btns = Array.prototype.slice.call(tabs.querySelectorAll('.tab-btn'));
    var panels = btns.map(function (b) { return document.getElementById(b.getAttribute('aria-controls')); });
    function select(id, push) {
      var found = false;
      btns.forEach(function (b, i) {
        var on = b.getAttribute('aria-controls') === id;
        if (on) found = true;
        b.setAttribute('aria-selected', on ? 'true' : 'false');
        b.tabIndex = on ? 0 : -1;
        panels[i].hidden = !on;
      });
      if (found && push) history.replaceState(null, '', '#' + id);
      if (found) document.dispatchEvent(new CustomEvent('tabshown', { detail: id }));
      return found;
    }
    btns.forEach(function (b, i) {
      b.addEventListener('click', function () { select(b.getAttribute('aria-controls'), true); });
      b.addEventListener('keydown', function (e) {
        var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (!d) return;
        var n = btns[(i + d + btns.length) % btns.length];
        n.focus(); n.click();
      });
    });
    function fromHash() {
      var h = location.hash.slice(1);
      if (h && select(h, false)) {
        var top = tabs.getBoundingClientRect().top + window.scrollY - 90;
        window.scrollTo({ top: top, behavior: 'auto' });
        return;
      }
      if (!btns.some(function (b) { return b.getAttribute('aria-selected') === 'true'; })) select(btns[0].getAttribute('aria-controls'), false);
    }
    window.addEventListener('hashchange', fromHash);
    fromHash();
  });

  // ---- Figure lightbox ----
  var lb = document.createElement('div');
  lb.className = 'lightbox'; lb.innerHTML = '<img alt="">';
  document.body.appendChild(lb);
  lb.addEventListener('click', function () { lb.classList.remove('open'); });
  document.querySelectorAll('.fig img').forEach(function (img) {
    img.addEventListener('click', function () { lb.querySelector('img').src = img.src; lb.querySelector('img').alt = img.alt; lb.classList.add('open'); });
  });

  // ---- Blog table-of-contents highlight ----
  var toc = document.querySelectorAll('.toc a');
  if (toc.length && 'IntersectionObserver' in window) {
    var map = {};
    toc.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { toc.forEach(function (a) { a.classList.remove('active'); }); var a = map[en.target.id]; if (a) a.classList.add('active'); }
      });
    }, { rootMargin: '-20% 0px -70% 0px' });
    Object.keys(map).forEach(function (id) { var el = document.getElementById(id); if (el) obs.observe(el); });
  }
})();
