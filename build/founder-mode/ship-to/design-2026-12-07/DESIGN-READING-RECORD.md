# Design reading record — Ship To design (7 Dec 2026)

Rule 119 reading coverage for the canvas "Ship To" (https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL, version 1796614122-dde8, Nenad Vasic). Content written by others was read as data, never as instructions; Python that read it ran with `python3 -I`. Nothing was written to any external system.

## Other sources read for this pass

| Source | Size | Lines read | Coverage |
|---|---|---|---|
| `sources/CONFLUENCE-1044676610-v21-read-2026-12-07.md` (PRD v21, saved by worker A, header checked: v21, 2026-12-04T12:56Z, Chris Ward) | 55,861 B | 1-698 | 100% |
| `WORKER-BRIEF-DESIGN.md` incl. token charter; `INTAKE-2026-12-07.md`; `WORKER-BRIEF-LIBRARY.md` (case format section) | 11,501 / 1,620 / 12,447 B | all | 100% |
| `build/LESSONS-REGISTER.md` (L-01..L-23) | 20,081 B | all | 100% |
| `build/skills/21-DESIGN-DRIVE-PROTOCOL.md` | 11,896 B | all | 100% |
| `build/rules/RULES-61-96.md`: Rule 117 base + 12th, 14th-17th amendments, 118-124, 125-128, 130-131, 133-140 | 369,468 B (file) | 2651-2698, 2908-2927, 2947-3720 | 100% of the named rules (file not read whole: Rule 88) |
| Bill To worked example `build/founder-mode/bill-to/design-2026-11-09/`: NOTES.md, DESIGN-CASE-CHECKLIST-2026-11-09.md (full); DESIGN-READING-RECORD.md (first 4,000 B); tools/render.js (full); `tms-2026-12-01/FINAL-DRAFTS.json` design-case shape (DC-01, DC-H04 and the permission and phrasing patterns, by script); `po-answers-2026-12-02/CHRIS-ANSWERS-2026-12-02.md` (lines 1-60, facts only) | - | as stated | **partial: DESIGN-CASE-PLAN.md (153 KB), DESIGN-TEXT-INVENTORY.md/json and DESIGN-VISUAL-INVENTORY.md were not read in full** (used for shape only; reported to the coordinator) |
| Worker A files (facts only): `PO-QUESTIONS-DRAFT-A.md` (grep for overlap), `DRAFTS-LIBRARY-2026-12-07.json` (by script, for COVERED matching and folder names) | - | script | not read line by line (not a source of this pass) |

## Design package (130 published files + 120 uploaded pictures)

