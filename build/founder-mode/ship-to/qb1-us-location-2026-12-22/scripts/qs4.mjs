import {toCompany} from './SW.mjs';
export default async(ctx)=>{ const {H,p,o,R,waitFor,QBO}=ctx; const txt=async()=>(await H.text()).replace(/\n+/g,' | ');
  for(const co of (process.env.COS||'QA 1 CA,QA 1 US').split(',')){ const tag=co.replace(/\s/g,'').toLowerCase();
    R[tag+'_sw']=await toCompany(ctx,co); if(!R[tag+'_sw']) { R[tag+'_err']='switch failed'; continue; }
    await p.goto(QBO+'/app/settings?p=Sales',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(20000);
    const nav=p.locator('[role=tab],[role=tablist] *,nav a,nav button,li a,li button').filter({hasText:/^\s*Sales\s*$/}).locator('visible=true');
    R[tag+'_navCount']=await nav.count(); for(let i=0;i<await nav.count();i++){ await nav.nth(i).click().catch(()=>{}); if(await waitFor(/Sales form content|Customise the way forms look|Customize the way forms look/i,40)) break; }
    await waitFor(/Sales form content/i,150); await p.waitForTimeout(4000);
    { const t=await txt(); const i=t.search(/Sales form content/); R[tag+'_sales']=i<0?t.slice(0,300):t.slice(i,i+900); }
    await H.shot(o,`f09-${tag}-settings-sales.png`,`${co}: Settings (gear) → Account and settings → Sales`,{fullPage:true});
    // reports list: sales tax reports
    await p.goto(QBO+'/app/standardreports',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/Standard|Reports/,150); await p.waitForTimeout(10000);
    { const t=await txt(); const m=t.split(' | ').filter(s=>/tax/i.test(s)); R[tag+'_taxReports']=[...new Set(m)].slice(0,40); }
    await H.shot(o,`f10-${tag}-reports-list.png`,`${co}: Reports → Standard reports`,{fullPage:true});
    if(/us/.test(tag)){ await p.goto(QBO+'/app/salestax',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/Overview|Economic nexus/,150); await p.getByText('Economic nexus',{exact:true}).locator('visible=true').first().click().catch(()=>{}); await waitFor(/Registered|Not registered|nexus/i,120); await p.waitForTimeout(8000); const t=await txt(); const i=t.search(/Economic nexus \|/); R[tag+'_nexus']=t.slice(Math.max(0,i),i+3000); await H.shot(o,`f04-${tag}-economic-nexus.png`,`${co}: Sales Tax → Economic nexus`,{fullPage:true});
      await p.getByText('Sales tax settings',{exact:true}).locator('visible=true').first().click().catch(()=>{}); await waitFor(/agenc/i,120); await p.waitForTimeout(8000); const t2=await txt(); const j=t2.search(/Sales tax settings \|/); R[tag+'_taxSettings']=t2.slice(Math.max(0,j),j+2500); await H.shot(o,`f11-${tag}-sales-tax-settings.png`,`${co}: Sales Tax → Sales tax settings`,{fullPage:true}); }
  }
};
