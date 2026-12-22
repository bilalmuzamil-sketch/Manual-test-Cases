// Ship To (FM, epic SV-13430) — bulk work orders for the PRD v36 "Update them too?" limit (500 documents, "Show all").
//
// Creates, on a QA branch that has Ship To:
//   * customer "<key> Shop" (with contact "<key> Contact" and unit "<key> Unit"),
//   * a saved Ship To address "<key> Yard" on that customer,
//   * <count> work orders in Estimate (no lines) at one location, each with Ship To = "<key> Yard".
// Work order <key>-n in the results file is the n-th one made (first = <key>-1, last = <key>-<count>).
//
// The app's own API is used, signed in the authentic way (qa-branch-boot.mjs quick-login as Admin).
// Work-order create has no Ship To field, so Ship To is set right after create with the same call the
// work order's Customer card makes: POST work-orders/{id}/ship-to {mode:"saved", ship_to_address_id}.
// The saved address is made with the Customer page's call POST customers/{id}/ship-to-addresses; if the
// branch refuses that, it falls back to the Customer card's "one-off, save to customer" call on the first
// work order.
//
// Resumable: the results JSON is written after every work order; a rerun with the same key skips what is done.
// Gentle: at most 4 at a time (default 3), stops after 5 failures in a row, slows down if the site does.
//
// Usage (secrets stay in /tmp; nothing secret is written to the results file):
//   source build/testing-tools/ensure_bridge.sh
//   CHROME_BIN=/usr/bin/google-chrome node build/founder-mode/ship-to/seeding/bulk_ship_to_orders.mjs \
//     --app https://sv13430.qa.shopview.com --api sv13430api.qa.shopview.com --sso /tmp/cln-qa13430/sso.txt \
//     --location b3c8c820-f815-4cf1-8938-10956c5ee71a --key ST-V36-2 --count 25 \
//     --street "3602 Richter Street" --city Kelowna --province "British Columbia" --postal "V1Y 3T7" [--parallel 3]
//     [--shop-street "1000 KLO Road" --shop-postal "V1Y 4X8"]   (the customer's own address; defaults shown)
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { bootOrigin } from '../../../testing-tools/qa-branch-boot.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const A = {}; for (let i = 2; i < process.argv.length; i++) { const a = process.argv[i]; if (a.startsWith('--')) { const v = process.argv[i + 1]; if (v === undefined || v.startsWith('--')) A[a.slice(2)] = true; else { A[a.slice(2)] = v; i++; } } }
for (const k of ['app', 'api', 'sso', 'location', 'key', 'count', 'street', 'postal']) if (!A[k]) { console.error('missing --' + k); process.exit(2); }
const COUNT = +A.count, PAR = Math.min(4, Math.max(1, +(A.parallel || 3)));
const CITY = A.city || 'Kelowna', PROV = A.province || 'British Columbia', CC = A.country || 'CA';
const OUT = A.out || path.join(HERE, 'results', `${A.key}.json`);
fs.mkdirSync(path.dirname(OUT), { recursive: true });
const R = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : { key: A.key, app: A.app, location: A.location, count: COUNT, items: {} };
R.count = Math.max(R.count || 0, COUNT);
const save = () => fs.writeFileSync(OUT, JSON.stringify(R, null, 1));
const log = (...x) => console.log(new Date().toISOString().slice(11, 19), ...x);

const b = await bootOrigin({ app: A.app, apiHost: A.api, ssoFile: A.sso, label: A.key, route: '/dashboard', key: 'admin' });
const p = b.page;
R.version = await p.evaluate(() => document.querySelector('meta[name=app-version]')?.content);
const lat = [];
async function call(m, u, body) {
  const t0 = Date.now();
  const r = await p.evaluate(async ({ api, m, u, body, loc }) => {
    const o = { method: m, credentials: 'include', headers: { Accept: 'application/json', 'x-location-id': loc } };
    if (body !== undefined) { o.headers['Content-Type'] = 'application/json'; o.body = JSON.stringify(body); }
    const res = await fetch(`https://${api}/api/${u}`, o); const t = await res.text(); let j = null; try { j = JSON.parse(t); } catch {}
    return { status: res.status, body: j ?? t.slice(0, 500) };
  }, { api: A.api, m, u, body, loc: A.location });
  lat.push(Date.now() - t0); if (lat.length > 30) lat.shift();
  return r;
}
const must = (r, what) => { if (r.status >= 300) throw new Error(`${what}: ${r.status} ${JSON.stringify(r.body).slice(0, 300)}`); return r.body; };
const median = () => { const s = [...lat].sort((a, b) => a - b); return s[Math.floor(s.length / 2)] || 0; };
const list = b => b?.data?.collection || b?.data?.addresses || b?.data?.ship_to_addresses || (Array.isArray(b?.data) ? b.data : []);
const addr = { address_1: A.street, address_2: null, city: CITY, state_or_province: PROV, postal_code: A.postal, country_code: CC };
// The customer's own address must differ from the yard, or editing the yard first asks "This is the customer's own address. Use This customer instead?"
// (ST-V36-2/-4/-5 were made before this option existed and have the yard's address as their own.)
const shopAddr = { ...addr, address_1: A['shop-street'] || '1000 KLO Road', postal_code: A['shop-postal'] || 'V1Y 4X8' };

