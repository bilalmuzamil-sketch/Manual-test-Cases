// One internal hour by hand: Reports > Timesheet Activities > New, a department and no work order. args: <last name> <department> <start> <end>
import { open, T } from './common.mjs'; import { newTs } from './ts.mjs'; const [, , n, dep, a, b] = process.argv, k = await open('p242-' + n, '/workorders'), { step, log, done } = k;
await step('t', async () => { await k.report('Timesheet Activities'); await k.page.waitForTimeout(2000); await newTs(k, { staff: 'Test-SV-13755 ' + n, dep, start: a, end: b }); });
await done();
