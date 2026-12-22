const lab=await G.p.locator('[data-test-id=profile_menu_button]').innerText(); if(!lab.trim().startsWith('Las Goku')) return 'wrong loc '+lab;
const before=JSON.parse(fs.readFileSync('/tmp/claude-0/s/009377708766/scratchpad/stqb/LG-map-before-qb6.json')); const cur=(await G.f('GET','/api/bookkeeping/integration')).body.data;
const sel=x=>x.collection.flatMap(g=>g.options.map(o=>g.groupKey+'|'+o.key+'|'+o.name+'->'+(o.selected?o.selected.id+' '+o.selected.name:'none')+(o.class?JSON.stringify(o.class):'')));
const diff=(a,b)=>sel(a).filter(x=>!sel(b).includes(x)); const o={cur_vs_before:diff(cur,before)}; const T=before.toggles;
const toggles={advancedModeEnabled:T.advancedModeEnabled, allocateShopSuppliesByClass:T.allocateShopSuppliesByClass, fallbacks:Object.fromEntries(Object.entries(T.fallbacks).filter(([k])=>k!=='issues'))};
const P='settings_group_product_and_service';
const settings=[['0430a33a-e047-4dfa-9ce7-2604a02bfa03',P],['f6f9ce51-c7f7-4d13-a564-cc20e2992f74',P],['ff9b1fd9-4b9b-4b56-81e1-cc3c917cb221',P],['tax---819f3c25-5d9b-4bc6-9ddc-4e284ebe2f6b','settings_group_tax']].map(([key,sectionKey])=>({key,sectionKey,id:null}));
const r=await G.f('PUT','/api/bookkeeping/settings',{settings,toggles}); const a=(await G.f('GET','/api/bookkeeping/integration')).body.data; o.r=[r.status,JSON.stringify(r.body).slice(0,200)]; o.after_vs_before=[diff(a,before),diff(before,a)]; o.toggles=JSON.stringify(a.toggles)===JSON.stringify(before.toggles); o.at=new Date().toISOString(); return o;
