/* Novéo Clean Services — interactions (aucun suivi ici : GTM s'en charge) */
(function () {
  var d = document, de = d.documentElement;
  de.classList.add('js');

  // En-tête : ombre au défilement
  var hdr = d.querySelector('.hdr');
  var onScroll = function () { if (hdr) hdr.classList.toggle('scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // Menu mobile
  var burger = d.querySelector('.burger');
  if (burger) burger.addEventListener('click', function () {
    var open = d.body.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  d.querySelectorAll('.mnav a').forEach(function (a) { a.addEventListener('click', function () { d.body.classList.remove('menu-open'); }); });

  // Menus déroulants (clic / tactile)
  d.querySelectorAll('.dd > button').forEach(function (b) {
    b.addEventListener('click', function (e) {
      var dd = b.parentNode, open = !dd.classList.contains('open');
      d.querySelectorAll('.dd.open').forEach(function (x) { x.classList.remove('open'); });
      dd.classList.toggle('open', open); b.setAttribute('aria-expanded', open ? 'true' : 'false'); e.stopPropagation();
    });
  });
  d.addEventListener('click', function () { d.querySelectorAll('.dd.open').forEach(function (x) { x.classList.remove('open'); }); });

  // Apparition au défilement
  var els = d.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (en) { en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else els.forEach(function (el) { el.classList.add('in'); });

  // Avant / après
  d.querySelectorAll('.ba input').forEach(function (r) {
    var set = function () { r.parentNode.style.setProperty('--pos', r.value + '%'); };
    r.addEventListener('input', set); set();
  });

  // Avis : afficher tout
  d.querySelectorAll('[data-more-reviews]').forEach(function (b) {
    b.addEventListener('click', function () {
      d.querySelectorAll('.rev.hidden').forEach(function (r) { r.classList.remove('hidden'); });
      b.remove();
    });
  });

  // Formulaire de devis en étapes (sans JS : tout s'affiche et s'envoie normalement)
  d.querySelectorAll('form.devis').forEach(function (f) {
    var steps = f.querySelectorAll('.f-step'), bars = f.querySelectorAll('.progress span'), i = 0;
    var show = function (n) {
      i = n;
      steps.forEach(function (s, k) { s.classList.toggle('active', k === n); });
      bars.forEach(function (b, k) { b.classList.toggle('on', k <= n); });
    };
    var valid = function (s) {
      var ok = true, err = s.querySelector('.f-err');
      var group = s.querySelector('[data-need-one]');
      if (group && !group.querySelector('input:checked')) ok = false;
      s.querySelectorAll('input[required],select[required],textarea[required]').forEach(function (x) { if (!x.checkValidity()) ok = false; });
      if (err) err.classList.toggle('show', !ok);
      if (!ok) { var bad = s.querySelector(':invalid'); if (bad) bad.reportValidity(); }
      return ok;
    };
    f.querySelectorAll('[data-next]').forEach(function (b) { b.addEventListener('click', function () { if (valid(steps[i])) show(i + 1); }); });
    f.querySelectorAll('[data-prev]').forEach(function (b) { b.addEventListener('click', function () { show(i - 1); }); });
    f.addEventListener('submit', function (e) {
      if (!valid(steps[i])) { e.preventDefault(); return; }
      // Aperçu GitHub Pages : pas de PHP, on montre simplement la page de remerciement
      if (f.dataset.preview) { e.preventDefault(); location.href = f.dataset.preview; }
    });
    // Présélection de la prestation depuis un lien ?p=toiture
    var p = new URLSearchParams(location.search).get('p');
    if (p) { var c = f.querySelector('input[name="Prestation[]"][data-k="' + p + '"]'); if (c) c.checked = true; }
    show(0);
  });
})();
