import fs from 'fs';
import base from './playwright.config.js';
import { defineConfig } from 'playwright/test';
/**
 * 17 Dec 2026 — the hand-over set for Mudassir: only the cases listed in handover/handover-cases.txt (handover-scope.csv "yes", automated here).
 * Run: `npm run handover` (headless) or `npm run handover:headed`. Same sign-in and site settings as the full suite (README.md, .env.example).
 * Left out on purpose: design, post-release, QuickBooks, Customer Portal and developer-help tests, and (20 Dec 2026, QA lead) tests that needed a
 * Staging before-release snapshot (handover-scope.csv, column "reason").
 */
const ids = fs.readFileSync(new URL('./handover/handover-cases.txt', import.meta.url), 'utf8').split(/\r?\n/).map((l) => l.trim()).filter((l) => /^\d+$/.test(l));
export default defineConfig({ ...base, testIgnore: ['**/zz-*.spec.ts'], grep: new RegExp(`@c(${ids.join('|')})\\b`) });
