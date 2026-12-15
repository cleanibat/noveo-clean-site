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
  var ERREURS = {
    formulaire: 'Il manque votre nom ou un numéro de téléphone valide.',
    taille: 'Vos photos étaient trop lourdes : la demande n’est pas partie. Renvoyez-la avec moins de photos, ou envoyez-les par WhatsApp.',
    envoi: 'L’envoi a échoué. Appelez-nous au 06 10 52 25 61 ou réessayez.'
  };
  var MAX_PHOTOS = 5, MAX_SIDE = 1600;
  function shrink(file) {
    return new Promise(function (ok) {
      if (!/^image\/(jpeg|png|webp|heic|heif)/i.test(file.type)) return ok(null);
      var url = URL.createObjectURL(file), im = new Image();
      im.onload = function () {
        var r = Math.min(1, MAX_SIDE / Math.max(im.width, im.height)), c = d.createElement('canvas');
        c.width = Math.round(im.width * r); c.height = Math.round(im.height * r);
        c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); URL.revokeObjectURL(url);
        c.toBlob(function (b) { ok(b ? new File([b], file.name.replace(/\.\w+$/, '') + '.jpg', { type: 'image/jpeg' }) : file); }, 'image/jpeg', 0.82);
      };
      im.onerror = function () { URL.revokeObjectURL(url); ok(file.size < 4e6 ? file : null); };
      im.src = url;
    });
  }
  d.querySelectorAll('form.devis').forEach(function (f) {
    var steps = f.querySelectorAll('.f-step'), bars = f.querySelectorAll('.progress span'), i = 0;
    var alertBox = f.querySelector('.f-alert'), started = false;
    var t = f.querySelector('input[name="_t"]'); if (t) t.value = String(Date.now());
    var show = function (n, focus) {
      i = n;
      steps.forEach(function (s, k) { s.classList.toggle('active', k === n); });
      bars.forEach(function (b, k) { b.classList.toggle('on', k <= n); });
      if (focus) { var first = steps[n].querySelector('legend, input:not([type=hidden]), select, textarea'); steps[n].setAttribute('tabindex', '-1'); (first && first.tagName !== 'LEGEND' ? first : steps[n]).focus({ preventScroll: false }); }
    };
    var valid = function (s) {
      var ok = true, err = s.querySelector('.f-err');
      var group = s.querySelector('[data-need-one]');
      if (group && !group.querySelector('input:checked')) ok = false;
      var bad = null;
      s.querySelectorAll('input:not([type=hidden]):not([type=file]),select,textarea').forEach(function (x) { if (!x.checkValidity()) { ok = false; bad = bad || x; } });
      if (err) err.classList.toggle('show', !ok);
      if (bad) bad.reportValidity();
      return ok;
    };
    f.querySelectorAll('[data-next]').forEach(function (b) { b.addEventListener('click', function () { if (valid(steps[i])) show(i + 1, true); }); });
    f.querySelectorAll('[data-prev]').forEach(function (b) { b.addEventListener('click', function () { show(i - 1, true); }); });
    // Fréquence : seulement pour les vitres, vérandas et vitrines
    var freq = f.querySelector('.fld-freq');
    var updFreq = function () {
      if (!freq) return;
      var need = Array.prototype.some.call(f.querySelectorAll('input[name="Prestation[]"]:checked'), function (c) { return ['vitres', 'veranda', 'pro'].indexOf(c.dataset.k) > -1; });
      freq.hidden = !need; freq.querySelector('select').disabled = !need;
      freq.parentNode.classList.toggle('one', !need);
    };
    f.querySelectorAll('input[name="Prestation[]"]').forEach(function (c) { c.addEventListener('change', updFreq); });
    // Photos : 5 au maximum, réduites à 1 600 px avant l'envoi
    var input = f.querySelector('input[type=file]');
    if (input && window.DataTransfer) input.addEventListener('change', function () {
      var files = Array.prototype.slice.call(input.files, 0, MAX_PHOTOS);
      if (input.files.length > MAX_PHOTOS && alertBox) { alertBox.textContent = 'Seules les ' + MAX_PHOTOS + ' premières photos seront envoyées.'; alertBox.hidden = false; }
      Promise.all(files.map(shrink)).then(function (out) {
        var dt = new DataTransfer(); out.forEach(function (x) { if (x) dt.items.add(x); }); input.files = dt.files;
      });
    });
    f.addEventListener('submit', function (e) {
      for (var k = 0; k < steps.length; k++) if (!valid(steps[k])) { e.preventDefault(); show(k, true); return; }
      if (started) { e.preventDefault(); return; } started = true;
      // Aperçu GitHub Pages : pas de PHP, on montre simplement la page de remerciement
      if (f.dataset.preview) { e.preventDefault(); location.href = f.dataset.preview; }
    });
    // Présélection de la prestation depuis un lien ?p=toiture, et message d'erreur renvoyé par contact.php
    var q = new URLSearchParams(location.search), p = q.get('p'), er = q.get('erreur');
    if (p) { var c = f.querySelector('input[name="Prestation[]"][data-k="' + p + '"]'); if (c) c.checked = true; }
    updFreq();
    if (er && alertBox) { alertBox.textContent = ERREURS[er] || ERREURS.envoi; alertBox.hidden = false; }
    show(0, false);
  });
})();
