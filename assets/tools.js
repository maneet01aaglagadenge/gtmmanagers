/* Free tools on gtmmanagers.com. Everything runs in the visitor's browser.
   Domain checker: public DNS lookups via Google Public DNS JSON API (dns.google). Nothing is stored. */
(function () {
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }

  // ---------- Cold email domain checker ----------
  var form = document.getElementById('dns-form');
  if (form) {
    var out = document.getElementById('dns-out');
    var DKIM_SELECTORS = ['google', 'selector1', 'selector2', 'default', 'dkim', 'mail', 's1', 's2', 'k1', 'k2', 'smtp', 'mxvault', 'zoho', 'protonmail'];
    function q(name, type) {
      return fetch('https://dns.google/resolve?name=' + encodeURIComponent(name) + '&type=' + type, { headers: { accept: 'application/dns-json' } })
        .then(function (r) { return r.json(); })
        .then(function (j) { return (j.Answer || []).filter(function (a) { return a.type === (type === 'TXT' ? 16 : type === 'MX' ? 15 : a.type); }).map(function (a) { return String(a.data).replace(/^"|"$/g, '').replace(/"\s*"/g, ''); }); });
    }
    function row(status, title, detail) {
      var r = el('div', 'chk ' + status);
      r.appendChild(el('b', null, (status === 'ok' ? '✓ ' : status === 'warn' ? '! ' : '✗ ') + title));
      r.appendChild(el('span', null, detail));
      out.appendChild(r);
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var d = (form.domain.value || '').trim().toLowerCase().replace(/^https?:\/\//, '').replace(/^www\./, '').replace(/\/.*$/, '').replace(/^.*@/, '');
      if (!/^[a-z0-9.-]+\.[a-z]{2,}$/.test(d)) { out.textContent = 'Enter a domain such as company.com.'; return; }
      out.textContent = 'Checking ' + d + '...';
      Promise.all([q(d, 'MX'), q(d, 'TXT'), q('_dmarc.' + d, 'TXT')].concat(DKIM_SELECTORS.map(function (s) { return q(s + '._domainkey.' + d, 'TXT').catch(function () { return []; }); })))
        .then(function (res) {
          out.textContent = '';
          out.appendChild(el('h3', null, 'Results for ' + d));
          var mx = res[0], txt = res[1], dmarc = res[2].filter(function (t) { return /^v=DMARC1/i.test(t); }), dk = res.slice(3);
          var score = 0;
          // MX
          if (mx.length) { score++; row('ok', 'MX records found', mx.length + ' mail server(s): ' + mx.slice(0, 3).join(', ')); }
          else row('bad', 'No MX records', 'This domain cannot receive email, so replies and bounces are lost. Mailbox providers treat that as a warning sign.');
          // SPF
          var spf = txt.filter(function (t) { return /^v=spf1/i.test(t); });
          if (spf.length === 1) {
            var s = spf[0], inc = (s.match(/\b(include:|a\b|mx\b|ptr\b|exists:|redirect=)/gi) || []).length;
            if (/\+all\b/.test(s)) row('bad', 'SPF allows anyone (+all)', 'Anyone can send as this domain. Change +all to ~all or -all. Record: ' + s);
            else if (inc > 10) row('warn', 'SPF may exceed 10 DNS lookups', 'SPF fails when it needs more than 10 lookups. Found about ' + inc + ' lookup terms. Record: ' + s);
            else { score++; row('ok', 'SPF record found', s); }
          } else if (spf.length > 1) row('bad', 'More than one SPF record', 'A domain must have exactly one SPF record; two make SPF fail. Merge them into one.');
          else row('bad', 'No SPF record', 'Add a TXT record starting with v=spf1 that lists the services allowed to send for this domain.');
          // DKIM
          var found = [];
          dk.forEach(function (a, i) { if (a.some(function (t) { return /v=DKIM1|k=rsa|p=/i.test(t); })) found.push(DKIM_SELECTORS[i]); });
          if (found.length) { score++; row('ok', 'DKIM key found', 'Selector(s): ' + found.join(', ')); }
          else row('warn', 'No DKIM key found on common selectors', 'We checked ' + DKIM_SELECTORS.length + ' common selectors. Your provider may use a custom one; check its admin console. Without DKIM, Gmail and Yahoo bulk-sender rules are not met.');
          // DMARC
          if (dmarc.length === 1) {
            var p = (dmarc[0].match(/\bp=(\w+)/i) || [])[1] || '';
            score++;
            if (/^none$/i.test(p)) row('warn', 'DMARC found, policy p=none', 'Meets the minimum for Gmail and Yahoo bulk senders. Once reports look clean, consider p=quarantine. Record: ' + dmarc[0]);
            else row('ok', 'DMARC found, policy p=' + p, dmarc[0]);
            if (!/rua=/i.test(dmarc[0])) row('warn', 'DMARC has no report address (rua)', 'Add rua=mailto:... to receive reports on who sends as your domain.');
          } else if (dmarc.length > 1) row('bad', 'More than one DMARC record', 'Keep exactly one TXT record at _dmarc.' + d + '.');
          else row('bad', 'No DMARC record', 'Add a TXT record at _dmarc.' + d + ' such as v=DMARC1; p=none; rua=mailto:dmarc@' + d + '. Gmail and Yahoo require DMARC for bulk senders.');
          var sum = el('p', 'chk-sum', score + ' of 4 core checks passed. ' + (score === 4 ? 'The authentication basics are in place. Warm-up, list quality and sending volume decide the rest.' : 'Fix the items above before sending cold email from this domain.'));
          out.insertBefore(sum, out.children[1]);
          var cta = el('p', 'chk-cta');
          cta.appendChild(document.createTextNode('Never send cold email from your main domain. '));
          var a = el('a', null, 'We set up separate, warmed sending domains for you →'); a.href = '#contact';
          cta.appendChild(a); out.appendChild(cta);
        })
        .catch(function () { out.textContent = 'The DNS lookup failed. Check your connection and try again.'; });
    });
  }

  // ---------- Outbound pipeline calculator ----------
  var calc = document.getElementById('calc-form');
  if (calc) {
    var res = document.getElementById('calc-out');
    function num(n) { return Math.round(n).toLocaleString('en-US'); }
    function run() {
      var v = function (k) { return Math.max(0, parseFloat(calc[k].value) || 0); };
      var meetings = v('meetings'), reply = v('reply') / 100, pos = v('positive') / 100, book = v('book') / 100, perBox = v('perbox'), steps = Math.max(1, v('steps')), days = Math.max(1, v('days'));
      res.textContent = '';
      if (!reply || !pos || !book || !perBox) { res.textContent = 'Fill every field with a number above zero.'; return; }
      var positives = meetings / book, replies = positives / pos, prospects = replies / reply, emails = prospects * steps, boxes = emails / (perBox * days);
      [['Prospects to contact each month', num(prospects)], ['Emails sent each month (all steps)', num(emails)], ['Replies you should expect', num(replies)], ['Positive replies', num(positives)], ['Sending mailboxes needed', Math.ceil(boxes) + ' (at ' + perBox + ' emails a day each)'], ['Sending domains needed', Math.ceil(boxes / 3) + ' (at 3 mailboxes per domain)']].forEach(function (r) {
        var d = el('div', 'calc-row'); d.appendChild(el('span', null, r[0])); d.appendChild(el('b', null, r[1])); res.appendChild(d);
      });
    }
    calc.addEventListener('input', run); calc.addEventListener('submit', function (e) { e.preventDefault(); run(); }); run();
  }
})();
