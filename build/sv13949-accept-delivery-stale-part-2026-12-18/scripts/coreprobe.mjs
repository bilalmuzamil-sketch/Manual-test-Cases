const m=await import('/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'); const {sessCookie:c}=await m.login('admin'); await m.changeLocation(c,'41369a91-00f8-4cef-95e3-cd0fe3cdaea3','America/Los_Angeles');
const api=async(mt,p,b)=>{const r=await m.api(c,mt,p,b??undefined); return {status:r.status,body:r.body};};
let cores=[]; for(let pg=1;pg<=8&&cores.length<5;pg++){ const r=await api('GET',`/api/inventory/parts?pagination[page]=${pg}&pagination[rowsPerPage]=100`); const col=r.body?.data?.collection||[]; if(!col.length) break; cores.push(...col.filter(x=>x.is_core==1||x.is_core===true)); }
console.log('cores found',cores.length, JSON.stringify(cores.slice(0,4).map(x=>({pn:x.part_number,id:x.id,qty:x.quantity,core_part_id:x.core_part_id}))));
const withCore=[]; for(let pg=1;pg<=3;pg++){ const r=await api('GET',`/api/inventory/parts?pagination[page]=${pg}&pagination[rowsPerPage]=100`); withCore.push(...(r.body?.data?.collection||[]).filter(x=>x.core_part_id)); }
console.log('parts with core',withCore.length, JSON.stringify(withCore.slice(0,3).map(x=>({pn:x.part_number,core_part_id:x.core_part_id,core_charge:x.core_charge}))));
