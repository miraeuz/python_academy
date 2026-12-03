# Verification — 2026-11-29

Environment: Linux, Node 24.22.3, Python 3.12.14, Playwright 1.62.1 with managed
Chromium. Test-only Django 5.2.8 was installed outside the app to execute the real
13.2 view. No application dependencies or lockfile changed. No real Telegram messages.

## Results

| Suite | Result | Evidence in `verification/` |
|---|---|---|
| Type/Svelte check | 0 errors, 0 warnings | `final-build.log` |
| Vite production build | PASS; large-chunk warning remains | `final-build.log` |
| Existing desktop activation | 4/4 tests | `final-activation.log` |
| Existing activation service | 11/11 tests | `final-activation.log` |
| New shared-IP classroom service | 4/4 tests; 100 concurrent students request and verify | `final-classroom.log` |
| New runtime lifecycle | 4/4 tests | `final-runtime-unit.log`, `final-build.log` |
| Quiz format/key verification | 1,406 format keys; 146 order permutations | `final-quiz.log` |
| Quiz engine | 11,522 grading assertions + 3 terminal-blank-line regressions | `final-quiz.log` |
| Content question bank | 1,436 questions, 949 predicted outputs, 10 independent lesson anchors | `final-bank.log` |
| Coding judge | 22,440 cases | `final-practical.log` |
| Practical-task coverage | 4,290 tasks; 22,072 distinct-input cases; first-example-only solutions rejected | `final-practical.log` |
| Existing quiz browser suite | 279 assertions | `final-quiz-ui.log` |
| Existing P0 browser regression | 321 assertions | `final-p0-ui.log` |
| New immediate-reload browser suite | 12 assertions | `final-draft-ui.log` |
| New startup-timeout/retry browser suite | 4 assertions, including real Python after retry | `final-runtime-ui.log` |
| New focus/reflow browser suite | 817 assertions in 24 configurations | `final-focus-layout-ui.log` |
| Django escaping | 18 executed cases: real view and local simulation | `fix05-escaping.log` |
| Compatibility | 7,493 exercise entries unchanged; 10 protected files byte-identical | `compatibility.json` |
| Revertability | 6/6 patches independently apply; all six reverse to exact baseline | `revert-check.txt` |
| Bundled notices | Privacy and four font notices match source bytes in the built app | `notices-check.txt` |

Counts overlap where suites intentionally test the same feature. They are not a
count of unique questions or a claim that every possible app behavior was tested.
The original P0 harness was adapted only to accept standard Playwright/browser
paths and included as `academy/tests/p0-regression-ui.cjs`; its assertions are unchanged.

The focus/reflow matrix is 360/768/1280/1920 px × 50/100/175% × light/dark,
with reduced motion enabled. It checks focus wrap/return, Escape, no-result focus,
dialog fit, page overflow, activity cells, PDF navigation and the text alternative.
The P0 regression covers those four widths and three zooms in both themes.
The existing quiz suite additionally covers 390, 1024 and 1440 px.

## Run again

From `academy/`, using Node 24 and Python 3.12/3.13:

```sh
npm ci
npm run check
npm run build
npm run test:activation
npm run test:quiz
python3 scripts/test-practical.py
python3 scripts/audit-bank.py
node --test tests/runtime-startup.mjs
node --test license-server/classroom.test.mjs
```

`npm run content` regenerates and verifies the full source-authored curriculum,
and was used for the Django update. It contains a measured timing example in 5.11,
so that generated output can vary. This delivery preserves the prior 5.11 output.

Browser suites require Playwright and Chromium; they are QA tools, not shipped app
dependencies. In a disposable QA checkout, install without changing the lockfile:

```sh
npm install --no-save --package-lock=false playwright@1.62.1
npx playwright install chromium
node tests/quiz-ui.cjs
node tests/critical-ui.cjs
node tests/runtime-ui.cjs
node tests/focus-layout-ui.cjs
```

Run these sequentially: the three new UI suites share local port 4201.
`quiz-ui.cjs` uses 4193; the P0 harness uses 4196. `CHROMIUM_PATH` and
`CHROMIUM_ARGS_JSON` optionally select a managed Chromium. The P0 full matrix
also needs `WIDTHS=[360,768,1280,1920]` and `STAGE=10` in the environment:

```sh
# Linux/macOS shell
WIDTHS='[360,768,1280,1920]' STAGE=10 node tests/p0-regression-ui.cjs
```

PowerShell: `$env:WIDTHS='[360,768,1280,1920]'`; `$env:STAGE='10'`; then run
`node tests/p0-regression-ui.cjs`. Its local screenshots are QA outputs and are
not part of this delivered ZIP.

For both Django examples, install Django 5.2.8 in an isolated test virtualenv,
then run `python scripts/test-django-escaping.py` from `academy/`. This does not
add Django to Pyodide or make a Django server run inside the app.

## Remaining manual checks

- Windows installer: install, activate, close/reopen, reload a draft immediately,
  uninstall and reinstall; check the disclosed retained user-data directory.
- Real licence service + Telegram: initial code, delayed/failed delivery, five bad
  codes, expiry, renewal, concurrent classroom requests and proxy aggregation.
- Low-RAM school PC and high-DPI screen: first Python startup, long reading session,
  big PDF, keyboard-only use, screen reader, offline and slow network.
- Storage failure and forced process termination: lifecycle flushing cannot execute
  after power loss/process kill and cannot create space in full storage.

Build success is not installer testing or a release. No publishing was performed.
