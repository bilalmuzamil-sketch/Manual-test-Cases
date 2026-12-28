import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
export const APP='https://app.staging.shopview.com';
export async function hiDpi(route='/', key='admin', tz='America/Edmonton') {
  const b = await bootOrigin({ app: APP, apiHost: 'api.staging.shopview.com', ssoFile: process.env.STAGING_SSO||'/tmp/qa-cookies/staging-2026-12-27-sso.txt', label:'staging', route, key });
  const state = await b.ctx.storageState();
  const ctx = await b.browser.newContext({ viewport:{width:1600,height:1000}, deviceScaleFactor:2, ignoreHTTPSErrors:true, storageState: state, timezoneId: tz });
  const page = await ctx.newPage(); page.setDefaultTimeout(45000);
  await b.ctx.close();
  return { browser: b.browser, ctx, page, templateSlug: b.templateSlug, nFePerms: b.nFePerms };
}
export async function ver(page){ return page.evaluate(()=>document.querySelector('meta[name=app-version]')?.content); }
