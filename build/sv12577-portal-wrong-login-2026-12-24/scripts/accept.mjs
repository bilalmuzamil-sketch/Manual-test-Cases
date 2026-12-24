import {person,PW,P} from './portal.mjs'; import fs from 'fs'; const L=JSON.parse(fs.readFileSync('inv_links.json')); const [who,...keys]=process.argv.slice(2);
const s=await person(who); const p=s.p;
for(const k of keys){ await s.go('/invite/'+(L[k]||k)); await p.getByRole('button',{name:/accept/i}).first().click(); await s.settle(2500); console.log(who,k,'after accept',p.url());
  const pw=p.locator('input[type=password]'); const n=await pw.count();
  if(n){ console.log(await p.locator('input').evaluateAll(e=>e.map(x=>[x.type,x.name||x.id,x.type=='password'?'':x.value]))); for(let i=0;i<n;i++) await pw.nth(i).fill(PW); const c=p.locator('button[role=checkbox]'); if(await c.count()) await c.first().click().catch(()=>{}); console.log(await p.locator('button:visible').allInnerTexts()); await p.locator('input[type=password]').last().press('Enter'); await s.settle(3500); }
  console.log(who,k,'end',p.url(),(await s.text(260))); }
await s.shot('accepted-'+who); console.log(JSON.stringify(s.reqs.map(r=>[r[0],r[1],r[2]]))); await s.close();
