// Read-back only: the Internal Work Orders switch in Settings > Settings > Work Orders.
import { open, T } from './common.mjs'; const k = await open('p190', '/workorders'), { page, step, log, done } = k; const H = `https://${process.env.BR}.qa.shopview.com`;
page.on('response', async r => { if (r.request().method() !== 'GET' && /setting|internal/.test(r.url()) && r.status() !== 204) log('CALL', r.request().method(), r.url().split('/api/')[1]?.slice(0, 80), r.status()); });
const go = async () => { await page.goto(H + '/workorders'); await page.waitForTimeout(3500); await k.settings('Settings'); await page.waitForTimeout(1500); await page.getByText('Settings', { exact: true }).filter({ visible: true }).last().click(); await page.waitForTimeout(3500); await page.locator('.q-page-container .q-tab').filter({ hasText: /^\s*Work Orders\s*$/ }).first().click(); await page.waitForTimeout(5000); };
const sw = () => page.locator('[data-test-id=input_internal_work_orders]').first(); const st = async () => (await sw().getAttribute('aria-checked')) ?? (await sw().locator('[aria-checked]').first().getAttribute('aria-checked'));
await step('read', async () => { await go(); log('NOW', await st()); await k.shot('now'); });
await done();
