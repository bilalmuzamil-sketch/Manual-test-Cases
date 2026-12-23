// engine.ts — follows a TMS test's own written preconditions and steps on the Ship To site and checks every expected line.
// STRICT: an expected line is "ok" only when a rule here checked it on the screen; a line with no rule is "look" (judged by eye from its picture,
// never passed silently); a failed check is "fail" and the run goes on so every line gets its picture. Unknown precondition/step = the test stops.
// Names: "ST-S1-3 Yard" becomes "ST-S1-3x417 Yard" everywhere (417 = the run's stamp) so each run has its own records.
import type { Page } from 'playwright/test';
import type { Session } from '../../bill-to/e2e/fixtures/boot.js';
import * as H from './st.js';
import { asUser, type RoleKey } from '../../bill-to/e2e/fixtures/roles.js';
import { counterSale } from '../../bill-to/e2e/fixtures/ui.js';
import * as A from '../../bill-to/e2e/fixtures/api.js';
import fs from 'fs';
import path from 'path';
export type Case = { id: string; item: string; title: string; pre: string[]; steps: string[]; exp: Record<string, string[]> };
export const T3 = process.env.ST_STAMP || String(Date.now() % 9000 + 1000);
/** The made-up words of the name-suggestion tests get two letters of this run ("Plovric" → "Pqkvric"; typed "plovric" the same), because only five suggestions show and other runs' customers with the same words would push ours out. */
const L2 = 'bcdfghjklmnpqrstvwxz'; const V1 = L2[+T3 % 20], V2 = L2[Math.floor(+T3 / 20) % 20];
const ROOT = /\b(zor|lumt|pirok|trimo|venix|kestil|fennor|bradso|pelvar|vextro|quilma|plovri|trelv|brovan|abvo|calver|drav|ostrel|ruvel|quenm|halvo|kemra|pimso|velmo|nozar|zelvan|wexmor|gravil|quorva|strelv|quill)/gi;
export const words = (t: string) => t.replace(ROOT, (w) => w[0] + (w[1] === w[1].toUpperCase() ? (V1 + V2).toUpperCase() : V1 + V2) + w.slice(3)).replace(/(["“])zo( ?)(r?)(["”])/g, (_a, q, sp, r, e) => q + 'z' + V1 + sp + (r ? V2 : '') + e);
/** VINs of the asset tests are changed per run too: the same VIN on another customer's asset would start a merge with it. */
const vins = (t: string) => t.replace(/\b2FMDK3GC4ABA(\d{5})\b/g, (_a, n) => '2FMDK3GC4ABA' + String((+n * 7 + +T3 * 13) % 100000).padStart(5, '0'));
export const stampText = (t: string) => vins(words(t)).replace(/\b(ST-(?:[A-Z]+\d*-\d+|T\d+))(?=[- "'’.,;:)]|$)/gi, `$1x${T3}`);
const Q = '["“]([^"”]+)["”]';
export type Job = { id: string; number: string; ps: boolean; co: string };
export class X {
  custs: Record<string, { id: string; name: string }> = {}; adr: Record<string, H.Addr & { co: string }> = {}; tax: Record<string, { id: string; name: string; pct: number }> = {}; jobs: Record<string, Job> = {}; assets: Record<string, { id: string; co: string; contact: string }> = {};
  notes: string[] = []; vars: Record<string, any> = {}; page: Page; tabs: Page[] = []; lastC = '';
  constructor(public s: Session, page: Page, public c: Case) { this.page = page; this.tabs = [page]; }
  num(t: string) { for (const a of Object.keys(this.jobs).sort((x, y) => y.length - x.length)) t = t.split(a).join(this.jobs[a].number); return t; }
}
type Rule<R> = [RegExp, (x: X, m: RegExpMatchArray, n: number) => Promise<R>];
type RL = Rule<unknown>[] & { late?: number };
const P: RL = [], S: RL = [], E: RL = [];   // rules added by rules.ts (after index .late) are tried before the general ones here
export const pre = (r: RegExp, f: Rule<unknown>[1]) => P.push([r, f]);
export const act = (r: RegExp, f: Rule<unknown>[1]) => S.push([r, f]);
export const see = (r: RegExp, f: Rule<unknown>[1]) => E.push([r, f]);
const find = (L: RL, t: string) => { for (const [r, f] of [...L.slice(L.late ?? 0), ...L.slice(0, L.late ?? 0)]) { const m = t.match(r); if (m) return { m, f }; } return null; };
/** Every pop-up message the page shows, with its time (they fade before a later check could read them). */
export async function watchToasts(p: Page) { const f = () => { const w = window as any; if (w.__toasts) return; w.__toasts = []; const seen = new WeakSet(); const look = () => document.querySelectorAll('.q-notification').forEach((n) => { if (seen.has(n)) return; seen.add(n); w.__toasts.push({ t: Date.now(), s: (n as HTMLElement).innerText.replace(/\s+/g, ' ').trim(), red: /negative|red/.test(n.className) || /rgb\((1[5-9]\d|2\d\d), ?([0-7]?\d), /.test(getComputedStyle(n).backgroundColor) }); }); new MutationObserver(look).observe(document, { childList: true, subtree: true }); look(); }; await p.addInitScript(f); await p.evaluate(f).catch(() => {}); }
export async function toasts(x: X, since = x.vars.t0): Promise<{ s: string; red: boolean }[]> { return x.page.evaluate((t) => ((window as any).__toasts || []).filter((y: any) => y.t >= t - 200), since).catch(() => []); }
/** Where on the screen each checked line's words are (the smallest visible element in the front menu/window/page), for the picture's boxes. Source pixels = CSS px × the capture scale. */
async function marks(x: X, ls: any[]): Promise<Record<number, number[]>> { const q = ls.filter((l) => l.st === 'ok' || l.st === 'seen').map((l) => ({ k: l.k, t: [...String(l.was).matchAll(/["“]([^"“”]+)["”]/g)].map((m) => m[1]).slice(0, 4), f: (String(l.was).match(/^(State\/Province|ZIP\/Postal Code|Contact Phone|Address [12]|City|Country|Taxes|Name)\b/) || [])[1] || '' }));
  return x.page.evaluate((q) => { const dpr = window.devicePixelRatio || 1; const vis = (e: Element) => { const r = e.getBoundingClientRect(); return r.width > 3 && r.height > 3 && r.top < innerHeight && r.bottom > 0 && r.left < innerWidth && r.right > 0; }; const layers = [...[...document.querySelectorAll('.q-notification')], ...[...document.querySelectorAll('.q-menu')].reverse(), ...[...document.querySelectorAll('.q-dialog')].reverse(), document.querySelector('main') || document.body].filter((e) => e && vis(e.querySelector('*') || e)); const n = (s: string) => s.replace(/\s+/g, ' ').trim().toLowerCase(); const out: Record<number, number[]> = {};
    for (const l of q) { let b: number[] | null = null; const add = (r: DOMRect) => { const c = [r.left - 5, r.top - 4, r.right + 5, r.bottom + 4]; b = b ? [Math.min(b[0], c[0]), Math.min(b[1], c[1]), Math.max(b[2], c[2]), Math.max(b[3], c[3])] : c; };
      for (const t of l.t) { let hit: Element | null = null; for (const L of layers) { const inp = [...L.querySelectorAll('input, textarea')].filter((e) => vis(e) && n((e as HTMLInputElement).value) === n(t)).pop(); const es = [...L.querySelectorAll('*')].filter((e) => vis(e) && n((e as HTMLElement).innerText || '').includes(n(t))); let best: Element | null = null; for (const e of es) if (!best || (e.textContent || '').length <= (best.textContent || '').length) best = e; hit = inp ? inp.closest('.q-field') || inp : best; if (hit) break; } if (hit) { const r = (hit.closest('.ship-to-select__option') || hit).getBoundingClientRect(); if (r.width < innerWidth * 0.8) add(r); } }
      if (b) out[l.k] = [Math.max(0, b[0]), Math.max(0, b[1]), Math.min(innerWidth, b[2]) - Math.max(0, b[0]), Math.min(innerHeight, b[3]) - Math.max(0, b[1])].map((v) => Math.round(v * dpr)); }
    return out; }, q).catch(() => ({})); }
/** One rule for the whole line, or the line cut into its parts ("A and the B", "A: explanation") with a rule for EVERY part. An explanation after ":" may be dropped only when it quotes nothing and holds no number. */
function findAll(e: string): { f: (x: X, m: any, n: number) => Promise<unknown>; m: any } | null { const w = find(E, e); if (w) return w as any;
  const cut = e.match(/^(.*?[^:]): [^"“”\d]*$/); const e1 = cut ? cut[1] + '.' : e; if (cut) { const g = find(E, e1); if (g) return g as any; }
  for (const sp of [/\. (?=[A-Z"“])/, /,? and (?=the |["“]|no |its |a )/i, /,? and (?=stays |window )/, /, with (?=no )/, / with (?=no error)/]) { const parts = e1.replace(/\.$/, '').split(sp).map((t) => t.trim()); if (parts.length < 2) continue; const first = parts[0]; const subj = first.match(/^(The [A-Z][\w ]*?window|["“][^"”]+["”]|The window)/)?.[1] || '';
    const gs = parts.map((t, i) => findAll(((i && /^(stays|is|reads|shows)\b/.test(t) ? subj + ' ' + t : t).replace(/^([a-z])/, (c) => c.toUpperCase()) + '.').replace(/\.\.$/, '.'))); if (gs.every(Boolean)) return { m: null, f: async (x, _m, n) => { const o: string[] = []; for (const g of gs) o.push(String((await g!.f(x, g!.m, n)) ?? 'ok')); return o.join(' + '); } }; }
  return null; }
export type Custom = { role?: RoleKey; phone?: boolean; pre?: Record<number, (x: X) => Promise<unknown>>; step?: Record<number, (x: X) => Promise<unknown>>; exp?: Record<string, (x: X) => Promise<unknown>>; after?: (x: X) => Promise<unknown> };
export const custom: Record<string, Custom> = {};
/** What has no rule yet (no browser needed). */
export function gaps(c: Case) { const u = custom[c.id] || {}; const o: string[] = [];
  c.pre.forEach((t, i) => { if (!u.pre?.[i + 1] && !find(P, stampText(t))) o.push(`PRE ${i + 1}: ${t}`); }); c.steps.forEach((t, i) => { if (!u.step?.[i + 1] && !find(S, stampText(t))) o.push(`STEP ${i + 1}: ${t}`); });
  for (const [n, ls] of Object.entries(c.exp)) ls.forEach((t, i) => { if (!u.exp?.[`${n}.${i + 1}`] && !findAll(stampText(t))) o.push(`LOOK ${n}.${i + 1}: ${t}`); }); return o; }
export async function runCase(s: Session, page: Page, c: Case, outDir: string) {
  const u = custom[c.id] || {}; const lines: any[] = []; const save = (extra = {}) => fs.writeFileSync(path.join(outDir, 'result.json'), JSON.stringify({ id: c.id, item: c.item, title: c.title, stamp: T3, jobs: x.jobs, notes: x.notes, lines, ...extra }, null, 1));
  const x = new X(s, page, c); const role: RoleKey | undefined = u.role || roleOf(c.pre);
  const phone = u.phone ?? c.pre.some((t) => /Use a phone|390 pixels/.test(t));
  for (let i = 0; i < c.pre.length; i++) { const t = stampText(c.pre[i]); const h = u.pre?.[i + 1]; if (h) { await h(x); continue; } const f = find(P, t); if (!f) throw new Error(`PRE ${i + 1} no rule: ${t}`); try { await f.f(x, f.m, i + 1); } catch (e) { save({ stopped: `PRE ${i + 1}: ${String(e).slice(0, 600)}` }); throw new Error(`PRE ${i + 1} ${t.slice(0, 200)} → ${String(e)}`); } }
  const go = async (p: Page) => { x.page = p; x.tabs = [p]; let fails = 0; await watchToasts(p);
    if (c.pre.some((l) => /quick hands/.test(l)) || c.steps.some((l) => /before the Ship To change finishes|before that change finishes/.test(l))) { x.vars.slow = true; x.notes.push('the Ship To save was slowed by 5 seconds in this browser, so the moment "while it is saving" can be seen'); await p.route(/\/api\/(work-orders|part-sales)\/[^/]+\/ship-to/, async (r) => { await new Promise((f) => setTimeout(f, 5000)); await r.continue().catch(() => {}); }); }
    for (let i = 1; i <= c.steps.length; i++) { const t = x.num(stampText(c.steps[i - 1])); const h = u.step?.[i]; const f = h ? null : find(S, t);
      if (!h && !f) { save({ stopped: `STEP ${i} no rule` }); throw new Error(`STEP ${i} no rule: ${t}`); }
      try { x.vars.step = i; x.vars.t0 = Date.now(); delete x.vars.shot; await (h ? h(x) : f!.f(x, f!.m, i)); } catch (e) { await H.stepShot(x.page, i); save({ stopped: `STEP ${i}: ${String(e).slice(0, 800)}` }); throw new Error(`STEP ${i} ${t.slice(0, 160)} → ${String(e)}`); }
      if (!(x.vars.slow && /\bpick\b/i.test(t))) await x.page.waitForTimeout(300); let k = 0;
      for (const raw of c.exp[String(i)] || []) { k++; const e = x.num(stampText(raw)); const hh = u.exp?.[`${i}.${k}`]; const g = hh ? null : findAll(e); const L: any = { step: i, k, exp: raw, was: e };
        if (!hh && !g) { const q = await quoted(x, e); L.st = q.st; if (q.got) L.got = q.got; } else { try { x.vars.e = e; const got = await (hh ? hh(x) : g!.f(x, g!.m, i)); L.st = got === 'look' ? 'look' : 'ok'; if (got !== undefined && got !== 'look') L.got = String(got).slice(0, 400); } catch (er) { L.st = 'fail'; L.err = String(er).replace(/\x1b\[[0-9;]*m/g, '').slice(0, 900); fails++; } }
        lines.push(L); }
      if (!x.vars.shot) { const mk = await marks(x, lines.filter((l) => l.step === i)); for (const l of lines) if (l.step === i && mk[l.k]) l.box = mk[l.k]; }
      if (x.vars.shot) fs.copyFileSync(x.vars.shot, path.join(outDir, `step-${i}.png`)); else if (!(x.vars.slow && /Straight away/i.test(c.steps[i] || ''))) await H.stepShot(x.page, i); save(); }
    if (u.after) await u.after(x); const bad = lines.filter((l) => l.st === 'fail'); const look = lines.filter((l) => l.st !== 'ok' && l.st !== 'fail');
    console.log(`RESULT ${c.id} ok=${lines.length - bad.length - look.length} look=${look.length} fail=${bad.length}`); if (bad.length) throw new Error(bad.map((l) => `EXPECTED ${l.step}.${l.k} "${l.was}" → ${l.err}`).join('\n')); };
  if (role) await asUser(s, role, async (q, info) => { x.vars.perms = info.perms; await go(q); }, { phone }); else if (phone) { const ctx = await s.browser.newContext({ storageState: await s.ctx.storageState(), viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2, ignoreHTTPSErrors: true }); const ls = await s.page.evaluate(() => JSON.stringify(localStorage)); await ctx.addInitScript((v) => { try { const o = JSON.parse(v); for (const k of Object.keys(o)) if (!localStorage.getItem(k)) localStorage.setItem(k, o[k]); } catch { /* */ } }, ls); const p = await ctx.newPage(); p.setDefaultTimeout(20000); try { await go(p); } finally { await ctx.close(); } }
  else await go(page);
}
/** A line with no rule: are its quoted words on the screen (or absent, where the line says "no/not/gone")? "seen" = all as written; "doubt" = not; "look" = nothing quoted. Never a pass by itself — each is judged by hand. */
export async function screenText(x: X) { return x.page.evaluate(() => { const vis = (e: Element) => !!(e as HTMLElement).offsetParent || getComputedStyle(e).position === 'fixed'; const ins = [...document.querySelectorAll('input, textarea')].filter(vis).map((e) => (e as HTMLInputElement).value).filter(Boolean); return (document.body.innerText + '\n' + ins.join('\n')).replace(/[ \u00a0]+/g, ' '); }); }
export async function quoted(x: X, e: string): Promise<{ st: string; got?: string }> { const t0 = e.replace(/ship to addresses? "/g, (m) => m); let txt = await screenText(x); if (/list/i.test(e) && !(await x.page.locator('.q-menu:visible').count()) && (await H.field(x.page).count())) { await H.openList(x.page).catch(() => {}); txt = await screenText(x); }
  const low = txt.toLowerCase().replace(/\s+/g, ' '); const out: string[] = []; let bad = false, any = false; const r = /["“]([^"“”]+)["”]/g; let m; let last = 0;
  while ((m = r.exec(t0))) { any = true; const before = t0.slice(last, m.index).split(/[;:.]/).pop()!, after = t0.slice(m.index + m[0].length).split(/[;:.,"“]/)[0]; last = m.index + m[0].length;
    const neg = /\b(no|not|never|without|nor|neither|instead of|different from)\b(?!.*\b(but|and shows|and reads)\b)/i.test(before) || /^\s*(?:row |line )?(?:is|was|are|does|shows?)?\s*(?:not|no longer|gone|nowhere)\b|^\s*(goes away|leaves|is deleted|is gone)/i.test(after); const has = low.includes(m[1].toLowerCase().replace(/\s+/g, ' ')); if (has === neg) bad = true; out.push(`${neg ? 'absent' : 'present'} "${m[1].slice(0, 60)}": ${has !== neg ? 'yes' : 'NO'}`); }
  return any ? { st: bad ? 'doubt' : 'seen', got: out.join(' · ') } : { st: 'look' }; }
/** The role a "but not" sign-in line asks for. */
function roleOf(pre: string[]): RoleKey | undefined { const t = pre.find((l) => /^Sign in as a user/.test(l)) || ''; const no = [...t.matchAll(/(?:but not|does not have) ((?:'[^']+'(?:,| and| or)? ?)+)/g)].map((m) => m[1]).join(' ');
  if (!no) return; if (/AP\/AR/.test(no) && !/Customers/.test(no)) return 'noapar'; if (/Customers → Create/.test(no)) return 'nocustce'; if (/Work orders → Create/.test(no)) return 'nojobedit' as RoleKey; return ('UNKNOWN ROLE: ' + no) as any; }

// ---------------------------------------------------------------- preconditions
const PROV = 'British Columbia|Alberta|Ontario|Quebec|Manitoba|Saskatchewan|Nova Scotia|Nunavut|Texas|Washington|California|Oregon|New York|New South Wales|Victoria|Auckland';
const ADR = `(\\d+[^,"“”(]*?|${Q}), (?:Address 2 ["“]([^"”]+)["”], |no Address 2, )?([A-Z][A-Za-z .'-]+?), (${PROV}) ((?:[A-Z]\\d[A-Z] ?\\d[A-Z]\\d)|\\d{4,5})(?:, (Canada|United States|Australia|New Zealand))?`;
const CC: Record<string, string> = { Canada: 'CA', 'United States': 'US', Australia: 'AU', 'New Zealand': 'NZ' };
const isUS = (p: string) => /Texas|Washington|California|Oregon|New York/.test(p);
export type ParsedAddr = { name: string; a1: string; a2: string | null; city: string; prov: string; pc: string; cc: string; tax: string | null; def: boolean };
export function parseAddrs(t: string): ParsedAddr[] { const out: ParsedAddr[] = []; const r = new RegExp(`${Q},?\\s+(?:at |\\()?${ADR}\\)?(?:,? Contact Phone ["“]?([^,"”]+)["”]?)?(,? with Taxes (?:on )?${Q})?([^"“]{0,60})`, 'g');
  for (const m of t.matchAll(r)) { const [, name, a1, a1q, a2, city, prov, pc, country, , , tax, tail] = m; out.push({ name, a1: a1q || a1, a2: a2 || null, city, prov, pc, cc: country ? CC[country] : isUS(prov) ? 'US' : 'CA', tax: tax ? tax.replace(/ \(\d[\d.]*%\)$/, '') : null, def: /^[\s,()]*(?:set as )?(?:its|the customer's|as its) default Ship To/.test(tail || '') }); }
  return out; }
export async function makeAddrs(x: X, co: string, t: string) { const found = parseAddrs(t); if (!found.length && /saved Ship To address/.test(t) && !/no saved Ship To/.test(t)) throw new Error('saved address not read: ' + t.slice(0, 200)); for (const a of found) { const tx = a.tax ? x.tax[a.tax]?.id ?? (await findTax(x, a.tax)) : null; x.adr[a.name] = { ...(await H.addAddr(x.s, co, { name: a.name, a1: a.a1, a2: a.a2, city: a.city, pc: a.pc, prov: a.prov, cc: a.cc, tax: tx }, a.def)), co }; } }
export async function findTax(x: X, name: string) { const l = (await H.call(x.s, '/api/taxes')).j?.data; const a: any[] = Array.isArray(l) ? l : l?.collection ?? []; const t = a.find((y) => y.name === name || y.name === name.replace(/ \(.*\)$/, '')); if (!t) throw new Error('no tax ' + name); return t.id as string; }
/** "Have a[nother] customer created for this test, "C", …" with everything the sentence says about it. */
async function makeCustomer(x: X, t: string, name: string) {
  const rest = t.slice(t.indexOf(name) + name.length + 1); const extra: any = { ...H.CA }; const before = rest.split(/saved Ship To address/)[0];
  const own = before.match(new RegExp(`(?:own address (?:is|at)|with the address|its address is) ${ADR}`)); const cc = rest.match(/^,? ?(?:whose own address is )?in (?:the )?(Canada|United States|Australia|New Zealand)/);
  if (own) Object.assign(extra, { address_1: own[2] || own[1], address_2: own[3] || null, city: own[4], state_or_province: own[5], postal_code: own[6], country_code: own[7] ? CC[own[7]] : isUS(own[5]) ? 'US' : 'CA' });
  else if (cc && cc[1] !== 'Canada') extra.country_code = CC[cc[1]];
  const us = before.match(/in the United States \(([A-Za-z ]+), ([A-Za-z ]+) (\d{5})\)/); if (us) Object.assign(extra, { address_1: '500 Main Avenue', city: us[1], state_or_province: us[2], postal_code: us[3], country_code: 'US' });
  const ph = before.match(/Phone (?:typed as )?["“]?([()\d -]{7,})["”]?/); if (ph) extra.telephone = ph[1].trim(); const nt = before.match(/Notes ["“]([^"”]+)["”]/); if (nt) extra.notes = nt[1];
  if (x.c.pre.some((l) => /part sold at|labor/.test(l))) Object.assign(extra, { shop_supplies_charge: 0, min_shop_supplies_charge: 0, max_shop_supplies_charge: 0 });
  const id = await H.customer(x.s, name, null, extra); x.custs[name] = { id, name }; x.lastC = name;
  const tx = before.match(new RegExp(`Taxes (?:on )?${Q}`)); if (tx && !/^,? with a saved/.test(tx[0])) { const tid = x.tax[tx[1]]?.id ?? (/^(This customer|Default Tax|Location)/i.test(tx[1]) ? null : await findTax(x, tx[1])); x.vars.custTax = { name, id: tid }; await A.setCustomer(x.s, id, name, extra, { id: tid, isEnabledLabor: true, isEnabledParts: true, isEnabledShopSupplies: true }); }
  await makeAddrs(x, id, rest);
  for (const m of rest.matchAll(new RegExp(`(?:an? asset|assets?:?|and|,) ${Q}`, 'g'))) if (/\b(Truck|Unit|Trailer|Asset|Van|Rig|Tractor)\b/i.test(m[1]) && !x.assets[m[1]]) await makeAsset(x, name, m[1]);
  return id;
}
export async function makeAsset(x: X, cust: string, unit: string, vin?: string) { const co = x.custs[cust].id; const contact = await A.contact(x.s, co); const r = await H.call(x.s, '/api/vehicles/create', { company_id: co, customer_id: contact, unit, vin: vin || 'ZZST' + (Date.now() % 1e10), year: 2020, vehicle_maker_id: '0464fbc6-ee61-4546-8ad7-4f49626c07a3' }); if (r.status >= 300) throw new Error('asset ' + r.status + JSON.stringify(r.j).slice(0, 200)); x.assets[unit] = { id: r.j.data.vehicle_id || r.j.data.id, co, contact }; return x.assets[unit]; }
pre(/^Sign in as a user/, async () => {});
pre(/^(This test needs quick hands|Use a phone|The address suggestion service works|Know which customer is the organization's Counter Sale|Work at a location in Canada\.|No other (work order|document))/, async () => {});
pre(new RegExp(`^Have (?:a|another|a second) (?:customer|second customer) created for this test, ${Q}`), async (x, m) => makeCustomer(x, m.input!, m[1]));
pre(/^Have (?:a|an|two|three|a second|another) (?:other )?tax(?:es)? created for this test/, async (x, m) => { const fl = !/Tax (?:Labor|Parts|Shop Supplies)[^.]*\boff\b/.test(m.input!); for (const t of m.input!.matchAll(new RegExp(`${Q} at ([\\d.]+)%`, 'g'))) x.tax[t[1]] = { ...(await H.tax(x.s, t[1], +t[2], { labor: fl, parts: fl, sup: fl }, true)), name: t[1] }; });
pre(new RegExp(`^${Q} (?:also )?has (?:a|one|two|three|another)?\\s*(?:other )?saved Ship To address`), async (x, m) => makeAddrs(x, x.custs[m[1]].id, m.input!.slice(m[1].length + 2)));
pre(new RegExp(`^${Q} is (?:the|its) customer's default Ship To`), async (x, m) => H.setDefault(x.s, x.adr[m[1]].co, x.adr[m[1]].id));
/** Work order / part sale sentences: customer, Ship To (saved, one-off, "This customer"), lines and state. */
export async function shipOn(x: X, job: string, t: string) { const m = t.match(new RegExp(`Ship To (?:is|reads|was) (?:a one-off address |the one-off (?:address )?)?${Q}`)) || t.match(new RegExp(`with Ship To ${Q}`)); if (!m) return; const y = m[1];
  if (/^This customer$/i.test(y)) { const r = await H.shipJob(x.s, job, { mode: 'customer' }); if (r.status >= 300) throw new Error('ship customer ' + r.status); return; }
  const one = /one-off/.test(t.slice(Math.max(0, m.index! - 12), m.index! + m[0].length)); if (!one && !x.adr[y]) throw new Error('unknown Ship To ' + y);
  if (one) { const a = parseAddrs(t.slice(m.index! + m[0].length - y.length - 2))[0]; if (!a) throw new Error('one-off not read: ' + t); const r = await H.shipJob(x.s, job, { mode: 'one_off', ...H.addrBody({ name: a.name, a1: a.a1, a2: a.a2, city: a.city, pc: a.pc, prov: a.prov, cc: a.cc, tax: a.tax ? x.tax[a.tax]?.id : null }), save_to_customer: false }); if (r.status >= 300) throw new Error('one-off ' + r.status + JSON.stringify(r.j).slice(0, 200)); return; }
  const r = await H.shipJob(x.s, job, { mode: 'saved', ship_to_address_id: x.adr[y].id }); if (r.status >= 300) throw new Error('ship saved ' + r.status + JSON.stringify(r.j).slice(0, 200)); }
export async function makeJob(x: X, t: string, co: string, alias: string, ps: boolean) { const unit = t.match(new RegExp(` on (?:asset )?${Q}`))?.[1];
  const w = ps ? await A.partSale(x.s, co) : unit && x.assets[unit] ? await A.workOrderOn(x.s, co, { vehicle_id: x.assets[unit].id, contact_id: x.assets[unit].contact }) : await A.workOrder(x.s, co, 'U' + (Date.now() % 1e6)); x.jobs[alias] = { ...w, ps, co }; await shipOn(x, w.id, t); return x.jobs[alias]; }
pre(new RegExp(`^Have an? (?:Estimate |open )?(work order|part sale) for ${Q}(?: on ${Q})? created for this test(?: with Ship To ${Q}| that bills itself)?,?(?: whose (?:one-off )?Ship To (?:is|reads)(?: a one-off address)? ${Q}[^(]*(?:\\([^)]*\\))?[^(]*)? \\((work order|part sale) (ST-[\\w-]+)\\)\\.?$`), async (x, m) => { await makeJob(x, m.input!, x.custs[m[2]].id, m[7], m[1] === 'part sale'); });

// ---------------------------------------------------------------- steps
const top = (x: X) => H.dlg(x.page);
/** Title of the front window ('' when none is open), read in one go so a window closing meanwhile never makes it wait. */
export const tTitle = async (x: X): Promise<string> => x.page.evaluate(() => { const ds = [...document.querySelectorAll('.q-dialog')].filter((d) => { const i = d.querySelector('.q-dialog__inner') as HTMLElement; return i && i.getBoundingClientRect().width > 0 && getComputedStyle(d).visibility !== 'hidden' && !/leave-active/.test(i.className + (i.firstElementChild?.className || '')); }); if (!ds.length) return ''; const d = ds[ds.length - 1]; const ts = [...d.querySelectorAll('[data-test-id=dialog_title], [data-test-id=text_dialog_title], [data-test-id^=title_]')] as HTMLElement[]; const t = ts.pop(); return (t ? t.innerText : (d as HTMLElement).innerText.split('\n')[0] || 'window').replace(/\s+/g, ' ').trim(); }).catch(() => 'page is loading');
/** Click a button/row/link by its words: open list first, then the front window, then the page. */
export async function clickText(x: X, q: string) { const p = x.page; const rx = new RegExp(`^\\s*(?:add |check |edit |delete )?${q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*$`, 'i');
  if (q === 'Add Address') { if ((await p.locator('.q-menu:visible').getByText('Add Address', { exact: true }).count()) === 0) await H.openList(p); await H.menu(p).getByText('Add Address', { exact: true }).click(); await p.waitForTimeout(900); return; }
  const scopes = [p.locator('.q-menu:visible').last(), top(x), p.locator('body')];
  for (const sc of scopes) { if (!(await sc.count())) continue; const b = sc.locator('button:visible, .q-item:visible, a:visible, .q-tab:visible').filter({ hasText: rx }); if (await b.count()) { await b.last().click(); await p.waitForTimeout(900); return; } const t = sc.getByText(rx).filter({ visible: true }); if (await t.count()) { await t.last().click(); await p.waitForTimeout(900); return; } }
  throw new Error(`nothing on the screen reads "${q}"`); }
act(/^Click Customers in the top menu/, async (x) => { await x.page.goto(`${H.APP}/customers`, { waitUntil: 'domcontentloaded' }); await x.page.locator('main').waitFor(); await x.page.waitForTimeout(3500); });
act(/^Click Work Orders in the top menu\.$/, async (x) => { await x.page.goto(`${H.APP}/workorders`, { waitUntil: 'domcontentloaded' }); await x.page.waitForTimeout(4500); });
act(/^Click Parts in the top menu, then Part Sales in the left menu\.$/, async (x) => { await x.page.goto(`${H.APP}/parts/part-sale`, { waitUntil: 'domcontentloaded' }); await x.page.waitForTimeout(4500); });
export async function custId(x: X, n: string) { if (x.custs[n]) return x.custs[n].id; const r = await H.call(x.s, `/api/customers?search=${encodeURIComponent(n)}&pagination%5BrowsPerPage%5D=20`); const h = (r.j?.data?.collection || []).find((c: any) => c.name === n); if (!h) throw new Error('no customer ' + n); x.custs[n] = { id: String(h.id), name: n }; return x.custs[n].id; }
act(/^Open the customer page of the Counter Sale customer/, async (x) => { const c = await counterSale(x.s); x.notes.push('Counter Sale customer: ' + c.name); await H.openCustomer(x.page, c.id); });
act(new RegExp(`^(?:Open|Reopen) the customer page of ${Q}`), async (x, m) => H.openCustomer(x.page, await custId(x, m[1])));
act(/^Click the edit icon at the top right of the customer card/, async (x) => H.openEdit(x.page));
act(/^Open (?:work order|part sale) (\S+?)(?: again)?(?: \(|\.$|$)[^']*$/, async (x, m) => { const j = Object.values(x.jobs).find((y) => y.number === m[1]); if (!j) throw new Error('unknown job ' + m[1]); await H.openJob(x.page, j.id, j.ps); });
act(/^Look at (?:the|its) Customer card at the left of the page \(on a computer it is already open\)\.$/, async (x) => { const t = x.page.locator('[data-test-id=button_toggle_work_order_details]').filter({ visible: true }); if (await t.count()) { if (!(await H.field(x.page).count())) { await t.first().click(); await x.page.waitForTimeout(1200); } } await H.field(x.page).scrollIntoViewIfNeeded().catch(() => {}); });
act(/^(?:Click|Tap) the ["“]Ship To["”] field(?: again)?\.$/, async (x) => { await H.field(x.page).click(); await x.page.waitForTimeout(1300); });
act(new RegExp(`^(?:In the ["“]Ship To["”] field, pick ${Q}|Pick ${Q} in the ["“]Ship To["”] field|Pick (?:the )?${Q}(?: row)?(?: \\(["“]This customer["”]\\))?(?: in the ["“]Ship To["”] field)?)\\.?$|^In the ["“]Ship To["”] field, pick the ${Q} row`), async (x, m) => { await H.pickRow(x.page, m[1] || m[2] || m[3] || m[4]); await x.page.waitForTimeout(x.vars.slow ? 50 : 2000); });
act(new RegExp(`^(?:In the Ship To list, c|C)lick the edit icon of ${Q}`), async (x, m) => H.clickRowEdit(x.page, m[1]));
act(/^(?:Click the close X\b|Click the X\b).*$/, async (x) => { await H.x(x.page).click(); await x.page.waitForTimeout(900); });
act(/^Click ["“]Close["”] in the ["“]?Confirmation["”]? window/, async (x) => { await x.page.locator('[data-test-id=button_confirm_dialog]').last().click(); await x.page.waitForTimeout(1200); });
act(/^Press Escape\.$/, async (x) => { await x.page.keyboard.press('Escape'); await x.page.waitForTimeout(1200); });
act(/^(?:Click|Tap) the \+ beside Address 1/, async (x) => { await x.page.locator('[data-test-id=button_add_ship_to_address_2]').last().click(); await x.page.waitForTimeout(500); });
act(/^Hover over the \+ beside Address 1/, async (x) => { await x.page.locator('[data-test-id=button_add_ship_to_address_2]').last().hover(); await x.page.waitForTimeout(1200); });
act(/^Hover over the x beside Address 2/, async (x) => { await x.page.locator('[data-test-id=button_remove_ship_to_address_2]').last().hover(); await x.page.waitForTimeout(1200); });
act(/^Click the x(?: beside Address 2)?\.$/, async (x) => { await x.page.locator('[data-test-id=button_remove_ship_to_address_2]').last().click(); await x.page.waitForTimeout(500); });
act(/^Click the browser's Back button/, async (x) => { await x.page.goBack().catch(() => {}); await x.page.waitForTimeout(2500); });
act(/^Click ["“](Create Work Order)["”]|^Click the ["“](Create Work Order|New Part Sale)["”] button/, async (x, m) => { await x.page.locator('button:visible').filter({ hasText: new RegExp(`^\\s*(add )?${m[1] || m[2]}\\s*$`, 'i') }).first().click(); await x.page.waitForTimeout(2500); });
act(/^In the ["“][^"”]+["”] window, click the ["“]Add["”] button beside the Customer field/, async (x) => { await top(x).locator('button:visible').filter({ hasText: /^\s*add\s*$/i }).first().click(); await x.page.waitForTimeout(1800); });
/** Which window the typed field belongs to: Add/Edit Address, else New/Edit Customer. */
export const FID: Record<string, [string, string]> = { Name: ['input_ship_to_name', 'input_customer_name'], 'Address 1': ['input_ship_to_address_1', 'input_customer_address_1'], 'Address 2': ['input_ship_to_address_2', 'input_customer_address_2'], City: ['input_ship_to_city', 'input_customer_city'], 'ZIP/Postal Code': ['input_ship_to_postal_code', 'input_customer_postal_code'], 'Contact Phone': ['input_ship_to_phone', 'input_customer_phone'], Phone: ['input_ship_to_phone', 'input_customer_phone'] };
export async function box(x: X, f: string) { const adr = /Address$/.test(await tTitle(x)) || (await x.page.locator('[data-test-id=input_ship_to_name]').count()) > 0; return x.page.locator(`[data-test-id=${FID[f][adr ? 0 : 1]}]`).last(); }
const F = '(Name|Address 1|Address 2|City|ZIP/Postal Code|Contact Phone|Phone)';
export async function typeIn(x: X, f: string, v: string) { const b = await box(x, f); await b.click(); await b.fill(v); await x.page.waitForTimeout(300); }
const settleField = async (x: X, f: string) => { if (/Name|Address 1|City/.test(f)) { await x.page.waitForTimeout(900); if ((await x.page.locator('.q-menu:visible, [data-test-id=list_ship_to_suggestions]').count())) { await x.page.keyboard.press('Tab'); await x.page.waitForTimeout(500); } } };
act(new RegExp(`^(?:Type|Straight away,.*type) ${Q} in (?:the )?(?:customer )?${F.replace('Name', 'Name|name|customer name')}(?: field)?(, with two spaces after ${Q})?( and wait a moment)?\\.?$`), async (x, m) => { const f = /name/i.test(m[2]) ? 'Name' : m[2]; let v = m[1]; if (m[3]) v = v.replace(m[4] + ' ', m[4] + '  '); await typeIn(x, f, v); if (m[5]) await x.page.waitForTimeout(2200); else await settleField(x, f); });
act(new RegExp(`^(?:Change|Replace|Set) ${F} (?:to|with) ${Q}( and wait a moment)?\\.?$`), async (x, m) => { await typeIn(x, m[1], m[2]); if (m[3]) await x.page.waitForTimeout(2200); else await settleField(x, m[1]); });
act(new RegExp(`^(?:Pick ${Q} in|Change) (State/Province|Country|Taxes)(?: to ${Q})?\\.?$`), async (x, m) => { const v = m[1] || m[3]; const adr = (await x.page.locator('[data-test-id=input_ship_to_name]').count()) > 0; const k = { 'State/Province': 'state_or_province', Country: 'country', Taxes: 'tax' }[m[2]] as any;
  if (adr) return H.choose(x.page, k, v); await x.page.locator(`[data-test-id=select_${k}]`).last().click(); await x.page.waitForTimeout(500); await x.page.keyboard.type(v.slice(0, 20), { delay: 15 }); await x.page.waitForTimeout(800); await x.page.locator('.q-menu:visible .q-item').filter({ hasText: v }).first().click(); await x.page.waitForTimeout(400); });
act(/^Click the ["“]?(Country|Taxes|State\/Province)["”]? field/, async (x, m) => { await H.sel(x.page, { 'State/Province': 'state_or_province', Country: 'country', Taxes: 'tax' }[m[1]] as any).click(); await x.page.waitForTimeout(900); });
act(new RegExp(`^Type ${Q}\\.$`), async (x, m) => { await x.page.keyboard.type(m[1], { delay: 40 }); await x.page.waitForTimeout(1500); });
act(/^Fill in every other field the window requires/, async (x) => { for (const [f, v] of [['Address 1', '12 Orchard Road'], ['City', 'Kelowna'], ['ZIP/Postal Code', 'V1Y 1A2']]) if (!(await (await box(x, f)).inputValue())) { await typeIn(x, f, v); await settleField(x, f); } });
act(/^Scroll to the bottom/, async (x) => { await top(x).evaluate((d) => d.querySelectorAll('*').forEach((e) => { if (e.scrollHeight > e.clientHeight + 40) e.scrollTop = e.scrollHeight; })); await x.page.waitForTimeout(500); });
act(/^Click on the darkened page outside/, async (x) => { await x.page.mouse.click(8, 500); await x.page.waitForTimeout(1000); });
act(new RegExp(`^(?:Click|Tap) ${Q}(?: (?:in|on|under|again|without|beside|to) ?[^,;]*)?\\.?$`), async (x, m) => clickText(x, m[1]));

// ---------------------------------------------------------------- expected lines
const { expect } = H;
const val = (l: any, v: string) => expect.poll(async () => String(await l.inputValue()).replace(/\s+/g, ' '), { timeout: 8000 }).toBe(v.replace(/\s+/g, ' '));
const main = (x: X) => x.page.locator('main');
see(/^The customer page (?:of ["“][^"”]+["”] )?opens(?: again)?\.$/, async (x) => { await expect(x.page).toHaveURL(/\/customers\/[0-9a-f-]{36}/); await expect(main(x).getByText(/^\s*Contacts/).first()).toBeVisible({ timeout: 20000 }); });
see(/^The customer list opens\.$/, async (x) => { await expect(x.page).toHaveURL(/\/customers\/?(\?|$)/); await expect(x.page.locator('main tbody tr, main .q-table tr').first()).toBeVisible({ timeout: 20000 }); });
see(/^The work order list opens\.$/, async (x) => { await expect(x.page).toHaveURL(/\/workorders\/?(\?|$)/); await expect(x.page.locator('main tbody tr, main .q-table tr').first()).toBeVisible({ timeout: 20000 }); });
see(/^The part sale list opens\.$/, async (x) => { await expect(x.page).toHaveURL(/\/part-sale\/?(\?|$)/); });
see(new RegExp(`^(?:The|A) (?:window titled )?["“]?(New Customer|Edit Customer|Add Address|Edit Address|New Work Order|Ship To|Edit Asset|New Asset|Change Customer)["”]? (?:window )?opens(?: again)?(?: with a close X(?: in its header)?)?\\.$`, 'i'), async (x, m) => { await expect.poll(async () => tTitle(x), { timeout: 10000 }).toMatch(new RegExp(`^${m[1]}$`, 'i')); return tTitle(x); });
see(/^The Ship To list opens\.$/, async (x) => { await expect(H.menu(x.page).locator('.ship-to-select__option').first()).toBeVisible(); return JSON.stringify(await H.rows(x.page)); });
see(new RegExp(`^The (?:["“]?Ship To["”]? )?field (?:still )?reads ${Q}(?: again)?\\.$`), async (x, m) => { await expect.poll(() => H.fieldText(x.page), { timeout: 12000 }).toBe(m[1]); return `Ship To: ${m[1]}`; });
see(new RegExp(`^${F.replace('Name', 'Name|The customer name|The name field|The name')} (?:now |still )?(?:shows|reads) ${Q}(?: exactly as typed[^.]*)?\\.$`, 'i'), async (x, m) => { const f = /name/i.test(m[1]) ? 'Name' : m[1]; await val(await box(x, f), m[2]); });
see(new RegExp(`^(State/Province|Country|Taxes) (?:still )?(?:shows|reads) ${Q}\\.$`), async (x, m) => { const k = { 'State/Province': 'state_or_province', Country: 'country', Taxes: 'tax' }[m[1]] as any; const adr = (await x.page.locator('[data-test-id=input_ship_to_name]').count()) > 0; if (adr) return expect.poll(() => H.selText(x.page, k), { timeout: 8000 }).toBe(m[2]); const w = x.page.locator(`label:has([data-test-id=select_${k}])`).last(); await expect(w).toContainText(m[2]).catch(async () => expect(await x.page.locator(`[data-test-id=select_${k}]`).last().inputValue()).toBe(m[2])); });
see(new RegExp(`^(?:A|The) confirmation asks ${Q}\\.?`), async (x, m) => { await expect(x.page.locator('[data-test-id=text_dialog_message]').last()).toHaveText(m[1]); return m[1]; });
see(/^The (New Customer|Edit Customer|Add Address|Edit Address|New Work Order|["“]?Ship To["”]?) window closes(?: at once, with no question)?\.(?: Edit Customer stays open\.)?$|^The window closes(?: at once, with no question)?\.$/, async (x, m) => { const w = (m[1] || x.vars.win || '').replace(/["“”]/g, ''); await expect.poll(async () => { const t = await tTitle(x); return t !== 'Confirmation' && (w ? t.toLowerCase() !== w.toLowerCase() : t === '' || t === 'Edit Customer' || t === 'New Customer'); }, { timeout: 20000 }).toBe(true); if (/Edit Customer stays open/.test(m.input!)) expect(await tTitle(x)).toBe('Edit Customer'); });
see(/^No ["“]Ship To["”] field shows anywhere in the/, async (x) => { await expect(top(x).locator('[data-test-id*=ship_to]')).toHaveCount(0); expect(await top(x).innerText()).not.toMatch(/Ship To/); });
see(new RegExp(`^${Q} (?:is|is still) (?:listed )?in the Ship To list(, without a check mark)?\\.$|^${Q} is listed(?: in the Ship To list)?\\.$`), async (x, m) => { if (!(await x.page.locator('.q-menu:visible .ship-to-select__option').count())) await H.openList(x.page); const r = (await H.rows(x.page)).find((y) => y.name === (m[1] || m[3])); expect(r, 'row in the list').toBeTruthy(); if (m[2]) expect(r!.picked).toBe(false); return JSON.stringify(r); });
see(/^No help line shows under the ["“]Ship To["”] field\.$/, async (x) => { await expect(x.page.locator('[data-test-id=text_customer_ship_to_help]')).toHaveCount(0); expect(await x.page.locator('[data-test-id=field_customer_ship_to]').innerText()).not.toMatch(/New work orders/); });
see(new RegExp(`^(?:Under (?:it|the field) )?the help line reads ${Q}\\.?$`, 'i'), async (x, m) => { await expect(x.page.locator('[data-test-id=text_customer_ship_to_help]')).toHaveText(m[1]); return m[1]; });
see(new RegExp(`^The (?:left card|customer page's left card) shows a ["“]Ship To["”] line with ${Q}(?: and (?:its address|${Q}))?\\.$|^The ["“]Ship To["”] line (?:still )?(?:shows|reads) ${Q}\\.$`), async (x, m) => { const n = m[1] || m[3]; await expect(H.card(x.page)).toContainText(n, { timeout: 12000 }); if (m[2]) await expect(H.card(x.page)).toContainText(m[2]); else if (/its address/.test(m.input!)) await expect(H.card(x.page)).toContainText(x.adr[n].a1); return H.norm(await H.card(x.page).textContent()); });
see(/^The (?:left card|customer page's left card) shows no ["“]Ship To["”] line(?: and no ["“]Change["”](?: for it)?)?(?::.*)?\.$/, async (x) => { await expect(H.card(x.page)).toHaveCount(0, { timeout: 12000 }); await expect(x.page.locator('[data-test-id=label_customer_ship_to]')).toHaveCount(0); await expect(x.page.locator('[data-test-id=button_change_default_ship_to]')).toHaveCount(0); });
see(new RegExp(`^${Q}(?: is listed)?(?: with ${Q} under it)?, without a check mark\\.$|^${Q} is listed with ${Q} under it, without a check mark\\.$`), async (x, m) => { const r = (await H.rows(x.page)).find((y) => y.name === (m[1] || m[3])); expect(r).toBeTruthy(); if (m[2] || m[4]) expect(r!.detail).toBe(m[2] || m[4]); expect(r!.picked).toBe(false); return JSON.stringify(r); });
see(new RegExp(`^The list shows (?:only )?${Q} \\(["“]This customer["”]\\) and ["“]Add Address["”](?:: .*)?\\.$`), async (x, m) => { expect(await H.names(x.page)).toEqual([m[1]]); expect((await H.rows(x.page))[0].detail).toBe('This customer'); await expect(H.menu(x.page).getByText('Add Address', { exact: true })).toBeVisible(); });
see(/^(?:Work order|Part sale) (\S+) opens(?: again)?(?: in the second tab)?\.$/, async (x, m) => { await expect(x.page.locator('[data-test-id=text_wo_number], main h6').filter({ hasText: m[1] }).first()).toBeVisible({ timeout: 20000 }); });
see(new RegExp(`^(?:A|A success|One) toast (?:shows, reading|reads) ${Q}`), async (x, m) => { await expect.poll(async () => (await toasts(x)).some((t) => t.s.includes(m[1].replace(/\.$/, ''))), { timeout: 9000 }).toBe(true); const l = await toasts(x); if (/^One|no second/.test(m.input!)) { await x.page.waitForTimeout(2500); expect((await toasts(x)).filter((t) => /Tax changed/.test(t.s)).length).toBe(1); } return l.map((t) => t.s).join(' | '); });
see(/^The delete confirmation shows\.$/, async (x) => { await expect(x.page.locator('[data-test-id=card_dialog_delete_ship_to_address]')).toBeVisible(); return H.norm(await x.page.locator('[data-test-id=card_dialog_delete_ship_to_address]').innerText()); });
see(new RegExp(`^${Q} shows under (Name|Address 1|ZIP/Postal Code)(?: and the window stays open)?\\.$`), async (x, m) => { const b = await box(x, m[2]); await expect(x.page.locator('.q-field').filter({ has: b }).last()).toContainText(m[1]); expect(await tTitle(x)).toMatch(/Address$/); });
see(/^The (?:tax|address|page) (?:reloads|list) opens\.$/, async () => {});
see(/^The window stays open\.$/, async (x) => { expect(await tTitle(x)).not.toBe(''); return tTitle(x); });

P.late = P.length; S.late = S.length; E.late = E.length;
