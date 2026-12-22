export default async({H,p,o,R,waitFor,dump,QBO})=>{
  await p.goto(QBO+'/app/invoices',{waitUntil:'domcontentloaded',timeout:60000}); R.listLoaded=await waitFor(/19872|ST-QBUS/i,150); await p.getByText('I Understand').click({timeout:2000}).catch(()=>{});
  await dump('list'); await H.shot(o,'q01-qa1us-invoices-list.png','QA 1 US: Sales → Invoices list with the proof invoice');
  const row=p.locator('tr,[role=row]').filter({hasText:/19872/}).first(); await row.getByText(/19872/).first().click(); R.formLoaded=await waitFor(/Bill to|Billing address|Customer/i,120); await p.waitForTimeout(8000);
  await dump('invoice'); await H.shot(o,'q02-qa1us-proof-invoice-form.png','QA 1 US: the proof invoice opened (as shown on the form)',{fullPage:true});
  R.invoiceUrl=p.url();
};
