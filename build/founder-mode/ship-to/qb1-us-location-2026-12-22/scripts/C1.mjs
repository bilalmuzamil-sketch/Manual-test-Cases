import {MASK} from './MASK.mjs';
import {boot,obs,saveObs,X,red} from './U.mjs'; import fs from 'fs';
const GO=process.env.GO==='1'; const H=await boot({intuit:true}); const p=H.p; const o=obs(); const R={at:new Date().toISOString(),go:GO};
const US='fa9c21cd-8dcb-433f-9823-0644aae803ea';
const txt=async pg=>red(await pg.evaluate(()=>document.body.innerText)).replace(/\n+/g,' | ');
try{
  if(!String(await p.evaluate(()=>localStorage.getItem('location'))).includes(US)){ await p.locator('[data-test-id=profile_menu_button]').click(); await p.waitForTimeout(1200); await p.locator('.q-menu .q-item',{hasText:'Change Location'}).first().click(); await p.waitForTimeout(2000); R.changeLocUI=await p.evaluate(()=>[...document.querySelectorAll('.q-menu,.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ').slice(0,300))); await p.getByText('ZZAUTOTEST Ship To US',{exact:true}).locator('visible=true').first().click(); await p.waitForTimeout(7000); }
  R.loc=await p.evaluate(()=>localStorage.getItem('location'));
  await p.goto('https://qb1.qa.shopview.com/administration/QuickBooks'); await p.waitForTimeout(9000);
  R.before=(await txt(p)).slice(0,1200); if(!GO) await H.shot(o,'c01-us-location-quickbooks-before.png','ZZAUTOTEST Ship To US: Settings → QuickBooks before connecting');
  const popP=p.context().waitForEvent('page',{timeout:15000}).catch(()=>null);
  await p.locator('[data-test-id=image_quickbooks_connect]').click(); const pop=await popP; const q=pop||p; R.popup=!!pop;
  for(let i=0;i<24;i++){ await q.waitForTimeout(5000); const t=await txt(q); if(/password|robot|captcha|verify it'?s you/i.test(t) && /Sign in|Password|robot|captcha|verify/i.test(t) && !/Connect|Choose a company|Select a company/i.test(t)){ R.stop='sign-in or robot check: '+t.slice(0,300); break; } if(/Connect|company/i.test(t)&&/intuit/.test(q.url())) break; }
  R.consentUrl=red(q.url()).replace(/(client_id|state)=[^&]+/g,'$1=…').slice(0,200); R.consent=(await txt(q)).slice(0,2500);
  R.selects=await q.evaluate(()=>[...document.querySelectorAll('select,[role=combobox],[role=listbox] ,button')].filter(e=>e.offsetParent).map(e=>(e.getAttribute('aria-label')||'')+' :: '+(e.innerText||e.value||'').replace(/\s+/g,' ').trim().slice(0,80)).slice(0,30));
  const shotQ=async(name,what)=>{ await q.evaluate(MASK).catch(()=>{}); await q.screenshot({path:'/home/user/Manual-test-Cases/build/founder-mode/ship-to/qb1-us-location-2026-12-22/'+name}); o.shots.push({file:name,what,at:new Date().toISOString()}); saveObs(o); };
  await shotQ(GO?'c03-intuit-consent-before-connect.png':'c02-intuit-consent-page.png','Intuit consent page opened by ShopView Connect (as shown)');
  if(GO && !R.stop){
    // choose company QA 1 US
    const inp=q.locator('input[placeholder="Search for a company"]').first(); await inp.click(); await inp.fill('QA 1 US'); await q.waitForTimeout(3000);
    R.companyOptions=await q.evaluate(()=>[...document.querySelectorAll('[role=option],li')].filter(e=>e.offsetParent).map(e=>e.innerText.replace(/\s+/g,' ').trim()).filter(Boolean).slice(0,20));
    const opt=q.locator('[role=option]:visible, li:visible').filter({hasText:/^\s*QA 1 US\s*$/}).first(); if(!(await opt.count())) throw new Error('QA 1 US not offered: '+JSON.stringify(R.companyOptions));
    await opt.click(); await q.waitForTimeout(2500); R.afterPick=(await txt(q)).slice(0,1500); R.pickedValue=await inp.inputValue().catch(()=>null); await shotQ('c04-intuit-company-qa1us-picked.png','Intuit "Please select your company" with QA 1 US picked, before Next');
    if(R.pickedValue!=='QA 1 US') throw new Error('picked value is '+R.pickedValue);
    await q.getByRole('button',{name:'Next'}).click(); await q.waitForTimeout(10000);
    for(let k=0;k<3;k++){ const t=await txt(q); R['page'+k]=t.slice(0,2500); R['url'+k]=red(q.url()).replace(/(client_id|state|code|realmId)=[^&]+/g,'$1=…').slice(0,160);
      if(/qb1\.qa\.shopview\.com/.test(q.url())) break;
      if(/password|captcha|robot/i.test(t)){ R.stop='Intuit asked for sign-in or a robot check'; break; }
      if(/already connected|disconnect/i.test(t)){ R.stop='warning about an existing connection: '+t.slice(0,300); await shotQ('c05-intuit-warning.png','Intuit warning'); break; }
      const c=q.getByRole('button',{name:/^(Connect|Authorize|Allow|Next|Continue)$/i}).first(); if(!(await c.count())) break;
      if(!/ShopView/i.test(t)) { R.stop='page does not name ShopView'; break; }
      await shotQ(`c05-intuit-consent-step${k}.png`,'Intuit consent before accepting (step '+k+')'); R['button'+k]=await c.innerText(); await c.click(); await q.waitForTimeout(12000); }
    if(R.stop) throw new Error(R.stop);
    for(let i=0;i<20;i++){ await q.waitForTimeout(5000); if(/qb1\.qa\.shopview\.com/.test(q.url()) && !/code=/.test(q.url())) break; if(/qb1\.qa\.shopview\.com/.test(q.url())) continue; }
    await q.waitForTimeout(10000); R.backUrl=q.url().replace(/(code|realmId|state)=[^&]+/g,'$1=…'); R.after=(await txt(q)).slice(0,2000);
    await q.goto('https://qb1.qa.shopview.com/administration/QuickBooks'); await q.waitForTimeout(10000); R.after2=(await txt(q)).slice(0,2500); await q.screenshot({path:'/home/user/Manual-test-Cases/build/founder-mode/ship-to/qb1-us-location-2026-12-22/c06-us-location-quickbooks-connected.png',fullPage:true}); o.shots.push({file:'c06-us-location-quickbooks-connected.png',what:'ZZAUTOTEST Ship To US: Settings → QuickBooks after connecting',at:new Date().toISOString()}); saveObs(o);
    const i=(await H.call('GET','/bookkeeping/integration',undefined,US)).body?.data||{}; R.integ={authUrl:!!i.authUrl,groups:(i.collection||[]).map(g=>g.title+'('+g.options.length+')'),taxes:(i.options?.taxes||[]).map(t=>t.name),customers:(i.options?.customers||[]).length}; fs.writeFileSync(X+'/integration-us.json',JSON.stringify(i,null,1));
  }
}catch(e){ R.err=String(e).split('\n').slice(0,3).join(' | ').slice(0,300); }
R.saved=await H.saveIntuit(); fs.writeFileSync(X+'/C1'+(GO?'go':'')+'.json',JSON.stringify(R,null,1)); console.log('done'); await H.b.browser.close();
