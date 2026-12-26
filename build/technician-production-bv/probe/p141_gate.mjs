// Look only: what the site shows without the saved sign-in, and with it.
import { createRequire } from 'module'; import fs from 'fs'; const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch(), raw = fs.readFileSync('/tmp/qa-cookies/sv13755-sso.txt', 'utf8').trim(), v = raw.replace(/^sv_sso_session=/, '');
await Promise.all([['no cookie', null], ['cookie', v]].map(async ([n, c]) => { const x = await b.newContext({ viewport: { width: 1300, height: 800 } }); if (c) await x.addCookies(['sv13755.qa.shopview.com', 'sv13755api.qa.shopview.com'].map(d => ({ name: 'sv_sso_session', value: c, domain: d, path: '/', secure: true })));
  const p = await x.newPage(); await p.goto('https://sv13755.qa.shopview.com/', { timeout: 40000 }).catch(e => console.log(n, e.message.slice(0, 80))); await p.waitForTimeout(12000); console.log('##', n, p.url().replace(/\?.*/, ''), '|', (await p.locator('body').innerText()).replace(/\s+/g, ' ').replace(/[\w.+-]+@[\w.-]+/g, '<email>').slice(0, 400), '| inputs', await p.locator('input:visible').evaluateAll(e => e.map(i => i.type))); }));
await b.close();
