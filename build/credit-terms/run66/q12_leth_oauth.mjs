// q12_leth_oauth.mjs — 7 Dec 2026, run 66: connect Staging Lethbridge - 4310 (no QuickBooks connection) to sandbox "CAN Staging" by opening the location's own
// Intuit connect link (data.authUrl of /api/bookkeeping/integration, kept in /tmp only; Staging hides the Settings > QuickBooks page). Intuit returns to
// app.staging.shopview.com/quickbooks-auth-code, which this browser (location = Lethbridge in localStorage) completes. QA lead 7 Dec: "CRUD anything QB or shopview".
import { stgStart } from './stglib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
const CO = process.env.COMPANY || 'CAN Staging', W = process.env.WHICH || 'stgcan'; const OUT = new URL('./q12/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const m = MV(s); const o = { where: s.where.name };
const qc = JSON.parse(fs.readFileSync(`/tmp/intuit/qb-${W}.json`, 'utf8')); await p.context().addCookies(Object.entries(qc.cookies).map(([name, value]) => ({ name, value, domain: '.intuit.com', path: '/', secure: true, sameSite: 'None' })));
await p.context().route(/accounts\.intuit\.com\/.*sign-?out|intuit\.com\/.*logout/i, (r) => r.abort());
const calls = []; p.on('response', (r) => { const u = r.url(); if (/api\.staging\.shopview\.com\/api\/(bookkeeping|quickbooks|integrations?)/i.test(u)) calls.push([r.request().method(), u.replace(/(code|realmId|state)=[^&]*/g, '$1=…').slice(0, 140), r.status()]); });
const txt = async () => (await p.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ');
const btns = async () => (await p.locator('button:visible, [role=button]:visible, a:visible').allInnerTexts().catch(() => [])).map((t) => t.replace(/\s+/g, ' ').trim()).filter((t) => t && t.length < 60);
try {
  const auth = fs.readFileSync('/tmp/intuit/leth-authurl.txt', 'utf8').trim();
  await p.goto(auth, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
  for (let i = 1; i <= 6 && /intuit\.com/.test(p.url()); i++) {
    o['i' + i] = { url: p.url().replace(/(state|code|client_id)=[^&]*/g, '$1=…').slice(0, 200), text: (await txt()).slice(0, 800), btns: await btns() }; await p.screenshot({ path: OUT + `i${i}.png` });
    const sel = p.locator('select:visible').first(); if (await sel.count()) { const opts = await sel.locator('option').allInnerTexts(); o['opts' + i] = opts; const pk = opts.find((x) => x.includes(CO)); if (pk) await sel.selectOption({ label: pk }); }
    const cb = p.locator('[role=combobox]:visible').first(); if (!(await sel.count()) && (await cb.count())) { await cb.click().catch(() => {}); await p.waitForTimeout(1500); o['optList' + i] = (await p.getByRole('option').allInnerTexts().catch(() => [])).slice(0, 20); const op = p.getByRole('option', { name: new RegExp('^\\s*' + CO + '\\s*$', 'i') }).first(); if (await op.count()) await op.click(); else await p.keyboard.press('Escape'); }
    const t1 = p.getByText(CO, { exact: true }).first(); if (!(await sel.count()) && !(await cb.count()) && (await t1.count())) await t1.click().catch(() => {});
    await p.waitForTimeout(1500); const go = p.getByRole('button', { name: /^(next|connect|continue|authorize|allow|yes|agree|confirm)$/i }).first(); if (!(await go.count())) { o['stop' + i] = 'no next button'; break; }
    await go.click().catch(() => {}); await p.waitForTimeout(15000);
  }
  o.landed = p.url().replace(/(state|code|realmId)=[^&]*/g, '$1=…').slice(0, 200); await p.waitForTimeout(10000); o.landedText = (await txt()).slice(0, 500); o.picLanded = await s.shot('landed');
  const af = await m.call('/api/bookkeeping/integration', null, 'GET'); o.after = { st: af.status, authUrl: !!af.j?.data?.authUrl, nCust: (af.j?.data?.customers || []).length, cust: (af.j?.data?.customers || []).slice(0, 12).map((x) => x.name), locs: (af.j?.data?.options?.locations || []).map((x) => x.name), err: af.status >= 300 ? JSON.stringify(af.j).slice(0, 200) : undefined };
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error').catch(() => ''); }
o.calls = calls; fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 5000)); await s.close(); process.exit(0);
