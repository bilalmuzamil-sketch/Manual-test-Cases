// q08_qa_connect.mjs — 7 Dec 2026, run 66: connect the QA site (sv-11638) to a QuickBooks SANDBOX company with the QA lead's Intuit session (cookies /tmp/intuit/qb-<W>.json),
// so the QuickBooks tests run on a site we control (Staging's own company is not in any session we hold). STAGE=look → read Settings > QuickBooks + buttons only;
// STAGE=connect → click Disconnect/Connect, follow Intuit's consent screen (pick COMPANY, default "CAN Staging"), come back, read the state. No Intuit sign-in is ever typed.
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton'; const ST = process.env.STAGE || 'look', W = process.env.WHICH || 'stgcan', CO = process.env.COMPANY || 'CAN Staging';
const OUT = new URL(`./q08-${ST}/`, import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const m = MV(s); const o = { stage: ST };
const qc = JSON.parse(fs.readFileSync(`/tmp/intuit/qb-${W}.json`, 'utf8')); await s.ctx.addCookies(Object.entries(qc.cookies).map(([name, value]) => ({ name, value, domain: '.intuit.com', path: '/', secure: true, sameSite: 'None' })));
await s.ctx.route(/accounts\.intuit\.com\/.*sign-?out|intuit\.com\/.*logout/i, (r) => r.abort());
const red = (x) => JSON.stringify(x).replace(/"(access|refresh)_?token[^"]*"\s*:\s*"[^"]*"/gi, '"$1":"<hidden>"');
const btns = async (pg) => (await pg.locator('button:visible, a:visible').allInnerTexts().catch(() => [])).map((t) => t.replace(/\s+/g, ' ').trim()).filter((t) => t && t.length < 50);
const txt = async (pg) => (await pg.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ');
try {
  await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => { localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); }); await p.waitForTimeout(2500);
  o.integ = red((await m.call('/api/bookkeeping/integration', null, 'GET')).j).slice(0, 900);
  await p.goto(`https://${s.HOST}/administration/quickbooks`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000);
  o.qbText = (await txt(p)).replace(/^.*?QuickBooks/, 'QuickBooks').slice(0, 700); o.btns = await btns(p); o.pic1 = await s.shot('qb-settings');
  if (ST === 'connect') {
    const dis = p.getByRole('button', { name: /disconnect/i }).first();
    if (await dis.count()) { await dis.click(); await p.waitForTimeout(2500); o.disDlg = (await txt(p)).slice(-500); o.picDis = await s.shot('disconnect-dialog'); const ok = p.locator('[role=dialog] button, .q-dialog button').filter({ hasText: /disconnect|yes|confirm|ok/i }).last(); if (await ok.count()) { await ok.click(); await p.waitForTimeout(8000); } o.afterDis = (await txt(p)).replace(/^.*?QuickBooks/, 'QuickBooks').slice(0, 400); o.picAfterDis = await s.shot('after-disconnect'); }
    const con = p.locator('button:visible, a:visible, img[alt*="connect" i]').filter({ hasText: /connect to quickbooks|^connect$/i }).first();
    const conImg = p.locator('img[alt*="Connect" i], [class*="connect" i] img').first();
    const [pop] = await Promise.all([s.ctx.waitForEvent('page', { timeout: 20000 }).catch(() => null), (await con.count() ? con : conImg).click({ timeout: 10000 }).catch((e) => { o.clickErr = String(e).slice(0, 200); })]);
    const ip = pop || p; await ip.waitForLoadState('domcontentloaded').catch(() => {}); await ip.waitForTimeout(15000);
    o.intuit1 = { url: ip.url().slice(0, 160), text: (await txt(ip)).slice(0, 900), btns: await btns(ip) }; o.picI1 = await ip.screenshot({ path: OUT + 'i1.png' }).then(() => OUT + 'i1.png');
    // company picker: Intuit shows a list/dropdown of companies, then "Next"/"Connect"
    for (let i = 0; i < 4 && /intuit\.com/.test(ip.url()); i++) {
      const pick = ip.getByText(CO, { exact: false }).first(); if (await pick.count()) { await pick.click().catch(() => {}); await ip.waitForTimeout(2500); }
      const go = ip.getByRole('button', { name: /^(next|connect|continue|authorize)$/i }).first(); if (await go.count()) { await go.click().catch(() => {}); } else break;
      await ip.waitForTimeout(12000); o['intuit' + (i + 2)] = { url: ip.url().slice(0, 160), text: (await txt(ip)).slice(0, 700), btns: await btns(ip) }; await ip.screenshot({ path: OUT + `i${i + 2}.png` }).catch(() => {});
    }
    o.finalUrl = ip.url().slice(0, 200);
    await p.bringToFront(); await p.goto(`https://${s.HOST}/administration/quickbooks`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(10000); o.after = (await txt(p)).replace(/^.*?QuickBooks/, 'QuickBooks').slice(0, 600); o.picAfter = await s.shot('qb-after');
    o.integAfter = red((await m.call('/api/bookkeeping/integration', null, 'GET')).j).slice(0, 900);
  }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error').catch(() => ''); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 6000)); await s.close(); process.exit(0);
