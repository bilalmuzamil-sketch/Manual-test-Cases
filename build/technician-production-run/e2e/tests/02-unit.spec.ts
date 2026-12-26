// 02-unit — no site: shows how engine.figures() reads a sentence (UNIT="…").
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import { figures } from '../engine.js';
test('unit', () => { for (const l of (process.env.UNIT || '').split('||')) console.log(JSON.stringify(figures(l, {}).figs.map((f: any) => [f.subj, f.kind, f.col, f.val, f.under]))); });
