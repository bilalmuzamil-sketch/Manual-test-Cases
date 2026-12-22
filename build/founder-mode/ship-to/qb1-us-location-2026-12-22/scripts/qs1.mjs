export default async({H,p,o,R,waitFor,dump,QBO})=>{
  const txt=async()=>(await H.text()).replace(/\n+/g,' | ');
  const tag=process.env.CO||'qa1us';
  // credit memo new form (look only, nothing saved)
  await p.goto(QBO+'/app/creditmemo',{waitUntil:'domcontentloaded',timeout:60000}); R.cmLoaded=await waitFor(/Credit memo|Credit Memo/i,150); await p.getByText('I Understand').click({timeout:2000}).catch(()=>{}); await p.waitForTimeout(8000);
  { const t=await txt(); const i=t.search(/Credit memo|CREDIT MEMO/); R.cmForm=t.slice(Math.max(0,i-100),i+2500); }
  R.cmLinks=await p.evaluate(()=>[...document.querySelectorAll('a,button,label')].filter(e=>e.offsetParent).map(e=>(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim()).filter(x=>/ship|address|tax|location/i.test(x)).slice(0,40));
  R.cmFields=await p.evaluate(()=>[...document.querySelectorAll('input,select,textarea')].filter(e=>e.offsetParent&&e.type!=='hidden').map(e=>(e.labels?.[0]?.innerText||e.getAttribute('aria-label')||e.name||e.placeholder||'').replace(/\s+/g,' ').trim()).filter(Boolean).slice(0,60));
  await H.shot(o,`f01-${tag}-new-credit-memo-form.png`,`${tag}: + Create → Credit memo (blank form, nothing saved)`,{fullPage:true});
  // new invoice form for comparison
  await p.goto(QBO+'/app/invoice',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/Invoice no|Invoice #|INVOICE/i,150); await p.waitForTimeout(6000);
  R.invLinks=await p.evaluate(()=>[...document.querySelectorAll('a,button,label')].filter(e=>e.offsetParent).map(e=>(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim()).filter(x=>/ship|address|tax|location/i.test(x)).slice(0,40));
  R.invFields=await p.evaluate(()=>[...document.querySelectorAll('input,select,textarea')].filter(e=>e.offsetParent&&e.type!=='hidden').map(e=>(e.labels?.[0]?.innerText||e.getAttribute('aria-label')||e.name||e.placeholder||'').replace(/\s+/g,' ').trim()).filter(Boolean).slice(0,60));
  await H.shot(o,`f02-${tag}-new-invoice-form.png`,`${tag}: + Create → Invoice (blank form, nothing saved)`,{fullPage:true});
  // settings: Sales and Advanced
  for(const [pg,re] of [['Sales',/Shipping|Sales form content/i],['Advanced',/Automation|Automatically apply/i]]){
    await p.goto(QBO+'/app/settings?p='+pg,{waitUntil:'domcontentloaded',timeout:60000}); R[pg+'Loaded']=await waitFor(re,150); await p.waitForTimeout(5000);
    const t=await txt(); const i=t.search(pg==='Sales'?/Sales form content/:/Automation/); R[pg]=t.slice(Math.max(0,i-50),i+(pg==='Sales'?1500:900));
    await H.shot(o,`f03-${tag}-settings-${pg.toLowerCase()}.png`,`${tag}: Settings (gear) → Account and settings → ${pg}`,{fullPage:true}); }
  // nexus (US only)
  if(/us/.test(tag)){ await p.goto(QBO+'/app/salestax/economicnexus',{waitUntil:'domcontentloaded',timeout:60000}).catch(()=>{}); await waitFor(/nexus|Registered/i,120); await p.waitForTimeout(6000); const t=await txt(); const i=t.search(/Economic nexus/); R.nexus=t.slice(Math.max(0,i),i+2500); await H.shot(o,`f04-${tag}-economic-nexus.png`,`${tag}: Sales Tax → Economic nexus`,{fullPage:true}); }
};
