// p83_qbmap.mjs — 10 Dec 2026, Bill To run 62 section 16 unblock: qb1 Fort Worth Fleet Center is connected to the QuickBooks sandbox company "QA 1 CA" but
// its Settings → QuickBooks mappings point at ids of ANOTHER company (Account Receivable → "(Expense) Professional Fees", Inventory Asset / Cost of Parts /
// deposit and fee items / class → ids that do not exist) — every invoice since lands on the Unexported report ("System Failure Error", "account … no
// longer exists", …). This re-maps every row to the matching QA 1 CA record with the same call the page's Save sends (PUT /api/bookkeeping/settings
// {settings:[{key,sectionKey,id,classId?,applyClass…?,cogsAccountId?}], toggles}). The settings BEFORE are kept in p83/before.json (restore = send them back).
// MODE=dry prints the payload only. Usage: [MODE=dry] node p83_qbmap.mjs
import { session } from './btapi.mjs'; import fs from 'fs';
const a = await session(); fs.mkdirSync('p83', { recursive: true }); const before = (await a.call('/api/bookkeeping/integration')).j?.data;
const strip = (x) => JSON.parse(JSON.stringify(x).replace(/"[a-zA-Z_]*[tT]oken[a-zA-Z_]*":"[^"]*"/g, '"token":"…"')); if (!fs.existsSync('p83/before.json')) fs.writeFileSync('p83/before.json', JSON.stringify(strip({ collection: before.collection, toggles: before.toggles }), null, 1));
const CLASS = '200200000000000016357' /* Admin */, COGS = '84';
const ACC = { accountReceivableId: '32', inventoryAssetId: '85', receivedPaymentsId: '26', refundsPaidFromId: '38', costOfPartsId: COGS, costOfPartsTaxId: COGS, customerDepositsLiabilityId: '1150040000' };
const ITEM = { customerDepositItemId: '30', customerCreditItemId: '31', feeItemId: '32', discountItemId: '33' };
const TAX = { Exempt: '2', 'Zero Tax': '3', GST: '7', 'HST BC': '5', 'Zero Rated': '3' };
const PROD = { Labor: '28', 'Shop Supplies': '1', Sublet: '13', Part: '29' };
const settings = [];
for (const g of before.collection) for (const o of g.options) { const sk = g.groupKey; let id;
  if (sk === 'settings_group_account') id = ACC[o.key]; else if (sk === 'settings_group_tax') id = TAX[o.name]; else if (sk === 'settings_group_other') id = o.key === 'classId' ? CLASS : o.key === 'locationId' ? null : undefined;
  else if (sk === 'settings_group_product_and_service') id = ITEM[o.key] ?? PROD[o.name];
  if (id === undefined) continue; const row = { key: o.key, sectionKey: sk, id };
  if (sk === 'settings_group_product_and_service') Object.assign(row, { classId: PROD[o.name] ? CLASS : (o.selectedClass?.id ?? null), applyClassToParts: o.applyClassToParts ?? null, applyClassToFeesAndDiscounts: o.applyClassToFeesAndDiscounts ?? null, cogsAccountId: ['Sublet', 'Part'].includes(o.name) ? COGS : (o.selectedCogsAccount?.id ?? null) });
  settings.push(row); }
const tg = JSON.parse(JSON.stringify(before.toggles)); delete tg.fallbacks.issues; tg.fallbacks.partSaleDefaultClassId = CLASS;
const body = { settings, toggles: tg }; fs.writeFileSync('p83/payload.json', JSON.stringify(body, null, 1));
if (process.env.MODE === 'dry') { console.log(JSON.stringify(body).slice(0, 2500)); process.exit(0); }
const r = await a.call('/api/bookkeeping/settings', body, 'PUT'); const after = (await a.call('/api/bookkeeping/integration')).j?.data;
const issues = []; for (const g of after.collection) for (const o of g.options) if ((o.issues || []).length) issues.push([o.name, o.issues]);
const sel = {}; for (const g of after.collection) for (const o of g.options) sel[o.name] = o.selected?.name ?? null;
fs.writeFileSync('p83/after.json', JSON.stringify(strip({ put: r.status, putBody: r.j, sel, issues, toggles: after.toggles }), null, 1)); console.log(JSON.stringify({ put: r.status, body: JSON.stringify(r.j).slice(0, 400), sel, issues }, null, 1).slice(0, 3000));
