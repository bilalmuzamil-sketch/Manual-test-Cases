import {toCompany} from './SW.mjs';
export default async(ctx)=>{ const {H,p,o,R,waitFor,QBO}=ctx; const txt=async()=>(await H.text()).replace(/\n+/g,' | ');
  const fields=async()=>p.evaluate(()=>[...document.querySelectorAll('input,select,textarea')].filter(e=>e.offsetParent&&e.type!=='hidden').map(e=>[(e.labels?.[0]?.innerText||e.getAttribute('aria-label')||e.name||'').replace(/\s+/g,' ').trim(),e.type==='checkbox'?e.checked:e.value]).filter(x=>x[1]!==''&&x[1]!==false&&!/^(Type|Status|Date|Search)$/.test(x[0])).slice(0,60));
  R.sw=await toCompany(ctx,'QA 1 US'); if(!R.sw) throw new Error('not QA 1 US');
  const openCust=async(n)=>{ await p.goto(QBO+'/app/customers',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(12000); const box=p.locator('#simple-search-input').last(); await box.fill(n); await p.keyboard.press('Enter'); await p.waitForTimeout(7000); await p.getByText(n,{exact:true}).first().click({force:true}); await p.waitForTimeout(12000); };
  await openCust('ZZAUTOTEST ST-QBUS Refund'); { const t=await txt(); const i=t.search(/\tDate\tType/); R.refundTx=t.slice(Math.max(0,i),i+1500); } await H.shot(o,'q11-qa1us-refund-customer-transactions.png','QA 1 US: customer ZZAUTOTEST ST-QBUS Refund, Transaction List',{fullPage:true});
  const rows=await p.locator('tr,[role=row]').filter({hasText:/View\/Edit|View/}).count(); R.rows=rows;
  let k=0; for(const re of [/Credit Memo/,/Cheque|Check|Refund/]){ await openCust('ZZAUTOTEST ST-QBUS Refund'); const row=p.locator('tr,[role=row]').filter({hasText:re}).filter({hasText:/\$|−|-/}).first(); if(!(await row.count())){ R['no'+k]=String(re); k++; continue; } await row.getByText(/View\/Edit|View/).first().click(); await p.waitForTimeout(15000); R['doc'+k]=await fields(); { const t=await txt(); const i=t.lastIndexOf('Subtotal'); R['docTotals'+k]=t.slice(Math.max(0,i),i+400); R['docLinks'+k]=await p.evaluate(()=>[...document.querySelectorAll('a,button,label')].filter(e=>e.offsetParent).map(e=>(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim()).filter(x=>/ship|address|tax|location/i.test(x)).slice(0,20)); }
    await H.shot(o,`q1${2+k}-qa1us-refund-doc-${k}.png`,`QA 1 US: ${k===0?'credit memo':'refund document'} for ZZAUTOTEST ST-QBUS Refund (open form)`,{fullPage:true}); k++; }
  // reports search for sales tax
  await p.goto(QBO+'/app/standardreports',{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(25000);
  const sb=p.locator('input[placeholder*="report" i], input[aria-label*="report" i]').locator('visible=true').first(); if(await sb.count()){ await sb.fill('tax'); await p.waitForTimeout(6000); }
  { const t=(await H.text()).split('\n').map(s=>s.trim()).filter(s=>/tax/i.test(s)&&s.length<80); R.taxReports=[...new Set(t)].slice(0,40); }
  await H.shot(o,'f10-qa1us-reports-tax.png','QA 1 US: Reports, searched "tax"',{fullPage:true});
};
