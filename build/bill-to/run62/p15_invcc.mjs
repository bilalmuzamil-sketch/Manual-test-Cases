// p15_invcc.mjs — 9 Dec 2026: on qb1, is Change Customer offered anywhere on an INVOICED work order (S6-7)? Card hover + every ⋮ menu's items. Read-only.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed06.json')); const u = await ui(); const p = u.p; const o = {}; fs.mkdirSync('p15', { recursive: true });
await u.openJob(`/workorders/${S['S6-7'].id}`); await p.waitForTimeout(2000); await p.locator('text=BT-S6-7 Old').first().hover(); await p.waitForTimeout(1200); o.cardAction = await p.locator('[data-test-id=customer_card_change_action]').count(); await p.screenshot({ path: 'p15/1-card.png' });
const kb = p.locator('main i, main button').filter({ hasText: /^(more_vert|more_horiz)$/ }); o.menus = []; for (let i = 0; i < await kb.count(); i++) { await kb.nth(i).click().catch(() => {}); await p.waitForTimeout(1200); o.menus.push(await u.menuItems()); await p.keyboard.press('Escape'); await p.waitForTimeout(500); }
o.anyChange = JSON.stringify(o.menus).includes('Change Customer'); fs.writeFileSync('p15/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await u.close(); process.exit(0);
