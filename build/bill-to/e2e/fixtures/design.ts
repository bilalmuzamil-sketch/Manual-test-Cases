// design.ts — helpers for the "Design — how it looks" cases (TMS run 62, section 24). The cases compare the screen with attached pictures; a script
// cannot judge "looks like the picture", so it checks what the picture SHOWS in measurable terms: the words, their order, which element sits
// above/beside which, the colour FAMILY (blue / grey / black / red / white, read from computed styles), font weight, and that nothing wraps,
// overlaps or runs out of its box. Exact likeness stays a human glance (README → "Design").
import type { Locator, Page } from 'playwright/test';

export type RGB = [number, number, number, number];   // r, g, b, alpha
export async function rgb(l: Locator, prop: 'color' | 'background-color' = 'color'): Promise<RGB> {
  const v = await l.evaluate((e, p) => { let x: Element | null = e; let c = getComputedStyle(x).getPropertyValue(p);
    // a transparent background is the parent's: walk up to the first painted one
    while (p === 'background-color' && x && /rgba\(0, 0, 0, 0\)|transparent/.test(c)) { x = x.parentElement; c = x ? getComputedStyle(x).getPropertyValue(p) : 'rgb(255, 255, 255)'; }
    return c; }, prop);
  const m = v.match(/[\d.]+/g)!.map(Number); return [m[0], m[1], m[2], m[3] ?? 1];
}
export const isBlue = ([r, g, b]: RGB) => b > 120 && b > r + 40 && b >= g;
export const isLightBlue = ([r, g, b]: RGB) => b > 200 && r > 170 && g > 190 && b > r + 8;
export const isGrey = ([r, g, b]: RGB) => Math.max(r, g, b) - Math.min(r, g, b) < 24 && r > 70 && r < 200;
export const isDarkGrey = ([r, g, b]: RGB) => Math.max(r, g, b) - Math.min(r, g, b) < 24 && r < 110;
export const isBlackish = ([r, g, b]: RGB) => r < 90 && g < 90 && b < 90;
export const isWhite = ([r, g, b]: RGB) => r > 235 && g > 235 && b > 235;
export const isRed = ([r, g, b]: RGB) => r > 150 && r > g + 60 && r > b + 60;
export const isYellow = ([r, g, b]: RGB) => r > 180 && g > 150 && b < 140;
export const weight = (l: Locator) => l.evaluate((e) => Number(getComputedStyle(e).fontWeight) || 400);
export const fontPx = (l: Locator) => l.evaluate((e) => parseFloat(getComputedStyle(e).fontSize));
export async function box(l: Locator) { const b = await l.boundingBox(); if (!b) throw new Error('element has no box (not on screen)'); return b; }
/** a is directly or somewhere below b (its top at or under b's bottom). */
export async function below(a: Locator, b: Locator) { const A = await box(a), B = await box(b); return A.y >= B.y + B.height - 2; }
export async function sameLine(a: Locator, b: Locator) { const A = await box(a), B = await box(b); return Math.abs((A.y + A.height / 2) - (B.y + B.height / 2)) < Math.max(A.height, B.height) / 2; }
export async function leftOf(a: Locator, b: Locator) { const A = await box(a), B = await box(b); return A.x + A.width <= B.x + 2; }
export async function inside(a: Locator, b: Locator) { const A = await box(a), B = await box(b); return A.x >= B.x - 1 && A.y >= B.y - 1 && A.x + A.width <= B.x + B.width + 1 && A.y + A.height <= B.y + B.height + 1; }
export async function overlaps(a: Locator, b: Locator) { const A = await box(a), B = await box(b); return !(A.x + A.width <= B.x || B.x + B.width <= A.x || A.y + A.height <= B.y || B.y + B.height <= A.y); }
/** Elements of a container that wrap onto 2+ lines although they hold one short word group, or overlap a sibling: a "nothing wraps or overlaps" check. */
export async function layoutProblems(container: Locator, selector = 'label, button, .q-field__label') {
  return container.locator(selector).evaluateAll((es) => { const vis = es.filter((e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; });
    const out: string[] = []; const rs = vis.map((e) => e.getBoundingClientRect());
    for (let i = 0; i < vis.length; i++) { const e = vis[i] as HTMLElement; if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).textOverflow !== 'ellipsis' && getComputedStyle(e).overflow === 'hidden') out.push('cut off: ' + e.innerText.slice(0, 40));
      for (let j = i + 1; j < vis.length; j++) { const a = rs[i], b = rs[j]; if (vis[i].contains(vis[j]) || vis[j].contains(vis[i])) continue; const ov = Math.min(a.right, b.right) - Math.max(a.left, b.left), oh = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top); if (ov > 2 && oh > 2) out.push(`overlap: "${(vis[i] as HTMLElement).innerText.slice(0, 30)}" / "${(vis[j] as HTMLElement).innerText.slice(0, 30)}"`); } }
    return out; });
}
export async function sortedAZ(list: string[]) { const a = list.map((x) => x.toLowerCase()); return a.every((x, i) => i === 0 || a[i - 1].localeCompare(x) <= 0); }
export async function viewport(page: Page, width: number, height = 900) { await page.setViewportSize({ width, height }); await page.waitForTimeout(800); }
