import { ui } from '/home/user/Manual-test-Cases/build/bill-to/run62/btui.mjs'; import fs from 'fs';
const seed = JSON.parse(fs.readFileSync('seed06.json')); const u = await ui(); const p = u.p;
await u.openJob(`/workorders/${seed['S6-7'].id}`); await p.waitForTimeout(4000);
const b = p.locator('[data-test-id=customer_card_change_action]').first();
const info = async () => b.evaluate((e) => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); let x = e, chain = []; while (x && chain.length < 6) { const c = getComputedStyle(x); chain.push([x.className.toString().slice(0, 40), c.opacity, c.visibility, c.display].join('|')); x = x.parentElement; } return { r: [r.x, r.y, r.width, r.height], chain }; });
console.log('before', JSON.stringify(await info()));
const card = p.locator('.q-card').filter({ has: b }).first(); await card.hover(); await p.waitForTimeout(1000); console.log('after card hover', JSON.stringify(await info()), await b.isVisible());
await b.click({ timeout: 5000 }).then(() => console.log('clicked')).catch((e) => console.log('click err', String(e).split('\n').slice(-4).join(' ')));
await p.waitForTimeout(2000); console.log('dialogs', await p.locator('.q-dialog:visible').count()); process.exit(0);
