// p75b_control.mjs — 10 Dec 2026, positive control for p75 (370914): on the EDITABLE long Bill To of work order BT-S3-23 (309179 passed with it on 9 Dec),
// rest the pointer on the name inside the field for 6 s and read the tooltip; screenshot ev/370914/Screenshot-5-control-hover.png.
import { ui } from './btui.mjs'; import { norm } from './lock5.mjs'; import fs from 'fs';
const S3 = JSON.parse(fs.readFileSync('seed03.json')); const u = await ui(); const { p } = u; u.test(370914, true);
await u.openJob(`/workorders/${S3['WO S3-23'].id}`); const f = p.locator('label').filter({ hasText: /^\s*Bill To/ }).first(); const b = await f.boundingBox(); const r = { field: norm(await f.innerText()), box: b && [b.x, b.y, b.width, b.height].map(Math.round) };
await p.mouse.move(700, 450); await p.waitForTimeout(800); for (const dx of [40, 90]) { await p.mouse.move(b.x + dx, b.y + b.height * 0.65); await p.waitForTimeout(6000); r['at' + dx] = norm((await p.locator('.q-tooltip:visible, [role=tooltip]:visible').allInnerTexts()).join(' | ')) || '(none)'; if (r['at' + dx] !== '(none)') break; }
await p.screenshot({ path: 'ev/370914/Screenshot-5-control-hover.png' }); fs.writeFileSync('ev/370914/probe-control.json', JSON.stringify(r, null, 1)); console.log(JSON.stringify(r)); await u.close?.(); process.exit(0);
