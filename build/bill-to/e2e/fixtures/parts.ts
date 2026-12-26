// parts.ts — part lines and credits for the credit cases (run62/seedcr.mjs, crcred.mjs, crapply.mjs, 10 Dec 2026).
// A part is added the way the Add Part window does: POST /api/work-orders/part/make-request with an in-stock inventory part (its bin) at a fixed
// sell price. A credit for a returned part is issued ON SCREEN: Finance tab → the invoice's ⋮ → "Issue Credit" → the part is already ticked
// (Qty To Credit 1 — clicking its box UNticks it) → "Issue Store Credit" → Reason → "Issue Credit".
import { expect, type Page } from 'playwright/test';
import { call } from './api.js';
import type { Session } from './boot.js';

const used = new Set<string>();
/** id of the part request addPart made last (16 Dec: a part sale's part is picked only after it is authorized on screen). */
export let lastPartRequestId = '';
async function stockPart(s: Session) {
  const own = (globalThis as any).__part as string | undefined;   // 26 Dec 2026: a test that names its part gets exactly that part
  if (own) { const o = await call(s, '/api/work-orders/part/request/inventory-parts-as-options-with-remaining-catalogue-parts?pagination%5BrowsPerPage%5D=25&search=' + encodeURIComponent(own)); const y = (o.j?.data?.collection || []).find((z: any) => z.part_type === 'inventory_part' && z.part_number === own && z.binLocations?.some((b: any) => b.quantity >= 1)); if (!y) throw new Error('part ' + own + ' is not in stock at this location'); return y; }
  const r = await call(s, '/api/work-orders/part/request/inventory-parts-as-options-with-remaining-catalogue-parts?pagination%5BrowsPerPage%5D=200&search=filter');
  const L = (r.j?.data?.collection || []).filter((x: any) => x.part_type === 'inventory_part' && Number(x.quantity) >= 1 && x.binLocations?.some((b: any) => b.quantity >= 1) && !used.has(x.value));
  // 15 Dec 2026: a part with only one or two left can already be promised to another job and refuses to be picked — take the best-stocked one
  L.sort((a: any, b: any) => Number(b.quantity) - Number(a.quantity));
  if (!L.length) { /* 23 Dec 2026: a new location has no stock — stock one part there */ return freshPart(s).catch((e) => { throw new Error('no in-stock inventory part found to sell (search "filter"), and stocking one failed: ' + String(e).slice(0, 200)); }); } used.add(L[0].value); return L[0];
}
const rowsOf = (j: any): any[] => { const d = j?.data ?? j; return Array.isArray(d) ? d : (d?.collection || d?.items || d?.rows || []); };
/** 16 Dec 2026: a FRESH inventory part at this location with stock in one bin — POST /api/inventory/parts/create honours `bins`
 *  (build/BLOCKED-sv9315-multibin-part.md, RESOLVED; probe97_createpart.mjs). Used when every listed part refuses the pick. Returns its option row. */
