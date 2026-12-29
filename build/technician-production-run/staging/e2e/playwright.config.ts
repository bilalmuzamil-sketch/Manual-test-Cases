/** Technician Production on Staging: read-only snapshots of other pages before and after the release, and the after-release tests. Uses the Bill To harness. Start with ../lane.sh. */
export default { testDir: '.', timeout: 1_800_000, expect: { timeout: 15_000 }, workers: 1, retries: 0, fullyParallel: false, use: { screenshot: 'off', trace: 'off' } };
