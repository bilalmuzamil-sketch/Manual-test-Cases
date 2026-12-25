// rules24.ts — 25 Dec 2026, Rule 173: rules for the wording proposed after a fresh reader's findings (run70/edit_1225b.py): the edit icon in the Ship To list, and changing the location by hand.
import * as H from './st.js'; import { X, first } from './engine.js';
const Q = '["“]([^"”]+)["”]'; type F = (x: X, m: RegExpMatchArray, n: number) => Promise<unknown>;
const S = (r: RegExp, f: F) => first.S.unshift([r, f]);
S(new RegExp(`^Click the ["“]Ship To["”] field, then click the edit icon of ${Q} in its list\\.$`), async (x, m) => { await H.clickRowEdit(x.page, m[1]); });
S(/^Sign in as a user who can reach the other location, click the location name and initials at the top right, then pick the other location under ["“]Change Location["”]\.$/, async (x) => {
  const { page } = x.s; await H.call(x.s, '/api/exit-switch-user', {}); x.page = page; x.vars.admin = true; await page.goto(`${H.APP}/customers`); await page.waitForTimeout(4000);
  await page.locator('header').getByText(/South Dallas/).first().click(); await page.waitForTimeout(1200); const chip = page.locator('.q-menu:visible').getByText(/South Dallas/).first(); await chip.click(); await page.waitForTimeout(1000);
  await page.locator('.q-menu:visible').last().getByText(String(x.vars.other.name).slice(0, 18)).first().click(); await page.waitForTimeout(5000); await H.stepShot(page, x.vars.step); x.notes.push('location changed by hand to: ' + x.vars.other.name); });
S(/^Open work order ["“]?([^"”\s]+)["”]? \([^)]*\)\. Then tap the pencil at the top right of the box with the work order's number; the Customer card opens below it\.$/, async (x, m) => { const j = Object.values(x.jobs).find((y) => y.number === m[1]) || x.jobs[m[1]]; if (!j) throw new Error('unknown job ' + m[1]); await H.openJob(x.page, j.id, j.ps); await x.page.locator('[data-test-id=button_toggle_work_order_details]').first().click(); await x.page.waitForTimeout(1500); });
S(/^Tap the ["“]Ship To["”] field on the Customer card\.$/, async (x) => { await H.openList(x.page); await x.page.waitForTimeout(600); });