// 1. customer, contact, unit
const name = `${A.key} Shop`;
if (!R.customerId) {
  const hit = list((await call('GET', `customers?search=${encodeURIComponent(name)}&limit=20`)).body).find(c => (c.name || '').trim() === name);
  R.customerId = hit?.id || null;
  if (!R.customerId) { const c = must(await call('POST', 'customers/create', { name, notes: `ZZAUTOTEST Ship To PRD v36 bulk (${A.key})`, credit_term: 'Net 30', ...shopAddr }), 'customer'); R.customerId = c.data.id || c.data.company_id; }
  R.customer = name; save(); log('customer', name, R.customerId);
}
if (!R.contactId) { const c = must(await call('POST', 'contacts/create', { company_id: R.customerId, first_name: A.key, last_name: 'Contact' }), 'contact'); R.contactId = c.data.contact_id || c.data.id; save(); }
if (!R.vehicleId) { const v = must(await call('POST', 'vehicles/create', { company_id: R.customerId, customer_id: R.contactId, unit: `${A.key} Unit` }), 'unit'); R.vehicleId = v.data.id || v.data.vehicle_id; save(); }

// 2. the saved Ship To address
const yard = `${A.key} Yard`;
const findYard = async () => list((await call('GET', `customers/${R.customerId}/ship-to-addresses`)).body).find(a => (a.name || '').trim() === yard);
async function newWo() {
  const w = must(await call('POST', 'work-orders/create', { company_id: R.customerId, vehicle_id: R.vehicleId, workplace_id: A.location, start_date: new Date().toISOString().slice(0, 10), is_vehicle_here: true, type: 'service' }), 'work order');
  const id = w.data.work_order_id || w.data.id;
  await call('POST', 'work-orders/change-contact', { work_order_id: id, contact_id: R.contactId });
  return id;
}
if (!R.addressId) {
  let y = await findYard();
  if (!y) {
    const r = await call('POST', `customers/${R.customerId}/ship-to-addresses`, { name: yard, ...addr });
    R.addressCreate = `customers/{id}/ship-to-addresses -> ${r.status}`;
    if (r.status >= 300) { // fallback: the Customer card's one-off "save to customer" on work order 1
      const id = R.items[1]?.id || await newWo(); R.items[1] = { id }; save();
      must(await call('POST', `work-orders/${id}/ship-to`, { mode: 'one_off', name: yard, ...addr, save_to_customer: true }), 'one-off save');
      R.addressCreate += '; made instead by work-orders/{id}/ship-to one_off save_to_customer on work order 1';
    }
    y = await findYard();
  }
  if (!y) throw new Error('saved address not found after create');
  R.addressId = y.id; R.address = { name: yard, ...addr }; save(); log('address', yard, R.addressId, R.addressCreate || 'existed');
}

// 3. the work orders
let fails = 0, stop = false;
async function one(n) {
  const it = R.items[n] = R.items[n] || {};
  if (!it.id) { it.id = await newWo(); save(); }
  if (!it.shipTo) {
    const s = must(await call('POST', `work-orders/${it.id}/ship-to`, { mode: 'saved', ship_to_address_id: R.addressId }), 'ship-to');
    const st = s?.data?.ship_to || s?.data?.work_order?.ship_to || s?.data;
    it.shipTo = st?.ship_to_address_id || st?.address_id || st?.id || 'set';
  }
  if (!it.number) { const v = await call('GET', `work-orders/view/${it.id}`); const w = v.body?.data?.work_order || {}; it.number = w.display_number; it.status = w.status; it.shipToName = w.ship_to?.name || null; }
  it.label = `${A.key}-${n}`; save();
}
const todo = []; for (let n = 1; n <= COUNT; n++) if (!(R.items[n]?.id && R.items[n]?.shipTo && R.items[n]?.number)) todo.push(n);
log(`version ${R.version}; ${COUNT - todo.length} already done, ${todo.length} to make, ${PAR} at a time`);
async function worker() {
  while (todo.length && !stop) {
    const n = todo.shift();
    try { await one(n); fails = 0; } catch (e) { fails++; log('fail', n, String(e.message).slice(0, 200)); todo.push(n); if (fails >= 5) { stop = true; R.stoppedFor = 'five failures in a row: ' + String(e.message).slice(0, 200); } await p.waitForTimeout(3000 * fails); }
    const md = median(); if (md > 6000) { log('site slow, median', md, 'ms; pausing 30 s'); R.slowPauses = (R.slowPauses || 0) + 1; await p.waitForTimeout(30000); }
    if (md > 20000) { stop = true; R.stoppedFor = 'site slowed down (median ' + md + ' ms)'; }
  }
}
const t0 = Date.now();
await Promise.all(Array.from({ length: PAR }, worker));
const done = Object.entries(R.items).filter(([n, i]) => +n <= COUNT && i.id && i.shipTo && i.number);
R.made = done.length; R.first = R.items[1]?.number; R.last = R.items[COUNT]?.number; R.medianMs = median(); R.finishedAt = new Date().toISOString(); R.seconds = Math.round((Date.now() - t0) / 1000);
save(); log(`done ${R.made}/${COUNT}; first ${A.key}-1 = ${R.first}; last ${A.key}-${COUNT} = ${R.last}; median ${R.medianMs} ms${R.stoppedFor ? '; STOPPED: ' + R.stoppedFor : ''}`);
await b.browser.close();
process.exit(R.made === COUNT ? 0 : 1);
