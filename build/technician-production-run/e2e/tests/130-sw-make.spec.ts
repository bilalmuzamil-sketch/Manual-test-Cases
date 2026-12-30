// 130-sw-make — makes the ten shops of 10008802 to 10008812 on the screen: SW=5,6,11,… (default all), one browser; goes on where it stopped. SW_TZ = zone of location and browser (default Europe/London).
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import * as W from '../onhold-switches.js';
const ALL = (process.env.SW || '5,6,11,1,2,3,4,7,8,9').split(','); const CLK = ['3', '4', '5', '6', '7', '9'];
for (const n of ALL) test(`shop ${n}`, async ({ s }) => { test.setTimeout(420_000); await W.makeOrg(s, n); const X = await W.open(s, n); await W.signIn(X); await W.makeLoc(X); if (CLK.includes(n)) await W.makeClock(X); await X.shot('k-ready'); W.say(n, 'READY', JSON.stringify(X.feats), W.n1(await X.page.locator('header, .q-header').first().innerText())); await X.close(); });
