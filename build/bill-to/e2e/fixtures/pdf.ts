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
export async function printPdf(page: Page, click?: () => Promise<void>): Promise<{ text: string; bytes: Buffer }> {
  let buf: Buffer | null = null;
  const h = (r: any) => { if (String(r.headers()['content-type'] || '').includes('pdf')) r.body().then((b: Buffer) => { buf = b; }).catch(() => {}); };
  page.context().on('response', h);
  const pop = page.context().waitForEvent('page', { timeout: 15_000 }).catch(() => null);
  await (click ? click() : page.locator('main i, main button').filter({ hasText: /^print$/ }).first().click());
  const np = await pop; for (let t = 0; t < 60 && !buf; t++) await page.waitForTimeout(500);
  page.context().off('response', h); if (np) await np.close().catch(() => {});
  if (!buf) throw new Error('the print icon opened no PDF');
  const d = await pdfParse(buf); return { text: String(d.text || '').replace(/[ \t]+/g, ' '), bytes: buf };
}
