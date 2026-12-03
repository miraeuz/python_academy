# Changelog — six audited fixes

Python Academy 2.55.0 · Mirae Academy · 2026-11-29

The application version and dependency lockfile are unchanged. Nine prior P0 fixes remain included.

## 1. Draft flush before reload

Revert: `CRITICAL-FIXES/revert-patches/revert-01.patch`

- `academy/src/components/ExCode.svelte`
- `academy/src/lib/store.svelte.ts`
- `academy/tests/critical-ui.cjs`

## 2. Python startup deadline and retry

Revert: `CRITICAL-FIXES/revert-patches/revert-02.patch`

- `academy/src/components/Output.svelte`
- `academy/src/lib/python.svelte.ts`
- `academy/tests/runtime-startup.mjs`
- `academy/tests/runtime-ui.cjs`

## 3. Classroom activation limits

Revert: `CRITICAL-FIXES/revert-patches/revert-03.patch`

- `academy/license-server/README.md`
- `academy/license-server/classroom.test.mjs`
- `academy/license-server/service.mjs`
- `academy/src/lib/license.ts`

## 4. Privacy and installer notices

Revert: `CRITICAL-FIXES/revert-patches/revert-04.patch`

- `PRIVACY.md`
- `academy/PRIVACY.md`
- `academy/public/notices/MiraeUzbekMono-LICENSE.txt`
- `academy/public/notices/OFL-jetbrainsmono.txt`
- `academy/public/notices/OFL-onest.txt`
- `academy/public/notices/OFL-unbounded.txt`
- `academy/public/notices/PRIVACY.md`
- `academy/resources/installer-terms.txt`

## 5. Safe Django HTML examples

Revert: `CRITICAL-FIXES/revert-patches/revert-05.patch`

- `academy/content/s13_django.py`
- `academy/scripts/test-django-escaping.py`
- `academy/src/data/course.json`

## 6. Search focus and accessible reflow

Revert: `CRITICAL-FIXES/revert-patches/revert-06.patch`

- `academy/src/components/BookReader.svelte`
- `academy/src/components/Library.svelte`
- `academy/src/components/Progress.svelte`
- `academy/src/components/SearchPalette.svelte`
- `academy/tests/focus-layout-ui.cjs`

## Delivery records

- `academy/tests/p0-regression-ui.cjs`: portable copy of the existing P0 audit assertions (browser/path adapter only).
- `CRITICAL-FIXES/README.md`: change summary, per-fix manual checks, remaining limits.
- `CRITICAL-FIXES/TESTING.md`: reproducible commands and test results.
- `CRITICAL-FIXES/CHANGELOG.md`: this complete changed-file list.
- `CRITICAL-FIXES/revert-patches/revert-01.patch` … `revert-06.patch`: independent reverse patches.
- `CRITICAL-FIXES/verification/`: logs, commit map, compatibility hashes, rollback proof and QA harness.

These delivery records are additive documentation; reverting a fix does not remove its historical report.
