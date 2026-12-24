// node pay.mjs <who> <invoice number> [contact="Ana One"] [card=visa|mc|saved] [save=1] [tag=xx] [stop=stripe] [amount=]
import {person,P} from './portal.mjs'; import fs from 'fs'; const [who,num,...o]=process.argv.slice(2); const a=Object.fromEntries(o.map(x=>x.split('=')));
const I=JSON.parse(fs.readFileSync('invoices.json')); const id=I.find(x=>x.number===num)?.inv.invoice_id||num; const tag=a.tag||`${who}-${num}`; const out={who,num,...a};
const s=await person(who,{dpr:2}); const p=s.p; const norm=t=>(t||'').replace(/\s*\n+\s*/g,' | ').slice(0,500);
try{
 await s.go('/invoices/'+id); if(a.via!=='terminal') await p.getByRole('button',{name:/pay now/i}).first().click(); await s.settle(1200);
 const D=()=>p.locator('[role=dialog]').last(); out.dialog1=norm(await D().innerText()); await s.shot(tag+'-1dialog');
 if(/who is this payment|recipient/i.test(out.dialog1)){
   if(a.contact){ await D().getByText('Select customer',{exact:true}).last().click().catch(()=>{}); await p.waitForTimeout(1200); const o=D().locator('div[tabindex="0"]').filter({hasText:'@'}); out.options=(await o.allInnerTexts()).map(norm); await s.shot(tag+'-1pick'); await o.filter({hasText:a.contact}).first().click(); await p.waitForTimeout(500);}
   await D().getByRole('button',{name:/next|continue/i}).last().click(); await s.settle(1200); out.dialog2=norm(await D().innerText()); }
 await D().getByRole('button',{name:/continue to checkout/i}).click(); await p.waitForURL(/checkout\.stripe\.com|\/pay\//,{timeout:22000}).catch(()=>{});
 if(!/stripe/.test(p.url())){ await p.waitForTimeout(1500); out.refused=norm(await s.text(900)); await s.shot(tag+'-refused'); throw new Error('no stripe page: '+p.url()); }
 let f=null; for(let i=0;i<25&&!f;i++){ await p.waitForTimeout(700); for(const x of p.frames()) if(/elements-inner/.test(x.url())&&await x.locator('button[type=submit]').filter({hasText:/^Pay/}).count().catch(()=>0)) f=x; }
 await p.waitForTimeout(1500); out.stripeText=norm(await f.locator('body').innerText()); out.saveOffered=await f.locator('input[name=savePayment]').count()>0; out.savedCards=(out.stripeText.match(/(Visa|Mastercard)[^|]{0,30}\d{4}|•+ ?\d{4}/gi)||[]); await s.shot(tag+'-2stripe');
 if(a.stop==='stripe') throw new Error('stopped at stripe on purpose');
 if(a.card!=='saved'){ if(!await f.locator('input[autocomplete=cc-number]').isVisible().catch(()=>0)){ const other=f.getByText(/new card|different|add (a )?(new )?card|another/i).first(); if(await other.count()) await other.click(); await p.waitForTimeout(1500);} 
  const ty=async(sel,v)=>{const l=f.locator(sel).first(); if(await l.isVisible().catch(()=>0)){await l.click(); await l.pressSequentially(v,{delay:35});}};
  await ty('input[autocomplete=cc-number]',a.card==='mc'?'5555555555554444':'4242424242424242'); await ty('input[autocomplete=cc-exp]','1234'); await ty('input[name=cvc]','123'); await ty('input[autocomplete=cc-name]','ZZ Test '+who);
  const ct=f.locator('select[name=country]'); if(await ct.isVisible().catch(()=>0)) await ct.selectOption('US').catch(()=>{}); await p.waitForTimeout(400); await ty('input[name=postalCode]','94107');
  const sv=f.locator('input[name=savePayment]'); if(a.save&&await sv.count()){ await sv.setChecked(true,{force:true}).catch(async()=>{await f.getByText(/save (my )?(payment|card|info)/i).first().click()}); out.saveTicked=await sv.isChecked(); }
  await s.shot(tag+'-3filled'); }
 await p.waitForTimeout(1200); const PB=f.getByRole('button',{name:/^\s*Pay\b/}).last(); await PB.focus(); await p.keyboard.press('Enter'); await p.waitForURL(u=>!/checkout\.stripe\.com/.test(u.toString()),{timeout:40000}).catch(()=>{}); await p.waitForTimeout(500);
 out.endUrl=p.url().slice(0,160); if(/stripe/.test(p.url())){ out.stuck=norm(await f.locator('body').innerText().catch(()=>'')); await s.shot(tag+'-stuck'); } else { await s.settle(2500); out.after=norm(await s.text(600)); await s.shot(tag+'-4after'); }
}catch(e){ out.err=e.message.slice(0,200); await s.shot(tag+'-err').catch(()=>{}); }
out.reqs=s.reqs.filter(r=>/invoices|batch|checkout/.test(r[2])&&!/stripe\.com/.test(r[2])).map(r=>[r[1],r[2],r[3]]).slice(-4);
fs.appendFileSync('paylog.jsonl',JSON.stringify({t:new Date().toISOString(),...out})+'\n'); console.log(JSON.stringify(out,null,1)); await s.save(); await s.b.close();
