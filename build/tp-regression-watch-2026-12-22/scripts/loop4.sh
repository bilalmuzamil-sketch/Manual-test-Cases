#!/bin/bash
export NODE_USE_ENV_PROXY=1 NODE_EXTRA_CA_CERTS=/root/.ccr/ca-bundle.crt
for e in stg prod; do ENV=$e SUF=-techv4 timeout 300 node it4.mjs > /tmp/v4-4tech-$e.log 2>&1; done
for e in stg prod; do ORG=$([ $e = prod ] && echo 72b2cc90-6964-4429-a207-76e55f946936 || echo d55bc308-e61a-438d-b5f1-c7a73c89d49f) ENV=$e timeout 60 node mkrole.mjs create 2>&1 | grep create; done
for e in stg prod; do ENV=$e EMAIL=$([ $e = prod ] && echo bilal.muzamil+tptech1222@shopview.com || echo tech@shopview.com) WPID=$([ $e = prod ] && echo b2fa63d5-02c8-46b1-95cf-ab44d96cdbbd) timeout 60 node assign.mjs 2>&1 | grep "^now"; done
for e in stg prod; do ENV=$e SUF=-custom timeout 300 node it4.mjs > /tmp/v4-4c-$e.log 2>&1; ENV=$e timeout 250 node it4d.mjs > /tmp/v4-4d-$e.log 2>&1; done
for e in stg prod; do ENV=$e EMAIL=$([ $e = prod ] && echo bilal.muzamil+tptech1222@shopview.com || echo tech@shopview.com) WPID=$([ $e = prod ] && echo b2fa63d5-02c8-46b1-95cf-ab44d96cdbbd) timeout 60 node assign.mjs restore 2>&1 | grep "^now"; ENV=$e timeout 60 node delroles.mjs 2>&1 | grep delete; done
echo LOOP4 DONE
