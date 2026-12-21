import {boot} from './a.mjs'; import fs from 'fs'; import {EV,PROD} from './lib.mjs';
const st=JSON.parse(fs.readFileSync(EV+`/${PROD?'prod':'stg'}-state.json`));
const s=await boot(process.argv[2]); const r=await s.A('GET','/api/work-orders/lines/'+st.wo); console.log(JSON.stringify(r.j).slice(0,1500)); await s.close();
