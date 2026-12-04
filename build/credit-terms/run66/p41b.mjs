// p41b.mjs — 4 Dec 2026: prove assignRole: put Tech ShopView on "ZZ CT All3", read back, put back on Technician, read back.
import { qaStart } from './qalib.mjs'; import { RL } from './rolelib.mjs';
const s = await qaStart(new URL('./p41/', import.meta.url).pathname); const r = RL(s); console.log('A', JSON.stringify(await r.assignRole('tech@shopview.com', 'ZZ CT All3'))); const d = await r.openStaff('tech@shopview.com'); console.log('readback', (await d.locator('.q-field:has(.q-field__label:text-is("Role"))').innerText()).replace(/\s+/g, ' ')); await s.page.keyboard.press('Escape');
console.log('B', JSON.stringify(await r.assignRole('tech@shopview.com', 'Technician'))); await s.close(); process.exit(0);
