// QuickBooks step runner: QSTEP=<file.mjs exporting default async (H,o,R,util)>
import {boot,obs,saveObs,X,QBO,red} from './U.mjs'; import fs from 'fs';
const H=await boot({intuit:true}); const p=H.p; const o=obs(); const R={at:new Date().toISOString()};
const waitFor=async(re,max=150)=>{ for(let i=0;i<max/5;i++){ await p.waitForTimeout(5000); const t=await H.text(); if(re.test(t)) return true; } return false; };
const dump=async(tag)=>{ R[tag]=(await H.text()).replace(/\n+/g,' | ').slice(0,5000); R[tag+'_fields']=await p.evaluate(()=>[...document.querySelectorAll('input,select,textarea')].filter(e=>e.offsetParent&&e.type!=='hidden').map(e=>({label:(e.labels?.[0]?.innerText||e.getAttribute('aria-label')||e.name||e.id||'').replace(/\s+/g,' ').slice(0,60),value:e.type==='checkbox'||e.type==='radio'?e.checked:e.value,type:e.type}))); fs.writeFileSync(X+'/'+process.env.TAG+'.json',JSON.stringify(R,null,1)); };
try{ const step=(await import('./'+process.env.QSTEP)).default; await step({H,p,o,R,waitFor,dump,QBO}); }catch(e){ R.err=String(e).split('\n').slice(0,3).join(' | ').slice(0,300); try{ await dump('atError'); await H.shot(o,process.env.TAG+'-error.png','error state'); }catch{} }
R.saved=await H.saveIntuit(); fs.writeFileSync(X+'/'+process.env.TAG+'.json',JSON.stringify(R,null,1)); console.log('done'); await H.b.browser.close();
