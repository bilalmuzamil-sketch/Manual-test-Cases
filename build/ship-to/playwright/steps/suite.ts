// suite.ts — turns one written test case into one Playwright test. The case (set-up, steps, expected results, in plain words) comes from ../cases/*.json,
// word for word as in the TMS; every sentence is matched to its step definition (rules*.ts) and shown as a named step in the Playwright report.
// "@alone" in a title: the test switches something for the whole company (older invoice layout, review before completion, internal work orders), so `npm run handover` runs it in its second part, one at a time.
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url'; import type { Page } from 'playwright/test';
import { test } from '../fixtures/test.js'; import type { Session } from '../fixtures/boot.js'; import { runCase, type Case } from './engine.js'; import './rules.js';
const DIR = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'cases');
export const cases = (file: string): Record<string, Case> => Object.fromEntries((JSON.parse(fs.readFileSync(path.join(DIR, `${file}.json`), 'utf8')) as Case[]).map((c) => [c.id, c]));
/** The link to the case, shown in the report. */
export const tms = (c: Case) => ({ annotation: { type: 'TMS', description: `https://tms.shopview.com/cases/${c.id}` } });
/** The test body: follow the written case. */
export const written = (c: Case) => async ({ s, page }: { s: Session; page: Page }) => { await runCase(s, page, c, test.info().outputPath()); };
