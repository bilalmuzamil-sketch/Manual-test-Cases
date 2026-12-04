// t1.mjs — run 66 item 333749 (case 723865): Credit Terms sits under Payment Methods in Settings and opens on Active.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
const OUT = new URL('./t1/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = { hosts: s.hosts };
o.url0 = p.url(); o.signedIn = !/login/i.test(p.url()); o.pic0 = await s.shot('workorders');
await p.locator('header').getByText(/South Dallas|AS$/).last().click().catch(() => {}); await p.waitForTimeout(1500); o.menu = (await p.locator('.q-menu').last().innerText().catch(() => '')).split('\n').map((x) => x.trim()).filter(Boolean).slice(0, 20);
await p.locator('.q-menu').last().getByText('Settings', { exact: true }).first().click().catch((e) => { o.menuErr = String(e).slice(0, 150); }); await p.waitForTimeout(5000); o.urlS = p.url(); /* the test's route: location name + initials at the top right, then Settings */
o.nav = await p.evaluate(() => { const t = [...document.querySelectorAll('aside, nav, .q-drawer')].map((e) => e.innerText).join('\n'); return t.split('\n').map((x) => x.trim()).filter(Boolean).slice(0, 80); });
o.pic1 = await s.shot('settings-menu');
const link = p.getByText('Credit Terms', { exact: true }).first(); o.found = await link.count(); if (o.found) { const b = await link.boundingBox(); o.linkBox = b; const pm = p.getByText('Payment Methods', { exact: true }).first(); o.pmBox = (await pm.count()) ? await pm.boundingBox() : null;
  await link.click(); await p.waitForTimeout(5000); o.url2 = p.url(); o.main = (await p.locator('main').innerText()).split('\n').map((x) => x.trim()).filter(Boolean).slice(0, 25);
  o.h = await p.evaluate(() => [...document.querySelectorAll('main h1, main h2, main .text-h5, main .text-h6')].map((e) => e.innerText.trim()).slice(0, 4));
  o.btns = await p.evaluate(() => [...document.querySelectorAll('main button')].map((b) => [b.innerText.replace(/\s+/g, ' ').trim(), b.getAttribute('aria-label'), b.className.includes('primary') || getComputedStyle(b).backgroundColor, Math.round(b.getBoundingClientRect().x), Math.round(b.getBoundingClientRect().y)]).slice(0, 12));
  o.tabs = await p.evaluate(() => [...document.querySelectorAll('[role=tab], .q-tab')].map((t) => [t.innerText.replace(/\s+/g, ' ').trim(), t.getAttribute('aria-selected'), t.className.includes('active')]));
  o.pic2 = await s.shot('credit-terms'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3500)); await s.close(); process.exit(0);
