import { runCase } from './caselib.mjs'; import { ver } from './lib.mjs'; import * as S from './seedlib.mjs';
const a=await S.sess(); console.log(a.status,a.loc); const g=await S.getSettings(); console.log('requireOrderingParts',g?.requireOrderingParts);
await runCase('_deployment-check',async c=>{ await c.go('/parts',7000); await c.snap('parts-left-navigation','Parts left navigation: no "Tasks" under Supply Chain'); console.log(await ver(c.page)); console.log((await c.page.evaluate(()=>document.body.innerText)).replace(/\n+/g,' | ').slice(0,900)); });
