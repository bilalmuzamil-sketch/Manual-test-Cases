import {start} from '/tmp/t78/lb.mjs'; const s=await start(); const p=s.page; const D='/tmp/t78/ev/';
await s.goto(`/workorders/${s.R.wo.main}/lines`,3500); await p.screenshot({path:D+'wo.png'});
console.log(await p.evaluate(()=>[...document.querySelectorAll('[data-test-id]')].map(e=>e.dataset.testId).filter(t=>/ship|tax|customer/.test(t)).join(' ')));
await s.goto('/administration/taxes',3500); await p.screenshot({path:D+'tax.png'}); console.log(p.url(), await p.evaluate(()=>[...new Set([...document.querySelectorAll('[data-test-id]')].map(e=>e.dataset.testId.replace(/[0-9a-f-]{36}/,'<id>')))].join(' ').slice(0,1500)));
await s.close();
