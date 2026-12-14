// Render the design boards used by the Fixed Rules cases into ../pictures/ (full-page screenshots of the design's own files).
const path = require('path'); const fs = require('fs'); const { chromium } = require('playwright');
const P = path.dirname(__dirname);
const TPD = path.join(P, '../../tiered-pricing/design-2026-11-14/files-v1794631438-539a/project');
const JOBS = { 'fixed-rules-board': `${P}/sources/design-2026-10-13-artifact/files/FixedRules.dc.html`,
  'behaviour-board': `${P}/sources/design-2026-10-13-artifact/files/Behaviour.dc.html`,
  'tiered-pricing-fixed-rules-tab': `${TPD}/FR01-Fixed.dc.html` };
(async () => {
  fs.mkdirSync(`${P}/pictures`, { recursive: true });
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1500, height: 1000 }, deviceScaleFactor: 1 });
  for (const [k, f] of Object.entries(JOBS)) {
    await pg.goto('file://' + path.resolve(f)); await pg.waitForTimeout(1500);
    await pg.screenshot({ path: `${P}/pictures/${k}.png`, fullPage: true });
    console.log(k, fs.statSync(`${P}/pictures/${k}.png`).size);
  }
  await b.close();
})();
