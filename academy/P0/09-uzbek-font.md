# P0-09 — Uzbek modifier-letter fallback (explicit user request)

The bundled JetBrains Mono 2.211 lacks U+02BB ʻ but contains U+02BC ʼ. Onest and Unbounded contain both. Keep those primary fonts; add Mirae Uzbek Mono immediately after JetBrains Mono in --mono.

Mirae Uzbek Mono is a local U+02BB-only subset of DejaVu Sans Mono 2.37, Regular and Bold. Original glyph outlines remain unchanged; the internal family is renamed. The WOFF files total 10,960 bytes. The upstream license is included in src/assets/fonts/MiraeUzbekMono-LICENSE.txt and credited in Settings. No runtime package or network font request is added.

DejaVu cell advance is 1233/2048 em; JetBrains Mono is 600/1000 em. size-adjust:99.6593674% matches the advance. unicode-range:U+02BB limits this fallback; other letters retain JetBrains Mono, including U+02BC in maʼlumot. UI text remains Onest. Font loading uses the existing swap policy.

Check: type “oʻzgaruvchi, gʻoya, toʻplam, maʼlumot” into Kod maydoni at 360/1280 px, 50/100/175% zoom, light/dark. Move the caret through each modifier letter. Verify double spaces remain present. Check regular and bold code/quiz text. Repeat on the real Windows/macOS app before release.

Validation: build and Svelte check passed. 229 browser assertions passed across 12 configurations, verifying the actual fonts via Chromium CSS.getPlatformFontsForNode, monospaced advances (spread <0.15 CSS px), both weights, Onest UI rendering, and exact editor text/codepoints/double spaces. No normalization, grading or answer-whitespace code changed. Native Windows/macOS rasterization is not verified in this Linux environment.
