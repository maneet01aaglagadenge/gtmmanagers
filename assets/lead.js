/* Inline lead form on content pages -> same Google Apps Script as the homepage (backend/Code.gs).
   The page path is appended to the message so the team sees which page converted. */
(function () {
  var ENDPOINT = 'https://script.google.com/macros/s/AKfycbzbO08Q6Z0pX06IhPb5lnUNLfijyzCh73M5kTqyyc85vfyDfc17CQ0ULjG1x9hkmb4E/exec';
  var f = document.getElementById('lead-form');
  if (!f) return;
  var btn = f.querySelector('button[type="submit"]'), st = f.querySelector('.form-status');
  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  function show(msg, cls) { st.hidden = false; st.className = 'form-status ' + cls; st.textContent = msg; }
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = new FormData(f);
    var name = (d.get('name') || '').trim(), email = (d.get('email') || '').trim(), co = (d.get('company') || '').trim();
    if (!name || !co || !EMAIL.test(email)) {
      show('Please add your name, a valid work email and your company.', 'err');
      f.querySelector(!name ? '#f-name' : !EMAIL.test(email) ? '#f-email' : '#f-co').focus();
      return;
    }
    d.set('message', ((d.get('message') || '').trim() + '\n\n[Sent from: ' + location.pathname + ']').trim());
    btn.disabled = true; show('Sending...', '');
    fetch(ENDPOINT, { method: 'POST', body: new URLSearchParams(d) })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (!j.ok) throw new Error(j.error || 'Failed');
        f.reset();
        show('Thanks, ' + name + '. We have your request. Check your inbox for a confirmation; a GTM manager will email you to arrange a time.', 'ok');
      })
      .catch(function (err) {
        var m = err && err.message;
        show((m && m !== 'Failed' && !/fetch|JSON/i.test(m) ? m : 'Something went wrong.') + ' You can also email ghanshyam@gtmmanagers.com.', 'err');
      })
      .then(function () { btn.disabled = false; });
  });
})();
/* Hide the mobile sticky CTA while the form itself is on screen. */
(function () {
  var b = document.querySelector('.sticky-cta'), c = document.getElementById('contact');
  if (!b || !c || !('IntersectionObserver' in window)) return;
  new IntersectionObserver(function (es) { b.style.display = es[0].isIntersecting ? 'none' : ''; }).observe(c);
})();
