import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const E=PROD?'prod':'stg', API=PROD?'https://api.shopview.com':'https://api.staging.shopview.com', KF=`/tmp/tp/openapi-${E}.txt`;
const s=await boot(PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a'); const p=s.page;
if(!fs.existsSync(KF)){
  await p.goto(BASE+'/administration/open-api',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
  await p.click('[data-test-id="button_create_api_key"]'); await p.waitForTimeout(1500);
  await p.fill('[data-test-id="input_credential_name"]','ZZAUTOTEST TP item7 key');
  const ck=await p.evaluate(()=>document.querySelector('[data-test-id="checkbox_all_scopes"]')?.getAttribute('aria-checked')); if(ck!=='true') await p.click('[data-test-id="checkbox_all_scopes"]');
  await p.click('[data-test-id="button_confirm_dialog"]'); await p.waitForTimeout(3000);
  const txt=await p.evaluate(()=>[...document.querySelectorAll('.q-dialog input, .q-dialog')].map(e=>e.value||e.innerText).join(' '));
  const key=(txt.match(/sv_[A-Za-z0-9_\-]+/)||txt.match(/[A-Za-z0-9_\-]{32,}/)||[])[0]; console.log('key made',!!key); if(!key){ console.log(txt.replace(/[A-Za-z0-9_\-]{24,}/g,'<KEY>').slice(0,400)); await s.close(); process.exit(1);} fs.writeFileSync(KF,key);
}
const key=fs.readFileSync(KF,'utf8').trim(); const H={Authorization:'Bearer '+key,Accept:'application/json'};
const get=async q=>{ const all=new Map(); let cur=''; let meta=null; for(let n=0;n<40;n++){ const r=await fetch(API+'/api/v1/part-categories?limit=50'+(q?'&'+q:'')+(cur?'&cursor='+encodeURIComponent(cur):''),{headers:H}); const j=await r.json(); if(r.status!==200){ console.log('status',r.status,JSON.stringify(j).slice(0,200)); break;} meta=meta||j.pagination; for(const c of (j.data||[])) all.set(c.id,c); if(!j.pagination?.has_more) break; cur=j.pagination.cursor; } console.log(q||'(all)','reported total',meta?.total,'read',all.size); return [...all.values()]; };
const allc=await get(''); const since=await get('updated_since=2026-12-14T00:00:00Z');
const byDay=a=>a.reduce((m,c)=>{const k=(c.updated_at||'').slice(0,13); m[k]=(m[k]||0)+1; return m;},{});
console.log(E,'all categories',allc.length,'| updated since 14 Dec',since.length);
console.log('updated_at hours (since list):',JSON.stringify(byDay(since)));
console.log('sample',JSON.stringify(since.slice(0,4).map(c=>({name:c.name,updated_at:c.updated_at,created_at:c.created_at,matrix:c.pricing_matrix_id??c.pricing_matrix??c.matrix_id}))));
fs.writeFileSync(EV+`/${E}-item7-openapi.json`,JSON.stringify({total:allc.length,since:since.map(c=>({name:c.name,updated_at:c.updated_at,created_at:c.created_at})),allUpdated:byDay(allc)},null,1));
await s.close();
