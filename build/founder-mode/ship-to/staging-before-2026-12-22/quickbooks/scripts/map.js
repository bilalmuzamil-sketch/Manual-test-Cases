const d=(await G.f('GET','/api/bookkeeping/integration')).body.data; const T=d.toggles;
fs.writeFileSync('/tmp/claude-0/s/009377708766/scratchpad/stqb/LG-map-before-qb6.json',JSON.stringify(d));
const toggles={advancedModeEnabled:T.advancedModeEnabled, allocateShopSuppliesByClass:T.allocateShopSuppliesByClass, fallbacks:Object.fromEntries(Object.entries(T.fallbacks).filter(([k])=>k!=='issues'))};
const P='settings_group_product_and_service';
const settings=[{key:'0430a33a-e047-4dfa-9ce7-2604a02bfa03',sectionKey:P,id:'1'},{key:'f6f9ce51-c7f7-4d13-a564-cc20e2992f74',sectionKey:P,id:'9'},{key:'ff9b1fd9-4b9b-4b56-81e1-cc3c917cb221',sectionKey:P,id:'11'},{key:'tax---819f3c25-5d9b-4bc6-9ddc-4e284ebe2f6b',sectionKey:'settings_group_tax',id:'2'}];
const lab=await G.p.locator('[data-test-id=profile_menu_button]').innerText(); if(!lab.trim().startsWith('Las Goku')) return 'wrong loc '+lab;
const r=await G.f('PUT','/api/bookkeeping/settings',{settings,toggles}); const a=(await G.f('GET','/api/bookkeeping/integration')).body.data;
const sel=x=>x.collection.flatMap(g=>g.options.filter(o=>o.selected).map(o=>o.name+'->'+JSON.stringify(o.selected).slice(0,60))); const b=sel(d); return [r.status,JSON.stringify(r.body).slice(0,300),sel(a).filter(x=>!b.includes(x)), 'toggles same '+(JSON.stringify(a.toggles)===JSON.stringify(d.toggles))];
