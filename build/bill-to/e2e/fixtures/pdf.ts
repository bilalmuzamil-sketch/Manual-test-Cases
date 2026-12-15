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
  await openJob(page, id, partSale); await page.locator('.q-tab', { hasText: 'Finance' }).first().click(); await page.waitForTimeout(5000);
}
/** Click `click` (default: the print icon on the page) and return the PDF it opens: { text, bytes }. */
export type PdfItem = { str: string; x: number; y: number; page: number };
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
    for (const it of tc.items) { items.push({ str: String(it.str), x: it.transform[4], y: it.transform[5], page: pg }); out += it.str + (it.hasEOL ? '\n' : ' '); } return out; };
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
