# Lead form backend (Google Apps Script)

The site is static (GitHub Pages), so it cannot hold an email password. The form posts to a
Google Apps Script web app that runs **as ghanshyam@gtmmanagers.com** and sends via Gmail.
No SMTP / app password is needed or stored.

What it sends on every signup:

| Email | To | CC | Reply-To |
|---|---|---|---|
| Lead notification (`templates/lead.html`) | ghanshyam@gtmmanagers.com | albin@, maneet@, alan@, ghanshyam@lal10.com | the lead |
| Client confirmation (`templates/client.html`) | the person who signed up only | none | ghanshyam@gtmmanagers.com |

## One-time deploy (about 3 minutes)

1. Signed in as **ghanshyam@gtmmanagers.com**, open https://script.new
2. Name the project `GTM Managers form`.
3. Replace `Code.gs` with the contents of `backend/Code.gs`.
4. Add a file (+ > Script) named `Templates` and paste `backend/Templates.gs`.
5. Select `testSend` in the toolbar and click **Run**, then approve the Gmail permission.
   Both sample emails should arrive (lead email to the team, confirmation to ghanshyam@gtmmanagers.com).
6. **Deploy > New deployment > Web app**: Execute as **Me**, Who has access **Anyone**. Deploy and copy the `/exec` URL.
7. In `index.html`, set `const LEAD_ENDPOINT = '<that URL>';`, commit and push. GitHub Pages redeploys automatically.

Until step 7, the form falls back to opening a pre-filled email to ghanshyam@gtmmanagers.com.

## Editing templates

Edit `templates/*.html`, then run `node backend/build-templates.js` and re-paste `Templates.gs`
into Apps Script (Deploy > Manage deployments > edit > New version).
Recipients and settings are in `CONFIG` at the top of `Code.gs`.
