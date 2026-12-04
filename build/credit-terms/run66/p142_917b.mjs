// p142_917b.mjs — as p141 but user B = Tech on the Admin role (Technician cannot open customer pages); Tech put back on Technician and read back.
// p141_917.mjs — 4 Dec 2026, run 66 333917 retest. Production (p140) confirms a work order is kept to its own location (another location's link → "WorkOrder not found",
// search finds nothing), the same as this QA site — so steps 3-4 cannot open the Finance tab from location B. The due date of invoice A (S36781-19700, Oct 5, 2026,
// term "ZZ S7 917 D10 7146", due Nov 10, 2026) is read from location B (Fort Worth) on the screens that do show it there: the customer's statement (customer page >
// Invoices > print statement, the same API call) and A/R Aging Detail — as Admin and as user B (Tech, on its own role). Baseline at South Dallas first.
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import { RL } from './rolelib.mjs'; import fs from 'fs'; import { execSync } from 'child_process';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p142/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const o = {}; const SD = 'b3c8c820-f815-4cf1-8938-10956c5ee71a', FW = 'f8a8b802-7780-4b16-bf10-343caeb616b2', CUST = 'db32f112-317b-4a9d-9ba2-9054ed7f82a2';
const read = async (s, who, loc, tag) => { const p = s.page; const m = MV(s); const r = {}; r.sw = (await m.call('/api/iam/change-location', { workplace_id: loc, workplace_timezone: 'America/Edmonton' })).status;
  await p.goto(`https://${s.HOST}/customers/${CUST}/invoices`, { waitUntil: 'domcontentloaded' }); await p.evaluate((l) => localStorage.setItem('location', JSON.stringify(l)), loc); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000);
  r.header = (await p.locator('header').innerText()).replace(/\s+/g, ' ').match(/(South Dallas|Fort Worth)[^ ]* ?[^ ]*/)?.[0]; r.row = (await p.locator('main tbody tr').filter({ hasText: '19700' }).first().innerText().catch(() => '')).replace(/\s+/g, ' '); r.pic = await s.shot(tag + '-invoices');
  const pr = await p.context().request.get(`https://${s.HOST.replace('.qa.shopview.com', 'api.qa.shopview.com')}/api/customers/${CUST}/statement-pdf`, { headers: { 'x-location-id': loc, Accept: 'application/pdf' } }); r.pdf = pr.status();
  if (pr.status() === 200) { const f = OUT + tag + '-statement.pdf'; fs.writeFileSync(f, await pr.body()); const tx = execSync(`pdftotext -layout '${f}' -`, { encoding: 'utf8' }); r.line = tx.split('\n').filter((x) => /19700/.test(x)).map((x) => x.replace(/\s+/g, ' ').trim()); r.heads = tx.split('\n').filter((x) => /Due|Date/i.test(x)).map((x) => x.replace(/\s+/g, ' ').trim()).slice(0, 3); try { execSync(`pdftoppm -png -r 110 -f 1 -l 1 '${f}' '${OUT}${tag}-statement'`); r.png = OUT + tag + '-statement-1.png'; } catch {} }
  await p.goto(`https://${s.HOST}/reports/ar-aging-detail`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); const t = (await p.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' '); r.aging = (t.match(/.{0,80}19700.{0,80}/) || [])[0] || 'S36781-19700 not in the first screen'; r.agingPic = await s.shot(tag + '-ar-aging-detail');
  o[tag] = r; fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); };
const s = await qaStart(OUT); const p = s.page; const rl = RL(s);
const pick = async (email, name) => { const d = await rl.openStaff(email); const f = d.locator('.q-field:has(.q-field__label:text-is("Role"))').first(); await f.click(); await p.waitForTimeout(1500);
  const re = new RegExp('^\\s*(check\\s*)?' + name.replace(/[/]/g, '\\/') + '\\s*$'); let opt = p.locator('.q-menu:visible .q-item').filter({ hasText: re }).first();
  for (let k = 0; k < 20 && !(await opt.count()); k++) { const b = await p.locator('.q-menu:visible').last().boundingBox(); if (!b) break; await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await p.mouse.wheel(0, 250); await p.waitForTimeout(250); opt = p.locator('.q-menu:visible .q-item').filter({ hasText: re }).first(); }
  const found = await opt.count(); if (found) { await opt.click(); await p.waitForTimeout(800); await d.locator('button').filter({ hasText: /Save/ }).last().click(); await p.waitForTimeout(3500); } else await p.keyboard.press('Escape');
  await p.goto(`https://${s.HOST}/administration/staff?search=${encodeURIComponent(email)}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000); return { found, row: (await p.locator('main tbody tr', { hasText: email }).first().innerText()).replace(/\s+/g, ' ') }; };

try { o.assign = await pick('tech@shopview.com', 'Admin');
process.env.QL = 'Tech'; const t = await qaStart(OUT + 'tech/'); try { await read(t, 'Tech', FW, 'fw-techadmin'); } catch (e) { o.ERRt = String(e).slice(0, 200); } await t.close(); process.env.QL = 'Admin'; } catch (e) { o.ERR = String(e).slice(0, 200); }
try { o.back = await pick('tech@shopview.com', 'Technician'); } catch (e) { o.backErr = String(e).slice(0, 160); } await s.close();
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 4000)); process.exit(0);
