// test.ts — the shared fixture: ONE signed-in browser per worker (`s`), reused by every test in the file, plus `page` = its page.
import { test as base, expect as baseExpect } from 'playwright/test';
// BT_SOFT=1 (17 Dec 2026, design judging on Staging): every expect is soft, so a test records each failed check and goes on to picture every step
// (stepShot) instead of stopping at the first one. Never used for a pass/fail run by itself — the pictures are then judged by hand.
const expect = process.env.BT_SOFT === '1' ? baseExpect.configure({ soft: true }) : baseExpect;
import { boot, APP, type Session } from './boot.js';
import { call } from './api.js';
import { attach as attachPace, factor as paceFactor, median as paceMedian } from './pace.js';
const perms = async (s: Session) => (((await call(s, '/api/auth/me/fe-permissions')).j?.data?.fe_permissions) || []).length;
// Applied to every fresh sign-in of the shared browser (worker start, and signInAgain below).
async function prep(s: Session) { attachPace(s.page);
  // 17 Dec 2026 (hand-over proof h2, 10000732): Staging can answer a page with the app's own "This section could not load … Reload" screen. Whenever
  // that screen is up before a test's next action or check, reload the page (the address keeps the tab, e.g. …/finance) and go on.
  await s.page.addLocatorHandler(s.page.getByText(/This section could not load|Part of the page failed to load/).first(), async () => {
    console.log(`load-error guard: "could not load" on ${s.page.url()} — reloading`); await s.page.reload({ waitUntil: 'domcontentloaded' }); await s.page.waitForTimeout(3000); }); }
// 18 Dec 2026 (hand-over proof h4-13, 10005342; trace): "switch back to the admin" (POST /api/exit-switch-user) answered 200 but its reply set the
// session cookie twice, and the browser kept NEITHER — every later call answered 401 not_authenticated, so the next test failed before it began.
// Seen once in ~5 full passes. When the admin cannot be restored by switching back, sign the shared browser in again from scratch — the same
// sign-in a fresh worker makes (which is how the tests after the failure passed) — and carry on.
export async function signInAgain(s: Session, why = 'the shared sign-in was lost after switching back to the admin') { console.log(`sign-in guard: ${why} — signing in again`);
  const old = s.browser; const n = await boot('/customers'); Object.assign(s, n); (s as any).switched = false; await prep(s); await old.close().catch(() => {}); }
export const test = base.extend<{ page: import('playwright/test').Page }, { s: Session; workplace: string | undefined }>({
  // 17 Dec 2026 (hand-over proof h1): a file or describe block can sign in at another location with test.use({ workplace: '<name contains>' }) —
  // Playwright then starts a fresh worker (sign-in) for it. Section 08 needs a location that remits to ANOTHER location (PRD v36 S8-R5: a location
  // set to "To this address" prints no Remit Payment To box), and Staging's home location remits to itself.
  workplace: [undefined, { scope: 'worker', option: true }],
  s: [async ({ workplace }, use) => { if (workplace) process.env.BT_WORKPLACE = workplace; const s = await boot('/customers'); await prep(s); (s as any).adminPerms = await perms(s);
    await use(s); await s.browser.close(); }, { scope: 'worker' }],
  // Guard (15 Dec 2026): a restricted-role test that died mid-way could leave the shared sign-in SWITCHED to that user, and every later test then
  // ran as them (all of section 12 failed that way). Each test starts by checking the admin's permission count and switches back if it dropped.
  page: async ({ s }, use, testInfo) => {
    // Pace (17 Dec 2026, fix5): on a slow Staging the fixed pauses and the time limit grow with the measured speed (fixtures/pace.ts).
    const f = paceFactor(); if (f > 1.15) { testInfo.setTimeout(Math.round(Math.max(testInfo.timeout, 240_000 * f))); console.log(`pace: Staging answers in ~${paceMedian()} ms (median) — fixed pauses ×${f.toFixed(1)}, time limit ${Math.round(testInfo.timeout / 1000)} s`); } const want = (s as any).adminPerms || 0; if (want && (await perms(s)) < want) { await call(s, '/api/exit-switch-user', {}); if ((await perms(s)) < want) await signInAgain(s); if ((await perms(s)) < want) throw new Error('the shared sign-in is switched to another user and could not be switched back'); }
    // Guard (17 Dec 2026, hand-over proof fix3): the active location lives in the browser's storage (boot.ts). A test that switches location in
    // the app (14 c10000813) left the shared page on Location B, and the NEXT test (19 c10005349) made its work order at the home location and
    // got "WorkOrder not found" opening it. Each test's starting location is saved here and put back after it, whatever the test did.
    const KEYS = ['location', 'timezone', 'country_code', 'current_shop_id'];
    const onApp = () => s.page.url().startsWith(APP);
    const saved: [string, string | null][] | null = onApp() ? await s.page.evaluate((k) => k.map((x) => [x, localStorage.getItem(x)] as [string, string | null]), KEYS).catch(() => null) : null;
    try { await use(s.page); } finally {
      if (saved && onApp()) {
        const now = await s.page.evaluate(() => localStorage.getItem('location')).catch(() => null);
        if (now !== saved[0][1]) { console.log(`location guard: test left the browser on ${now}; restoring ${saved[0][1]}`);
          await s.page.evaluate((kv) => kv.forEach(([k, v]) => (v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v))), saved).catch(() => {}); }
      }
    } },
});
export { expect };

/** 16 Dec 2026 (Staging): a picture of the screen at each numbered step, so every Staging result carries one screenshot per expected result
 *  (Rules 130/148). Saved as step-<n>.png in the test's output folder (a repeat of the same step becomes step-<n>b.png …). Never fails a test. */
import fs from 'fs';
export async function stepShot(page: import('playwright/test').Page, n: number | string) {
  if (process.env.BT_STEPSHOTS === '0') return; // 28 Dec 2026: the hand-over package takes no picture of every step (faster); a failure still gets one
  if (!/staging/.test(process.env.BT_APP || '') && !process.env.BT_STEPSHOTS) return;
  try {
    let f = test.info().outputPath(`step-${n}.png`); let k = 0;
    while (fs.existsSync(f) && k < 25) f = test.info().outputPath(`step-${n}${String.fromCharCode(98 + k++)}.png`);
    await page.screenshot({ path: f, timeout: 8000 });
  } catch { /* a picture is evidence, never a reason to fail */ }
}

/** 17 Dec 2026 (hand-over to Mudassir): where a test writes extra evidence files (PDFs, facts.json, pictures beyond step shots).
 *  Default: test-results/evidence/<name> under this folder, so it runs on any machine. BT_EVDIR=<folder> sends them elsewhere
 *  (our own runs set BT_EVDIR to build/bill-to/run62/ev so the result-posting scripts find them). */
import path from 'path';
export function evDir(name: string) { const d = path.resolve(process.env.BT_EVDIR || path.join(process.cwd(), 'test-results', 'evidence'), name); fs.mkdirSync(d, { recursive: true }); return d; }
