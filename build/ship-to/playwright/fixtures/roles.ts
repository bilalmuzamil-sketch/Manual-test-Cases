// roles.ts — run a check AS a staff member whose role lacks some permissions (the hand-run's btrole.mjs + rolelib.mjs, ported).
// How it works (proven on the QA site 9 Dec 2026, run62/srole.mjs): the admin session calls POST /api/switch-user {user_id}, a NEW browser
// context is opened from the admin's cookies with the switched user's localStorage, the test runs in it, and /api/exit-switch-user is ALWAYS called
// afterwards. While switched, the server answers the admin's calls as that user too — so seed every record BEFORE asUser(), never inside it.
// The roles and staff are made once per site, through the Roles & Permissions screen (Admin template, listed permissions OFF, read back) and the
// Staff page's own call; ensureRoleUser() reuses them when they already exist. Names start "ZZ BT" / "zz.bt." so they are easy to find.
import type { Page, BrowserContext } from 'playwright/test';
import { APP, APIH, type Session } from './boot.js';
import { call } from './api.js';

type Spec = { sw?: string; row?: string; box?: string };
export const PERM: Record<string, Spec> = {
  apar:    { sw: 'View and Manage AP/AR Data' },
  woCE:    { row: 'Manage work orders the core', box: 'Create & Edit' },
  psCE:    { row: 'Manage part sales, returns', box: 'Create & Edit' },
  custCE:  { row: 'Access and maintain customer records', box: 'Create & Edit' },
  custView:{ row: 'Access and maintain customer records', box: 'View' },
  invView: { row: 'Generate invoices and record payments', box: 'View' },
  sfd:     { sw: 'See Financial Data' },
};
/** The restricted users the Bill To cases need — role name, the permissions turned OFF, the staff e-mail (a placeholder domain; no mail is sent). */
export const ROLE_USERS = {
  noapar:    { role: 'ZZ BT NoAPAR',    off: ['apar'],            email: 'zz.bt.noapar@qa.shopview.local' },
  nocustce:  { role: 'ZZ BT NoCustCE',  off: ['custCE'],          email: 'zz.bt.nocustce@qa.shopview.local' },
  nojobedit: { role: 'ZZ BT NoJobEdit', off: ['woCE', 'psCE'],    email: 'zz.bt.nojobedit@qa.shopview.local' },
  psonly:    { role: 'ZZ BT PSOnly',    off: ['woCE'],            email: 'zz.bt.psonly@qa.shopview.local' },
  wonops:    { role: 'ZZ BT WONoPS',    off: ['psCE'],            email: 'zz.bt.wonops@qa.shopview.local' },
  // section 05 (toast buttons) — run62/mkroles5.mjs
  nosfd:      { role: 'ZZ BT NoSFD',      off: ['sfd'],              email: 'zz.bt.nosfd@qa.shopview.local' },
  noinvview:  { role: 'ZZ BT NoInvView',  off: ['invView'],          email: 'zz.bt.noinvview@qa.shopview.local' },
  nocustview: { role: 'ZZ BT NoCustView', off: ['custView'],         email: 'zz.bt.nocustview@qa.shopview.local' },
  noinvsfd:   { role: 'ZZ BT NoInvSFD',   off: ['invView', 'sfd'],   email: 'zz.bt.noinvsfd@qa.shopview.local' },
  // Ship To (23 Dec 2026): a full-permission person who can reach the test location only; and one with the other permission gaps its tests name
  oneloc:     { role: 'ZZ ST OneLoc',     off: [],                   email: 'zz.st.oneloc@qa.shopview.local' },
  noaparcust: { role: 'ZZ BT NoAPARCust', off: ['apar', 'custView'], email: 'zz.bt.noaparcust@qa.shopview.local' },
  // Ship To 10005678: its Customers > Create & Edit is taken away while an Edit Asset window is open (24 Dec 2026)
  addrperm:   { role: 'ZZ ST AddrPerm',   off: ['invView', 'psCE'],  email: 'zz.st.addrperm@qa.shopview.local' },
} as const;
export type RoleKey = keyof typeof ROLE_USERS;

const coll = (d: any): any[] => (Array.isArray(d) ? d : d?.collection ?? []);
async function findStaff(s: Session, email: string) { return coll((await call(s, '/api/staff?limit=200&search=' + encodeURIComponent(email))).j?.data).find((x: any) => String(x.email).toLowerCase() === email); }

