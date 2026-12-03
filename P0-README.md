# Python Academy by Mirae Academy — P0 source export

Exported 2026-11-24. Application version remains 2.55.0; this package adds the nine P0 fixes. Final application commit: cdee101407242123e89bae52fd1b87c9400a6c5c. Baseline: the previously delivered source ZIP, version 55.

All nine fixes are already applied. This is the full source repository, including existing GitHub Actions workflows, course data, books/assets, desktop/mobile source and activation code. Changes in this export are scoped to the Svelte academy interface and its supporting font/docs. No publication or deployment was performed.

- `CHANGELOG-P0.md`: complete changed/added-file list against the original ZIP.
- `P0-BEFORE-AFTER.md`: before/after checklist and how to inspect each fix.
- `P0-UNSURE.md`: unverified items and scope limits.
- `academy/P0-COLOR-INVENTORY.md`: variable/use inventory recorded before color edits.
- `academy/P0/01-sidebar.md` through `09-uzbek-font.md`: individual fix notes.
- `P0/revert-patches/remove-01.patch` through `remove-09.patch`: nine independent removal patches.
- `P0/verification/`: recorded test logs, contrast/font evidence and protected-file hashes.
- `academy/src/assets/fonts/MiraeUzbekMono-Regular.woff`, `MiraeUzbekMono-Bold.woff`, `MiraeUzbekMono-LICENSE.txt`: bundled DejaVu-derived fallback and upstream licence.

## Build

Use the existing repository build instructions and workflows. For the Svelte application, from `academy/`:

```sh
npm ci
npm run check
npm run test:quiz
npm run build
```

The build script copies Pyodide from the installed dependency. Dependencies, generated dist/release output, temporary browser tools and local Git metadata are excluded from this source archive. Existing activation configuration and release-signing requirements still apply; this export does not change them. The inherited repository also contains other project folders; only the academy interface received these P0 changes.

## Remove or restore one fix

Unzip into a folder, open a terminal at the repository root (the directory containing `academy/`), and choose its number. Example for fix 04:

```sh
git apply --check P0/revert-patches/remove-04.patch
git apply --whitespace=nowarn P0/revert-patches/remove-04.patch
```

These patches are already in the removal direction: do NOT add `-R` when removing a fix. To restore that fix after removing it:

```sh
git apply --reverse --check P0/revert-patches/remove-04.patch
git apply --reverse --whitespace=nowarn P0/revert-patches/remove-04.patch
```

Every patch was independently applied to the full P0 snapshot, then reversed; each round trip reproduced the exact source. Check first before applying to a locally edited tree or after removing another overlapping fix. Multiple combined removals are not guaranteed conflict-free; do not force a failed patch. Rebuild after a removal. Removing fix 09 also removes both fallback font files and its licence while restoring the previous font stack/credit.

## Recorded verification

- Svelte: 0 errors, 0 warnings.
- Production build passed; existing large-chunk warning remains.
- Quiz bank: 1,406 keys verified and 146 order permutations executed.
- Grading engine: 11,522 assertions plus 3 terminal blank-line regressions passed.
- Six quiz formats: 279 browser assertions passed.
- Final layout integration: 321 assertions passed across 360/768/1280/1920 px, 50/100/175% interface zoom, light/dark; includes long profile names, reset confirmation/cancellation and real empty Python output.
- Uzbek font: 229 assertions, including actual rendered font identification, regular/bold cell advances and exact editor characters/double spaces.
- All 245 protected files match baseline bytes: grading, storage keys, content/IDs, Python harness and activation logic.

Detailed per-fix counts and limits are in the notes and recorded logs. Tests were run in Linux Chromium; this is not a signed native installer or an Android/iOS release build.
