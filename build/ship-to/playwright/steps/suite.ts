// suite.ts — turns one written test case into one Playwright test. The case (set-up, steps, expected results, in plain words) comes from ../cases/*.json,
// word for word as in the TMS; every sentence is matched to its step definition (rules*.ts) and shown as a named step in the Playwright report.
// "@alone" in a title: the test switches something for the whole company (older invoice layout, review before completion, internal work orders), so `npm run handover` runs it in its second part, one at a time.
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url'; import type { Page } from 'playwright/test';
import { test, signInAgain } from '../fixtures/test.js'; import type { Session } from '../fixtures/boot.js'; import { runCase, restamp, type Case } from './engine.js'; import './rules.js';
const DIR = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'cases');
export const cases = (file: string): Record<string, Case> => Object.fromEntries((JSON.parse(fs.readFileSync(path.join(DIR, `${file}.json`), 'utf8')) as Case[]).map((c) => [c.id, c]));
/** The link to the case, shown in the report. */
export const tms = (c: Case) => ({ annotation: { type: 'TMS', description: `https://tms.shopview.com/cases/${c.id}` } });
/** Tests that work with a kept record on Staging and therefore always use the same code in their names: 10005659 has a customer in a SECOND organization (nobody has to sign in there). */
const KEPT: Record<string, string> = { '10005659': '424242' };
/** The test body: follow the written case. A failed test is NOT tried again, with one exception: when ShopView itself ended the sign-in while the test was going
 *  (every following call answers 401, for example because somebody changed the user's role), the test could not go on. Then it signs in again and starts over once, with new names, and says so in the log. */
export const written = (c: Case) => async ({ s, page }: { s: Session; page: Page }) => { test.skip(['10005760', '10005915'].includes(c.id) && new Date().toLocaleDateString('en-CA', { timeZone: 'America/Edmonton' }).endsWith('-01'), 'first day of the month: a payment dated yesterday belongs to another month, and the report shows it differently'); const g = globalThis as any; g.__signInLost = false; const t0 = Date.now(); if (!process.env.ST_STAMP) restamp(KEPT[c.id]); /* new names for every test: two tests may use the same written names (28 Dec 2026, 10006540) */
  try { await runCase(s, page, c, test.info().outputPath()); } catch (e) { if (!g.__signInLost) throw e;
    console.log(`SIGN-IN ENDED during ${c.id}: the site answered 401 while the test was going; signing in again and starting this test over`); test.info().annotations.push({ type: 'started over', description: 'the site ended the sign-in during the test' });
    test.info().setTimeout(test.info().timeout + (Date.now() - t0)); await signInAgain(s, 'the site ended the sign-in'); g.__signInLost = false; restamp(KEPT[c.id]); await runCase(s, s.page, c, test.info().outputPath()); } };
