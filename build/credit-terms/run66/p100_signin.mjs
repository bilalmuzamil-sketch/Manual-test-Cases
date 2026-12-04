// p100_signin.mjs — 4 Dec 2026: prove the new QA-site cookies work (Credit Terms page opens, not Google sign-in). Read only.
import { qaStart } from './qalib.mjs';
process.env.TZID = 'America/Edmonton';
const s = await qaStart(new URL('./p100/', import.meta.url).pathname); const p = s.page;
await p.goto(`https://${s.HOST}/administration/credit-terms`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000);
const t = (await p.locator('body').innerText()).replace(/\s+/g, ' ');
console.log(JSON.stringify({ url: p.url().replace(/\?.*/, ''), google: /accounts\.google/.test(p.url()), title: t.slice(0, 120), header: (await p.locator('header').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(-40), pic: await s.shot('signin') }));
await s.close(); process.exit(0);
