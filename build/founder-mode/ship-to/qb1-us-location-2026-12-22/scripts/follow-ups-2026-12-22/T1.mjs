import {boot,obs,X} from './U.mjs'; import fs from 'fs';
const H=await boot(); const p=H.p; const o=obs(); const R={at:new Date().toISOString()}; const dlg=()=>p.locator('.q-dialog').last();
const TAX='ZZAUTOTEST Ship To US TX 12%';
try{
  await p.goto('https://qb1.qa.shopview.com/administration/taxes'); await p.waitForTimeout(9000);
  R.exists=await p.getByText(TAX,{exact:true}).count();
  if(!R.exists){ await p.locator('[data-test-id=button_new_tax]').click(); await p.waitForTimeout(2000);
    await dlg().locator('[data-test-id=input_tax_name] input, input[data-test-id=input_tax_name]').first().fill(TAX);
    await dlg().locator('[data-test-id=input_rate_name_0] input, input[data-test-id=input_rate_name_0]').first().fill('Texas test tax 12%');
    await dlg().locator('[data-test-id=input_rate_percentage_0] input, input[data-test-id=input_rate_percentage_0]').first().fill('12');
    for(const t of ['toggle_tax_labor','toggle_tax_parts']){ const e=dlg().locator(`[data-test-id=${t}]`); if((await e.getAttribute('aria-checked'))!=='true') await e.click(); }
    await H.shot(o,'t01-new-tax-tx-12-filled.png','Settings → Taxes → New Tax "ZZAUTOTEST Ship To US TX 12%", filled before Save'); await p.locator('[data-test-id=button_save_tax]').click(); await p.waitForTimeout(4000); }
  R.row=await p.getByText(TAX,{exact:true}).count();
  const t=await H.call('GET','/taxes?pagination[rowsPerPage]=100'); R.taxes=(t.body?.data?.collection||[]).filter(x=>/ZZAUTOTEST Ship To US/.test(x.name)).map(x=>[x.id,x.name,x.rate??x.total_rate]);
}catch(e){ R.err=String(e).slice(0,300); }
fs.writeFileSync(X+'/T1.json',JSON.stringify(R,null,1)); console.log(JSON.stringify(R)); await H.b.browser.close();
