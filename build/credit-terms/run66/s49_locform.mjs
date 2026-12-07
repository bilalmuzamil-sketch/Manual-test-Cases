// s49_locform.mjs — picture of "ZZAUTOTEST Location Empty"'s Edit Location form showing an empty Timezone (334009 precondition). Opened and closed, nothing saved.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s49/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = {};
try { await p.goto(`https://${s.HOST}/administration/locations`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000);
  const row = p.locator('tr', { hasText: 'ZZAUTOTEST Location Empty' }).first(); await row.locator('button, i', { hasText: 'edit_note' }).first().click(); await p.waitForTimeout(4000);
  const d = p.locator('.q-dialog:visible').last(); o.tz = await d.evaluate((el) => [...el.querySelectorAll('input')].map((i) => [i.getAttribute('aria-label') || i.closest('.q-field')?.innerText?.split('\n')[0] || '', i.value]).filter((x) => /time ?zone/i.test(x[0]))); await d.getByText(/time ?zone/i).first().scrollIntoViewIfNeeded().catch(() => {}); await p.waitForTimeout(800); o.pic = await s.shot('009-edit-location');
  await p.keyboard.press('Escape'); } catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error').catch(() => ''); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await s.close(); process.exit(0);
