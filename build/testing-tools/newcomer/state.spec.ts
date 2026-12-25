// state.spec.ts — signs in once through the shared harness and saves the browser state for the newcomer's own browser (never committed). Run from ship-to/e2e: OUT=/tmp/claude-0/newcomer/state.json ./run.sh sv13430 newcomer ../../testing-tools/newcomer/state.spec.ts  (copied into tests/ by start.sh)
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import fs from 'fs';
test('state', async ({ s }) => { const o = process.env.OUT || '/tmp/claude-0/newcomer/state.json'; await s.ctx.storageState({ path: o }); fs.chmodSync(o, 0o600); console.log('saved', s.page.url()); });
