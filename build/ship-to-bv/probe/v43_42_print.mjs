// Print MY documents from the Finance tab (print icon) and keep text + page picture. Args: layout tag (m|l), keys p5727,p5729…; key:e = estimate, also keeps the Finance tab picture.
import { v43, printPdf } from './v43lib.mjs'; const [tag, keys] = process.argv.slice(2), k = await v43('v43-42-' + tag + keys.slice(0, 5)), { page, log, done, step, rd, shot, build, go, T, body } = k; await build();
for (const key of keys.split(',')) await step(key, async () => { const o = rd()[key]; await go((o.ps ? '/parts/part-sale/' + o.ps : '/workorders/' + o.w) + '/finance', 4500); log(key, await body(40)); await shot(key); const t = T(await printPdf(k, tag + '-' + key)); log('PDF', key, t.replace(/.*?572-175-3471/, '').slice(0, 420)); });
await build(); await done();
