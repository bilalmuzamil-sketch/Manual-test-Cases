import {sess,S} from './lib.mjs'; import fs from 'fs'; const e=process.argv[2]; const s=await sess(e); const D=JSON.parse(fs.readFileSync(`/tmp/sv8736/${e}.json`)),p=s.page; const d=D.wo.UIH;
await s.go(`/workorders/${d.o}/lines`); await p.locator('[data-test-id="line_title"]').first().click({button:'right'}); await p.waitForTimeout(800);
await p.locator(`[data-test-id="menu-item_request_part_${d.l}"]`).click(); await p.waitForTimeout(2000);

const f=async(t,v)=>{const l=p.locator(`.q-dialog [data-test-id="${t}"]`); await l.click(); await l.fill(v); await p.waitForTimeout(400);};
await f('select_part','ZUIH1'); await p.waitForTimeout(1500); await p.screenshot({path:'/tmp/sv8736/ui1.png'}); await p.keyboard.press('Tab'); await p.waitForTimeout(600);
await f('input_workorder_part_description','Hose clamp'); await f('input_workorder_part_quantity','3');
await f('select_part_vendor','ZZ 8736 Vendor A'); await p.waitForTimeout(1500); await p.locator('.q-menu .q-item').filter({hasText:'ZZ 8736 Vendor A'}).first().click(); await p.waitForTimeout(400);
await f('input_part_cost','4.925'); await p.keyboard.press('Tab'); await p.waitForTimeout(1500); await p.screenshot({path:`/tmp/sv8736/ui2-${e}.png`});
await p.locator('.q-dialog [data-test-id="button_workorder_part_save"]').click(); await p.waitForTimeout(3500); await p.screenshot({path:`/tmp/sv8736/ui3-${e}.png`});
const b=p.locator('[data-test-id="button_part_request_action"]').first(); console.log(await b.innerText().catch(()=>'no btn')); await b.click(); await p.waitForTimeout(3000); console.log(await b.innerText().catch(()=>'')); console.log(s.writes.filter(w=>/part/.test(w)).join('\n'));
await s.close();
