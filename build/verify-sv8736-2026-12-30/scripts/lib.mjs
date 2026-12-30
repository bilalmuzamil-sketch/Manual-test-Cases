import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
import fs from 'fs';
export async function sess(env,o={}){
  const base={dir:env==='qa'?'/tmp/qa87':'/tmp/qa88',vp:{width:1700,height:1300},...o};
  if(env==='qa'){ const c=JSON.parse(fs.readFileSync('/tmp/cln/cookies-2026-12-29.json')); return open({...base,env:'branch',ticket:'8736',cookies:{sv_sso_session:c.sv_sso_session}}); }
  const [u,p]=fs.readFileSync('/tmp/prod/creds','utf8').split('\n'); return open({...base,env:'prod',user:u.trim(),pw:p.trim()});
}
export const S=e=>JSON.parse(fs.readFileSync(`/tmp/sv8736/${e}-po.json`));
// everything money on a receive block / modal
export const read=(p,re)=>p.evaluate(re=>{const R=new RegExp(re);return [...document.querySelectorAll('[data-test-id]')].filter(e=>R.test(e.dataset.testId)&&e.getBoundingClientRect().width>0).map(e=>[e.dataset.testId.replace(/_[0-9a-f-]{36}/,''),(e.tagName==='INPUT'?e.value:(e.querySelector('input')?.value??e.innerText)).trim()])},re);
export const n=t=>Number(String(t).replace(/[^0-9.-]/g,''));
