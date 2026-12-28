// pdf.ts — read the PDF a print icon opens (run62/pdflib.mjs, ported). Headless Chromium shows only "Preparing preview…" in the new tab,
// so the document is taken from the network response (content-type pdf) and its text is extracted with pdf-parse — the same document
// the tester's print icon opens. The Finance tab is opened first, as in the manual steps.
import type { Page } from 'playwright/test';
// the library's index.js runs a self-test when imported without a parent module; import the worker file directly
// eslint-disable-next-line @typescript-eslint/ban-ts-comment
// @ts-ignore — no types shipped
import pdfParse from 'pdf-parse/lib/pdf-parse.js';
import { openJob } from './ui.js';

export async function openFinance(page: Page, id: string, partSale = false) {
  await openJob(page, id, partSale); await page.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await page.waitForTimeout(5000);
}
/** Click `click` (default: the print icon on the page) and return the PDF it opens: { text, bytes }. */
export type PdfItem = { str: string; x: number; y: number; page: number; w?: number };   // w = the text run's width (pdf.js), for overlap checks
export async function printPdf(page: Page, click?: () => Promise<void>): Promise<{ text: string; bytes: Buffer; items: PdfItem[] }> {
  // a print can answer with more than one pdf response (or a cut-off one): keep every body and use the last COMPLETE pdf (%PDF … %%EOF);
  // if none arrives complete, print once more (15 Dec: "Invalid PDF structure" on an invoice print)
  const complete = (b: Buffer) => b.subarray(0, 5).toString() === '%PDF-' && b.subarray(Math.max(0, b.length - 1024)).toString('latin1').includes('%%EOF');
  let buf: Buffer | null = null;
  for (let attempt = 0; attempt < 2 && !buf; attempt++) {
    const got: Buffer[] = [];
    const h = (r: any) => { if (String(r.headers()['content-type'] || '').includes('pdf')) r.body().then((b: Buffer) => { got.push(b); }).catch(() => {}); };
    page.context().on('response', h);
    const pop = page.context().waitForEvent('page', { timeout: 15_000 }).catch(() => null);
    await (click ? click() : page.locator('main i, main button').filter({ hasText: /^print$/ }).first().click());
    const np = await pop; for (let t = 0; t < 60 && !got.some(complete); t++) await page.waitForTimeout(500);
    page.context().off('response', h); if (np) await np.close().catch(() => {});
    buf = got.filter(complete).pop() || null;
  }
  if (!buf) throw new Error('the print icon opened no complete PDF (twice)');
  const items: PdfItem[] = []; let pg = 0;
  // pagerender: keep every text item with its position (x left→right, y bottom→top) so tests can check which block sits left of which
  const pagerender = async (pageData: any) => { pg++; const tc = await pageData.getTextContent(); let out = '';
    for (const it of tc.items) { items.push({ str: String(it.str), x: it.transform[4], y: it.transform[5], page: pg, w: Number(it.width) || 0 }); out += it.str + (it.hasEOL ? '\n' : ' '); } return out; };
  const d = await pdfParse(buf, { pagerender }); return { text: String(d.text || '').replace(/[ \t]+/g, ' '), bytes: buf, items };
}

/** The x of the first text item that equals (or starts with) `label` on `page` (default 1); -1 when absent. */
export const xOf = (items: PdfItem[], label: string, page = 1) => items.find((i) => i.page === page && i.str.trim().startsWith(label))?.x ?? -1;
/** The text printed under a heading in its column: items between the heading's x and the next heading to its right, below it. */
export function column(items: PdfItem[], heading: string, nextHeadings: string[], page = 1, depth = 140) {
  const h = items.find((i) => i.page === page && i.str.trim() === heading); if (!h) return '';
  const right = Math.min(...nextHeadings.map((n) => xOf(items, n, page)).filter((x) => x > h.x), 1e9);
  return items.filter((i) => i.page === page && i.x >= h.x - 2 && i.x < right - 2 && i.y < h.y && i.y > h.y - depth).sort((a, b) => b.y - a.y || a.x - b.x).map((i) => i.str).join(' ').replace(/\s+/g, ' ').trim();
}
/** The text of one address block (Customer / Bill To / Remit Payment To), robust to BOTH document designs:
 *  - legacy CENTRES each block under its heading (values start LEFT of the heading's x), modern left-aligns — so the column runs between the
 *    midpoints of neighbouring headings, not from the heading's x;
 *  - the block ends at the first vertical gap > 22 pt (lines are ~14–15 pt apart; the ASSET/UNIT table below starts 30+ pt lower) — so the
 *    unit table under the blocks is never read as part of a block. Measured 15 Dec 2026 on both designs (qb1/sv12289 v26.50.1-6506083). */
