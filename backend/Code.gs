/**
 * GTM Managers — "Book a GTM call" form handler (Google Apps Script web app).
 *
 * Runs as ghanshyam@gtmmanagers.com and sends mail through that Gmail account.
 * No SMTP or app password is stored anywhere: Google authorises the script itself.
 *
 *  - Internal lead email  -> TO ghanshyam@gtmmanagers.com, CC the team (Reply-To = the lead)
 *  - Client confirmation  -> TO the person who signed up only (no CC, no team addresses shown)
 *
 * Deploy: see backend/README.md
 */

const CONFIG = {
  SENDER_NAME: 'GTM Managers',
  LEAD_TO: 'ghanshyam@gtmmanagers.com',
  LEAD_CC: ['albin@lal10.com', 'maneet@lal10.com', 'alan@lal10.com', 'ghanshyam@lal10.com'],
  CLIENT_REPLY_TO: 'ghanshyam@gtmmanagers.com',
  SITE_URL: 'https://gtmmanagers.com/',
  TIMEZONE: 'Asia/Kolkata',
  TZ_LABEL: 'IST',
  // Optional: paste a Google Sheet ID to also log every lead as a row. Leave '' to skip.
  SHEET_ID: '',
  // Anti-abuse: above this many signups per hour, the team still gets every lead
  // but client confirmation emails are skipped (so the form can't be used to spam others).
  MAX_CLIENT_EMAILS_PER_HOUR: 30,
};

function doPost(e) {
  try {
    const p = (e && e.parameter) || {};
    // Honeypot: real people never fill this hidden field.
    if (p.website) return json_({ ok: true });

    const lead = {
      name: clean_(p.name, 120),
      email: clean_(p.email, 200).toLowerCase(),
      company: clean_(p.company, 160),
      market: clean_(p.market, 80),
      message: clean_(p.message, 4000),
      type: clean_(p.type, 20),
    };
    const isTestimonial = lead.type === 'testimonial';
    if (!lead.name || !lead.company || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(lead.email)) {
      return json_({ ok: false, error: 'Please add your name, a valid work email and your company.' });
    }

    // Basic rate limit: one submission per email per 60 seconds.
    const cache = CacheService.getScriptCache();
    const key = 'lead:' + lead.email;
    if (cache.get(key)) return json_({ ok: true });
    cache.put(key, '1', 60);

    const sendClient = underHourlyCap_(cache);
    lead.capped = !sendClient;

    const submittedAt = Utilities.formatDate(new Date(), CONFIG.TIMEZONE, "d MMM yyyy, h:mm a") + ' ' + CONFIG.TZ_LABEL;
    const vars = {
      name: esc_(lead.name),
      email: esc_(lead.email),
      company: esc_(lead.company),
      market: esc_(lead.market || 'Not specified'),
      message: lead.message ? esc_(lead.message).replace(/\n/g, '<br>') : '<span style="color:#6B7280;">(left blank)</span>',
      submitted_at: esc_(submittedAt),
      site_url: CONFIG.SITE_URL,
    };

    // 1) Internal lead notification — team only.
    GmailApp.sendEmail(
      CONFIG.LEAD_TO,
      (isTestimonial ? 'New testimonial / client feedback: ' : 'New lead: ') + lead.name + ', ' + lead.company + ' (' + (lead.market || 'n/a') + ')',
      leadText_(lead, submittedAt),
      {
        name: CONFIG.SENDER_NAME + ' Website',
        cc: CONFIG.LEAD_CC.join(','),
        replyTo: lead.email,
        htmlBody: fill_(LEAD_HTML, vars),
      }
    );

    // 2) Client confirmation — only to the person who signed up (skipped if hourly cap is hit).
    if (sendClient && isTestimonial) GmailApp.sendEmail(
      lead.email,
      'Thank you for your feedback | GTM Managers',
      'Thanks, ' + lead.name + '. The team has your feedback. If you agreed to let us publish it, we will email you the exact wording for approval before anything goes live.

The GTM Managers team',
      { name: CONFIG.SENDER_NAME, replyTo: CONFIG.CLIENT_REPLY_TO }
    );
    else if (sendClient) GmailApp.sendEmail(
      lead.email,
      'We received your request | GTM Managers',
      'Thanks, ' + lead.name + '. We have your request. A GTM manager will email you to arrange a time.\n\n' +
        'Company: ' + lead.company + '\nTarget market: ' + (lead.market || 'Not specified') + '\n\n' +
        'Want to add something before the call? Just reply to this email.\n\nThe GTM Managers team',
      {
        name: CONFIG.SENDER_NAME,
        replyTo: CONFIG.CLIENT_REPLY_TO,
        htmlBody: fill_(CLIENT_HTML, vars),
      }
    );

    if (CONFIG.SHEET_ID) {
      try {
        SpreadsheetApp.openById(CONFIG.SHEET_ID).getSheets()[0]
          .appendRow([submittedAt, lead.name, lead.email, lead.company, lead.market, lead.message]);
      } catch (err) { console.error('Sheet log failed: ' + err); }
    }

    return json_({ ok: true });
  } catch (err) {
    console.error(err);
    return json_({ ok: false, error: 'Something went wrong. Please email ghanshyam@gtmmanagers.com.' });
  }
}

function doGet() {
  return json_({ ok: true, service: 'gtmmanagers-form' });
}

/** Run once from the editor to authorise Gmail and send yourself both sample emails. */
function testSend() {
  doPost({ parameter: {
    name: 'Test Person', email: CONFIG.LEAD_TO, company: 'Test Co',
    market: 'United States', message: 'Testing the form.\nSecond line.',
  } });
}

// ---------- helpers ----------
function underHourlyCap_(cache) {
  const lock = LockService.getScriptLock();
  lock.waitLock(5000);
  try {
    const k = 'hour:' + Utilities.formatDate(new Date(), 'UTC', 'yyyyMMddHH');
    const n = Number(cache.get(k) || 0) + 1;
    cache.put(k, String(n), 3700);
    return n <= CONFIG.MAX_CLIENT_EMAILS_PER_HOUR;
  } finally { lock.releaseLock(); }
}
function clean_(v, max) { return String(v == null ? '' : v).replace(/\r/g, '').trim().slice(0, max); }
function esc_(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}
function fill_(tpl, vars) { return tpl.replace(/\{\{(\w+)\}\}/g, (m, k) => (k in vars ? vars[k] : m)); }
function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
function leadText_(l, at) {
  return (l.capped ? '[Hourly cap reached: no confirmation was sent to this lead]\n\n' : '') +
    'New signup from the "Book a GTM call" form\n\n' +
    'Name: ' + l.name + '\nWork email: ' + l.email + '\nCompany: ' + l.company +
    '\nTarget market: ' + l.market + '\nSubmitted: ' + at + '\n\nWhat they sell, and to whom:\n' + l.message;
}