/** Index of a permission switch/checkbox on the open role page (the SMALLEST block holding the row text — a large ancestor matches every row). */
export const idxOf = (page: Page, spec: Spec) => page.evaluate((spec) => {
  const ts = [...document.querySelectorAll('[role=switch], [role=checkbox]')];
  const lab = (t: Element) => { let r: any = t; for (let k = 0; k < 4 && r.parentElement; k++) { r = r.parentElement; if (r.innerText.trim().length > 3) break; } return r.innerText.replace(/subdirectory_arrow_right/g, '').replace(/\s+/g, ' ').trim(); };
  if (spec.sw) { const ex = ts.findIndex((t) => t.getAttribute('role') === 'switch' && lab(t) === spec.sw); return ex >= 0 ? ex : ts.findIndex((t) => t.getAttribute('role') === 'switch' && lab(t).startsWith(spec.sw + ' ')); }
  const holders = [...document.querySelectorAll('*')].filter((e: any) => e.innerText && e.innerText.includes(spec.row) && e.querySelector('[role=checkbox]'));
  holders.sort((a, b) => a.querySelectorAll('[role=checkbox]').length - b.querySelectorAll('[role=checkbox]').length);
  const h = holders[0]; if (!h) return -1; const cb = [...h.querySelectorAll('[role=checkbox]')].find((t) => lab(t) === spec.box); return cb ? ts.indexOf(cb) : -1;
}, spec);

