# CHANGELOG — P0 export

2026-11-24 · Python Academy by Mirae Academy · application version 2.55.0 unchanged.

Nine isolated presentation fixes; no grading, content, storage or whitespace-policy changes. This list is compared byte-for-byte with the original 395-file ZIP. No original files were deleted.

## Changed existing files

| File | Change |
|---|---|
| `academy/src/App.svelte` | 03 — minimum reopen-button target. |
| `academy/src/app.css` | 01/04/09 — scoped navigation selectors, code-muted token and bundled glyph fallback. |
| `academy/src/components/CodeEditor.svelte` | 04 — muted code comment/gutter/placeholder contrast. |
| `academy/src/components/ExCode.svelte` | 03/08 — reset target and sample-summary focus token. |
| `academy/src/components/ExQuiz.svelte` | 06/08 — shortcut copy and opaque input focus. |
| `academy/src/components/Gate.svelte` | 06 — remove stale fixed exercise quantity. |
| `academy/src/components/Home.svelte` | 02 — compact hero and narrow-card wrapping. |
| `academy/src/components/LessonCode.svelte` | 03 — copy/run target floors. |
| `academy/src/components/Library.svelte` | 07 — remove book hover translation. |
| `academy/src/components/Output.svelte` | 04 — secondary output text contrast. |
| `academy/src/components/Playground.svelte` | 01/04/05 — isolated output class, readable hints, wrapping toolbar. |
| `academy/src/components/PracticeHub.svelte` | 05/06 — wrapped count groups and Uzbek overline. |
| `academy/src/components/Settings.svelte` | 05/09 — shrinkable rows, wrapped reset labels and fallback-font credit. |
| `academy/src/components/Sidebar.svelte` | 01/03 — navigation namespace and collapse-button target. |

## Added files

Fonts include their upstream DejaVu/Bitstream licence. Fix notes, independent removal patches, checklists and recorded verification evidence are included below.

- `CHANGELOG-P0.md`
- `P0-BEFORE-AFTER.md`
- `P0-README.md`
- `P0-UNSURE.md`
- `P0/FILE-SHA256.json`
- `P0/revert-patches/remove-01.patch`
- `P0/revert-patches/remove-02.patch`
- `P0/revert-patches/remove-03.patch`
- `P0/revert-patches/remove-04.patch`
- `P0/revert-patches/remove-05.patch`
- `P0/revert-patches/remove-06.patch`
- `P0/revert-patches/remove-07.patch`
- `P0/revert-patches/remove-08.patch`
- `P0/revert-patches/remove-09.patch`
- `P0/verification/build-09.log`
- `P0/verification/final-integration.log`
- `P0/verification/fix-01.log`
- `P0/verification/fix-02.log`
- `P0/verification/fix-03.log`
- `P0/verification/fix-04-ui.json`
- `P0/verification/fix-04.log`
- `P0/verification/fix-05.log`
- `P0/verification/fix-06.log`
- `P0/verification/fix-07.log`
- `P0/verification/fix-08-ui.json`
- `P0/verification/fix-08.log`
- `P0/verification/fix-09-ui.json`
- `P0/verification/fix-09.log`
- `P0/verification/fix-10-ui.json`
- `P0/verification/protected-baseline.json`
- `P0/verification/quiz-browser.log`
- `P0/verification/quiz-engine.log`
- `P0/verification/revert-checks.json`
- `P0/verification/svelte-check.log`
- `academy/P0-COLOR-INVENTORY.md`
- `academy/P0/01-sidebar.md`
- `academy/P0/02-home.md`
- `academy/P0/03-targets.md`
- `academy/P0/04-code-contrast.md`
- `academy/P0/05-wrapping.md`
- `academy/P0/06-copy.md`
- `academy/P0/07-books.md`
- `academy/P0/08-focus.md`
- `academy/P0/09-uzbek-font.md`
- `academy/src/assets/fonts/MiraeUzbekMono-Bold.woff`
- `academy/src/assets/fonts/MiraeUzbekMono-LICENSE.txt`
- `academy/src/assets/fonts/MiraeUzbekMono-Regular.woff`

Dependency manifests, lockfiles and GitHub Actions workflows are unchanged. Generated build files, node_modules and the local .git database are not shipped.
