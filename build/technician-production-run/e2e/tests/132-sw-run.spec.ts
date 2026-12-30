// 132-sw-run — runs the switch tests in their own shops: TP_IDS=<ids>. Tests that wait for the developer wait side by side in one browser when TOGETHER=1 (each goes on as soon as its shop's switch changes); otherwise one after the other.
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import { runOne, IDS } from '../onhold-swrun.js';
const ids = (process.env.TP_IDS || '').split(',').filter((x) => IDS.includes(x)); const L = (Number(process.env.SW_WAIT || 240) + 20) * 60e3;
if (process.env.TOGETHER) test('together', async ({ s }) => { test.setTimeout(L * 2); const R = await Promise.all(ids.map(async (id, i) => { await new Promise((r) => setTimeout(r, i * 4000)); try { await runOne(id, s); return ''; } catch (e) { console.log('STOPPED', id, String(e).slice(0, 700)); return id; } })); if (R.some(Boolean)) throw new Error('stopped: ' + R.filter(Boolean).join(', ')); });
else for (const id of ids) test(id, async ({ s }) => { test.setTimeout(L); await runOne(id, s); });
