// zz-network-error-check — THROWAWAY (never in the hand-over set: playwright.handover.config.ts ignores zz-*). 18 Dec 2026: proves the
// one-time redo added to tests/22 10005352 (noErrors). A: the feature-flags request is made to fail ONCE, the way it did in headed2-22
// (positive control: the "Network Error" message really shows); a redo then leaves no error. B: it fails EVERY time — the redo must still
// see the error, so the check still fails a page that keeps erroring. Run ONLY when no other Staging run is active (quick-login).
import { test, expect } from '../fixtures/test.js';
import { norm } from '../fixtures/ui.js';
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