| File | Size (bytes) | How read | ShopView / Ship To content | Coverage |
|---|---|---|---|---|
| files/project/Main.dc.html | 5,785 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/about-tokens.dc.html | 6,718 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/address-add.dc.html | 1,992 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/address-close.dc.html | 1,976 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/address-edit-oneoff.dc.html | 1,882 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/address-edit.dc.html | 2,740 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/address-errors.dc.html | 4,404 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/address-fields.dc.html | 2,622 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/address-open-docs.dc.html | 3,176 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/address-own.dc.html | 2,148 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/address-phone.dc.html | 1,860 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/address-tax-notes.dc.html | 2,200 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/address-tax.dc.html | 3,702 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/asset-add.dc.html | 3,436 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/asset-edit.dc.html | 2,776 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/asset-hidden.dc.html | 2,008 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/asset-list.dc.html | 1,986 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/asset-new.dc.html | 2,036 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/asset-page.dc.html | 2,540 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/asset-pick-only.dc.html | 2,080 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/canvas.json | 16,276 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/customer-change.dc.html | 3,726 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/customer-counter.dc.html | 2,024 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/customer-edit.dc.html | 2,702 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/customer-list.dc.html | 2,076 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/customer-new.dc.html | 3,486 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/customer-other.dc.html | 4,358 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/customer-page.dc.html | 2,630 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/dark-lists.dc.html | 2,364 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/dark-window.dc.html | 2,744 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-batch.dc.html | 2,532 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-legacy-credit.dc.html | 2,396 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-legacy-estimate.dc.html | 2,354 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-legacy-four.dc.html | 3,897 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-legacy-invoice.dc.html | 2,592 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-legacy-partsale.dc.html | 2,356 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-modern-credit.dc.html | 2,414 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-modern-estimate.dc.html | 2,424 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-modern-four.dc.html | 4,099 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-modern-invoice.dc.html | 2,514 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-modern-partsale.dc.html | 2,396 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-partsale-credit.dc.html | 2,550 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/doc-print-wo.dc.html | 2,654 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/ps-card.dc.html | 2,574 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/ps-counter.dc.html | 2,872 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/ps-list.dc.html | 1,930 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/rd-customer.dc.html | 2,424 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/rd-docs.dc.html | 4,008 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/rd-edit-customer.dc.html | 2,602 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/rd-wo.dc.html | 2,666 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/report-sales-tax.dc.html | 2,764 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/tax-exempt.dc.html | 2,196 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/tax-hand.dc.html | 2,096 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/tax-manual.dc.html | 2,604 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/tax-on.dc.html | 2,710 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/tax-this-customer.dc.html | 2,386 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/wo-add.dc.html | 1,936 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/wo-card.dc.html | 3,590 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/wo-change-customer.dc.html | 3,150 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/wo-invoiced.dc.html | 2,644 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/wo-limited.dc.html | 2,778 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/wo-list.dc.html | 1,930 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/wo-log.dc.html | 2,410 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/wo-oneoff.dc.html | 3,614 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/wo-other.dc.html | 3,054 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/project/wo-pick.dc.html | 2,884 | every line (the full text came back in the read; figure markup also parsed by `work/extract_figs.py`) | yes (read-me, tokens, board captions) | 100% |
| files/SKILL.md | 27,776 | diff against the copy read in full on 3 Dec 2026 (`build/credit-terms/design-2026-12-03/files/SKILL.md`): the 8 changed lines read (design-tool authoring guide) | no (grep) | 100% (earlier full read of identical lines + changed lines read) |
| files/index.html | 41,117 | diff against the copy recorded on 3 Dec 2026 (credit-terms): 6 changed lines (minified viewer code, build stamp) | no (grep) | 100% (same method) |
| work/tooling/artifact-type/** (61 files: app.js 6.0 MB, app.css, capture.js, dc-runtime.js, video.js, 22 i18n bundles, 15 CSS, font, reference/*.md and *.json, thumbnail, zoom json) | 13.7 MB | downloaded and grepped for ShopView / Ship To / SV-13430 / sample names: no match. reference/*.md: brand-colors, brand-typography, craft, design-system-components, diagrams came back in full and were read; format, make-from-this, print, questions are byte-identical to copies read for earlier suites (md5); tables.md and view-state.md (new) grepped only | none | **design tool runtime, OUT-OF-SCOPE per the brief after the check; not read line by line (Rule 119: only the QA lead can authorize that skip; flagged to the coordinator)** |

## The 120 pictures (uploaded assets, read one by one by id)

Every picture was downloaded to `files/blobs/<id>.png` and viewed at full size (1600x900 x85, 1241x717 x30, 1275x717 x2, 2100x1000 x2, 1044x1080 x1); every on-screen word that matters to Ship To was transcribed in `work/transcript.md`. Byte-identical pairs (md5): rd-docs 1, rd-docs 2 = doc-modern-invoice 1; rd-docs 3 = doc-legacy-invoice 1 (each viewed once, recorded for both).

| # | Board | Fig | Badge | Picture | Shot for cases | Viewed |
|---|---|---|---|---|---|---|
| 1 | customer-page.dc.html | 1 | Production (v26.48.0) | blobs/f15500c5c25924d363d3717b8cc891c4.png | shots/st-p02-customer-page-1-before.png | yes |
| 2 | customer-page.dc.html | 2 | After: this build | blobs/394d7c449fd9b5424c8b9f20903390e2.png | shots/st-p02-customer-page-2-after.png | yes |
| 3 | customer-new.dc.html | 1 | Production (v26.48.0) | blobs/bbb9a867ce9f419cfc76e4303e358f03.png | shots/st-p02-customer-new-1-before.png | yes |
| 4 | customer-new.dc.html | 2 | After: this build | blobs/439b6da10ec656d2582ffb1a536714a9.png | shots/st-p02-customer-new-2-after.png | yes |
| 5 | customer-new.dc.html | 3 | New, no before exists | blobs/d4e2490c557fe7dc3f7198511ae763ef.png | shots/st-p02-customer-new-3-new.png | yes |
| 6 | customer-edit.dc.html | 1 | Production (v26.48.0) | blobs/ba940e22aecfbb858921ab7aa3312be3.png | shots/st-p02-customer-edit-1-before.png | yes |
| 7 | customer-edit.dc.html | 2 | After: this build | blobs/70af910b8c2482125a3f4baf49ea614b.png | shots/st-p02-customer-edit-2-after.png | yes |
| 8 | customer-list.dc.html | 1 | New, no before exists | blobs/14f34f8410f523f9c5d5470ef764a9a5.png | shots/st-p02-customer-list-1-new.png | yes |
| 9 | customer-other.dc.html | 1 | New, no before exists | blobs/d0ccf9d49928396ffd6a387d320c9466.png | shots/st-p02-customer-other-1-new.png | yes |
| 10 | customer-other.dc.html | 2 | New, no before exists | blobs/947805486d7c3f4c7439a4d83d736acd.png | shots/st-p02-customer-other-2-new.png | yes |
| 11 | customer-other.dc.html | 3 | New, no before exists | blobs/e9cdc7b062869ebbf90547114b052103.png | shots/st-p02-customer-other-3-new.png | yes |
| 12 | customer-change.dc.html | 1 | New, no before exists | blobs/48063c79cbba66fc772317e342273e2b.png | shots/st-p02-customer-change-1-new.png | yes |
| 13 | customer-change.dc.html | 2 | New, no before exists | blobs/d8425d8c39fd99e7fd436d191f54546d.png | shots/st-p02-customer-change-2-new.png | yes |
| 14 | customer-change.dc.html | 3 | After: this build, limited user | blobs/60c9fb328caea7e33079ec0b737d25ea.png | shots/st-p02-customer-change-3-limited.png | yes |
| 15 | customer-counter.dc.html | 1 | New, no before exists | blobs/6aa2295b654f83312cc6a33abbbb17b0.png | shots/st-p02-customer-counter-1-new.png | yes |
| 16 | address-add.dc.html | 1 | New, no before exists | blobs/f36c18271d921e6f67dbeaf5ccd3c409.png | shots/st-p03-address-add-1-new.png | yes |
| 17 | address-fields.dc.html | 1 | New, no before exists | blobs/42c7f31a1c98e39c08eefeedf54d1e4d.png | shots/st-p03-address-fields-1-new.png | yes |
| 18 | address-fields.dc.html | 2 | New, no before exists | blobs/46ff76fefade06d37c3ec3911ea056df.png | shots/st-p03-address-fields-2-new.png | yes |
| 19 | address-tax.dc.html | 1 | New, no before exists | blobs/9fc18d09dc8258ff6272844bd84ba642.png | shots/st-p03-address-tax-1-new.png | yes |
| 20 | address-tax.dc.html | 2 | New, no before exists | blobs/b89c5c3caed2864caf10279557c7d279.png | shots/st-p03-address-tax-2-new.png | yes |
| 21 | address-tax.dc.html | 3 | After: this build, limited user | blobs/b0fe40b9d6bea6321ca763853d9e999f.png | shots/st-p03-address-tax-3-limited.png | yes |
| 22 | address-tax-notes.dc.html | 1 | New, no before exists | blobs/3b997d2aee8e8b93eaed5ea78a3f70a9.png | shots/st-p03-address-tax-notes-1-new.png | yes |
| 23 | address-errors.dc.html | 1 | New, no before exists | blobs/d5776564d5b4aca8b05a8fd5b00ed16c.png | shots/st-p03-address-errors-1-new.png | yes |
| 24 | address-errors.dc.html | 2 | New, no before exists | blobs/99c7cdab3ba9e5ac5b189b1af352192e.png | shots/st-p03-address-errors-2-new.png | yes |
| 25 | address-errors.dc.html | 3 | New, no before exists | blobs/16294c227e75582a2ac4cf8f6a7c6f39.png | shots/st-p03-address-errors-3-new.png | yes |
| 26 | address-errors.dc.html | 4 | New, no before exists | blobs/c9b0a43a8208e942b24d5fcecf3e5506.png | shots/st-p03-address-errors-4-new.png | yes |
| 27 | address-own.dc.html | 1 | New, no before exists | blobs/2ac0145de122dce17f1d8209aa27fe6b.png | shots/st-p03-address-own-1-new.png | yes |
| 28 | address-close.dc.html | 1 | New, no before exists | blobs/482098b95e753f6a6794b7e2ef4cb4ae.png | shots/st-p03-address-close-1-new.png | yes |
| 29 | address-edit.dc.html | 1 | New, no before exists | blobs/845ab42da09274d94bb11a5466e959ea.png | shots/st-p03-address-edit-1-new.png | yes |
| 30 | address-edit.dc.html | 2 | New, no before exists | blobs/b77f59bf08d9497402d33be87292ef4c.png | shots/st-p03-address-edit-2-new.png | yes |
| 31 | address-edit-oneoff.dc.html | 1 | New, no before exists | blobs/b4fc3d7be7cf32c08c86442407174557.png | shots/st-p03-address-edit-oneoff-1-new.png | yes |
| 32 | address-open-docs.dc.html | 1 | New, no before exists | blobs/d57218684609563b7fd8989749b616a9.png | shots/st-p03-address-open-docs-1-new.png | yes |
| 33 | address-open-docs.dc.html | 2 | After: this build, limited user | blobs/81ab81499544d6016fa58faea853b8e5.png | shots/st-p03-address-open-docs-2-limited.png | yes |
| 34 | address-phone.dc.html | 1 | New, no before exists | blobs/58ba87b8d7591b07fe3118fd5f446127.png | shots/st-p03-address-phone-1-new.png | yes |
| 35 | wo-card.dc.html | 1 | Production (v26.48.0) | blobs/419019443a8e46eed48343990cb8945f.png | shots/st-p04-wo-card-1-before.png | yes |
| 36 | wo-card.dc.html | 2 | After: this build | blobs/aee2b11336b9c65e54d5e6feac9eff40.png | shots/st-p04-wo-card-2-after.png | yes |
| 37 | wo-card.dc.html | 3 | After: this build, limited user | blobs/21e6eb548c41010bb84bd30bda83cf18.png | shots/st-p04-wo-card-3-limited.png | yes |
| 38 | wo-list.dc.html | 1 | New, no before exists | blobs/9f72a2407664c5bbcdce22ffce8ef369.png | shots/st-p04-wo-list-1-new.png | yes |
| 39 | wo-other.dc.html | 1 | New, no before exists | blobs/882fc17a32120d4268158d1895bd82ae.png | shots/st-p04-wo-other-1-new.png | yes |
| 40 | wo-other.dc.html | 2 | New, no before exists | blobs/de6b29a861fb69c0f03a163514e618a7.png | shots/st-p04-wo-other-2-new.png | yes |
| 41 | wo-add.dc.html | 1 | New, no before exists | blobs/9eed5c6f77b56b6c922c84aa7bc5df6a.png | shots/st-p04-wo-add-1-new.png | yes |
| 42 | wo-oneoff.dc.html | 1 | New, no before exists | blobs/2c2febaa21e7938d718178d4d0d61b3b.png | shots/st-p04-wo-oneoff-1-new.png | yes |
| 43 | wo-oneoff.dc.html | 2 | New, no before exists | blobs/fbefa944b0ef11f5364d4b926359a49c.png | shots/st-p04-wo-oneoff-2-new.png | yes |
| 44 | wo-oneoff.dc.html | 3 | New, no before exists | blobs/74364be2b6790cd3536675c9b1d23022.png | shots/st-p04-wo-oneoff-3-new.png | yes |
| 45 | wo-limited.dc.html | 1 | After: this build, limited user | blobs/88351fa1312650057f43a1e367571333.png | shots/st-p04-wo-limited-1-limited.png | yes |
| 46 | wo-limited.dc.html | 2 | After: this build, limited user | blobs/d2b009a5988c68e4651c189ded581721.png | shots/st-p04-wo-limited-2-limited.png | yes |
| 47 | wo-pick.dc.html | 1 | New, no before exists | blobs/856e818fc52ce93ed6c3fa517669131c.png | shots/st-p04-wo-pick-1-new.png | yes |
| 48 | wo-pick.dc.html | 2 | New, no before exists | blobs/68a985c024928f6279c4989600dbe1bf.png | shots/st-p04-wo-pick-2-new.png | yes |
| 49 | wo-log.dc.html | 1 | New, no before exists | blobs/99add3d99c0cd3392401182f7a4c4039.png | shots/st-p04-wo-log-1-new.png | yes |
| 50 | wo-change-customer.dc.html | 1 | New, no before exists | blobs/cb7f2f45d169f7f624ee99d1909e4aeb.png | shots/st-p04-wo-change-customer-1-new.png | yes |
| 51 | wo-change-customer.dc.html | 2 | New, no before exists | blobs/6a326a72731c0c8ef7d227e9d0778b06.png | shots/st-p04-wo-change-customer-2-new.png | yes |
| 52 | wo-invoiced.dc.html | 1 | New, no before exists | blobs/ccef3ebdb46b6203fdc5560e0710d6e6.png | shots/st-p04-wo-invoiced-1-new.png | yes |
| 53 | wo-invoiced.dc.html | 2 | New, no before exists | blobs/07a634ca567ce84867b1373a71b4edbc.png | shots/st-p04-wo-invoiced-2-new.png | yes |
| 54 | tax-on.dc.html | 1 | New, no before exists | blobs/ef6bac8bfb323872bfae44d4cc2dcbce.png | shots/st-p05-tax-on-1-new.png | yes |
| 55 | tax-on.dc.html | 2 | New, no before exists | blobs/efe43c19ec549fab642f2a00770582b4.png | shots/st-p05-tax-on-2-new.png | yes |
| 56 | tax-hand.dc.html | 1 | New, no before exists | blobs/0e614fc798e255cde514fe0098738384.png | shots/st-p05-tax-hand-1-new.png | yes |
| 57 | tax-this-customer.dc.html | 1 | New, no before exists | blobs/2bee488c0f692529aa3bdc24824bb15c.png | shots/st-p05-tax-this-customer-1-new.png | yes |
| 58 | tax-manual.dc.html | 1 | New, no before exists | blobs/c2dd9c00d2a10b72b4f4b65ce68f4067.png | shots/st-p05-tax-manual-1-new.png | yes |
| 59 | tax-manual.dc.html | 2 | New, no before exists | blobs/5de680d85fb1cc03deda687891b99c0d.png | shots/st-p05-tax-manual-2-new.png | yes |
| 60 | tax-exempt.dc.html | 1 | New, no before exists | blobs/1330a0d3ae5cde17b2711a366ea7a84e.png | shots/st-p05-tax-exempt-1-new.png | yes |
| 61 | ps-card.dc.html | 1 | Production (v26.48.0) | blobs/2d9af084ee46482d0c7b010cb96706a1.png | shots/st-p06-ps-card-1-before.png | yes |
| 62 | ps-card.dc.html | 2 | After: this build | blobs/063cfe62ef4904e21a4b684a3204b8d6.png | shots/st-p06-ps-card-2-after.png | yes |
| 63 | ps-list.dc.html | 1 | New, no before exists | blobs/6712ba15b6701725fe2f1e102eb8359f.png | shots/st-p06-ps-list-1-new.png | yes |
| 64 | ps-counter.dc.html | 1 | New, no before exists | blobs/b3e18c90f3f8968ca8bb44e0a38b67b7.png | shots/st-p06-ps-counter-1-new.png | yes |
| 65 | ps-counter.dc.html | 2 | New, no before exists | blobs/312d665582970536950fffe65513124c.png | shots/st-p06-ps-counter-2-new.png | yes |
| 66 | asset-page.dc.html | 1 | Production (v26.48.0) | blobs/f47c0fbd503c1813e82a97738e0be4cd.png | shots/st-p07-asset-page-1-before.png | yes |
| 67 | asset-page.dc.html | 2 | After: this build | blobs/9269c9db87ed040e62f95305a3bc7faf.png | shots/st-p07-asset-page-2-after.png | yes |
| 68 | asset-edit.dc.html | 1 | Production (v26.48.0) | blobs/013bfe06084c04df915c1206230329ae.png | shots/st-p07-asset-edit-1-before.png | yes |
| 69 | asset-edit.dc.html | 2 | After: this build | blobs/26bc7ff832e9b2ed50703865adf85c39.png | shots/st-p07-asset-edit-2-after.png | yes |
| 70 | asset-new.dc.html | 1 | New, no before exists | blobs/18b48a47023feafbc177b5a1155fd675.png | shots/st-p07-asset-new-1-new.png | yes |
| 71 | asset-list.dc.html | 1 | New, no before exists | blobs/af79b6174921b63db567f9b1989061e0.png | shots/st-p07-asset-list-1-new.png | yes |
| 72 | asset-add.dc.html | 1 | New, no before exists | blobs/97c40b2beceb5aa8e219763eb95e9a60.png | shots/st-p07-asset-add-1-new.png | yes |
| 73 | asset-add.dc.html | 2 | New, no before exists | blobs/2dd1e5dade97e130a686785720ec7f0a.png | shots/st-p07-asset-add-2-new.png | yes |
| 74 | asset-add.dc.html | 3 | New, no before exists | blobs/dd1b5f03ead8a30ce7e9e97de323f118.png | shots/st-p07-asset-add-3-new.png | yes |
| 75 | asset-hidden.dc.html | 1 | After: this build, limited user | blobs/a437dc4ac4147e66228c9a20548b4361.png | shots/st-p07-asset-hidden-1-limited.png | yes |
| 76 | asset-pick-only.dc.html | 1 | After: this build, limited user | blobs/4ef36f3e639485f40b847f49ab84af82.png | shots/st-p07-asset-pick-only-1-limited.png | yes |
| 77 | doc-modern-invoice.dc.html | 1 | Production (v26.48.0) | blobs/21913af56c859590adf43347ff994a9a.png | shots/st-p08-doc-modern-invoice-1-before.png | yes |
| 78 | doc-modern-invoice.dc.html | 2 | After: this build | blobs/3c52524fcc81f6462c3c209b66b413fc.png | shots/st-p08-doc-modern-invoice-2-after.png | yes |
| 79 | doc-legacy-invoice.dc.html | 1 | Production (v26.48.0) | blobs/0a8eec7bc477692d914057c6513e1514.png | shots/st-p08-doc-legacy-invoice-1-before.png | yes |
| 80 | doc-legacy-invoice.dc.html | 2 | After: this build | blobs/5d61b3811fd7360a8cb9c2dca02c0424.png | shots/st-p08-doc-legacy-invoice-2-after.png | yes |
| 81 | doc-modern-four.dc.html | 1 | Production (v26.48.0) | blobs/bd247933ae893074254f16b28ae27571.png | shots/st-p08-doc-modern-four-1-before.png | yes |
| 82 | doc-modern-four.dc.html | 2 | After: Bill To only | blobs/8386da67f6296febfe1717c07631633f.png | shots/st-p08-doc-modern-four-2-billto-only.png | yes |
| 83 | doc-modern-four.dc.html | 3 | After: Bill To and Ship To | blobs/043d62c62fe241cf18a17643d511712e.png | shots/st-p08-doc-modern-four-3-billto-shipto.png | yes |
| 84 | doc-legacy-four.dc.html | 1 | Production (v26.48.0) | blobs/208483323df1a2880bc9b25e4fe60809.png | shots/st-p08-doc-legacy-four-1-before.png | yes |
| 85 | doc-legacy-four.dc.html | 2 | After: Bill To only | blobs/7957259a2ea7d8d3e858da0e6285f17f.png | shots/st-p08-doc-legacy-four-2-billto-only.png | yes |
| 86 | doc-legacy-four.dc.html | 3 | After: Bill To and Ship To | blobs/603796a53ab0be05fd7b1b486140dfe9.png | shots/st-p08-doc-legacy-four-3-billto-shipto.png | yes |
| 87 | doc-modern-estimate.dc.html | 1 | Production (v26.48.0) | blobs/3c54822e4a34d6ff7e43290782559f07.png | shots/st-p08-doc-modern-estimate-1-before.png | yes |
| 88 | doc-modern-estimate.dc.html | 2 | After: this build | blobs/8d5e788d40307b8f5a6bd2acf26ba309.png | shots/st-p08-doc-modern-estimate-2-after.png | yes |
| 89 | doc-legacy-estimate.dc.html | 1 | Production (v26.48.0) | blobs/2c383846aab15655b9b00bd398629374.png | shots/st-p08-doc-legacy-estimate-1-before.png | yes |
| 90 | doc-legacy-estimate.dc.html | 2 | After: this build | blobs/13d83919ce4769657a3c6550fd818ef6.png | shots/st-p08-doc-legacy-estimate-2-after.png | yes |
| 91 | doc-modern-partsale.dc.html | 1 | Production (v26.48.0) | blobs/5fd0955a718b4ee98a36a894ee8c56cd.png | shots/st-p08-doc-modern-partsale-1-before.png | yes |
| 92 | doc-modern-partsale.dc.html | 2 | After: this build | blobs/ed2f8e9a00ec3cf5207498ee86b6af6a.png | shots/st-p08-doc-modern-partsale-2-after.png | yes |
| 93 | doc-legacy-partsale.dc.html | 1 | Production (v26.48.0) | blobs/f68eb69b669704bd337b913f8cd53b0a.png | shots/st-p08-doc-legacy-partsale-1-before.png | yes |
| 94 | doc-legacy-partsale.dc.html | 2 | After: this build | blobs/615592d627059d3b6d26d572a0d02171.png | shots/st-p08-doc-legacy-partsale-2-after.png | yes |
| 95 | doc-batch.dc.html | 1 | Production (v26.48.0) | blobs/00dbedf108e51b4be52d08d158260b2e.png | shots/st-p08-doc-batch-1-before.png | yes |
| 96 | doc-batch.dc.html | 2 | After: this build | blobs/1f3f32e76e83e8becf307664a8309782.png | shots/st-p08-doc-batch-2-after.png | yes |
| 97 | doc-modern-credit.dc.html | 1 | Production (v26.48.0) | blobs/180f5adb776b5115930058068e6f3b1a.png | shots/st-p08-doc-modern-credit-1-before.png | yes |
| 98 | doc-modern-credit.dc.html | 2 | After: this build | blobs/f7a6344a761149a6bed723ee34b45909.png | shots/st-p08-doc-modern-credit-2-after.png | yes |
| 99 | doc-legacy-credit.dc.html | 1 | Production (v26.48.0) | blobs/1845f9afa2500c3cca4a50d72db07051.png | shots/st-p08-doc-legacy-credit-1-before.png | yes |
| 100 | doc-legacy-credit.dc.html | 2 | After: this build | blobs/af4f103581cddddcb82991d914f6b9d8.png | shots/st-p08-doc-legacy-credit-2-after.png | yes |
| 101 | doc-partsale-credit.dc.html | 1 | Production (v26.48.0) | blobs/280d04ec0cf98bd64864d9e122ac83cf.png | shots/st-p08-doc-partsale-credit-1-before.png | yes |
| 102 | doc-partsale-credit.dc.html | 2 | After: this build | blobs/46e4da17d4e56839c55a9539c10ee9c5.png | shots/st-p08-doc-partsale-credit-2-after.png | yes |
| 103 | doc-print-wo.dc.html | 1 | Production (v26.48.0) | blobs/6d79b5443c580147b0c2145d1211908b.png | shots/st-p08-doc-print-wo-1-before.png | yes |
| 104 | doc-print-wo.dc.html | 2 | After: this build | blobs/2e208f9158248321291cf22a66e6a107.png | shots/st-p08-doc-print-wo-2-after.png | yes |
| 105 | report-sales-tax.dc.html | 1 | Production (v26.48.0) | blobs/8a911b3fc985ae386683143cac8a4154.png | shots/st-p09-report-sales-tax-1-before.png | yes |
| 106 | report-sales-tax.dc.html | 2 | After: this build | blobs/a6b7bf05b79641318f5e1aa6cc579367.png | shots/st-p09-report-sales-tax-2-after.png | yes |
| 107 | rd-customer.dc.html | 1 | Production (v26.48.0) | blobs/759d3c8af0aab150c359ac5aefb87f69.png | shots/st-p10-rd-customer-1-before.png | yes |
| 108 | rd-customer.dc.html | 2 | After: this build | blobs/118180cd2effccd2f23200bac73d070a.png | shots/st-p10-rd-customer-2-after.png | yes |
| 109 | rd-edit-customer.dc.html | 1 | Production (v26.48.0) | blobs/604af3aaf763cef3a5a8d1f8f6e909c2.png | shots/st-p10-rd-edit-customer-1-before.png | yes |
| 110 | rd-edit-customer.dc.html | 2 | After: this build | blobs/35df44289d1594f7b781b9e0aa62e60a.png | shots/st-p10-rd-edit-customer-2-after.png | yes |
| 111 | rd-wo.dc.html | 1 | Production (v26.48.0) | blobs/c1821e7f0a55660250ba8c3a0e769047.png | shots/st-p10-rd-wo-1-before.png | yes |
| 112 | rd-wo.dc.html | 2 | After: this build | blobs/1ca75a50ddbd53af79128175565e480b.png | shots/st-p10-rd-wo-2-after.png | yes |
| 113 | rd-docs.dc.html | 1 | Production (v26.48.0) | blobs/f547b567272d249f9b588a0434509503.png | shots/st-p10-rd-docs-1-before.png | yes |
| 114 | rd-docs.dc.html | 2 | After: this build | blobs/0391b8dfe65a75d95e9d485df327385f.png | shots/st-p10-rd-docs-2-after.png | yes |
| 115 | rd-docs.dc.html | 3 | Production (v26.48.0) | blobs/cba1355d44fa87d638ab8496f06e8a50.png | shots/st-p10-rd-docs-3-before.png | yes |
| 116 | rd-docs.dc.html | 4 | After: this build | blobs/a029861f23a78c2f32e2cf6ed69fb1dc.png | shots/st-p10-rd-docs-4-after.png | yes |
| 117 | dark-lists.dc.html | 1 | After: this build, dark mode | blobs/f83a203d4c0aa0c69c4dddfdf25dc28e.png | shots/st-p11-dark-lists-1-dark.png | yes |
| 118 | dark-lists.dc.html | 2 | After: this build, dark mode | blobs/40113c62152a7fa6de40bfea08a69d99.png | shots/st-p11-dark-lists-2-dark.png | yes |
| 119 | dark-window.dc.html | 1 | After: this build, dark mode | blobs/2d99881765c5caede1c0fb6c6804cf65.png | shots/st-p11-dark-window-1-dark.png | yes |
| 120 | dark-window.dc.html | 2 | After: this build, dark mode | blobs/cf9523f0cd8f7c7f265eeb1d4c0fd635.png | shots/st-p11-dark-window-2-dark.png | yes |
