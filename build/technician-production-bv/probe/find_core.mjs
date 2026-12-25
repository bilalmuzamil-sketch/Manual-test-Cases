// Read only: open work orders with a four-digit number, work orders with no customer, labor rates with no location. get(u) => {status, json}
export async function find(get, log) {
  const rows = [], q = (p, extra) => `/api/work-orders?pagination%5Bpage%5D=${p}&pagination%5BrowsPerPage%5D=200&pagination%5BsortBy%5D=number&pagination%5Bdescending%5D=false${extra}`;
  const ST = ['estimate', 'approved', 'in_progress', 'review', 'ready_for_review', 'completed'], f = s => `&filters%5B0%5D%5Bfield%5D=status&filters%5B0%5D%5Bvalue%5D=${s}`;
  await Promise.all(ST.map(async s => { for (let p = 1; p <= 12; p++) { const x = await get(q(p, f(s))), c = x.json?.data?.work_orders || []; if (p === 1 && x.status !== 200) log(s, x.status); rows.push(...c); if (c.length < 200) break; } }));
  const u = [...new Map(rows.map(w => [w.id, w])).values()], n = {}; u.forEach(w => n[w.status] = (n[w.status] || 0) + 1); log('open work orders read', u.length, n);
  const four = u.filter(w => /-\d{1,4}$/.test(w.number)); log('four digits or fewer', four.length, four.slice(0, 12).map(w => [w.number, w.status, w.classification, w.linesCount + ' lines'].join('|')).join(' ; '));
  const nc = u.filter(w => !w.companyName); log('no customer', nc.length, nc.slice(0, 12).map(w => [w.number, w.status, w.classification, w.linesCount + ' lines'].join('|')).join(' ; '));
  const r = (await get('/api/labour-types')).json?.data?.collection || []; const z = r.filter(x => !x.workplaceId); log('labor rates', r.length, 'with no location', z.length, z.slice(0, 8).map(x => x.name + ' ' + x.labour_rate).join(' ; '), '| fields', Object.keys(r[0] || {}).join(','));
  return { four, nc, z, r };
}
