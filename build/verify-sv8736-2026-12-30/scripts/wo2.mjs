import {sess,S} from './lib.mjs'; const e=process.argv[2]; const s=await sess(e); const D=S(e),p=s.page;
for(const k of ['V','HC']){ await s.go(`/workorders/${D.wo[k].o}/lines`); await p.waitForTimeout(800); await p.locator('.q-page a,.q-page [role=tab],.q-tab').filter({hasText:/^Stats/}).first().click(); await p.waitForTimeout(3000); console.log(k,p.url().split('/').slice(-2).join('/'),(await p.evaluate(()=>document.querySelector('.q-page').innerText.replace(/\s+/g,' '))).replace(/^.*?Finance/,'').slice(0,900));}
await p.keyboard.press('Escape'); await p.locator('[data-test-id="global_search_trigger"]').click(); await p.waitForTimeout(800); await p.keyboard.type(e==='qa'?'19869':'S2-2344',{delay:60}); await p.waitForTimeout(3000);
console.log('SEARCH',(await p.evaluate(()=>(document.querySelector('.q-dialog')||document.body).innerText.replace(/\s+/g,' '))).slice(0,700)); await p.screenshot({path:`/tmp/sv8736/search-${e}.png`});
await s.close();
