"""fig.py — 10 Dec 2026: Jira HTML for full-width inline pictures (format guide getContentFormatGuide/editJiraIssue): one banner line + one figure per picture.
Usage: python3 fig.py COLLECTION id:file:width:height:"banner" …  (prints HTML)."""
import sys
c = sys.argv[1]; out = []
for a in sys.argv[2:]:
    i, f, w, h, t = a.split(':', 4)
    out.append(f'<p><strong>{t}</strong></p><figure data-type="media-single" data-layout="full-width" data-width="100" data-width-type="percentage"><div data-type="media" data-media-type="file" data-id="{i}" data-collection="{c}" data-alt="{f}" data-width="{w}" data-height="{h}"></div></figure>')
print(''.join(out))
