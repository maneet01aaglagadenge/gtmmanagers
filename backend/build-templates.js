// Regenerates Templates.gs from templates/*.html. Run: node backend/build-templates.js
const fs = require('fs'), path = require('path');
const dir = __dirname, read = (f) => fs.readFileSync(path.join(dir, 'templates', f), 'utf8');
const out = '// AUTO-GENERATED from backend/templates/*.html by build-templates.js. Edit the .html files, not this.\n' +
  'const CLIENT_HTML = ' + JSON.stringify(read('client.html')) + ';\n\n' +
  'const LEAD_HTML = ' + JSON.stringify(read('lead.html')) + ';\n';
fs.writeFileSync(path.join(dir, 'Templates.gs'), out);
console.log('Templates.gs written');
