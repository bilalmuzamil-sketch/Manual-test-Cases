# Rebuilds the contact sheets worker C viewed (2x2, each picture at most 720x540, file name under each).
import re, subprocess, os
VF = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
S = VF + 'design-current/project/shots/'
os.makedirs(VF + '_c_montage', exist_ok=True)
order = []
for b in ['DefaultBillTo', 'BillJob', 'Blocked', 'ServiceFor', 'GettingPaid', 'DeletePayer', 'AssetTab']:
    for m in re.findall(r'shots/([^"]+\.png)', open(f'{VF}design-current/project/{b}.dc.html').read()):
        if m not in order: order.append(m)
order += [f for f in sorted(os.listdir(S)) if f not in order]
for gi in range(0, len(order), 4):
    args = ['montage']
    for f in order[gi:gi + 4]: args += ['-label', f, S + f]
    subprocess.run(args + ['-tile', '2x2', '-geometry', '720x540>+4+4', '-pointsize', '14', f'{VF}_c_montage/m{gi // 4:02d}.png'], check=True)
print(len(order), 'pictures')
