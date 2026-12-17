// zz-stg-pnotif.spec.ts — 17 Dec 2026, Staging: portal Settings: Payments → Payment Notifications ON + one recipient, so the SHOP's copy of the
// refund emails (run 62 tests 10006520 / 10006526-28, step "the shop's mailbox has Refund Processing and Refund Processed") lands in a mailbox we can
// read. Same change as on the QA site 15 Dec (/tmp/claude-0/p_notif_on.mjs). The recipient is a plus-address of the mailbox in /tmp/claude-0/mailbase
// (tag BT_SHOPTAG, default btstg1217shop) — never printed or committed. Run alone: --grep @pnotif. Writes /tmp/claude-0/pnotif-stg.json + picture.
import { test, expect } from '../fixtures/test.js';
import fs from 'fs';

test('portal Payment Notifications on, shop recipient added @pnotif', async ({ page }) => {
  const [L, D] = fs.readFileSync('/tmp/claude-0/mailbase', 'utf8').trim().split('@'); const addr = `${L}+${process.env.BT_SHOPTAG || 'btstg1217shop'}@${D}`;
  await page.locator('header .q-avatar, header [class*="avatar" i]').last().click(); await page.waitForTimeout(2000);
  const [p] = await Promise.all([page.context().waitForEvent('page', { timeout: 30_000 }), page.locator('.q-menu:visible .q-item').filter({ hasText: /Customer Portal/i }).first().click()]);
  await p.waitForLoadState().catch(() => {}); await p.waitForTimeout(8000); await p.setViewportSize({ width: 1440, height: 1600 });
  await p.goto(new URL('/admin/payments', p.url()).href); await p.waitForTimeout(6000);
  await p.getByText('Payment Notifications').first().click(); await p.waitForTimeout(2500);
  const box = p.locator('input[name=notifications_enabled]'); const before = { enabled: await box.isChecked(), hadRecipient: (await p.locator('textarea').last().inputValue()).includes(addr) };
  if (!before.enabled) await p.getByText('Enable payment notifications').first().click();
  const ta = p.locator('textarea').last(); const cur = await ta.inputValue(); if (!cur.includes(addr)) await ta.fill(cur ? cur + '\n' + addr : addr);
  await p.getByRole('button', { name: /^\s*Save\s*$/ }).last().click(); await p.waitForTimeout(4000);
  await p.reload(); await p.waitForTimeout(6000); await p.getByText('Payment Notifications').first().click(); await p.waitForTimeout(2500);
  const after = { enabled: await p.locator('input[name=notifications_enabled]').isChecked(), recipientSaved: (await p.locator('textarea').last().inputValue()).includes(addr) };
  fs.writeFileSync('/tmp/claude-0/pnotif-stg.json', JSON.stringify({ at: new Date().toISOString(), before, after }, null, 1));
  await p.screenshot({ path: '/tmp/claude-0/pnotif-stg.png' }); console.log('pnotif', JSON.stringify({ before, after }));
  expect(after.enabled, 'Payment Notifications switched on (read back after reload)').toBe(true); expect(after.recipientSaved, 'recipient saved (read back)').toBe(true);
});
