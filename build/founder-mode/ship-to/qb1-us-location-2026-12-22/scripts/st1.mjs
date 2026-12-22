export default async({H,p,o,R,waitFor,dump,QBO})=>{
  await p.goto(QBO+'/app/salestax',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/Get started/,150); await p.getByText('I Understand').click({timeout:2000}).catch(()=>{});
  await p.getByRole('button',{name:'Get started'}).click(); await waitFor(/address/i,90); await p.waitForTimeout(8000);
  await dump('step1'); await H.shot(o,'u03-sales-tax-step1-business-address.png','Sales tax set-up step 1: Double-check your business address (as shown, nothing changed)',{fullPage:true}); };
