// 40-state — saves the signed-in browser state at one location to OUT (a file in /tmp, never committed), so that a person or another script can open the test site without signing in.
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import fs from 'fs';
test('state', async ({ s }) => { fs.writeFileSync(process.env.OUT!, JSON.stringify(await s.page.context().storageState()), { mode: 0o600 }); console.log('SAVED', s.page.url()); });
