# Python Academy — six audited release fixes

Mirae Academy · 2.55.0 source patch set · 2026-11-29.

All nine earlier P0 fixes, their original revert patches, fonts and licence texts
are retained. These changes do not modify grading, exercise IDs/order, saved-data
keys/schema, quiz output whitespace or coding-judge whitespace normalization.
`verification/compatibility.json` records the comparison against the audited ZIP:
7,493 exercise entries unchanged. Only topic 13.2 teaching blocks changed.

## Changes and how to check each one

| Fix | Before | After | Manual check |
|---|---|---|---|
| 1 — draft persistence | An editor-local 400 ms debounce could lose the latest code on reload. | `pagehide` and `beforeunload` copy the current editor draft and synchronously persist it. | Edit a coding task and reload immediately, after 100 ms, and after 399 ms. Repeat at 360 px/175% dark, 1280 px/100% light and 1920 px/50% light. Include a trailing newline; it must survive. Normal navigation must also preserve the draft. |
| 2 — runtime startup | Awaiting Python readiness had no deadline. | Startup fails after 30 seconds, ends the busy state, shows an Uzbek explanation and an explicit retry. Old worker events cannot overwrite a new startup. | Block `py-worker.js`, press Run and wait 30 seconds. Restore access and press “Pythonni qayta yuklash”; then run `print(1)`. Repeat with a missing runtime file. Code should remain in the editor. Execution limits remain 6 seconds for tasks and 8 seconds for checking. |
| 3 — classroom activation | The 11th code request sharing one IP was blocked. | A shared socket IP allows 120 code reservations and 1,200 API calls per hour. Device limits remain 5 requests/hour, 60-second resend, 10-minute code expiry and 5 wrong tries. Rejected device requests do not spend shared code quota. Cooldown returns the real deadline. | Run `classroom.test.mjs` (100 concurrent simulated students), then stage several real PCs on the same school Wi-Fi. Confirm that repeated requests from one PC still hit its own limit. No real Telegram messages were sent by these automated tests. |
| 4 — notices | Root/installer text described direct Telegram requests, raw machine fields and complete deletion on uninstall. Academy text also included a nonexistent request identifier. | Notices describe the HTTPS service, actual fields, signed receipt, SQLite/IP processing, Telegram recipients, retention limits, backup exclusions and incomplete reset/uninstall. Complete font notices and privacy text are copied into `dist/notices` by Vite. | Read `academy/PRIVACY.md` and the installer notice; compare with `electron/license.cjs` and `license-server/service.mjs`. Check `dist/notices` after build. In a disposable installed profile, compare backup/reset/uninstall behavior; do not erase a real student's profile. |
| 5 — Django HTML | Two view examples interpolated untrusted name text directly into HTML. | The real view uses `format_html` with a fixed template; the runnable simulation uses `html.escape`. Uzbek explanation states the context limits. | Open 13.2; substitute `<b>Ali</b>`, quotes and `A & B` for the name. Output should contain escaped text, not injected markup. Run `test-django-escaping.py` to execute both versions. |
| 6 — accessibility/layout | Tab could escape Search, Escape only worked in its input; Progress/Library/PDF controls overflowed at high zoom. | Native modal semantics, explicit Tab wrap, Escape throughout, labelled input/close button and focus return. Activity cells, book cards and reader controls reflow; PDF text remains available. | At 360/768/1280/1920 px × 50/100/175% × light/dark: Tab/Shift+Tab through Search, test empty/no-result states, Escape, reopen. Check all three pages for horizontal clipping and use PDF page controls and text mode. Repeat keyboard checks with reduced motion. |

## Revert exactly one fix

From the extracted project root (Git is required; no remote is needed):

```sh
git apply --check CRITICAL-FIXES/revert-patches/revert-03.patch
git apply CRITICAL-FIXES/revert-patches/revert-03.patch
```

Replace `03` with `01`…`06`. These are already reverse patches: **do not use `-R`
to remove a fix**. To reapply it later, use `git apply -R` on that same patch.
All six patches were individually applied to a clean index of the final source.
Applying 06→01 restored the exact audited baseline tree. Keep a backup of any
subsequent edits before applying patches; `--check` detects context conflicts.
Reverting a fix deliberately restores its bug and may remove its targeted test.

`P0/revert-patches` remains the historical set for the earlier nine design fixes;
those patches were not regenerated against this release. Overlap with newer fixes
can require reverting the newer fix first. Use `--check` before applying them.

## What this delivery does not establish

- No installer has been tested on a classroom PC; no new APK/IPA, signed installer
  or deployed site is claimed. This is the full source ZIP with a successful web build.
- This desktop source requires its Node/SQLite licence service and a configured
  HTTPS URL/public key. The owner's last description was Telegram bot API only.
  These local service tests do not resolve that deployment gap. The shared-IP fix
  takes effect only when the running service is updated.
- Real Telegram delivery, live proxy limits, signed packaging and licence renewal
  on real hardware still need staging tests. Nothing was published or sent to Telegram.
- Per-IP limits are finite. A reverse proxy can aggregate several schools; plan
  capacity and edge protection rather than trusting arbitrary forwarded headers.
- Remaining audit findings were not silently treated as fixed: weak machine identity,
  offline revocation/clock weaknesses, activation delivery race, backup validation,
  client-visible solutions, network-capable learner Python and broad content/UX gaps.
- Runtime edits in lesson examples are not saved as exercise drafts. The retry keeps
  the current editor contents; it is not a crash-proof backup guarantee. Lifecycle
  flushing cannot run after power loss, forced process kill, or storage exhaustion.
- Main JavaScript still triggers Vite's large-chunk warning. No 4 GB classroom PC
  performance claim or full screen-reader/WCAG certification is made.
- Book redistribution permissions were described as available for “most” books;
  title-by-title evidence is still outstanding. Operator retention/deletion policy
  also needs an actual decision; the notice describes current code, not legal certification.
- Content generation contains a timing demonstration in 5.11. Regeneration changed
  only its measured duration (0.0012→0.0010 s); that unrelated generated output was
  preserved from the baseline. No answer key was hand-edited.

See `TESTING.md` for exact results and commands, and `CHANGELOG.md` for every changed file.
