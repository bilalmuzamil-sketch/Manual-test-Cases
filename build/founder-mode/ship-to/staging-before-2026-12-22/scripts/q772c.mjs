import {call} from './svp.mjs';
let hits=[], total=0, firsts=new Set(), rn=null;
for(let p=1;p<=80;p++){ const r=await call('GET',`/api/bookkeeping/unexported-items?pagination%5Bpage%5D=${p}&pagination%5BrowsPerPage%5D=100&pagination%5BsortBy%5D=&pagination%5Bdescending%5D=false&filters%5B0%5D%5Bfield%5D=groupName&filters%5B0%5D%5Bvalue%5D=customer`); const c=r.body?.data?.collection||[]; if(p===1){ rn=JSON.stringify(r.body?.data?.pagination); } if(!c.length) break; firsts.add(c[0].id); total+=c.length; hits.push(...c.filter(x=>/48482|10005772/.test(JSON.stringify(x)))); if(c.length<100) break; }
console.log('pagination',rn,'rows',total,'distinct first ids',firsts.size,'hits',JSON.stringify(hits).slice(0,900));
