// st.ts — Ship To screen + data helpers used by every section spec. Records are named "<test's own name> <run stamp>".
import type { Page } from 'playwright/test';
import { expect as expect0, stepShot } from '../../bill-to/e2e/fixtures/test.js';
/** 28 Dec 2026: a wait of 5 s or more gets three times as long before it gives up. A test that is right goes on at once; only a slow site needs it (Staging took 51 s for one save). */
const PATIENCE = +(process.env.ST_PATIENCE || 3);
export const expect = new Proxy(expect0, { get: (t, k) => (k === 'poll' ? (f: any, o: any) => t.poll(f, { ...(typeof o === 'string' ? { message: o } : o), timeout: (o?.timeout ?? 15000) >= 5000 ? (o?.timeout ?? 15000) * PATIENCE : o.timeout }) : Reflect.get(t, k)) }) as typeof expect0;
import * as A from '../../bill-to/e2e/fixtures/api.js';
import { call, customer, workOrder, partSale, asset, workOrderOn, STAMP, nm } from '../../bill-to/e2e/fixtures/api.js';
import { openCustomer, dlg, norm, openJob } from '../../bill-to/e2e/fixtures/ui.js';
import { APP, type Session } from '../../bill-to/e2e/fixtures/boot.js';
export { call, customer, workOrder, partSale, asset, workOrderOn, STAMP, nm, openCustomer, dlg, norm, openJob, APP, stepShot };
export const HELP = "New work orders and part sales ship to this address. Existing ones don't change.";
export const ASK = 'Are you sure you want to close this dialog?';
const BC = 'British Columbia';
export type Addr = { id: string; name: string; a1: string; a2?: string | null; city: string; pc: string; prov?: string; cc?: string; tax?: string | null; phone?: string | null };
export const addrBody = (a: Omit<Addr, 'id'>) => ({ name: a.name, address_1: a.a1, address_2: a.a2 ?? null, city: a.city, state_or_province: (a.prov ?? BC).replace('Quebec', 'Québec') /* the app's own spelling, 23 Dec */, postal_code: a.pc, country_code: a.cc ?? 'CA', phone: a.phone ?? null, tax_id: a.tax ?? null });
/** Save an address on a customer; def=true makes it the default Ship To. */
export async function addAddr(s: Session, co: string, a: Omit<Addr, 'id'>, def = false): Promise<Addr> {
  const r = await call(s, `/api/customers/${co}/ship-to-addresses`, addrBody(a)); if (r.status >= 300) throw new Error('add address ' + r.status + JSON.stringify(r.j).slice(0, 200));
  const id = r.j.data.id; if (def) await setDefault(s, co, id); return { ...a, id };
}
export async function setDefault(s: Session, co: string, id: string | null) { const r = await call(s, `/api/customers/${co}/default-ship-to`, { default_ship_to_address_id: id }); if (r.status >= 300) throw new Error('default ' + r.status + JSON.stringify(r.j).slice(0, 200)); }
export const addrs = async (s: Session, co: string): Promise<any[]> => { const d = (await call(s, `/api/customers/${co}/ship-to-addresses`)).j?.data; return Array.isArray(d) ? d : d?.collection ?? []; };
/** Customer in Kelowna, BC, Canada unless told otherwise. */
export const CA = { address_1: '1 Orchard Road', city: 'Kelowna', state_or_province: BC, postal_code: 'V1Y 1A1', country_code: 'CA' };
export async function shop(s: Session, base: string, extra: Record<string, unknown> = {}) { const name = nm(base); return { name, id: await customer(s, name, null, { ...CA, ...extra }) }; }
/** Tax made for the test (one rate); name carries the stamp. */
export async function tax(s: Session, base: string, pct: number, flags = { labor: true, parts: true, sup: true }, raw = false) {
  const name = raw ? base : nm(base); const r = await call(s, '/api/taxes', { name, rates: [{ name, percentage: pct }], is_enabled_labor: flags.labor, is_enabled_parts: flags.parts, is_enabled_shop_supplies: flags.sup });
  if (r.status >= 300) throw new Error('tax ' + r.status + JSON.stringify(r.j).slice(0, 200));
  const l = (await call(s, '/api/taxes?pagination%5BrowsPerPage%5D=1000')).j?.data; const a: any[] = Array.isArray(l) ? l : l?.collection ?? []; const t = a.find((x) => x.name === name); return { id: (r.j?.data?.id ?? t?.id) as string, name, pct };
}
/** From v26.52.3-96e24f7 (Staging, 26 Dec 2026) the app's own call for a one-off address must name the customer (company_id), as the screen does; on sv13430 v26.52.3-b97a067 it did not have to. */
export const shipJob = async (s: Session, job: string, body: Record<string, unknown>) => { let r = await call(s, `/api/work-orders/${job}/ship-to`, body); if (r.status === 400 && /company_id/.test(JSON.stringify(r.j))) { const v = await A.view(s, job); r = await call(s, `/api/work-orders/${job}/ship-to`, { ...body, company_id: v.company?.id ?? v.company_id ?? v.customer?.company_id }); } return r; };

