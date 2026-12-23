// The cut-off ends: 7850 (first work order still old, the list shows the new street) and 5719 (totals now, after the update).
import { look } from './llib.mjs'; import fs from 'fs'; const k = await look('w210' + (process.env.ONLY || '')), { step, log, card, money, edit, menu, T, page } = k;
await step('5719c', async () => { const { w1, w2 } = JSON.parse(fs.readFileSync(process.env.OUT + '/ids-5719.json')); log('5719 now', await money(w1), '||', await money(w2)); log('  cards', await card(w1), await card(w2)); });
await step('7850c', async () => { const S = JSON.parse(fs.readFileSync(process.env.OUT + '/w183.json')); log('keys', Object.keys(S)); const c = S.c || S.o?.c || S.co; if (!c) return; await edit(c); log('7850 list', T(await menu().first().innerText()).slice(0, 260)); });
await k.done();
