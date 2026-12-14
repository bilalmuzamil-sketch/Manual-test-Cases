// t08_setrule.mjs — 14 Dec 2026, S7-R3 tier test data: from tier "BT-S7-3 Tier ZZAUTOTEST" open General Matrix (edit_note), switch the tier's column from
// "Previous tier" to Markup % and give every cost range 10% markup (Default is 300%…), then Save. GO=1 saves; otherwise only reads the dropdown options.
import { ui } from './btui.mjs';
const TIER = process.env.TIER || '5a31ce02-ae57-4504-9e55-d075162938a4';
const u = await ui(); const p = u.p; u.test('setrule');
await u.s.go('/administration/pricing/tiers/' + TIER); await p.waitForTimeout(5000);
await p.locator('tr').filter({ hasText: 'General Matrix' }).first().locator('button').filter({ hasText: 'edit_note' }).first().click(); await p.waitForTimeout(4000);
const head = p.locator('th, .q-th').filter({ hasText: 'BT-S7-3' }).first(); console.log('HEAD', (await head.innerText()).replace(/\s+/g, ' '));
await head.locator('.q-field, .q-select, [role=combobox], button').first().click(); await p.waitForTimeout(1200); const opts = await u.menuItems(); console.log('OPTIONS', opts); await u.snap('options');
if (process.env.GO) { const DRY = process.env.DRY;
  await p.locator('.q-menu:visible .q-item').filter({ hasText: /^Markup/ }).first().click(); await p.waitForTimeout(1500);
  const rows = p.locator('tbody tr'); const n = await rows.count(); let filled = 0; console.log('ROW1', await rows.nth(0).evaluate(e => [...e.children].map((c,i) => i + ':' + c.innerText.replace(/\s+/g,' ') + ':' + [...c.querySelectorAll('input')].map(x => (x.getAttribute('aria-label')||'') + '=' + x.value).join(',')).join(' ¦ ')));
  const ins = p.locator('input[aria-label*=" to $"][aria-label^="2 BT-S7-3"]'); const k = await ins.count(); for (let i = 0; i < k; i++) { await ins.nth(i).fill('10'); filled++; }
  console.log('filled', filled, 'of', n); await u.snap('filled'); if (DRY) process.exit(0);
  await p.getByRole('button', { name: 'Save' }).click(); await p.waitForTimeout(3000);
  console.log('AFTER SAVE', (await p.locator('.q-dialog:visible, .q-notification').allInnerTexts()).join(' || ').slice(0, 800)); await u.snap('saved');
  const conf = p.locator('.q-dialog:visible .q-btn').filter({ hasText: /Save|Confirm|Apply/ }); if (await conf.count()) { await conf.last().click(); await p.waitForTimeout(3000); console.log('CONFIRMED', (await p.locator('.q-notification').allInnerTexts()).join(' | ')); await u.snap('confirmed'); }
}
process.exit(0);
