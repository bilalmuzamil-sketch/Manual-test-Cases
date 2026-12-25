// Create OUR OWN technicians in Settings > Staff through the window (names Test-SV-13755 <X>). ALIAS=<mail prefix+%s@domain> comes from the environment, never from the repo.
import { open, T } from './common.mjs'; const k = await open('p10-' + process.argv[2], '/workorders'), { page, step, log, done } = k;
const names = process.argv.slice(2), dlg = () => page.locator('.q-dialog:visible').last();
const f = l => dlg().locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: l }) }).first();
const pick = async (l, rx) => { await f(l).click(); await page.waitForTimeout(900); await page.locator('.q-menu:visible .q-item').filter({ hasText: rx }).first().click(); await page.waitForTimeout(500); if (await page.locator('.q-menu:visible').count()) { await page.keyboard.press('Tab'); await page.waitForTimeout(400); } };
await step('staff', async () => { await k.settings('Staff'); });
for (const n of names) await step('create-' + n, async () => {
  await page.locator('[data-test-id=button_add_new_staff_member]').click(); await page.waitForTimeout(1200);
  await f('First Name').locator('input').fill('Test-SV-13755'); await f('Last Name').locator('input').fill(n); await f('Email').locator('input').fill(process.env.ALIAS.replace('%s', 'tp' + n.toLowerCase().replace(/\W/g, '')));
  await pick('Role', /^\s*Technician\s*$/); await pick('Location', /South Dallas/).catch(e => log('loc', e.message.slice(0, 80)));
  await dlg().locator('.q-field').filter({ hasText: 'All Departments' }).first().click(); await page.waitForTimeout(900); log('DEPS', await k.popt(300)); await page.locator('.q-menu:visible .q-item').first().click(); await page.waitForTimeout(400); await dlg().getByText('New Staff Member').first().click(); await page.waitForTimeout(400);
  log('LOCMENU', await k.popt(200)); await dlg().locator('.q-toggle').filter({ hasText: 'Time Clock' }).click(); await page.waitForTimeout(300); const t = dlg().locator('.q-toggle').filter({ hasText: 'Technician' }); log('TECH before', await t.getAttribute('aria-checked')); if (await t.getAttribute('aria-checked') !== 'true') await t.click(); await k.shot('filled-' + n);
  const sv = dlg().locator('button').filter({ hasText: 'Save & Close' }); log('SAVE disabled', await sv.isDisabled()); await sv.click(); await page.waitForTimeout(3500); log(n, 'AFTER', (await k.popt(400)).map(s => s.replace(/\S+@\S+/g, '<email>'))); await k.shot('after-' + n); });
const s = await k.api('GET', 'staff?limit=300'); log('API', s.s, JSON.stringify(s.d).slice(0, 200).replace(/\S+@\S+/g, '')); const L = (Array.isArray(s.d) ? s.d : s.d.collection || s.d.staff || Object.values(s.d).find(Array.isArray) || []); log('OURS', L.filter(x => /Test-SV-13755/.test(JSON.stringify(x))).map(x => [x.last_name || x.name, x.id, x.staff_id]));
await done();
