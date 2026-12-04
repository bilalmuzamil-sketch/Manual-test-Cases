// ctlib.mjs — 4 Dec 2026: Credit Terms page actions through the screen (like a tester): list names, create a term (Net days or day of the following month),
// make default, deactivate, reactivate. Every term made for run 66 is named "ZZ…" so it is easy to find. Idempotent: an existing name is not re-created.
export function CT(s) { const p = s.page;
  const open = async (tab = 'Active') => { await p.goto(`https://${s.HOST}/administration/credit-terms`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4500); if (tab !== 'Active') { await p.locator('main [role=tab]', { hasText: tab }).first().click(); await p.waitForTimeout(2500); } };
  const names = () => p.evaluate(() => [...document.querySelectorAll('main tbody tr')].map((tr) => (tr.querySelector('td')?.innerText || '').replace(/\b(info|lock|Default)\b/g, '').replace(/\s+/g, ' ').trim()));
  const create = async (name, kind, n) => { await open('Active'); const a = await names(); await open('Inactive'); const i = await names(); if (a.includes(name) || i.includes(name)) return 'exists';
    await open('Active'); await p.locator('main button[aria-label="New Credit Term"]').first().click(); await p.waitForTimeout(1500); const d = p.locator('.q-dialog').last();
    await d.locator('input[aria-label="Name"]').fill(name); const radios = d.locator('input[type=radio], [role=radio]'); 
    if (kind === 'net') { await d.getByText('Due Net X days').click(); await d.locator('input[aria-label="Days"]').fill(String(n)); } else { await d.getByText('Due day of the following month').click(); await d.locator('input[aria-label="Day"]').fill(String(n)); }
    await d.getByRole('button', { name: 'Create Credit Term' }).click(); await p.waitForTimeout(3000); const still = await p.locator('.q-dialog:visible').count(); const msg = still ? (await p.locator('.q-dialog').last().innerText()).replace(/\s+/g, ' ').slice(0, 200) : 'saved'; if (still) await p.keyboard.press('Escape'); return msg; };
  const menu = async (name, item) => { const b = p.locator(`main button[aria-label="Actions for ${name}"]`).first(); if (!(await b.count())) return 'no row ' + name; await b.click(); await p.waitForTimeout(1000); const it = p.locator('.q-menu').last().getByText(item, { exact: true }).first(); if (!(await it.count())) { await p.keyboard.press('Escape'); return 'no item ' + item; } await it.click(); await p.waitForTimeout(1500);
    const dlg = p.locator('.q-dialog:visible').last(); let txt = ''; if (await dlg.count()) { txt = (await dlg.innerText()).replace(/\s+/g, ' ').slice(0, 300); return { dialog: txt }; } return 'done'; };
  const confirm = async (label) => { const dlg = p.locator('.q-dialog:visible').last(); const b = dlg.getByRole('button', { name: label }).last(); await b.click(); await p.waitForTimeout(2500); return (await p.locator('.q-dialog:visible').count()) ? (await p.locator('.q-dialog').last().innerText()).replace(/\s+/g, ' ').slice(0, 200) : 'closed'; };
  return { open, names, create, menu, confirm };
}
