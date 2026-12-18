// zz-network-error-check — THROWAWAY (never in the hand-over set: playwright.handover.config.ts ignores zz-*). 18 Dec 2026: proves the
// one-time redo added to tests/22 10005352 (noErrors). A: the feature-flags request is made to fail ONCE, the way it did in headed2-22
// (positive control: the "Network Error" message really shows); a redo then leaves no error. B: it fails EVERY time — the redo must still
// see the error, so the check still fails a page that keeps erroring. Run ONLY when no other Staging run is active (quick-login).
import { test, expect } from '../fixtures/test.js';
import { norm, openJob, jobCard } from '../fixtures/ui.js';
import { customer, workOrder } from '../fixtures/api.js';
import { APP } from '../fixtures/boot.js';
const FF = /\/api\/organization\/feature-flags/;
for (const mode of ['once', 'always'] as const) {
  test(`${mode} · feature-flags request fails ${mode}`, async ({ page }) => {
    let n = 0; await page.route(FF, (r) => (mode === 'always' || n++ === 0) ? r.abort('failed') : r.continue());
    const errs = async () => norm((await page.locator('.q-notification:visible').allInnerTexts()).join(' '));
    await page.goto(`${APP}/customers`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
    const first = await errs(); console.log(mode, 'first:', JSON.stringify(first)); expect(first, 'positive control').toMatch(/network error/i);
    await page.reload({ waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
    const second = await errs(); console.log(mode, 'after redo:', JSON.stringify(second));
    if (mode === 'once') expect(second).not.toMatch(/error|failed/i); else expect(second).toMatch(/error|failed/i);
  });
}
// C (18 Dec 2026, proof h5-10 10001737): every Staging API request goes unanswered for 100 s, as in the 22:49:48–22:50:51 gap. Positive control: the
// job page really stays unloaded while the gap lasts. Then openJob must still load it — tries 1–3 fall inside the gap, try 4 (after the 20 s
// pause) lands after it. Before the fix (three tries back to back) this test fails.
test('gap · Staging answers nothing for 100 s, openJob still loads the job', async ({ s, page }) => {
  test.setTimeout(420_000);
  const W = await workOrder(s, await customer(s, `ZZAUTOTEST gap ${Date.now()}`), 'ZZ gap Unit');
  const until = Date.now() + 100_000; await page.route(/api\.staging\.shopview\.com/, (r) => Date.now() < until ? r.abort('failed') : r.continue());
  await page.goto(`${APP}/workorders/${W.id}/lines`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(15_000);
  expect(await jobCard(page).isVisible(), 'positive control: the job does not load during the gap').toBe(false);
  const lines: string[] = []; const log = console.log; console.log = (...a: unknown[]) => { lines.push(a.join(' ')); log(...a); };
  try { await openJob(page, W.id); } finally { console.log = log; }
  console.log('loaded', Math.round((Date.now() - until) / 1000), 's after the gap ended; retries:', lines.filter((l) => /opening it again/.test(l)).length);
  expect(lines.some((l) => /opening it again \(4\/5\)/.test(l)), 'needed a try after the third').toBe(true);
  await expect(jobCard(page)).toBeVisible();
});
