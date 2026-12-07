// q11_stg_connect.mjs — 7 Dec 2026, run 66: connect the UNCONNECTED Staging location "Staging Lethbridge - 4310" (authUrl set, 0 QB customers) to the QuickBooks
// sandbox company "CAN Staging", which the QA lead's Intuit session can read — so the QuickBooks tests run on the released Staging build against a company we can see.
// QA lead 7 Dec: "CRUD anything QB or shopview environments they way you need". The location's view is set in this browser only (localStorage + x-location-id); the
// QA lead's server-side location is not switched. Every screen is pictured. STAGE=look stops at Intuit's first screen.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const ST = process.env.STAGE || 'connect', CO = process.env.COMPANY || 'CAN Staging', W = process.env.WHICH || 'stgcan';
const OUT = new URL(`./q11-${ST}/`, import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = { where: s.where.name, stage: ST };
const qc = JSON.parse(fs.readFileSync(`/tmp/intuit/qb-${W}.json`, 'utf8')); await p.context().addCookies(Object.entries(qc.cookies).map(([name, value]) => ({ name, value, domain: '.intuit.com', path: '/', secure: true, sameSite: 'None' })));
await p.context().route(/accounts\.intuit\.com\/.*sign-?out|intuit\.com\/.*logout/i, (r) => r.abort());
const txt = async (pg) => (await pg.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ');
const btns = async (pg) => (await pg.locator('button:visible, a:visible, [role=button]:visible').allInnerTexts().catch(() => [])).map((t) => t.replace(/\s+/g, ' ').trim()).filter((t) => t && t.length < 60);
const red = (x) => JSON.stringify(x).replace(/"([a-z_]*token[a-z_]*)"\s*:\s*"[^"]*"/gi, '"$1":"<hidden>"');
try {
  const before = await s.call('/api/bookkeeping/integration', null, 'GET'); o.before = { st: before.status, authUrl: !!before.j?.data?.authUrl, nCust: (before.j?.data?.customers || []).length };
  await p.goto(`https://${s.HOST}/administration/quickbooks`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000);
  o.page = (await txt(p)).replace(/^.*?QuickBooks/, 'QuickBooks').slice(0, 500); o.btns = await btns(p); o.pic1 = await s.shot('lethbridge-qb-settings');
  const con = p.locator('button:visible, a:visible, img:visible').filter({ hasText: /connect/i }).first(); const img = p.locator('img[alt*="onnect" i]:visible, [class*="connect" i]:visible').first();
  const target = (await con.count()) ? con : img; o.hasConnect = await target.count();
  if (o.hasConnect) {
    const [pop] = await Promise.all([p.context().waitForEvent('page', { timeout: 20000 }).catch(() => null), target.click({ timeout: 10000 }).catch((e) => { o.clickErr = String(e).slice(0, 200); })]);
    const ip = pop || p; await ip.waitForLoadState('domcontentloaded').catch(() => {}); await ip.waitForTimeout(15000);
    o.i1 = { url: ip.url().replace(/state=[^&]*/, 'state=…').slice(0, 220), text: (await txt(ip)).slice(0, 900), btns: await btns(ip) }; await ip.screenshot({ path: OUT + 'i1.png' }).catch(() => {});
    if (ST === 'connect') for (let i = 0; i < 5 && /intuit\.com/.test(ip.url()); i++) {
      const dd = ip.locator('select:visible').first(); if (await dd.count()) { const opts = await dd.locator('option').allInnerTexts(); o['opts' + i] = opts; const pick = opts.find((x) => x.includes(CO)); if (pick) await dd.selectOption({ label: pick }); }
      const comboIn = ip.locator('[role=combobox]:visible, input[aria-haspopup]:visible').first(); if (!(await dd.count()) && (await comboIn.count())) { await comboIn.click().catch(() => {}); await ip.waitForTimeout(1500); const opt = ip.getByRole('option', { name: new RegExp(CO, 'i') }).first(); if (await opt.count()) await opt.click(); }
      const pickTxt = ip.getByText(CO, { exact: true }).first(); if (await pickTxt.count()) await pickTxt.click().catch(() => {}); await ip.waitForTimeout(1500);
      const go = ip.getByRole('button', { name: /^(next|connect|continue|authorize|allow|yes)$/i }).first(); if (!(await go.count())) break; await go.click().catch(() => {});
      await ip.waitForTimeout(14000); o['i' + (i + 2)] = { url: ip.url().replace(/(state|code)=[^&]*/g, '$1=…').slice(0, 220), text: (await txt(ip)).slice(0, 700), btns: await btns(ip) }; await ip.screenshot({ path: OUT + `i${i + 2}.png` }).catch(() => {});
    }
    o.finalUrl = ip.url().replace(/(state|code|realmId)=[^&]*/g, '$1=…').slice(0, 200);
    await p.bringToFront(); await p.goto(`https://${s.HOST}/administration/quickbooks`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(10000); o.after = (await txt(p)).replace(/^.*?QuickBooks/, 'QuickBooks').slice(0, 500); o.pic2 = await s.shot('lethbridge-qb-after');
    const af = await s.call('/api/bookkeeping/integration', null, 'GET'); o.afterInteg = { st: af.status, authUrl: !!af.j?.data?.authUrl, nCust: (af.j?.data?.customers || []).length, cust5: (af.j?.data?.customers || []).slice(0, 8).map((x) => x.name), locs: (af.j?.data?.options?.locations || []).map((x) => x.name) };
  }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error').catch(() => ''); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 5000)); await s.close(); process.exit(0);
