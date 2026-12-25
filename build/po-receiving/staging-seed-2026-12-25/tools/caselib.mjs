import { hiDpi, APP } from './lib.mjs';
import { go as go0, snap as snap0, mainText, ver, impersonate, exitImpersonation, OUTROOT } from './shot.mjs';
import fs from 'fs';
export const ST=JSON.parse(fs.readFileSync('/tmp/claude-0/s/009377708766/scratchpad/pr25/state.json','utf8'));
const SJ='/tmp/claude-0/s/009377708766/scratchpad/pr25/shots.json'; export const shots=fs.existsSync(SJ)?JSON.parse(fs.readFileSync(SJ,'utf8')):{};
const mine=new Set(); export function saveShots(){ const cur=fs.existsSync(SJ)?JSON.parse(fs.readFileSync(SJ,'utf8')):{}; for(const k of mine) cur[k]=shots[k]; fs.writeFileSync(SJ, JSON.stringify(cur,null,1)); }
export async function dismiss(page){ for(const t of ['Got it','Dismiss']){ const l=page.locator(`button:has-text("${t}")`); const n=await l.count(); for(let i=0;i<n;i++){ try{ if(await l.nth(i).isVisible()) await l.nth(i).click({timeout:2000}); }catch{} } } }
export async function runCase(key, fn, o={}){ for(let a=1;a<=3;a++){ const r=await runCase1(key,fn,o); if(r!=='retry') return r; console.log('retry',key,a); await new Promise(z=>setTimeout(z,15000)); } }
export async function runCase1(key, fn, {tz='America/Edmonton', asAdmin=false, append=false}={}){
  const t=ST[key]?.tester; const b=await hiDpi('/dashboard','admin',tz); const page=b.page; if(!append||!shots[key]) shots[key]=(shots[key]||[]).filter(()=>append); mine.add(key); let n=(shots[key].filter(x=>x.file).length)+1; let who=null;
  const ctx={page, rec:ST[key]?.records||{}, tester:t,
    go: async(route,w=5000)=>{ await go0(page,route,w); await dismiss(page); },
    snap: async(name, what)=>{ await dismiss(page); await page.waitForTimeout(600); const hd=await page.evaluate(()=>document.body.innerText.includes('Staging Heavy Duty - 9919')); if(!hd) throw new Error('wrong location in the header'); const er=await page.evaluate(()=>/not found|doesn't exist|Request failed/i.test(document.body.innerText)); if(er) throw new Error('error shown on the page'); const f=await snap0(page,key,String(n++).padStart(2,'0')+'-'+name); const v=await ver(page); const txt=(await mainText(page)).slice(0,200); shots[key].push({file:f, what, url:page.url().replace(APP,''), takenAt:new Date().toISOString(), version:v, user:who?.who?.name||'Admin Shopview', browserTimeZone:tz, pageStart:txt}); saveShots(); console.log(key,f,txt.slice(0,100)); return txt; },
    click: async(text,{exact=false,role='button'}={})=>{ let l=page.getByRole(role,{name:text,exact}); if(!await l.count()) l=page.getByText(text,{exact}); await l.first().click(); await page.waitForTimeout(1500); },
    text: ()=>mainText(page) };
  try{ await b.ctx.addInitScript(()=>{ try{ localStorage.setItem('location',JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); }catch{} }); await page.goto(APP+'/dashboard',{waitUntil:'domcontentloaded'}); await page.waitForTimeout(2500); const cl=await page.evaluate(async()=>{ const r=await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({workplace_id:'b3c8c820-f815-4cf1-8938-10956c5ee71a',workplace_timezone:'America/Edmonton'})}); return r.status; }); await page.reload(); await page.waitForTimeout(3000);
    if(t && !asAdmin){ who=await impersonate(page,t.user_id); await page.waitForTimeout(2000); await dismiss(page); const bar=await page.evaluate(()=>{ const m=document.body.innerText.match(/Account Access Mode:?\s*([^\n]*)/); return m?m[1]:null; }); if(!bar||!bar.includes(t.name)) throw new Error('impersonation did not take: '+JSON.stringify({who,bar})); who.who.name=t.name; who.bar=bar; }
    await fn(ctx); }
  catch(e){ if(String(e).includes('impersonation did not take')){ console.log('IMP-FAIL',key); await b.browser.close(); return 'retry'; } console.log('ERR',key,String(e).slice(0,300)); shots[key].push({error:String(e).slice(0,400), at:new Date().toISOString()}); saveShots(); try{ await snap0(page,key,'zz-error-state'); }catch{} }
  finally{ try{ if(t && !asAdmin) await exitImpersonation(page); }catch{} await b.browser.close(); }
}
