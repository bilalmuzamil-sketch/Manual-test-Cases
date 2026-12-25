// Statuses of our lines (work orders 19862-19867), to pair with what New Timesheet offers. Look only.
import { open, T } from './common.mjs'; import { S } from './fin.mjs'; const k = await open('p101', '/workorders'), { page, step, log, done } = k;
for (const w of ['wo2', 'wo3', 'wo4', 'wo5', 'wo6', 'woInt']) await step(w, async () => { await page.goto(`https://${process.env.BR}.qa.shopview.com/workorders/${S[w]}/lines`); await page.waitForTimeout(6000); const t = T(await page.locator('.q-page-container').first().innerText()); log(w, t.slice(0, 60), '|', (t.match(/.{60}\b(Complete|Authorized|In Progress|Declined|Authorization required|Closed|Invoiced)\b.{30}/g) || []).slice(0, 4)); });
await done();
