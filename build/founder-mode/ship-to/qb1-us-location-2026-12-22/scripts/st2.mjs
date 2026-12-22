export default async({H,p,o,R,waitFor,dump,QBO})=>{
  await p.goto(QBO+'/app/salestax',{waitUntil:'domcontentloaded',timeout:60000}); await waitFor(/Get started|Business address|agenc/i,150); await p.getByText('I Understand').click({timeout:2000}).catch(()=>{});
  if(await p.getByRole('button',{name:'Get started'}).count()){ await p.getByRole('button',{name:'Get started'}).click(); await waitFor(/Business address/i,90); }
  await dump('step1'); await p.getByRole('button',{name:'Next'}).click(); await waitFor(/agenc/i,90); await p.waitForTimeout(8000);
  await dump('step2'); await H.shot(o,'u04-sales-tax-step2-agencies.png','Sales tax set-up step 2: Tell us who collects your tax (before choosing)',{fullPage:true});
  R.step2_buttons=await p.evaluate(()=>[...document.querySelectorAll('button,[role=combobox],[role=button]')].filter(e=>e.offsetParent).map(e=>(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim()).filter(Boolean).slice(0,60)); };
