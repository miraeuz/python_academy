# P0 uncertainties and limits

1. **Native rendering:** tests used Linux Chromium. Windows/macOS Electron font rasterization, high-DPI behavior and packaged-app startup still need a real-device smoke test. No signed installer, APK or IPA was built in this P0 pass.
2. **Font fallback:** JetBrains Mono 2.211 lacks U+02BB `ʻ`; DejaVu Sans Mono 2.37 provides it in a renamed, bundled subset. U+02BC `ʼ` remains JetBrains Mono; UI text remains Onest. Regular/bold browser cell advances were verified. Font-swap appearance on cold native launch remains a visual review item.
3. **Coverage:** the 321 final integration assertions concern the changed Home, Practice/Review, Settings and Playground layouts. They do not establish that every screen and state is flawless across the entire matrix. Keyboard focus and quiz regressions have separate logs. System-theme switching and low-memory GPU performance were not benchmarked in this export.
4. **P1 issues remain:** full sidebar layout redesign, search-dialog focus containment, Results grid improvements, full design-token consolidation, complete code-theme/selected-syntax contrast audit, and a redesigned reset dialog were intentionally not included.
5. **Build warning:** the existing large JavaScript chunk warning remains (approximately 7.85 MB uncompressed in the recorded build). Splitting bundles was outside P0.
6. **Activation/security:** activation presentation copy changed; activation code, server, credentials, storage and expiry behavior did not. No new activation-security certification is claimed.
7. **Revert scope:** all nine patches individually remove one fix from the supplied full P0 snapshot and restore cleanly. Later local edits or combinations of overlapping removals can require conflict resolution. Always run `git apply --check` first.
8. **Input targets:** 24 px is the chosen minimum for small desktop icon controls, not a claim that every control meets a 44 px mobile target.
9. **Inherited source:** the full ZIP preserves the original repository's other application folders and workflows. This P0 work targets `academy/`; it does not newly verify or upgrade the inherited mobile projects.

Grading logic, exercise IDs, saved-state keys, course/content structure, typed-output whitespace preservation and coding-judge trimming remain byte-identical in the 245 protected baseline files. No content regeneration was run.
