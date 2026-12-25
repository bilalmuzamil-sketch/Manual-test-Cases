// Shared bits for the Technician Production set-up walks.
import { start, T } from '../../ship-to-bv/probe/lib.mjs';
export { T };
export async function open(name, route) {
  const k = await start(name, route), { page } = k; await page.setViewportSize({ width: 1700, height: 1000 });
  k.hdr = page.locator('header, .q-header'); k.shot = n => page.screenshot({ path: `${k.OUT}/${n}.png` });
  k.popt = async (n = 1500) => (await page.locator('.q-menu:visible, .q-dialog:visible, .q-notification:visible').allInnerTexts()).map(T).map(s => s.slice(0, n));
  k.fields = (sc = '.q-dialog:visible') => page.locator(`${sc} .q-field, ${sc} .q-checkbox, ${sc} .q-toggle, ${sc} .q-radio, ${sc} button`).evaluateAll(a => a.filter(x => x.offsetParent).map(x => (x.classList[0] || x.tagName) + ':' + ((x.querySelector('.q-field__label') || x).innerText || x.getAttribute('aria-label') || '').replace(/\s+/g, ' ').slice(0, 45) + (x.querySelector('input')?.value ? '=' + x.querySelector('input').value.slice(0, 30) : '') + (x.getAttribute('aria-checked') ? '=' + x.getAttribute('aria-checked') : '')).slice(0, 60));
  k.profile = async () => { await k.hdr.locator('[data-test-id=profile_menu_button]').click(); await page.waitForTimeout(900); };
  k.settings = async item => { await k.profile(); await page.locator('.q-menu:visible').getByText('Settings', { exact: true }).click(); await page.waitForTimeout(3000); if (item) { await page.getByText(item, { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(3500); } };
  k.report = async item => { await k.hdr.getByText('Reports', { exact: true }).first().click(); await page.waitForTimeout(1200); await page.getByText(item, { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(4500); };
  k.btns = (sc) => page.locator(`${sc} button, ${sc} a, ${sc} .q-icon`).evaluateAll(a => a.filter(x => x.offsetParent).map(x => (x.innerText || '').replace(/\s+/g, ' ').slice(0, 30) + '|' + (x.getAttribute('aria-label') || '') + '|' + (x.getAttribute('data-test-id') || '')).slice(0, 40));
  return k;
}
