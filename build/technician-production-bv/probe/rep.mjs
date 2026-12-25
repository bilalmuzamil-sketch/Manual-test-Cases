// Read our rows on Technician Production. args: words to look for (default our tag, Unassigned, Deleted, Totals); EXPAND=<name> opens that row.
import { open, T } from './common.mjs'; const k = await open('rep', '/workorders'), { page, step, log, done } = k; const rx = new RegExp(process.argv[2] || 'Test-SV|Unassigned|Deleted|Totals');
await step('report', async () => { await k.report('Technician Production'); await page.waitForTimeout(3000); if (process.env.EXPAND) { await page.locator('tr:visible').filter({ hasText: process.env.EXPAND }).first().click(); await page.waitForTimeout(1500); } for (const s of (await page.locator('tr:visible').allInnerTexts()).map(T).filter(s => rx.test(s))) log(s.replace('keyboard_arrow_', '')); await k.shot('rep'); });
await done();
