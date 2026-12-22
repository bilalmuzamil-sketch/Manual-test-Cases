#!/bin/bash
export NODE_USE_ENV_PROXY=1 NODE_EXTRA_CA_CERTS=/root/.ccr/ca-bundle.crt
for k in $KEYS; do
  if [ "$ENV" = prod ]; then export EMAIL=bilal.muzamil+tptech2@shopview.com TECHCREDS=/tmp/prod/creds.tptech2; R="This year"; else unset EMAIL TECHCREDS; R=""; fi
  ROLE="ZZAUTOTEST TP SBC $k" timeout 60 node assign.mjs 2>&1 | grep "^now"
  case "$k" in B|C|E|F) TAG=role$k timeout 200 node pa.mjs 2>&1 | grep '^{' | cut -c1-900;; esac
  case "$k" in X) WHO=tech TAG=role$k RANGE="$R" timeout 300 node sbc2.mjs 2>&1 | grep '^{' | cut -c1-900;; esac
done
timeout 60 node assign.mjs restore 2>&1 | grep "^now"
