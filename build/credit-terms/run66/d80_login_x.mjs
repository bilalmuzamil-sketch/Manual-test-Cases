// d80_login_x.mjs — 4 Dec 2026: read-only check after d76 landed on Google's sign-in page: does the saved QA-site session still open the app?
import { qaStart } from './qalib.mjs'; import fs from 'fs';
const OUT = new URL('./d80/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = {};
for (const path of ['/workorders', '/administration/credit-terms']) { await p.goto(`https://${s.HOST}${path}`, { waitUntil: 'domcontentloaded' }).catch(() => {}); await p.waitForTimeout(7000); o[path] = { url: p.url().replace(/[?#].*/, ''), text: (await p.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 120) }; await s.shot(path.replace(/\W+/g, '-')); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await s.close(); process.exit(0);