/** One numbered step: do it, check it, picture it. The picture is taken even when a check fails. */
export async function step(page: Page, n: number, fn: () => Promise<unknown>) { try { await fn(); } catch (e) { await stepShot(page, n); throw new Error(`STEP ${n}: ${String(e)}`); } await page.waitForTimeout(250); await stepShot(page, n); }

// ---- customer page
export const card = (page: Page) => page.locator('[data-test-id=text_customer_ship_to]');
export const editIcon = (page: Page) => page.locator('i:visible, button:visible').filter({ hasText: /^\s*edit_note\s*$/ }).first();
export async function openEdit(page: Page) { await editIcon(page).click(); await expect(title(page)).toHaveText(/Edit Customer/i); await loaded(page); await page.waitForTimeout(900); }
/** 28 Dec 2026: while a window still loads, it is greyed out with a turning circle and its buttons do nothing: a person waits, so do we. */
export async function loaded(page: Page) { await expect.poll(() => dlg(page).locator('.q-spinner').filter({ visible: true }).count().catch(() => 0), { timeout: 30000 }).toBe(0).catch(() => {}); }
/** Every request for data that has no answer yet, with the moment it was sent (watched from the start of a test, engine.ts). */
const openGets = new WeakMap<object, Map<any, number>>();
export function watchGets(page: Page) { const c = page.context(); if (openGets.has(c)) return; const m = new Map<any, number>(); openGets.set(c, m); c.on('request', (r) => { if (r.method() === 'GET' && /\/api\//.test(r.url()) && !/sentry|google/.test(r.url())) m.set(r, Date.now()); }); c.on('requestfinished', (r) => m.delete(r)); c.on('requestfailed', (r) => m.delete(r)); }
const unanswered = (page: Page) => [...(openGets.get(page.context()) ?? [])].filter(([, t]) => Date.now() - t > 5000).map(([r, t]) => `${new URL(r.url()).pathname.replace(/[0-9a-f]{8}-[0-9a-f-]{27}/g, '…')} (${Math.round((Date.now() - t) / 1000)} s)`).join(', ') || 'none';
/** A list that loads shows grey bars instead of rows; in the front window when one is open, else on the page. */
export const bars = (page: Page) => page.evaluate(() => { const shown = (e: Element) => (e as HTMLElement).offsetHeight > 0; const w = [...document.querySelectorAll('.q-dialog')].filter((d) => [...d.children].some(shown)).pop(); return [...(w ?? document).querySelectorAll('.q-table--loading')].filter(shown).length; }).catch(() => 0);
/** 28 Dec 2026: three times in about 1,900 tests one answer never came and the list stayed on its grey bars (build/WORKED-AROUND.md, row 10; the app itself gives up after 60 s). Then a person asks again, so do we: at most twice, always written down.
 *  Only a list that is still loading is asked again (or one that does not show what `ready` looks for): what the list shows in the end is judged by the test's own check, so a wrong list still fails. */
export async function listReady(x: { page: Page; c: { id: string }; notes: string[] }, what: string, again: () => Promise<unknown>, o: { ms?: number; page?: Page; ready?: () => Promise<boolean> } = {}) { const p = o.page ?? x.page; const ms = o.ms ?? 22000; watchGets(p); const ok = o.ready ?? (async () => (await bars(p)) === 0);
  for (let k = 0; ; k++) { const t0 = Date.now(); let good = await ok(); while (!good && Date.now() - t0 < ms) { await p.waitForTimeout(250); good = await ok(); } if (good) return true;
    const n = `${what}: ${(await bars(p)) ? 'still on its grey loading bars' : 'no row shown'} after ${Math.round((Date.now() - t0) / 1000)} seconds; not answered: ${unanswered(p)}`; x.notes.push(n + (k < 2 ? '; asked again' : '; given up')); console.log(`LIST STUCK ${x.c.id} ${n}${k < 2 ? ', asked again' : ', given up'}`); if (k >= 2) return false; await again(); } }
export async function openNew(page: Page) { await page.locator('button:visible').filter({ hasText: /new customer/i }).first().click(); await expect(title(page)).toHaveText(/New Customer/i); await page.waitForTimeout(900); }
export const title = (page: Page) => dlg(page).locator('[data-test-id=dialog_title]').last();
export const x = (page: Page) => dlg(page).locator('[data-test-id=button_close_dialog]').last();
export const wins = (page: Page) => page.locator('.q-dialog:visible').count();
/** Close X, then the "Confirmation" question, then its "Close". */
export async function confirmOpen(page: Page) { await expect(dlg(page)).toContainText(ASK); }
export async function confirmClose(page: Page) { await dlg(page).locator('button').filter({ hasText: /^\s*close\s*$/i }).filter({ hasNotText: /cancel/i }).last().click(); await page.waitForTimeout(900); }

// ---- the Ship To field and list inside a window (Edit/New Customer, Ship To window)
export const field = (page: Page) => page.locator('[data-test-id=select_customer_ship_to], [data-test-id=select_default_ship_to], [data-test-id=select_ship_to], [data-test-id=select_asset_ship_to], [data-test-id=select_vehicle_ship_to]').filter({ visible: true }).last();
export const fieldReads = (page: Page, t: string) => expect.poll(async () => fieldText(page), { timeout: 10_000 }).toBe(t);
/** The read-only Ship To (invoiced, history, no permission): plain text, no input. */
export const locked = (page: Page) => page.locator('[data-test-id=text_ship_to]').filter({ visible: true }).last();
export async function fieldText(page: Page) { await field(page).or(locked(page)).first().waitFor({ timeout: 20_000 }).catch(() => {}); /* an invoice locks the field: for a moment neither form is there */ if (!(await field(page).count()) && (await locked(page).count())) return norm(await locked(page).textContent()); return field(page).evaluate((e) => ((e as HTMLInputElement).value || (e as HTMLElement).innerText || '').trim()); }
export const menu = (page: Page) => page.locator('.q-menu:visible').last();
/** An empty part sale opens its own Add Part window a moment after the page: closed as a user would, or it covers the card. */
export async function noAddPart(page: Page) { const d = page.locator('.q-dialog:visible').filter({ hasText: /^\s*Add Part/ }); if (await d.count()) { await d.last().locator('button, i').filter({ hasText: /^\s*close\s*$/ }).first().click().catch(() => {}); await page.waitForTimeout(700); } }
export async function openList(page: Page) { if (/part-sale/.test(page.url())) await noAddPart(page); if (!(await page.locator('.q-menu:visible .ship-to-select__option').count())) await field(page).click({ timeout: 25_000 }); await expect(menu(page).locator('.ship-to-select__option').first()).toBeVisible(); await page.waitForTimeout(500); await expect.poll(() => page.locator('.q-field .q-spinner, .q-field__append .q-spinner').filter({ visible: true }).count(), { timeout: 10000 }).toBe(0).catch(() => {}); /* the list first holds only the chosen address; the others load a moment later */ await page.waitForTimeout(200); }
export type Row = { name: string; detail: string; picked: boolean; edit: boolean };
export async function rows(page: Page): Promise<Row[]> { return menu(page).locator('.ship-to-select__option').evaluateAll((es) => es.map((e) => { const ic = [...e.querySelectorAll('i')].filter((i) => (i as HTMLElement).offsetParent && getComputedStyle(i).visibility !== 'hidden').map((i) => (i.textContent || '').trim());
  return { name: (e.querySelector('.short-text-content')?.textContent || '').trim(), detail: (e.querySelector('.ship-to-select__detail')?.textContent || '').trim(), picked: ic.includes('check'), edit: ic.some((t) => /edit/.test(t)) }; })); }
export const row = (page: Page, name: string) => menu(page).locator('.ship-to-select__option').filter({ has: page.locator('.short-text-content', { hasText: name }) }).first();
export async function pickRow(page: Page, name: string) { await openList(page); if (/^this customer$/i.test(name) && !(await names(page)).includes(name)) { await menu(page).locator('.ship-to-select__option').filter({ hasText: /This customer/ }).first().locator('.short-text-content').first().click(); await page.waitForTimeout(60); return; } await row(page, name).locator('.short-text-content').first().click(); await page.waitForTimeout(60); }
/** 28 Dec 2026: right after it opens, the address window can be drawn a second time (once the customer's addresses have loaded): it counts as open when its title and its Save button stay for a second and a half. */
async function settled(page: Page, t: string) { let since = 0; const t0 = Date.now(); for (;;) { const d = dlg(page); const ok = (await title(page).innerText({ timeout: 500 }).catch(() => '')).trim() === t && (await d.locator('button:visible').filter({ hasText: /^\s*Save\s*$/ }).count()) > 0; if (!ok) since = 0; else if (!since) since = Date.now(); else if (Date.now() - since > 1500) return; if (Date.now() - t0 > 45000) throw new Error(`the ${t} window did not stay open`); await page.waitForTimeout(150); } }
export async function clickAdd(page: Page) { await openList(page); await menu(page).getByText('Add Address', { exact: true }).click(); await expect(title(page)).toHaveText('Add Address'); await settled(page, 'Add Address'); }
export async function clickRowEdit(page: Page, name: string) { await openList(page); await row(page, name).locator('i').filter({ hasText: /edit/ }).first().click(); await expect(title(page)).toHaveText('Edit Address'); await settled(page, 'Edit Address'); }
export async function names(page: Page) { return (await rows(page)).map((r) => r.name); }
export async function closeList(page: Page) { if (await page.locator('.q-menu:visible').count()) { await title(page).click().catch(() => {}); await page.waitForTimeout(400); } }

// ---- the Add Address / Edit Address window
export const AF = { name: 'input_ship_to_name', a1: 'input_ship_to_address_1', a2: 'input_ship_to_address_2', city: 'input_ship_to_city', pc: 'input_ship_to_postal_code', phone: 'input_ship_to_phone' };
export const af = (page: Page, k: keyof typeof AF) => page.locator(`[data-test-id=${AF[k]}]`).last();
export async function type(page: Page, k: keyof typeof AF, v: string) { const f = af(page, k); await f.click(); await f.fill(v); await page.waitForTimeout(250); await expect(f).toHaveValue(v); if (k === 'a1' || k === 'city') await shutMenu(page); }
/** Address search suggestions under a typed field: close them without closing the window. */
export async function shutMenu(page: Page) { await page.keyboard.press('Tab'); await page.waitForTimeout(300); }
export const sel = (page: Page, k: 'state_or_province' | 'country' | 'tax') => page.locator(`[data-test-id=select_ship_to_${k}]`).last();
export async function selText(page: Page, k: 'state_or_province' | 'country' | 'tax') { return sel(page, k).evaluate((e) => ((e as HTMLInputElement).value || (e.closest('label') as HTMLElement)?.querySelector('.q-field__native')?.textContent || (e as HTMLElement).innerText || '').trim()); }
export async function choose(page: Page, k: 'state_or_province' | 'country' | 'tax', v: string) { await sel(page, k).click(); await page.waitForTimeout(400); await page.keyboard.press('Control+A'); await page.keyboard.type(v.replace(/ \([\d.]+%\)$/, ''), { delay: 15 }); await page.waitForTimeout(700);
  await page.locator('.q-menu:visible .q-item').filter({ hasText: v }).first().click(); await page.waitForTimeout(400); expect(await selText(page, k)).toContain(v); }
export async function saveAddr(page: Page) { await page.locator('[data-test-id=button_save_ship_to_address]').last().click(); await page.waitForTimeout(1200); }
/** Steps Name, Address 1, City, ZIP, State/Province starting at number n (five steps, five pictures). */
export async function fillAddr(page: Page, n: number, a: { name: string; a1: string; city: string; pc: string; prov?: string }) {
  await step(page, n, () => type(page, 'name', a.name)); await step(page, n + 1, () => type(page, 'a1', a.a1)); await step(page, n + 2, () => type(page, 'city', a.city)); await step(page, n + 3, () => type(page, 'pc', a.pc));
  await step(page, n + 4, () => choose(page, 'state_or_province', a.prov ?? BC));
}
export const saveCust = async (page: Page) => { await loaded(page); await page.locator('[data-test-id=button_save_customer]').last().click(); await expect(page.locator('[data-test-id=dialog_customer]')).toBeHidden({ timeout: 20_000 }); await page.waitForTimeout(1500); };

/** A second browser tab with the same time limits as the first (a new tab has none, so a click on something already gone would wait for ever). */
export async function newTab(page: Page): Promise<Page> { const p = await page.context().newPage(); p.setDefaultTimeout(25_000); return p; }

/** The Change Customer arrows show only while the pointer is over the Customer card. */
export async function overCard(p: Page) { const n = p.locator('[data-test-id=link_customer_card_name]').filter({ visible: true }).first(); const a = p.locator('[data-test-id=customer_card_change_action]').first(); for (let i = 0; i < 4; i++) { await n.scrollIntoViewIfNeeded().catch(() => {}); await p.mouse.move(700, 480); await n.hover({ timeout: 8000 }).catch(() => {}); await p.waitForTimeout(700); if (await a.isVisible().catch(() => false)) return; await p.waitForTimeout(800); } }

/** A vendor in Canada with an address (the app's own address for it: parts-catalogue/add-vendor); its id is found by name because the answer may be empty. */
export async function vendor(s: Session, name: string) { const T = (await call(s, '/api/taxes?pagination%5BrowsPerPage%5D=1000')).j?.data; const ta: any[] = Array.isArray(T) ? T : T?.collection ?? []; const b = { name, address_1: '8 Vendor Road', address_2: null, city: 'Kelowna', state_or_province: 'British Columbia', postal_code: 'V1Y 1A8', country: 'CA', country_code: 'CA', tax_id: (ta.find((t) => t.name === 'GST') || ta[0]).id, telephone: null, credit_term: 'Net 30', credit_limit: 0 }; let r = await call(s, '/api/parts-catalogue/add-vendor', b); if (r.status >= 300) throw new Error('vendor ' + r.status + JSON.stringify(r.j).slice(0, 300));
  const L = (await call(s, '/api/parts-catalogue/vendors?search=' + encodeURIComponent(name))).j?.data; const a: any[] = Array.isArray(L) ? L : L?.collection ?? []; const v = a.find((y) => y.name === name); const id = r.j?.data?.vendor_id || v?.id; if (!id) throw new Error('vendor made but not found: ' + JSON.stringify(a.slice(0, 2)).slice(0, 200)); return id as string; }

/** Staging has Google's address suggestions: the list opens over City, State and ZIP a moment after the street is typed. A person presses Tab to go to the next box; the list closes and nothing is picked. */
export async function closePlaces(p: Page) { for (let i = 0; i < 3 && (await p.locator('.sv-places-dropdown__item:visible').count()); i++) { await p.keyboard.press('Tab'); await p.waitForTimeout(500); } }
/** 28 Dec 2026: a document that cannot be deleted (parts received, completed, invoiced) lets go of the taxes a test made: tax set by hand cleared, Ship To back to the customer. */
export async function letGo(s: Session, job: string): Promise<string> { const a = await call(s, `/api/work-orders/${job}/tax`, { tax: null }).catch(() => ({ status: 0 })); const b = await shipJob(s, job, { mode: 'customer' }).catch(() => ({ status: 0 })); return `${a.status}/${b.status}`; }
/** The customer's work orders and part sales, by the run code in its name. */
export async function jobsOf(s: Session, code: string): Promise<{ id: string; status: string }[]> { const d = (await call(s, `/api/work-orders?search=${encodeURIComponent(code)}&pagination%5BrowsPerPage%5D=50&pagination%5Bpage%5D=1`)).j?.data; const l: any[] = Array.isArray(d) ? d : d?.work_orders ?? d?.collection ?? []; return l.filter((w) => JSON.stringify(w).includes(code)).map((w) => ({ id: w.id ?? w.work_order_id, status: String(w.status?.key ?? w.status ?? '') })); }
/** Save in the front window, as a person does it (28 Dec 2026): a list still hanging open over the window takes the first click, so it is closed first (a click on the window's title); a button with a turning circle does nothing yet, so we wait. */
export async function pressSave(page: Page) { await loaded(page); for (let k = 0; k < 3 && (await page.locator('.q-menu:visible').count()); k++) { await title(page).click({ timeout: 4000 }).catch(() => {}); await page.waitForTimeout(600); } const b = dlg(page).locator('button').filter({ hasText: /^\s*save\s*$/i }).last(); await b.click(); }

/** Points at something and stays there until its small box (tooltip) shows. A message that appears above can push the thing away from the pointer (28 Dec 2026, "Required" above Address 2): then the pointer leaves and comes back, as a person does. No box after four tries: nothing is said here, the expected line decides. */
export async function pointAt(p: any, what: any, tries = 4) { for (let i = 0; i < tries; i++) { await what.hover(); await p.waitForTimeout(1200); if (await p.locator('.q-tooltip:visible').count()) return; if (i < tries - 1) { await p.mouse.move(4, 4); await p.waitForTimeout(500); } } }
