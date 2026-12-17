// pace.ts — 17 Dec 2026 (hand-over proof fix5): the tests' fixed pauses stretch with Staging's MEASURED speed.
// Fresh measurement that day (trace timings of the API calls): median 470–620 ms from 19:00 to 21:34 UTC, then 1.3–4.1 s from 22:17 (p90 up to
// 10 s). At that speed a fixed 2.5 s pause ends before the screen has answered, and tests failed at random steps (a window still open, a total
// not yet shown, a search menu still empty). Every API answer the browser or call() gets is timed; each page.waitForTimeout(ms) then waits
// ms × factor, factor = median of the last 40 answers ÷ BT_PACE_BASE_MS (600), never below 1 and at most BT_PACE_MAX (3). The test time limit
// grows by the same factor. BT_PACE=0 turns it off. Condition waits (expect, waitFor) are unchanged — this only lengthens FIXED pauses.
import type { Page } from 'playwright/test';
const win: number[] = [];
export function record(ms: number) { if (ms > 0 && ms < 120_000) { win.push(ms); if (win.length > 40) win.shift(); } }
export function median() { if (!win.length) return 0; const a = [...win].sort((x, y) => x - y); return a[Math.floor(a.length / 2)]; }
export function factor() {
  if (process.env.BT_PACE === '0' || win.length < 8) return 1;
  const base = Number(process.env.BT_PACE_BASE_MS || 600), cap = Number(process.env.BT_PACE_MAX || 3);
  return Math.min(cap, Math.max(1, median() / base));
}
const attached = new WeakSet<Page>();
export function attach(page: Page) {
  if (attached.has(page)) return; attached.add(page);
  page.on('requestfinished', (req) => { try { if (!/^api\./.test(new URL(req.url()).host)) return; const t = req.timing(); if (t.responseEnd > 0) record(t.responseEnd); } catch { /* ignore */ } });
  const orig = page.waitForTimeout.bind(page);
  (page as any).waitForTimeout = (ms: number) => orig(Math.round(ms * factor()));
}
