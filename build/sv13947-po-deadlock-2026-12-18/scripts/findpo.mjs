const [ENV,...nums]=process.argv.slice(2);
let api;
if(ENV==='staging'){ const m=await import('/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'); const {sessCookie:c}=await m.login('admin'); await m.changeLocation(c,'41369a91-00f8-4cef-95e3-cd0fe3cdaea3','America/Los_Angeles'); api=async(mt,p,b)=>{const r=await m.api(c,mt,p,b); return {status:r.status,body:r.body};}; }
else { const m=await import('/tmp/claude-0/s/603979787929/scratchpad/prodapi.mjs'); await m.login(); api=m.api; }
for(const n of nums){ const r=(await api('GET',`/api/inventory/orders?pagination%5Bpage%5D=1&pagination%5BrowsPerPage%5D=5&search=${encodeURIComponent(n)}`)).body; const c=r.data?.collection||r.data?.orders||r.data||[]; const arr=Array.isArray(c)?c:Object.values(c).find(Array.isArray)||[]; console.log(n, JSON.stringify(arr.slice(0,3).map(o=>({id:o.id,number:o.number||o.orderNumber,total:o.total_price??o.totalPrice??o.total,wo:o.work_order_id||o.workOrderId}))));
  if(!arr.length) console.log('raw',JSON.stringify(r).slice(0,300)); }
