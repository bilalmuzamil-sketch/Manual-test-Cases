// p148_alive.mjs — 7 Dec 2026: is the QA-site sign-in (renewed by the QA lead) alive? Reads the signed-in user and the build line on screen.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
const OUT = new URL('./p148/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = {};
try { await p.goto(`https://${s.HOST}/workorders`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); o.url = p.url().replace(/^https:\/\/[^/]+/, ''); o.header = (await p.locator('header').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(-60);
  o.me = await p.evaluate(async (h) => { const r = await fetch(`https://${h}/api/auth/me/fe-permissions`, { credentials: 'include' }); return r.status; }, s.HOST.replace('.qa.shopview.com', 'api.qa.shopview.com'));
  o.build = (await p.evaluate(() => document.body.innerText)).match(/v\d{2}\.\d+\.\d+-[0-9a-f]{7}/)?.[0] || 'not on this screen'; o.pic = await s.shot('alive'); } catch (e) { o.ERR = String(e).slice(0, 200); }
console.log(JSON.stringify(o)); await s.close(); process.exit(0);
