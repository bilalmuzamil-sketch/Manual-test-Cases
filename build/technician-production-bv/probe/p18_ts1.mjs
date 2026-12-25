import { open, T } from './common.mjs'; import { newTs } from './ts.mjs'; const k = await open('p18', '/workorders'), { page, step, log, done } = k; // record from yesterday 11:00 PM to today 12:30 AM, then what the list shows for Ana
await step('ts', async () => { await k.report('Timesheet Activities'); await newTs(k, { staff: 'Test-SV-13755 Ana', wo: '19858', line: 'Brake', start: 'Dec 24, 2026 11:00 PM', end: 'Dec 25, 2026 12:30 AM' }); });
await step('list', async () => { log('ROWS', (await page.locator('tbody tr:visible').filter({ hasText: 'Test-SV' }).allInnerTexts()).map(T)); await k.shot('list'); });
await done();