export function block(items: PdfItem[], heading: RegExp, allHeadings: RegExp[], page = 1) {
  const hs = allHeadings.map((re) => items.find((i) => i.page === page && re.test(i.str.trim()))).filter(Boolean).sort((a, b) => a!.x - b!.x) as PdfItem[];
  const h = items.find((i) => i.page === page && heading.test(i.str.trim())); if (!h) return '';
  const k = hs.findIndex((x) => x === h); const lo = k > 0 ? (hs[k - 1].x + h.x) / 2 : -1e9; const hi = k < hs.length - 1 ? (h.x + hs[k + 1].x) / 2 : 1e9;
  const inCol = items.filter((i) => i.page === page && i.x >= lo && i.x < hi && i.y < h.y - 2 && i.y > h.y - 200 && i.str.trim()).sort((a, b) => b.y - a.y || a.x - b.x);
  const out: PdfItem[] = []; let last = h.y; for (const i of inCol) { if (last - i.y > 22) break; out.push(i); last = i.y; }
  return out.map((i) => i.str).join(' ').replace(/\s+/g, ' ').trim();
}
export const BLOCKS = { c: /^customer$/i, b: /^bill\s+to$/i, r: /^remit\s+payment\s+to$/i };
export const blockOf = (items: PdfItem[], which: 'c' | 'b' | 'r') => block(items, BLOCKS[which], Object.values(BLOCKS));
/** Items of one address block (same rules as block()). */
export function blockItems(items: PdfItem[], heading: RegExp, allHeadings: RegExp[], page = 1): PdfItem[] {
  const hs = allHeadings.map((re) => items.find((i) => i.page === page && re.test(i.str.trim()))).filter(Boolean).sort((a, b) => a!.x - b!.x) as PdfItem[];
  const h = items.find((i) => i.page === page && heading.test(i.str.trim())); if (!h) return [];
  const k = hs.findIndex((x) => x === h); const lo = k > 0 ? (hs[k - 1].x + h.x) / 2 : -1e9; const hi = k < hs.length - 1 ? (h.x + hs[k + 1].x) / 2 : 1e9;
  const inCol = items.filter((i) => i.page === page && i.x >= lo && i.x < hi && i.y < h.y - 2 && i.y > h.y - 200 && i.str.trim()).sort((a, b) => b.y - a.y || a.x - b.x);
  const out: PdfItem[] = []; let last = h.y; for (const i of inCol) { if (last - i.y > 22) break; out.push(i); last = i.y; } return out;
}
/** Pairs of text runs from DIFFERENT address blocks that overlap on the same line ([] = every block keeps to itself). */
export function blockOverlaps(items: PdfItem[], page = 1): string[] {
  const bl = (Object.keys(BLOCKS) as ('c' | 'b' | 'r')[]).map((k) => blockItems(items, BLOCKS[k], Object.values(BLOCKS), page)); const out: string[] = [];
  for (let a = 0; a < bl.length; a++) for (let b = a + 1; b < bl.length; b++) for (const i of bl[a]) for (const j of bl[b]) {
    if (Math.abs(i.y - j.y) > 3) continue; const [l, r] = i.x <= j.x ? [i, j] : [j, i]; if (l.x + (l.w || 0) > r.x + 0.5) out.push(`"${l.str.trim()}" runs into "${r.str.trim()}"`); }
  return out;
}

/** Text and positioned items of a PDF already in hand (Ship To, 23 Dec 2026: the AccountingHub batch print downloads one file with several invoices). */
export async function readPdf(buf: Buffer): Promise<{ text: string; bytes: Buffer; items: PdfItem[] }> { const items: PdfItem[] = []; let pg = 0; const d = await pdfParse(buf, { pagerender: async (pd: any) => { pg++; const tc = await pd.getTextContent(); for (const it of tc.items) items.push({ str: String(it.str), x: it.transform[4], y: it.transform[5], page: pg, w: Number(it.width) || 0 }); return tc.items.map((i: any) => i.str).join(' '); } }); return { text: String(d.text || ''), bytes: buf, items }; }
