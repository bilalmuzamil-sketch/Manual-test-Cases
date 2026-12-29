#!/usr/bin/env python3
"""standin.py — OFFLINE: invented set-up files (ids, roles, users, four invented people) for the round staging2-dry, so that check_all.py can prove words, set-ups, steps and plan of the Staging repeat without calling any site."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); R = '/tmp/claude-0/tp/final/staging2-dry'; os.makedirs(R, exist_ok=True); s = open(H + '/110-standing.spec.ts').read(); HD, LB = 'Staging Heavy Duty - 9919', 'Staging Lethbridge - 4310'
N = ['TP Main'] + ['TP ' + k for k in re.findall(r"'([SDX]\d)'", s)] + re.findall(r"'((?:TP (?:Location|Two)|Test-SV)[^']+)'", s.split('test(')[0]) + [HD, LB]
r4 = open(H + '/../../e2e/tests/04-roles.spec.ts').read(); roles = ['Admin', 'Technician', 'Office User', 'Service Advisor', 'Time Clock User', 'TP No Money'] + [k for k in re.findall(r"'(TP No [A-Za-z ]+)':", r4)]
json.dump({'loc': {n: f'loc-{i}' for i, n in enumerate(N)}, 'dep': [['Administration', 'd1']], 'role': {k: k for k in roles}}, open(R + '/setup.json', 'w'))
P = dict(big='Pat Miller', a='Pat Miller', b='Second Person', c='Last Month', c2='Invoiced Only', sort='Sort Person', oldline='Open Line'); P['all'] = sorted(set(P.values())); json.dump(P, open(R + '/people.json', 'w'))
U = {n: {'id': 'u-' + n, 'locs': re.findall(r"'([^']+)'", l)} for n, l in re.findall(r"\['(TP [^']+)', '[^']+', \[([^\]]+)\]\]", r4)}; U.update({k + ' User': {'id': 'u-' + k, 'locs': ['TP Main', 'TP S5', 'TP S6']} for k in roles if k.startswith('TP No ')}); U['TP Three Locations'] = {'id': 'u-3', 'locs': ['TP Location-A', 'TP Location-B', 'TP Location-C']}; U['Pat Miller'] = {'id': 'u-b', 'locs': [HD]}; json.dump(U, open(R + '/users.json', 'w'))
print('stand-in:', len(N), 'locations,', len(roles), 'roles,', len(U), 'users')
