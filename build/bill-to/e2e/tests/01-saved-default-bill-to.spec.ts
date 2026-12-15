// 01 · Saved default Bill To on the customer page — TMS run 62 section "Saved default Bill To on the customer page".
// One test per manual case, TMS case id FIRST in the name and as a tag. Every case here PASSED by hand on the QA site (qb1/sv12289, 9–10 Dec 2026)
// before it was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 1 — quoted in the manual case.
// Each test makes its own customers ("BT-S1-n … <run stamp>") through the app's own calls, then checks the screen.
// 10000636 (no AP/AR access) and 10000637 (no Customers Create & Edit) run AS a restricted staff member (fixtures/roles.ts).
import { test, expect } from '../fixtures/test.js';
import { customer, setCustomer, workOrder, nm } from '../fixtures/api.js';
import { asUser, go } from '../fixtures/roles.js';
import { openCustomer, dlg, menuItems, bitLine, changeLink, paysFor, counters, mainText, woBillTo, pick, openJob, counterSale, norm } from '../fixtures/ui.js';

test.describe('01 · Saved default Bill To on the customer page', () => {

  test('10000626 · The customer page shows Bill Invoices To with Change @c10000626', async ({ s, page }) => {
    const payer = nm('BT-S1-1 Payer'), branch = nm('BT-S1-1 Branch');
    const p = await customer(s, payer); const b = await customer(s, branch, p);
    await openCustomer(page, b);
    // Step 1: "Bill Invoices To" with the payer and "Change"; the line sits under IBS, Contacts and Assets below it.
    await expect(bitLine(page)).toBeVisible(); await expect(page.locator('main')).toContainText(payer); await expect(changeLink(page)).toBeVisible();
    const yIbs = (await page.locator('text=IBS').first().boundingBox())!.y, yBit = (await bitLine(page).boundingBox())!.y, yCnt = (await counters(page).first().boundingBox())!.y;
    expect(yBit, '"Bill Invoices To" sits under IBS').toBeGreaterThan(yIbs); expect(yCnt, 'Contacts/Assets below it').toBeGreaterThan(yBit);
    // Step 2: the window — title, explanation line, field showing the payer, Cancel and Save.
    await changeLink(page).click(); const d = dlg(page); await expect(d).toBeVisible();
    await expect(d).toContainText('Bill Invoices To');
    await expect(d).toContainText(`New work orders and part sales for ${branch} will be billed to this customer. Existing ones don't change.`);
    await expect(d.locator('label').filter({ hasText: 'Bill Invoices To' })).toContainText(payer);
    await expect(d.getByRole('button', { name: /^cancel$/i })).toBeVisible(); await expect(d.getByRole('button', { name: /^save$/i })).toBeVisible();
    await page.keyboard.press('Escape');
  });

  test('10000628 · Bill Invoices To lists this customer first and narrows as you type @c10000628', async ({ s, page }) => {
    const payer = nm('BT-S1-2 Payer'), branch = nm('BT-S1-2 Branch'), zeph = nm('BT-S1-2 Zephyrine Fleet');
    const p = await customer(s, payer); await customer(s, zeph); const b = await customer(s, branch, p);
    await openCustomer(page, b);
    await expect(bitLine(page)).toBeVisible(); await expect(page.locator('main')).toContainText(payer); await expect(changeLink(page)).toBeVisible();   // step 1
    await changeLink(page).click(); const d = dlg(page); await expect(d).toBeVisible();                                                               // step 2
    await d.locator('label').filter({ hasText: 'Bill Invoices To' }).first().click(); await page.waitForTimeout(1800);                              // step 3
    let list = await menuItems(page); expect(list[0], 'first option is this customer').toBe(`${branch} (this customer)`);
    const inp = d.locator('input').first();
    await inp.fill('BT-S1-2'); await page.waitForTimeout(2200); list = await menuItems(page);                                                      // step 4
    expect(list[0]).toBe(`${branch} (this customer)`); expect(list.some((t) => t.startsWith(payer)), 'the current pick is listed').toBeTruthy();
    await inp.fill(zeph); await page.waitForTimeout(2200); list = await menuItems(page);                                                           // step 5
    expect(list[0]).toBe(`${branch} (this customer)`); expect(list.slice(1).every((t) => t.includes('Zephyrine')), 'only Zephyrine customers follow').toBeTruthy();
    await page.keyboard.press('Escape'); await page.keyboard.press('Escape');
  });

  test('10000629 · Saving (this customer) clears the default and the payer\'s Pays for counter @c10000629', async ({ s, page }) => {
    const payer = nm('BT-S1-3 Payer'), branch = nm('BT-S1-3 Branch');
    const p = await customer(s, payer); const b = await customer(s, branch, p);
    await openCustomer(page, p); await expect(paysFor(page)).toBeVisible(); expect(norm(await paysFor(page).locator('xpath=..').innerText())).toContain('1');   // step 1
    await openCustomer(page, b); await expect(bitLine(page)).toBeVisible(); await expect(page.locator('main')).toContainText(payer);                          // step 2
    await changeLink(page).click(); const d = dlg(page); await expect(d.locator('label').filter({ hasText: 'Bill Invoices To' })).toContainText(payer);       // step 3
    await d.locator('label').filter({ hasText: 'Bill Invoices To' }).first().click(); await page.waitForTimeout(1500);
    await page.locator('.q-menu:visible .q-item').filter({ hasText: '(this customer)' }).first().click(); await page.waitForTimeout(800);
    // step 4 — the case says the field shows "<branch> (this customer)"; the PRD (S1-R5) only says that option is FIRST and that saving it clears the
    // default, and elsewhere (S2-R1, S3-R2) the field reads "This customer". The app shows "This Customer" (also on 9 Dec, when this case passed by hand).
    // The test follows the PRD's logic (Rule 137): either wording of "this customer" passes. Case wording reported to the QA lead, not edited (Rule 114).
    await expect(d.locator('label').filter({ hasText: 'Bill Invoices To' })).toContainText(new RegExp(`this customer`, 'i'));
    await d.getByRole('button', { name: /^save$/i }).click(); await expect(page.locator('.q-dialog:visible')).toHaveCount(0);                                // step 5
    await expect(counters(page).first()).toBeVisible(); await expect(page.locator('text=Bill Invoices To')).toHaveCount(0); await expect(page.getByText('Change', { exact: true })).toHaveCount(0);
    await openCustomer(page, p); await expect(counters(page).first()).toBeVisible(); await expect(page.locator('text=/Pays for/')).toHaveCount(0);           // step 6
  });

  test('10000630 · A changed default applies only to work orders and part sales created afterwards @c10000630', async ({ s, page }) => {
    const one = nm('BT-S1-4 Payer One'), two = nm('BT-S1-4 Payer Two'), branch = nm('BT-S1-4 Branch');
    const p1 = await customer(s, one); await customer(s, two); const b = await customer(s, branch, p1);
    const wo = await workOrder(s, b, 'BT-S1-4 Unit');   // made while Payer One is the default → its Bill To is Payer One
    await openCustomer(page, b); await expect(page.locator('main')).toContainText(one);                                                  // step 1
    await changeLink(page).click(); const d = dlg(page); await expect(d).toBeVisible();                                                  // step 2
    await pick(page, d, 'Bill Invoices To', two, two);                                                                                    // step 3
    await d.getByRole('button', { name: /^save$/i }).click(); await expect(page.locator('.q-dialog:visible')).toHaveCount(0);            // step 4
    await expect(page.locator('main')).toContainText(two);
    await openJob(page, wo.id); await expect(page.locator('body')).toContainText(branch);   // the Customer card sits outside <main>                                                 // step 5
    await expect(woBillTo(page)).toContainText(one);                                                                                      // step 6: existing work order unchanged
    // steps 7–11: a new work order for the branch — no Bill To field in the window; the new work order's Bill To is Payer Two
    await page.goto(`${page.url().replace(/\/workorders.*/, '')}/workorders`); await page.waitForTimeout(3000);
    await page.locator('[data-test-id=button_new_work_order]').first().click(); const nw = dlg(page); await expect(nw).toBeVisible();
    await expect(nw.locator('label').filter({ hasText: /^\s*Bill To/ })).toHaveCount(0);
    await pick(page, nw, 'Customer', branch, branch); await pick(page, nw, 'Asset', null, 'BT-S1-4 Unit');
    await expect(nw.locator('label').filter({ hasText: /^\s*Bill To/ })).toHaveCount(0);
    await nw.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(6000);
    await expect(page.locator('body')).toContainText(branch); await expect(woBillTo(page)).toContainText(two);
    // steps 12–15: a new part sale — no Bill To field; its Bill To is Payer Two
    await openCustomer(page, b); await page.locator('.q-tab').filter({ hasText: /^\s*Part Sales/ }).first().click(); await page.waitForTimeout(3000);
    await page.getByRole('button', { name: /new part sale/i }).first().click(); const ps = dlg(page); await expect(ps).toBeVisible();
    await expect(ps.locator('label').filter({ hasText: /^\s*Bill To/ })).toHaveCount(0); await expect(ps).toContainText(branch);
    await ps.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(6000);
    await expect(page.locator('body')).toContainText(branch); await expect(woBillTo(page)).toContainText(two);
  });

  test('10000631 · The Pays for counter, tooltip and window list the customers billed to it @c10000631', async ({ s, page }) => {
    const payer = nm('BT-S1-5 Payer'), zulu = nm('BT-S1-5 Zulu Branch'), alpha = nm('BT-S1-5 Alpha Branch');
    const p = await customer(s, payer); await customer(s, zulu, p); const a = await customer(s, alpha, p);   // Zulu made first, so A to Z differs from creation order
    await openCustomer(page, p); await expect(paysFor(page)).toBeVisible(); expect(norm(await paysFor(page).locator('xpath=..').innerText())).toContain('2');   // step 1
    await paysFor(page).hover(); await expect(page.locator('.q-tooltip:visible')).toContainText('Customers billed to this customer by default');               // step 2
    await paysFor(page).click(); const d = dlg(page);                                                                                                            // step 3
    await expect(d).toContainText(`${payer} pays for`);
    const links = await d.locator('a').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.trim()));
    expect(links.slice(0, 2), 'A to Z, each a link').toEqual([alpha, zulu]);
    await expect(d).toContainText(`These customers bill new work orders and part sales to ${payer} by default.`); await expect(d.getByRole('button', { name: /close/i })).toBeVisible();
    await d.getByRole('button', { name: /close/i }).click(); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); await expect(page).toHaveURL(new RegExp(p));   // step 4
    await paysFor(page).click(); await expect(dlg(page)).toContainText(`${payer} pays for`);                                                                      // step 5
    await dlg(page).locator('a').filter({ hasText: alpha }).first().click(); await expect(page).toHaveURL(new RegExp(a)); await expect(page.locator('main')).toContainText(alpha);   // step 6
  });

  test('10000634 · A long Pays for list scrolls inside its window @c10000634', async ({ s, page }) => {
    const payer = nm('BT-S1-6 Payer'); const p = await customer(s, payer); const N = 22;
    for (let i = 1; i <= N; i++) await customer(s, nm(`BT-S1-6 Branch ${String(i).padStart(2, '0')}`), p);
    await openCustomer(page, p); expect(norm(await paysFor(page).locator('xpath=..').innerText())).toContain(String(N));                 // step 1
    await paysFor(page).click(); const d = dlg(page);                                                                                    // step 2
    const links = d.locator('a'); await expect(links.first()).toContainText(nm('BT-S1-6 Branch 01'));
    await expect(d).toContainText(`${payer} pays for`); await expect(d.getByRole('button', { name: /close/i })).toBeVisible();
    const before = await page.evaluate(() => window.scrollY); const last = links.last(); await last.scrollIntoViewIfNeeded(); await page.mouse.wheel(0, 3000); await page.waitForTimeout(800);   // step 3
    await expect(last).toContainText(nm(`BT-S1-6 Branch ${N}`)); await expect(last).toBeInViewport();
    expect(await page.evaluate(() => window.scrollY), 'the page behind does not scroll').toBe(before);
    await expect(d.getByRole('button', { name: /close/i })).toBeVisible(); await d.getByRole('button', { name: /close/i }).click();
  });

  test('10000635 · A customer that bills itself shows no Bill Invoices To line on its page @c10000635', async ({ s, page }) => {
    const solo = await customer(s, nm('BT-S1-7 Solo'));
    await openCustomer(page, solo); await expect(counters(page).first()).toBeVisible();                                                  // step 1
    await expect(page.locator('text=Bill Invoices To')).toHaveCount(0); await expect(page.getByText('Change', { exact: true })).toHaveCount(0);
    await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(2000);                         // step 2
    await expect(dlg(page).locator('label').filter({ hasText: 'Bill Invoices To' }).first()).toContainText('This customer');
    await page.keyboard.press('Escape');
  });

  test('10000638 · The Counter Sale customer\'s page offers no way to set Bill Invoices To @c10000638', async ({ s, page }) => {
    const cs = await counterSale(s); await openCustomer(page, cs.id);
    await expect(counters(page).first()).toBeVisible(); await expect(page.locator('text=Bill Invoices To')).toHaveCount(0); await expect(page.getByText('Change', { exact: true })).toHaveCount(0);
  });

  test('10000641 · A new work order bills the payer, not the payer\'s own default (one hop) @c10000641', async ({ s, page }) => {
    const parent = nm('BT-S1-11 Parent'), payer = nm('BT-S1-11 Payer'), branch = nm('BT-S1-11 Branch');
    const pa = await customer(s, parent); const py = await customer(s, payer, pa); const b = await customer(s, branch, py);
    await workOrder(s, b, 'BT-S1-11 Unit');          // gives the branch its asset
    await workOrder(s, py, 'BT-S1-11 Payer Unit');   // "New Work Order" is greyed on a customer with no asset (hand-run finding)
    await openCustomer(page, py); await expect(page.locator('main')).toContainText(parent); expect(norm(await paysFor(page).locator('xpath=..').innerText())).toContain('1');   // step 1
    await page.getByRole('button', { name: /new work order/i }).first().click(); const d = dlg(page); await expect(d).toBeVisible();     // step 2
    await pick(page, d, 'Customer', branch, branch); await pick(page, d, 'Asset', null, 'BT-S1-11 Unit');                                // steps 3–4
    await expect(d.locator('label').filter({ hasText: /^\s*Bill To/ })).toHaveCount(0);
    await d.getByRole('button', { name: /^save$/i }).click(); await page.waitForTimeout(6000); await expect(page.locator('body')).toContainText(branch);   // step 5
    await expect(woBillTo(page)).toContainText(payer); await expect(woBillTo(page)).not.toContainText(parent);                           // step 6
  });

  test('10000904 · At phone width the customer page shows Bill Invoices To, Change and Pays for @c10000904', async ({ s, page }) => {
    const parent = nm('BT-S1-13 Parent'), payer = `BT-S1-13-NorthernPlainsHeavyTruckandTrailerRepairServicesWest${process.env.BT_STAMP || ''}`.slice(0, 80), branch = nm('BT-S1-13 Branch');
    const pa = await customer(s, parent); const py = await customer(s, payer + ' ' + Date.now() % 1000, pa); const b = await customer(s, branch, py);
    const vp = page.viewportSize(); await page.setViewportSize({ width: 390, height: 844 });
    try {
      await openCustomer(page, b); await expect(bitLine(page)).toBeVisible(); await expect(changeLink(page)).toBeInViewport();             // step 1
      expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'no sideways page scroll').toBeTruthy();
      await openCustomer(page, py); await expect(page.locator('main')).toContainText(parent); await expect(changeLink(page)).toBeVisible(); // step 2
      expect(norm(await paysFor(page).locator('xpath=..').innerText())).toContain('1');
    } finally { if (vp) await page.setViewportSize(vp); }
  });

  test('10005311 · Counter Sale is never offered in the Bill Invoices To window @c10005311', async ({ s, page }) => {
    const payer = nm('BT-S1-16 Payer'), branch = nm('BT-S1-16 Branch'); const p = await customer(s, payer); const b = await customer(s, branch, p); const cs = await counterSale(s);
    await openCustomer(page, b); await expect(page.locator('main')).toContainText(payer); await expect(changeLink(page)).toBeVisible();  // step 1
    await changeLink(page).click(); const d = dlg(page); await expect(d).toBeVisible();                                                   // step 2
    await d.locator('label').filter({ hasText: 'Bill Invoices To' }).first().click(); await page.waitForTimeout(1000);
    await d.locator('input').first().fill(cs.name); await page.waitForTimeout(2200); const list = await menuItems(page);                 // step 3
    expect(list[0]).toBe(`${branch} (this customer)`); expect(list.some((t) => t === cs.name || t.startsWith(cs.name + ' ')), 'Counter Sale not offered').toBeFalsy();
    await page.keyboard.press('Escape'); await page.keyboard.press('Escape');
  });

  // @c10000636 @c10000637 (tags for make_mapping.py) — AS a staff member whose role lacks one permission (fixtures/roles.ts: switch-user, always switched back).
  for (const [id, who, n, why] of [['10000636', 'noapar', '8', 'AP/AR Data access'], ['10000637', 'nocustce', '9', 'Customers Create & Edit']] as const) {
    test(`${id} · Without ${why} the Bill Invoices To line shows without Change @c${id}`, async ({ s }) => {
      const payer = nm(`BT-S1-${n} Payer`), branch = nm(`BT-S1-${n} Branch`); const p = await customer(s, payer); const b = await customer(s, branch, p);   // set by the Admin, BEFORE switching
      await asUser(s, who, async (q, info) => {
        expect(info.perms.length, 'the restricted user is signed in').toBeGreaterThan(0);
        await go(q, `/customers/${b}`);                                                                                                       // step 1
        await expect(q.locator('main')).toContainText(branch);                     // positive control: the right customer page is open
        await expect(q.locator('text=Bill Invoices To').first()).toBeVisible(); await expect(q.locator('main')).toContainText(payer);
        await expect(q.getByText('Change', { exact: true })).toHaveCount(0);
      });
    });
  }
});
