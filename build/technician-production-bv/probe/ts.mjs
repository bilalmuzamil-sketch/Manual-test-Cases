// Shared: create a clock record in Timesheet Activities > New, through the window. rec = {staff, wo, line, dep, start:'MM/DD/YYYY hh:mm AM', end}
import { T } from './common.mjs';
export async function newTs(k, rec) { const { page, log } = k, dlg = () => page.locator('.q-dialog:visible').last(), F = i => dlg().locator('.q-field').nth(i), item = t => page.locator('.q-menu:visible .q-item').filter({ hasText: t }).first();
  await page.locator('[data-test-id=button_new_timesheet]').click(); await page.waitForTimeout(1000);
  await F(0).click(); await page.keyboard.type(rec.staff); await page.waitForTimeout(900); await item(rec.staff).click(); await page.waitForTimeout(1000);
  if (rec.dep) { await F(1).click(); await page.waitForTimeout(800); await item(rec.dep).click(); await page.waitForTimeout(500); }
  if (rec.wo) { await F(2).click(); await page.waitForTimeout(500); await page.keyboard.type(rec.wo); await page.waitForTimeout(1800); await item(rec.wo).click(); await page.waitForTimeout(1200); await F(3).click(); await page.waitForTimeout(900); await item(rec.line).click(); await page.waitForTimeout(400); }
  const put = async (l, v) => { const i = dlg().locator('.q-field').filter({ hasText: l }).last().locator('input'); await i.click(); await i.fill(v); await page.waitForTimeout(300); return i.inputValue(); };
  log('TYPED', await put('Start', rec.start), '|', await put('End', rec.end)); await dlg().getByText('New Timesheet').first().click(); await page.waitForTimeout(500); await k.shot('ts-filled'); const c = dlg().locator('button').filter({ hasText: 'Create' }); log('CREATE off?', await c.isDisabled()); await c.click({ timeout: 4000 }).catch(e => log('cannot create', T(e.message).slice(0, 80))); await page.waitForTimeout(3000); log('AFTER', (await k.popt(500))); }
