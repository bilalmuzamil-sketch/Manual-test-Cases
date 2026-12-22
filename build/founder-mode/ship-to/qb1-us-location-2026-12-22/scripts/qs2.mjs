export default async({H,p,o,R,waitFor,dump,QBO})=>{
  const txt=async()=>(await H.text()).replace(/\n+/g,' | ');
  const tag=process.env.CO||'qa1us';
  const errs=[]; p.on('console',m=>{ if(m.type()==='error') errs.push(m.text().slice(0,150)); });
  await p.goto(QBO+'/app/settings?p=Advanced',{waitUntil:'domcontentloaded',timeout:60000}); R.advLoaded=await waitFor(/Automatically apply|Automation\s*\|/i,280);
  if(!R.advLoaded){ await p.getByText('Advanced',{exact:true}).first().click().catch(()=>{}); R.advLoaded2=await waitFor(/Automatically apply|Automation\s*\|/i,150); }
  R.consoleErrs=errs.slice(0,8);
  const t=await txt(); const i=t.search(/Automation/); R.adv=t.slice(Math.max(0,i-50),i+900);
  await H.shot(o,`f05-${tag}-settings-advanced-automation.png`,`${tag}: Settings → Account and settings → Advanced (Automation section)`,{fullPage:true});
};
