// Shared by the Phase 11 walks: open MY customer's Edit Customer, its Ship To list, type like a person, read the window.
import { go2 } from './flib.mjs'; import fs from 'fs';
export const IDS = g => JSON.parse(fs.readFileSync(process.env.OUT + '/w181-' + g + '/ids.json'));
export async function pk(name) { const k = await go2(name), { page, go, dlg, fld, vals, menu, T, log } = k;
  const openShip = async () => { await fld(dlg(), /^Ship To/).click(); await page.waitForTimeout(1200); };
  const edit = async c => { await go('/customers/' + c + '/work-orders', 2000); await page.locator('main i:visible').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(2500); await openShip(); };
  const pencil = async n => { await menu().locator('.q-item').filter({ hasText: n }).locator('i, button').filter({ hasText: /^edit(_note)?$/ }).first().click(); await page.waitForTimeout(1800); };
  const put = async (l, v) => { const i = fld(dlg(), l).locator('input').first(); await i.click(); await i.press('Control+a'); await i.pressSequentially(v, { delay: 25 }); await page.waitForTimeout(350); };
  const state = async v => { await fld(dlg(), /^State/).locator('input').first().click(); await page.keyboard.type(v.slice(0, 7), { delay: 40 }); await page.waitForTimeout(700); await menu().getByText(v).first().click(); await page.waitForTimeout(400); };
  const win = async () => T(await dlg().innerText()); const tax = async () => ({ v: (await vals('.q-dialog')).filter(x => /^(Name|Address 1|State|ZIP|Taxes|Country)/.test(x[0] || '')).slice(-6).map(x => x.slice(0, 2).join('=')), hint: (await win()).match(/Used before.{0,70}/)?.[0] || 'no hint' });
  const save = async () => { await dlg().locator('button').filter({ hasText: /^Save$/i }).last().click(); await page.waitForTimeout(2500); };
  const shot = async n => page.screenshot({ path: `${process.env.OUT}/${name}/${n}.png` });
  return { ...k, edit, openShip, pencil, put, state, win, tax, save, shot, click: async t => { await dlg().getByText(t, { exact: true }).last().click(); await page.waitForTimeout(1800); } }; }