async function freshPart(s: Session) {
  // shapes read on the QA site 16 Dec 2026 (run62/binprobe*.mjs): bin-locations → data.binLocations[]; categories → data.collection[{value,label}];
  // a not-yet-stocked catalogue part comes from the Add Part options list itself (part_type "catalogue_part": value, part_number, category).
  const bj = (await call(s, '/api/inventory/bin-locations')).j; const bins: any[] = bj?.data?.binLocations || rowsOf(bj); const bin = bins.find((b) => b.isDefault) || bins[0];
  if (!bin) throw new Error('no bin location at this shop');
  const opts = (await call(s, '/api/work-orders/part/request/inventory-parts-as-options-with-remaining-catalogue-parts?pagination%5BrowsPerPage%5D=200&search=filter')).j?.data?.collection || [];
  // a catalogue part can already be stocked at this location ("… already exists at this location.") — try the next one, up to 8
  const cands = opts.filter((x: any) => x.part_type === 'catalogue_part' && !used.has(x.value)).slice(0, 8); let pn = '', err = '';
  for (const src of cands) { used.add(src.value); const cat = src.category || rowsOf((await call(s, '/api/inventory/categories')).j)[0]?.value; if (!cat) continue;
    const r = await call(s, '/api/inventory/parts/create', { catalog_part_id: src.value, part_number: src.part_number, description: src.name, name: src.name, category_id: cat, quantity: 5, cost: 12.5, tags: [], bins: [{ id: bin.id, quantity: 5, isDefault: true }] });
    if (r.status < 300) { pn = src.part_number; break; } err = JSON.stringify(r.j).slice(0, 200); if (!/already exists/i.test(err)) throw new Error('fresh part: HTTP ' + r.status + ' ' + err); }
  if (!pn) {   // every catalogue part offered is already stocked here — create a ZZAUTOTEST part of our own (no catalogue link)
    const own = 'ZZBT' + Date.now().toString().slice(-8); const cat = rowsOf((await call(s, '/api/inventory/categories')).j)[0]?.value;
    const r = await call(s, '/api/inventory/parts/create', { catalog_part_id: null, part_number: own, description: 'ZZAUTOTEST Bill To part', name: 'ZZAUTOTEST Bill To part', category_id: cat, quantity: 5, cost: 12.5, tags: [], bins: [{ id: bin.id, quantity: 5, isDefault: true }] });
    if (r.status >= 300) throw new Error('fresh part: no catalogue part could be stocked (' + err + '); own part: HTTP ' + r.status + ' ' + JSON.stringify(r.j).slice(0, 200)); pn = own; }
  const o = await call(s, '/api/work-orders/part/request/inventory-parts-as-options-with-remaining-catalogue-parts?pagination%5BrowsPerPage%5D=25&search=' + encodeURIComponent(pn));
  const x = (o.j?.data?.collection || []).find((y: any) => y.part_type === 'inventory_part' && y.part_number === pn);
  if (!x) throw new Error('fresh part ' + pn + ' created but not offered as an inventory part'); used.add(x.value); return x;
}
/** One inventory part on `lineId` of job `woId`, sold at a fixed `price`. */
export async function addPart(s: Session, woId: string, lineId: string, price: number, pick = true) {
  // 15 Dec 2026 (v26.50.2): a part listed as in stock can still refuse the pick ("Part … is not available to pick.") — reserved elsewhere or its bin is at
  // another location. Then the request is removed (POST part/remove-request/{id}) and the next best-stocked part is tried, up to 5 parts.
  let last = '';
  for (let attempt = 0; attempt < 6; attempt++) {
    const x = attempt < 5 ? await stockPart(s) : await freshPart(s);   // last try: a part this test stocks itself
    const bin = x.binLocations.find((b: any) => b.quantity >= 1);
    const body: any = { ...x, purchase_price: x.purchase_price / 100, sell_price: price, cost: x.cost / 100, fixed_sell_price: price, is_fixed_price: true, environmental_charge: null, margin: 45, quantity: 1, optionKey: x.value + '-inventory_part', description: x.name, inventory_part_id: x.value, catalogue_part_id: null, part_source_type: 'inventory', part_category_id: x.category, another: false, line: lineId, work_order: woId, bins: [{ id: bin.binLocationId, name: bin.name, quantity: 1 }] };
    delete body.binLocations; const r = await call(s, '/api/work-orders/part/make-request', body); if (r.status >= 300) throw new Error('add part: HTTP ' + r.status + ' ' + JSON.stringify(r.j).slice(0, 200));
    // An inventory part must be PICKED before the work order can complete, whatever the "Require picking" setting says
    // (api LineCompletableValidator). Pick it the way the completion wizard's Pick All does: POST work-orders/{id}/pick-inventory-parts { partRequestIds }.
    const prId = r.j?.data?.id; lastPartRequestId = prId || ''; if (!prId || !pick) return x.name as string;
    const pk = await call(s, `/api/work-orders/${woId}/pick-inventory-parts`, { partRequestIds: [prId] }); if (pk.status < 300) return x.name as string;
    last = 'pick part: HTTP ' + pk.status + ' ' + JSON.stringify(pk.j).slice(0, 200);
    if (!/not available to pick/i.test(last)) throw new Error(last);
    await call(s, `/api/work-orders/part/remove-request/${prId}`, {});
  }
  throw new Error(last + ' (5 listed parts and one freshly stocked part tried)');
}
/** A work-order line whose total = labour + parts (a fixed line's total REPLACES its parts otherwise — seedcr note). Returns its line id. */
export async function partsLine(s: Session, woId: string, labour: number, partsSum: number) {
  await call(s, '/api/work-orders/lines/create', { work_order_id: woId, line_name: 'ZZAUTOTEST parts line', description: 'ZZAUTOTEST parts line', time_estimate: '0', tech_time: '0', status: 'authorized', is_authorized_to_repair: true, is_diagnosis: false, is_parts_required_are_authorized: true, is_warranty: false, tech_story: '', fixed_line_total: (labour + partsSum).toFixed(2), fixed_line_labor_price: labour.toFixed(2), fixed_line_parts_price: partsSum.toFixed(2), assigned_techs: [], another: false });
  const L = (await call(s, '/api/work-orders/lines/' + woId)).j?.data?.collection || []; return L[L.length - 1]?.line_id as string;
}
/** Issue a store credit for the returned part from the invoice on the Finance tab (on screen). Returns the toasts seen. */
export async function issueCredit(page: Page, reason = 'ZZAUTOTEST returned part') {
  await page.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await page.waitForTimeout(5000);   // role=tab works on part sales too (v26.50.2)
  const dots = page.locator('main i:visible').filter({ hasText: /^more_vert$/ }); let ok = false;
  for (let i = (await dots.count()) - 1; i >= 0 && !ok; i--) { await dots.nth(i).click(); await page.waitForTimeout(1200); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /Issue Credit/ }).first(); if (await it.count()) { await it.click(); ok = true; } else await page.keyboard.press('Escape'); }
  expect(ok, 'the invoice menu offers Issue Credit').toBeTruthy(); await page.waitForTimeout(3000); const d = page.locator('.q-dialog:visible').last();
  await d.getByText(/Issue Store Credit/).first().click().catch(() => {}); await page.waitForTimeout(800);
  await d.locator('label').filter({ hasText: /Reason/ }).locator('input, textarea').first().fill(reason).catch(() => {}); await page.waitForTimeout(800);
  const go = d.locator('button:enabled').filter({ hasText: /^\s*Issue Credit\s*$/i }).last(); await expect(go, 'Issue Credit is enabled').toBeVisible(); await go.click(); await page.waitForTimeout(5000);
  const toasts = (await page.locator('.q-notification').allInnerTexts()).join(' | '); for (let i = 0; i < 3 && await page.locator('.q-dialog:visible').count(); i++) { await page.keyboard.press('Escape'); await page.waitForTimeout(600); } return toasts;
}
