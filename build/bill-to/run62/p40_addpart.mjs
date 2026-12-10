// p40_addpart.mjs — 10 Dec 2026, Bill To 296630: why "Save & Close" in the part sale's Add Part window does not save (s03b). Opens part sale S3-9,
// Add Part, picks the first part, fills Quantity and the Inventory Amount, presses Save & Close, records every input, validation text and POST.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed03b.json')); const u = await ui(); const { p, menuItems, norm } = u; const o = {}; const posts = [];
p.on('request', (r) => { if (r.method() !== 'GET' && /api/.test(r.url())) posts.push({ m: r.method(), url: r.url().replace(/https:\/\/[^/]+/, ''), body: (r.postData() || '').slice(0, 600) }); });
p.on('response', async (r) => { if (r.request().method() !== 'GET' && /api/.test(r.url())) posts.push({ status: r.status(), url: r.url().replace(/https:\/\/[^/]+/, ''), txt: (await r.text().catch(() => '')).slice(0, 300) }); });
await u.openJob(`/parts/part-sale/${S['S3-9'].id}/part-requests`); await p.waitForTimeout(2500);
await p.locator('main button').filter({ hasText: /Add Part/ }).first().click(); await p.waitForTimeout(2500); const d = p.locator('.q-dialog:visible').last();
const inp = d.locator('label').filter({ hasText: /Part/ }).first().locator('input'); await inp.click(); await inp.fill('a'); await p.waitForTimeout(3000); await p.locator('.q-menu:visible .q-item').first().click(); await p.waitForTimeout(2500);
o.inputs = await d.locator('input').evaluateAll((es) => es.map((e) => ({ type: e.type, val: e.value, aria: e.getAttribute('aria-label'), label: e.closest('label')?.innerText.replace(/\s+/g, ' ').slice(0, 40) || null, td: !!e.closest('td'), vis: !!(e.offsetWidth || e.offsetHeight) })));
const q = d.locator('label').filter({ hasText: /^\s*Quantity/ }).first().locator('input'); if (await q.count()) { await q.fill('1'); await q.press('Tab'); }
const am = d.locator('td input:visible').last(); o.amCount = await d.locator('td input:visible').count(); await am.click(); await am.fill('1'); await am.press('Tab'); await p.waitForTimeout(1000);
o.before = await d.locator('input').evaluateAll((es) => es.map((e) => e.value)); await p.screenshot({ path: 'p40-before.png' });
o.btns = await p.locator('.q-dialog').last().locator('button, [role=button], .q-btn').evaluateAll((es) => es.map((e) => e.tagName + ':' + JSON.stringify(e.textContent.trim())));
  const sc = p.getByText(/Save\s*&\s*Close/i).last(); o.scCount = await p.getByText(/Save\s*&\s*Close/i).count(); o.clickErr = await sc.click({ timeout: 8000 }).then(() => null).catch((e) => String(e).slice(0, 500)); await p.waitForTimeout(5000);
o.after = { dialogs: await p.locator('.q-dialog:visible').count(), errs: (await p.locator('.q-field--error, .q-field__messages:visible').allInnerTexts()).map(norm).filter(Boolean), toasts: (await p.locator('.q-notification').allInnerTexts()).map(norm) };
await p.screenshot({ path: 'p40-after.png' }); o.posts = posts; o.rows = await p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).slice(0, 5));
fs.writeFileSync('p40.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3500)); process.exit(0);