/** Make the role through the screen (Create Custom Role → Admin template → name → permissions OFF → Create), reading each switch back. */
async function createRole(page: Page, name: string, off: string[]): Promise<string | null> {
  await page.goto(`${APP}/administration/roles-permissions`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4500);
  await page.getByRole('button', { name: /Create Custom Role/i }).first().click(); await page.waitForTimeout(2500);
  const d = page.locator('.q-dialog:visible').last(); await d.getByText('Admin', { exact: true }).first().click(); await page.waitForTimeout(600);
  await d.getByRole('button', { name: /^Apply$/ }).click(); await page.waitForTimeout(4000);
  await page.locator('input[aria-label="Role name*"]').first().fill(name);
  for (const k of off) {
    const i = await idxOf(page, PERM[k]); if (i < 0) throw new Error(`role ${name}: permission "${k}" not found on the Roles page`);
    const t = page.locator('[role=switch], [role=checkbox]').nth(i);
    if ((await t.getAttribute('aria-checked')) === 'true') { await t.click(); await page.waitForTimeout(500); }
    const cf = page.locator('.q-dialog:visible button').filter({ hasText: /^\s*(Disable|Confirm)\s*$/ }).last(); if (await cf.count()) { await cf.click(); await page.waitForTimeout(500); }  // "Disable View and Manage AP/AR Data?"
    if ((await t.getAttribute('aria-checked')) !== 'false') throw new Error(`role ${name}: could not turn "${k}" off`);
  }
  await page.getByRole('button', { name: /^(Save|Create)$/ }).last().click(); await page.waitForTimeout(1500);
  const cf = page.locator('.q-dialog:visible button', { hasText: /^Confirm$/ }).last(); if (await cf.count()) { await cf.click(); await page.waitForTimeout(2500); }
  // 16 Dec 2026 (Staging): "Similar role already exists — A role "<name>" with identical permissions already exists." The app refuses a duplicate;
  // that role HAS exactly the permissions asked for, so its name is returned and ensureRoleUser uses it instead.
  const dup = page.locator('.q-dialog:visible').filter({ hasText: /identical permissions already exists/i }).last();
  if (await dup.count()) { const t = await dup.innerText(); const m = t.match(/role\s+["“]([^"”]+)["”]\s+with identical permissions/i);
    await dup.locator('button').filter({ hasText: /^\s*(Close|Cancel|OK)\s*$/i }).last().click().catch(() => page.keyboard.press('Escape')); await page.waitForTimeout(800);
    return m ? m[1] : null; }
  return null;
}

/** The staff member for `key`, making the role and the staff member first when this site does not have them yet. Returns the staff row. */
export async function ensureRoleUser(s: Session, key: RoleKey): Promise<any> {
  const u = ROLE_USERS[key]; let row = await findStaff(s, u.email); if (row) return row;
  const me = (await call(s, '/api/auth/me')).j?.data; let org = me?.organization_id || me?.details?.organization_id || me?.organization?.id;
  // Staging (v26.50.2-abda213, 16 Dec 2026) answers /api/auth/me with 404 — read the organisation from the locations list instead
  if (!org) org = coll((await call(s, '/api/workplaces?per_page=5')).j?.data)[0]?.organization_id;
  const roles = async () => coll((await call(s, `/api/organizations/${org}/roles?pagination[rowsPerPage]=200`)).j?.data);
  let role = (await roles()).find((x: any) => (x.name ?? x.label) === u.role);
  if (!role) { const same = await createRole(s.page, u.role, [...u.off]); role = (await roles()).find((x: any) => (x.name ?? x.label) === u.role) || (same ? (await roles()).find((x: any) => (x.name ?? x.label) === same) : undefined); }
  if (!role && !u.off.length) role = (await roles()).find((x: any) => /^admin$/i.test(x.name ?? x.label ?? ''));   // full permissions wanted: the site's own Admin role (Staging refuses a second role with the same permissions)
  if (!role) throw new Error(`could not make the role ${u.role}: the site has ${(await roles()).map((x: any) => x.name ?? x.label).join(', ').slice(0, 300)}`);
  const deps = coll((await call(s, '/api/departments')).j?.data); const svc = deps.find((d: any) => (d.name ?? d.label) === 'Service') ?? deps[0];
  const wp = process.env.BT_WORKPLACE_ID;
  await call(s, '/api/iam/create', { email: u.email, first_name: 'ZZAUTOTEST BT', last_name: key, role_id: role.id, departments: [svc?.id].filter(Boolean), workPlaceId: wp, workplace_id: wp });
  row = await findStaff(s, u.email); if (!row) throw new Error(`could not make the staff member ${u.email}`);
  await call(s, '/api/staff/enrollment/create', { staffId: row.staff_id, workplaceId: wp, departmentId: svc?.id });
  return row;
}

/** Run `fn` in a fresh page signed in as the restricted user; always switches back to the admin afterwards. */
export async function asUser<T>(s: Session, key: RoleKey, fn: (q: Page, info: { perms: string[] }) => Promise<T>, opt: { phone?: boolean } = {}): Promise<T> {
  const row = await ensureRoleUser(s, key);
  let sw = await call(s, '/api/switch-user', { user_id: row.id });
  if (sw.status >= 300) { await call(s, '/api/exit-switch-user', {}); sw = await call(s, '/api/switch-user', { user_id: row.id }); }
  if (sw.status >= 300) throw new Error(`switch-user to ${ROLE_USERS[key].email}: HTTP ${sw.status} ${JSON.stringify(sw.j).slice(0, 160)}`);
  (s as any).switched = true; let ctx: BrowserContext | undefined;
  try {
    const fe = (await call(s, '/api/auth/me/fe-permissions')).j?.data ?? null; const user = sw.j?.data ?? null; const wp = process.env.BT_WORKPLACE_ID;
    ctx = await s.browser.newContext({ storageState: await s.ctx.storageState(), viewport: opt.phone ? { width: 390, height: 844 } : { width: 1440, height: 900 }, hasTouch: !!opt.phone, isMobile: !!opt.phone, ...(process.env.BT_PHONE_DPR ? { deviceScaleFactor: +process.env.BT_PHONE_DPR } : {}), ignoreHTTPSErrors: true });
    await ctx.route(/\/api\/(auth\/)?(login|logout|quick-login|iam\/logout)\b/i, (rt) => rt.abort());   // the restricted page must never sign the shared session out
    await ctx.addInitScript(([u, f, loc]: [any, any, any]) => { try { localStorage.setItem('user', JSON.stringify({ data: u })); if (f) localStorage.setItem('fe_permissions_wrapper', JSON.stringify(f)); localStorage.setItem('location', JSON.stringify(loc)); if (u?.token) localStorage.setItem('token', u.token); } catch { /* */ } }, [user, fe, wp] as any);
    const q = await ctx.newPage(); q.setDefaultTimeout(20_000);
    const perms: string[] = (fe?.fe_permissions || []).map((x: any) => x.name || x.slug || x);
    return await fn(q, { perms });
  } finally { await ctx?.close().catch(() => {}); await call(s, '/api/exit-switch-user', {}); (s as any).switched = false; }
}
export const go = async (q: Page, path: string) => { await q.goto(`${APP}${path}`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(4000); };
export { APIH };
