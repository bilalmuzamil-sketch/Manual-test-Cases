// q14_devportal.mjs — 7 Dec 2026: sandbox companies are opened from Intuit's developer portal (Dashboard > Sandboxes). With the QA lead's Intuit session, read the
// sandbox list (names, company ids, "Go to company" links) and the avatar menu in the sandbox (Switch company?). Read-only.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const OUT = new URL('./qb/q14/', import.meta.url).pathname; const q = await qbStart(OUT, process.env.WHICH || 'stgcan'); const p = q.page; const o = {};
try {
  for (const u of ['https://developer.intuit.com/app/developer/sandbox', 'https://developer.intuit.com/app/developer/dashboard']) { await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(16000);
    o[u] = { url: p.url().slice(0, 140), text: (await q.text()).slice(0, 1500), links: await p.evaluate(() => [...document.querySelectorAll('a')].map((a) => [a.innerText.trim().slice(0, 40), a.href]).filter((x) => /qbo|company|sandbox/i.test(x.join(' '))).slice(0, 30)) }; await q.shot(u.split('/').pop()); }
  await p.goto('https://sandbox.qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(14000);
  const av = p.locator('button[aria-label*="rofile" i], button[aria-label*="ccount" i], [data-testid*="profile" i]').first(); o.av = await av.count(); if (o.av) { await av.click(); await p.waitForTimeout(3000); o.avMenu = (await q.text()).slice(-1200); await q.shot('avatar-menu'); }
} catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 7000)); await q.close(); process.exit(0);
