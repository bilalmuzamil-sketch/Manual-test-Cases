#!/bin/bash
# typecheck.sh — finds a name that is used but not there (missing import) in the Ship To scripts BEFORE a run starts; 29 Dec 2026: one missing import stopped two tests of the final run. Exit 1 = such a name. Takes about half a minute. --selftest = proves that it finds one.
H=$(cd "$(dirname "$0")" && pwd); B=$H/../../bill-to/e2e; C=$(mktemp /tmp/tsc-XXXX.json); X=; [ "$1" = --selftest ] && { X=$H/zz-selftest.ts; echo 'export const a = notThereAtAll(1);' > $X; }
echo "{\"extends\":\"$B/tsconfig.json\",\"compilerOptions\":{\"typeRoots\":[\"$B/node_modules/@types\"]},\"include\":[\"$H/*.ts\",\"$H/tests/run.spec.ts\"]}" > $C
o=$(cd $B && nice ./node_modules/.bin/tsc -p $C 2>&1); rm -f $C $X; n=$(echo "$o" | grep -E "TS(2304|2552|2305|2724|2300|2451|1[0-9]{3}):"); [ -n "$n" ] && { echo "$n" | cut -c1-220; echo "NOT READY: a name is missing"; exit 1; }; echo "names: right"
