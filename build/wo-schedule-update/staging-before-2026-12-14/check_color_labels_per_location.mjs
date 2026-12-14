// Reads schedule colour labels per workplace to learn whether names are per location or per organization.
import { login, api, changeLocation } from './lib.mjs';
const { sessCookie } = await login('admin');
const wp = (await api(sessCookie, 'GET', '/api/staff/my-workplaces')).body.data.collection;
for (const w of wp) {
  const c = await changeLocation(sessCookie, w.id, w.timezone);
  const r = await api(sessCookie, 'GET', '/api/schedule/color-labels');
  console.log(w.id.slice(0,8), w.name, w.timezone, 'shop_id', w.shop_id, 'chg', c.status, JSON.stringify(r.body?.data?.colorLabels?.filter(x=>x.isCustom)));
}
