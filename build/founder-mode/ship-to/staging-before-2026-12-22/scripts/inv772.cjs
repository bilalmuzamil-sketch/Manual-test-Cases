const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{
  const ST='/tmp/intuit/qb-live-state.json'; const OUT='/home/user/Manual-test-Cases/build/founder-mode/ship-to/staging-before-2026-12-22/10005772'; fs.mkdirSync(OUT,{recursive:true});
  const b=await chromium.launch(); const ctx=await b.newContext({storageState:ST, viewport:{width:1440,height:1000}, timezoneId:'America/Edmonton'});
  const p=await ctx.newPage(); const red=s=>s.replace(/[\w.+-]+@[\w.-]+/g,'[email]').replace(/(Good (morning|afternoon|evening)|Welcome),[^\n]*/g,'$1, [name]').replace(/muzamil|bilal/ig,'[name]');
  const mask=()=>[p.locator('text=/Welcome|Good (morning|afternoon|evening)|muzamil|bilal/i')];
  const save=async()=>{ if(!/accounts\.intuit\.com/.test(p.url())){await ctx.storageState({path:ST}); fs.chmodSync(ST,0o600);} else console.log('ON SIGN-IN PAGE — stop'); };
  const out={};
  await p.goto('https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=9341456794918254',{waitUntil:'domcontentloaded',timeout:90000}); await p.waitForTimeout(15000); out.afterSwitch=p.url().replace(/[?#].*/,''); await save();
  if(/accounts\.intuit\.com/.test(p.url())){ console.log(JSON.stringify(out)); await b.close(); return; }
  await p.goto('https://sandbox.qbo.intuit.com/app/customers',{waitUntil:'domcontentloaded',timeout:90000}); await p.waitForTimeout(12000);
  try{ await p.getByRole('button',{name:'I Understand'}).click({timeout:3000}); }catch(e){}
  out.company=red((await p.innerText('body')).split('\n').slice(0,3).join(' | '));
  const box=p.locator('input[aria-label="Search"]:not([placeholder^="Navigate"]), input[placeholder="Search"]').last();
  await box.click(); await box.fill('ST-S-10005772'); await p.keyboard.press('Enter'); await p.waitForTimeout(7000);
  const lt=red(await p.innerText('body')); const i=lt.indexOf('ST-S-10005772'); out.listHit=i>=0; out.listCtx=lt.slice(Math.max(0,i-100),i+300);
  await save();
  if(out.listHit){ await p.getByText(/ST-S-10005772/).first().click(); await p.waitForTimeout(12000);
    const ct=red(await p.innerText('body')); const j=ct.search(/Invoice/); out.custPage=ct.slice(0,200); out.txns=ct.slice(Math.max(0,ct.indexOf('Type')-50), ct.indexOf('Type')+900);
    await p.screenshot({path:OUT+'/02a-quickbooks-customer.png',mask:mask()}); await save();
    try{ await p.locator('tr:has-text("Invoice")').first().click({timeout:10000}); await p.waitForTimeout(12000); }catch(e){ out.rowErr=e.message.slice(0,120); }
    out.invUrl=p.url().replace(/&.*$/,''); const it=red(await p.innerText('body')); out.invText=it.slice(0,2500);
    await p.screenshot({path:OUT+'/02-quickbooks-invoice.png',mask:mask(),fullPage:false}); out.at=new Date().toISOString();
    // leave without saving anything
    await save(); }
  fs.writeFileSync('/tmp/claude-0/s/009377708766/scratchpad/qb/inv772.json',JSON.stringify(out,null,1));
  console.log(JSON.stringify(out).slice(0,3500)); await b.close();
})();
