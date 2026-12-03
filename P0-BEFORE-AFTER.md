# P0 before/after checklist

All nine fixes are present in this ZIP. Use this table for visual review; all wording, scoring and progress behavior outside the stated presentation changes stays as delivered before P0.

| Fix | Before | After | How to check |
|---|---|---|---|
| 01 | Global sidebar selectors reached the Playground output pane. | Sidebar styles use `.academy-sidebar`; workspace uses `.playground-output`. | Kod maydoni: output has no navigation blur/padding; open/close course navigation. |
| 02 | Mascot occupied an ineffective standalone hero row; narrow Home cards could clip. | Explicit text/image grid, compact stats and shrinkable cards. | Bosh sahifa: mascot beside text at desktop; hidden in constrained content; CTA remains readable. |
| 03 | Copy/reset/sidebar targets became too small at low zoom. | 24 CSS px target floor; lesson Run has a 32 px height floor. | In lessons and a code exercise, click and Tab to copy/run/reset/collapse/reopen. |
| 04 | Faint gutters, comments, placeholders and output hints. | New `--code-muted: #a9b4dd` on the existing dark code surfaces. | Kod maydoni: inactive line numbers and empty output are readable. No background/palette migration. |
| 05 | Practice counts, profile/reset rows and code toolbar could clip at high zoom. | Grouped/wrapping counts, shrinkable form tracks, multiline reset labels and wrapping toolbar. | Practice/Review/Settings/Playground: inspect long names; click reset twice to see both confirmations, then cancel. |
| 06 | Activation promised 20 exercises; quiz button implied Enter alone; Practice said PYTHON LAB. | Quantity-neutral copy, accurate adjacent Ctrl / ⌘ + Enter hint, PYTHON AMALIYOTI. | Inspect first-open activation, Practice overline and quiz check button. |
| 07 | Book card translated upward on hover. | Shadow feedback without movement. | Hover a book near the scrolling edge; its target stays still. |
| 08 | Translucent typed-answer focus and undefined sample-summary `--accent`. | Opaque quiz focus and existing `--lapis` for summaries. | Tab to typed answer and sample summary; toggle the summary with keyboard. |
| 09 | JetBrains Mono lacked U+02BB and fell back to proportional Onest. | Bundled DejaVu Sans Mono 2.37 U+02BB-only fallback, renamed Mirae Uzbek Mono. | Type `oʻzgaruvchi, gʻoya, toʻplam, maʼlumot` and move the caret across each modifier letter. |

## Review matrix

- [ ] Widths: 360, 768, 1280 and 1920 CSS px.
- [ ] Interface zoom: 50%, 100%, 175%; check zoom via the app setting.
- [ ] Light and dark themes; also confirm system mode follows the OS.
- [ ] Normal motion and OS reduced-motion setting, especially Library hover.
- [ ] Long Uzbek words and profile names fit; no clipped controls in the fixed rows.
- [ ] Keyboard focus remains visible on answers, samples and small controls.
- [ ] `oʻzgaruvchi`, `gʻoya`, `toʻplam`, `maʼlumot` render in UI and code; regular/bold; spaces preserved.
- [ ] Typed-output answer spaces stay meaningful; coding-judge trimming behavior stays unchanged.
- [ ] Complete a quiz, reload a draft and revisit it; existing progress remains.

These boxes are for the user's final review on real hardware. They are not a claim that every screen/state has been exhaustively audited. Automated results are separately recorded in P0/verification and P0-README.md.

## Color/font boundary

No previously defined color token was renamed or had its value changed. The undefined `--accent` reference was replaced only at its sample-summary use. `--code-muted` is new. Existing `--lapis` is reused opaquely for focus. `--mono` adds one fallback family; its other families are retained. The full pre-edit usage list is in academy/P0-COLOR-INVENTORY.md.
