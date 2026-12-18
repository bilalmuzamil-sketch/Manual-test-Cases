import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
export const HD='b3c8c820-f815-4cf1-8938-10956c5ee71a';
export const EV='/home/user/Manual-test-Cases/build/sv14155-tenant-ratchet-customer-lookups-2026-12-18/ev';
export const seeded=()=>JSON.parse(fs.readFileSync(EV+'/seeded.json','utf8'));
export const PROD=process.env.ENV==='prod'; export const BASE=PROD?'https://app.shopview.com':'https://app.staging.shopview.com';
export async function start(dir='/tmp/qa14155',vp={width:1600,height:1000},dpr=1){
  if(PROD) dir=dir+'p'; fs.mkdirSync(dir,{recursive:true});
  if(PROD){ const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); const s=await open({env:'prod',dir,user:u,pw,vp,dpr}); await s.page.waitForTimeout(3000); s.ids=async()=>s.page.$$eval('[data-test-id]',els=>els.filter(e=>e.offsetParent!==null).map(e=>e.getAttribute('data-test-id')+'«'+(e.innerText||'').trim().replace(/\s+/g,' ').slice(0,40)+'»')); s.log=[]; s.page.on('response',r=>{const u=r.url(); if(/\/api\//.test(u)&&r.request().method()!=='GET') s.log.push(r.status()+' '+r.request().method()+' '+u.replace(/^https:\/\/[^/]+/,''));}); return s; }
  const s=await open({env:'staging',dir,cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),vp,dpr});
  const r=await s.page.evaluate(async(HD)=>{const x=await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:HD,workplace_timezone:'America/Edmonton'})}); localStorage.setItem('location',HD);localStorage.setItem('timezone','America/Edmonton');localStorage.setItem('country_code','CA'); return x.status;},HD);
  console.log('loc',r);
  s.A=async(m,p,b)=>{const x=await s.api(p,m==='GET'?null:{method:m,headers:{'Content-Type':'application/json'},body:JSON.stringify(b||{})}); return {status:x.status,j:x.json||x.text};};
  s.ids=async()=>s.page.$$eval('[data-test-id]',els=>els.filter(e=>e.offsetParent!==null).map(e=>e.getAttribute('data-test-id')+'«'+(e.innerText||'').trim().replace(/\s+/g,' ').slice(0,40)+'»'));
  s.log=[]; s.page.on('response',r=>{const u=r.url(); if(/\/api\//.test(u)&&r.request().method()!=='GET') s.log.push(r.status()+' '+r.request().method()+' '+u.replace(/^https:\/\/[^/]+/,''));});
  return s;
}
export const CUST=process.env.CID||'9a4cea63-ad6e-45c4-8f38-188546917ab5';
export async function custTab(s,tab){ await s.page.goto(`${BASE}/customers/${CUST}/${tab}`,{waitUntil:'domcontentloaded'}); await s.page.waitForTimeout(6000); }
export async function pickMethod(s,name='Cash'){ const p=s.page; await p.locator('[data-test-id="select_payment_method"]').click(); await p.waitForTimeout(1000); const opts=(await p.locator('.q-menu .q-item').allInnerTexts()).map(x=>x.trim()); const i=opts.findIndex(x=>x===name); if(i<0) throw new Error('method not offered: '+name+' in '+opts.join('/')); await p.locator('.q-menu .q-item').nth(i).click(); await p.waitForTimeout(800); return opts; }
export async function txIdByNumber(s,num){ return s.page.evaluate(n=>{ for(const cb of document.querySelectorAll('[data-test-id^="checkbox_transaction_"]')){ const tr=cb.closest('tr'); if(tr&&tr.innerText.includes(n)) return cb.getAttribute('data-test-id').replace('checkbox_transaction_',''); } return null; },num); }
