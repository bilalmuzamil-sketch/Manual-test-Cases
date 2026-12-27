/** Technician Production (TMS run 90) runner. Reuses the proven Bill To harness (build/bill-to/e2e/fixtures). Start with ./run.sh. */
export default { testDir: './tests', timeout: 1_080_000, expect: { timeout: 15_000 }, workers: 1, retries: 0, fullyParallel: false, use: { screenshot: 'off', trace: 'off' } };
