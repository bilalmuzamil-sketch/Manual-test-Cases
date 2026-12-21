import {boot} from './a.mjs';
const s=await boot(process.argv[2]);
let out=[]; for(let pg=1;pg<=3;pg++){ const p=await s.A('GET',`/api/inventory/parts?limit=100&page=${pg}&pagination[page]=${pg}&pagination[rowsPerPage]=100&search=`); out=out.concat(p.j.data.collection||[]); }
const ok=out.filter(x=>!x.core_part_id&&!x.is_core&&Number(x.quantity)>=3&&x.is_active&&x.workplace_id===process.argv[2]);
console.log(out.length, ok.length); console.log(ok.slice(0,6).map(x=>[x.id,x.part_number,x.name,x.quantity,x.sell_price,x.purchase_price,x.category].join(' | ')).join('\n'));
await s.close();
