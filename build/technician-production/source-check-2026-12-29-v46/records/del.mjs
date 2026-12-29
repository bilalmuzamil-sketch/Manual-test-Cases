import { open } from './look.mjs'; const S='/tmp/claude-0/s/009377708766/scratchpad/';
const {page,browser}=await open('/schedule');
try{ await page.getByText('Day',{exact:true}).first().click(); await page.waitForTimeout(3500); await page.screenshot({path:S+'x1.png'});
 const ev=page.getByText('TP-S4-79x Customer'); console.log('blocks',await ev.count()); const bs=await Promise.all((await ev.all()).map(e=>e.boundingBox())); console.log(bs); const k=bs.findIndex(b=>b&&b.x>520); await ev.nth(k).click(); await page.waitForTimeout(2000); await page.screenshot({path:S+'x2.png'});
 const D=()=>page.evaluate(()=>[...document.querySelectorAll('.q-dialog,.q-menu,[role=dialog]')].map(x=>x.innerText).join('\n---\n').replace(/\n+/g,' | ')); console.log(await D());
 await page.getByRole('button',{name:'Delete shift'}).click(); await page.waitForTimeout(1500); await page.screenshot({path:S+'x3.png'}); console.log('DEL',await D());
 await page.locator('.q-dialog').last().getByRole('button',{name:/^Delete/}).last().click(); await page.waitForTimeout(1500); await page.screenshot({path:S+'x4.png'}); console.log('AFTER',(await page.evaluate(()=>document.body.innerText)).match(/.*(deleted|Undo).*/gi)); await page.waitForTimeout(6000);
}catch(e){console.log(String(e).slice(0,400)); await page.screenshot({path:S+'xerr.png'});} await browser.close();
