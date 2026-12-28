// run.mjs — `npm run handover [-- --headed] [-- -g <words>]`: the whole suite in two parts, the way it was proved.
//   part 1: every test that can run side by side (ST_WORKERS at once, default 3) · part 2: the tests tagged @alone, one by one (they change a company-wide setting)
// Ends with one summary and exit code 0 only when every test passed.
import { spawnSync } from 'node:child_process'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const cli = path.join(path.dirname(createRequire(import.meta.url).resolve('playwright/package.json')), 'cli.js'); const extra = process.argv.slice(2); const own = extra.some((a) => /^(-g|--grep|tests)/.test(a));
const parts = own ? [['chosen', [], process.env.ST_WORKERS || '1']] : [['side-by-side', ['--grep-invert', '@alone'], process.env.ST_WORKERS || '3'], ['alone', ['--grep', '@alone'], '1']];
let bad = 0; const T = { passed: 0, failed: 0, other: 0 }; const names = [];
for (const [name, args, w] of parts) {
  const json = path.resolve(`results/${name}.json`); fs.rmSync(json, { force: true });
  const r = spawnSync(process.execPath, [cli, 'test', ...args, `--workers=${w}`, ...extra], { stdio: 'inherit', env: { ...process.env, ST_JSON: json, ST_HTML: `playwright-report/${name}`, ST_OUT: `test-results/${name}` } }); if (r.status) bad = 1;
  try { const walk = (s) => { for (const x of s.specs || []) { const st = x.tests[0]?.results.at(-1)?.status; if (st === 'passed') T.passed++; else { T[st === 'failed' || st === 'timedOut' ? 'failed' : 'other']++; names.push(`${st || 'did not run'}: ${x.title}`); } } (s.suites || []).forEach(walk); }; JSON.parse(fs.readFileSync(json, 'utf8')).suites.forEach(walk); } catch { bad = 1; names.push(`part "${name}" wrote no result file — see the messages above`); }
}
console.log(`\nSHIP TO SUITE: ${T.passed} passed, ${T.failed} failed${T.other ? `, ${T.other} did not run` : ''}`); names.forEach((n) => console.log('  ' + n)); console.log(`Reports: ${parts.map((p) => `playwright-report/${p[0]}/index.html`).join(' · ')}`); process.exit(bad);
