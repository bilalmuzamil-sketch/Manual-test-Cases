// 06 · Read how the "From other customers" suggestions under Name are built.
import { test } from '../../../bill-to/e2e/fixtures/test.js';
import * as H from '../st.js'; import fs from 'fs';
test('06 · probe4', async ({ s, page }) => { const c = await H.shop(s, 'ST-P4 Shop');
  await H.openCustomer(page, c.id); await H.openEdit(page); await H.clickAdd(page); await H.af(page, 'name').click(); await H.af(page, 'name').pressSequentially('zqplo', { delay: 60 }); await page.waitForTimeout(3500);
  const g = () => page.getByText('From other customers').last().evaluate((e) => { let p: any = e; for (let i = 0; i < 3 && p.parentElement; i++) { p = p.parentElement; if (p.innerText.length > 60) break; } return p.outerHTML; });
  fs.writeFileSync('/tmp/claude-0/shipto/sugg.html', await g()); await page.keyboard.press('ArrowDown'); await page.waitForTimeout(400); fs.writeFileSync('/tmp/claude-0/shipto/sugg2.html', await g());
  await page.keyboard.press('Enter'); await page.waitForTimeout(1500); fs.writeFileSync('/tmp/claude-0/shipto/sugg3.txt', await H.dlg(page).innerText()); });
