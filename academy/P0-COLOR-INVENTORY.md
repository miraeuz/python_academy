# P0 color and font variable inventory — recorded before edits

No existing defined color variable will be renamed or have its value changed. The proposed full design-token migration is NOT part of P0.

## Reference being replaced

`--accent` is undefined in the shipped global CSS. Its only source use is `components/ExCode.svelte:244`, the sample-summary focus outline. Replace that reference with the existing `--lapis`; do not create a new palette or change `--lapis`.

## New variable

`--code-muted: #a9b4dd` is added for text on the current dark code/output surfaces in both UI themes. No background color changes.

## Hardcoded text declarations moving to --code-muted

- CodeEditor.svelte: comment highlight; .cm-gutters; .cm-placeholder.
- Output.svelte: .lbl, .ms, .empty. The inactive status dot remains unchanged.
- Playground.svelte: .bh, .ph, .ph kbd.

## Focus treatment

`ExQuiz.svelte .written:focus-visible` changes from a 25% transparent mix of `--lapis` to opaque `var(--lapis)`. The existing selected border and all scoring states remain unchanged.

## Existing related variables and every source use

### --accent

Changed value: **no**.

- `components/ExCode.svelte:244`

### --lapis

Changed value: **no**.

- `App.svelte:155`
- `app.css:87`
- `app.css:115`
- `app.css:122`
- `app.css:128`
- `app.css:129`
- `app.css:132`
- `components/BookReader.svelte:46`
- `components/ExCode.svelte:251`
- `components/ExQuiz.svelte:138`
- `components/ExQuiz.svelte:141`
- `components/ExQuiz.svelte:148`
- `components/ExQuiz.svelte:152`
- `components/ExQuiz.svelte:153`
- `components/ExQuiz.svelte:157`
- `components/Gate.svelte:264`
- `components/Gate.svelte:282`
- `components/Gate.svelte:291`
- `components/Gate.svelte:295`
- `components/Home.svelte:200`
- `components/Home.svelte:234`
- `components/Home.svelte:241`
- `components/Lesson.svelte:44`
- `components/Library.svelte:19`
- `components/Playground.svelte:89`
- `components/Ring.svelte:24`
- `components/SearchPalette.svelte:117`
- `components/Settings.svelte:141`
- `components/Settings.svelte:149`
- `components/Sidebar.svelte:176`
- `components/Sidebar.svelte:217`
- `components/Topic.svelte:238`
- `components/Topic.svelte:253`
- `components/Topic.svelte:266`
- `components/Topic.svelte:284`
- `components/Topic.svelte:300`
- `components/Topic.svelte:306`

### --code-bg

Changed value: **no**.

- `components/CodeEditor.svelte:53`
- `components/ExCode.svelte:266`
- `components/ExCode.svelte:277`
- `components/ExCode.svelte:316`
- `components/Home.svelte:218`
- `components/LessonCode.svelte:100`
- `components/Playground.svelte:91`
- `components/Playground.svelte:96`

### --code-line

Changed value: **no**.

- `components/ExCode.svelte:277`
- `components/ExCode.svelte:278`
- `components/ExCode.svelte:281`
- `components/ExCode.svelte:291`
- `components/ExCode.svelte:293`
- `components/ExCode.svelte:294`
- `components/ExQuiz.svelte:142`
- `components/Home.svelte:218`
- `components/LessonCode.svelte:100`
- `components/LessonCode.svelte:101`
- `components/LessonCode.svelte:111`
- `components/LessonCode.svelte:112`
- `components/LessonCode.svelte:113`
- `components/Output.svelte:26`
- `components/Playground.svelte:91`
- `components/Playground.svelte:92`
- `components/Playground.svelte:96`
- `components/Playground.svelte:97`

### --mono

Font stack only: insert a bundled Uzbek monospace glyph fallback after JetBrains Mono; retain existing remaining fallbacks. Not a color change.

- `app.css:92`
- `components/CodeEditor.svelte:54`
- `components/CodeEditor.svelte:55`
- `components/ExCode.svelte:260`
- `components/ExCode.svelte:279`
- `components/ExCode.svelte:285`
- `components/ExCode.svelte:293`
- `components/ExCode.svelte:313`
- `components/ExCode.svelte:315`
- `components/ExLink.svelte:95`
- `components/ExQuiz.svelte:141`
- `components/ExQuiz.svelte:146`
- `components/ExQuiz.svelte:147`
- `components/ExQuiz.svelte:162`
- `components/ExQuiz.svelte:164`
- `components/FileTabs.svelte:39`
- `components/Gate.svelte:248`
- `components/Gate.svelte:249`
- `components/Gate.svelte:251`
- `components/Gate.svelte:288`
- `components/Home.svelte:218`
- `components/LessonCode.svelte:112`
- `components/Library.svelte:19`
- `components/Output.svelte:32`
- `components/Output.svelte:33`
- `components/Playground.svelte:93`
- `components/Playground.svelte:98`
- `components/SearchPalette.svelte:121`
- `components/Topic.svelte:216`
