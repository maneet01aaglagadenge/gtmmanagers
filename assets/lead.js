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
/* Client feedback / testimonial form (/testimonials/) -> same Apps Script, marked type=testimonial. */
(function () {
  var ENDPOINT = 'https://script.google.com/macros/s/AKfycbzbO08Q6Z0pX06IhPb5lnUNLfijyzCh73M5kTqyyc85vfyDfc17CQ0ULjG1x9hkmb4E/exec';
  var f = document.getElementById('testimonial-form');
  if (!f) return;
  var btn = f.querySelector('button[type="submit"]'), st = f.querySelector('.form-status');
  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  function show(msg, cls) { st.hidden = false; st.className = 'form-status ' + cls; st.textContent = msg; }
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = new FormData(f);
    var g = function (k) { return (d.get(k) || '').trim(); };
    if (!g('name') || !g('company') || !EMAIL.test(g('email')) || !g('quote')) {
      show('Please add your name, a valid work email, your company and your feedback.', 'err');
      return;
    }
    var msg = 'TESTIMONIAL / CLIENT FEEDBACK\n\nFeedback:\n' + g('quote') +
      '\n\nResult they are happy to share: ' + (g('result') || '(none)') +
      '\nRole: ' + (g('role') || '(not given)') +
      '\nPermission to publish with name, role and company: ' + (d.get('consent') ? 'YES' : 'NO, do not publish') +
      '\n\n[Sent from: ' + location.pathname + ']';
    var body = new URLSearchParams({ name: g('name'), email: g('email'), company: g('company'),
      market: 'Testimonial', type: 'testimonial', message: msg, website: g('website') });
    btn.disabled = true; show('Sending...', '');
    fetch(ENDPOINT, { method: 'POST', body: body })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (!j.ok) throw new Error(j.error || 'Failed');
        f.reset();
        show('Thank you, ' + g('name') + '. The team has your feedback' + (d.get('consent') ? ' and will email you the final wording before anything is published.' : '.'), 'ok');
      })
      .catch(function () { show('Something went wrong. You can also email ghanshyam@gtmmanagers.com.', 'err'); })
      .then(function () { btn.disabled = false; });
  });
})();
