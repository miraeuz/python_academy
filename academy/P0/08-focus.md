# P0-08 — visible quiz and sample focus

Typed-answer focus uses an opaque 3 px --lapis outline. Sample summaries replace the undefined --accent reference with --lapis. Neither existing variable values nor answer handling changed. See the pre-change color inventory.

Check: Tab to an input/output answer and a code problem’s sample summary at 360/1280 px, 50/100/175% zoom, light/dark. The ring must be visible. Toggle the summary with Space/Enter; answer text and spaces remain untouched.

Validation: build passed; 49 browser assertions passed, including visible answer focus, >=3:1 ring-to-answer-surface contrast, and nontransparent sample-summary outlines across 12 configurations.
