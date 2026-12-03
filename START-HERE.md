# Yangilanish: Python Academy 2.55.0

Mavzu savollari va dizayn yangilandi. Oltita savol formati, javoblarni tiklash va tartiblash topshiriqlari qo‘shildi.

- [2.55.0 yangiliklari va yig‘ish](academy/RELEASE-2.55.0.md)
- [Tekshiruv hisoboti](academy/TEST_REPORT-2.55.0.md)

# Python Academy — Mirae Academy

This update targets the **desktop application in `academy/`**. The root Flutter project and `desktop/` are retained legacy projects; they are not this redesigned application. No new Android APK or iOS IPA is supplied in this archive.

## Build with GitHub Actions

1. Upload the complete archive contents to your repository, including `.github/`.
2. Deploy `academy/license-server/` following its README. Keep the signing private key and Telegram bot token on that server only.
3. In repository Settings → Secrets and variables → Actions → Variables, set `LICENSE_API_URL` to the service's HTTPS origin and `LICENSE_PUBLIC_KEY` to the complete PEM contents of `public-key.txt` (including BEGIN/END lines).
4. Run **Build Mirae Academy Liquid** under Actions. Verification runs before Windows, macOS and Linux packaging. Download the platform artifacts after a successful run.

Installer packaging deliberately fails when activation configuration is missing. Windows signing can use `WIN_CSC_LINK` and `WIN_CSC_KEY_PASSWORD`. The macOS artifact is unsigned; Developer ID signing and notarization must be configured before public distribution. This workflow has not been executed on GitHub in this session.

## Local development

Use Node 24 and Python 3.13. From `academy/`:

```sh
npm ci
npm run content
npm run check
npm run test:activation
npm run build
npm run dev
```

The browser development mode does not enforce desktop activation. The packaged Electron application does. `npm run dist` packages the desktop application after checking activation variables and bundling Pyodide for offline Python execution.

## Added learning content

- 129 original coding tasks with 368 reference test cases.
- 30 multiple-choice quizzes.
- Total bank: 143 topics, 1,228 coding tasks, 1,252 quizzes and 539 external problem links.
- Practical task search, difficulty/topic filters, unsolved review, drafts, automatic checking and learning path.
- Cumulative practice sessions combine current-topic problems with earlier-topic review, up to 50. Early topics can have fewer.

**This is not 50 new distinct coding tasks for every topic.** Reused review problems keep their existing IDs and progress; they are not counted as new content. The generators are hand-authored content sources, not number/name substitution templates. Review new content pedagogically before classroom release.

## Interface and integrity fixes

Purple glass accents with readable content panels; light/dark/system appearance; 50–175% size setting; curved lesson path with mascot; improved test/code workspace. Exam submissions are invalidated when code changes and stale async checks cannot award points. Drafts flush on navigation. Imported progress is sanitized and activation signatures are checked before entry.

## Activation migration

New signed licences replace the previous locally generated licence format. Existing users must reactivate. Codes expire after 10 minutes, are bound to an installation and have attempt limits. A successful retry returns the same grant. Receipts last one year; renewal extends remaining validity. Offline receipts can be verified without the server, but local clock/installation checks are not tamper-proof DRM. Reinstalling or changing machine identity can require support.

## Verification and limits

Svelte/type checking, production bundle, activation tests, added reference solutions and the app's Python judge were tested locally. Browser checks covered navigation, code execution and system theme. Native installers, Windows/macOS signing, real-device mobile UI and a deployed activation endpoint were not tested. Student code runs locally; this is a learning checker, not a secure competitive-programming judge. Hidden solutions/test integrity cannot be guaranteed on a learner-controlled computer.

See `academy/PRIVACY.md`. Created by MIRAE ACADEMY.

## 2.1 update

29 more lesson-assigned coding tasks were added, from basic output to nested loops, recursion, matrix rotation, stacks and interval selection. Practice defaults to the selected topic and easy-to-hard order; cumulative review remains opt-in. Natijalarim shows coding completion and 14-day XP activity; Qaydlarim searches and edits lesson notes. Repeated external-link completion no longer awards XP repeatedly. Code changes invalidate pending check results; navigating back from an exam now requires confirmation. Storage quota failures show a backup reminder.

Local verification: 368 added reference cases through the application judge, zero Svelte/type errors, production build, 15 activation tests, browser navigation/new pages/system-theme/stale-result checks. The original bank was regenerated with its existing validation. This is not a full independent pedagogical or security audit of every legacy problem.

## 2.2 lesson-only update

See LESSON-REVISION.md for reviewed book pages, corrections and scope. Nine section introductions and 23 lesson expansions were added; 22 new runnable lesson examples bring the total to 717. Exercise and quiz content is unchanged.

## 2.3.0 — Books and lesson coverage

Three supplied PDFs are now bundled for offline reading under Kutubxona. Twelve supplementary theory lessons cover introductory workflow, Turtle, Tkinter and Matplotlib. See BOOK-COVERAGE.md for scope, source mapping and runtime requirements. Main course and exercise IDs are preserved. The desktop pages use wider adaptive layouts, and the learning path includes a section overview. PDF rendering has been verified in headless Chromium; native Electron packaging remains unverified here.

## 2.4.0 — First three 30-task practice sets

90 new auto-checked programs: 30 each for arithmetic (3.1), branching (4.1) and for-loops (4.4), with 10 easy/10 medium/10 hard per topic. Each has at least three distinct inputs; 301 new test cases. The requested 30 new tasks for every topic is **not yet complete**: see PRACTICE-30-STATUS.md for all 143 topics. The bank now has 1,318 coding tasks; quizzes and external links are unchanged. New sets can be filtered in Amaliy mashgʻulot. Program exercises now show up to three expandable I/O examples.

## 2.5.0

Students can open Amaliy mashgʻulot, select Yangi 30 talik toʻplamlar and choose a topic. The six complete sets include 180 tasks. Version 2.5 adds 90 tasks for 2.13, 4.6 and 5.1. The function exercises check return values directly. See PRACTICE-30-STATUS.md for the full topic list.

## 2.6.0

The practice collection now includes 30 exercises for matrices (6.4). Select Amaliy mashgʻulot → Yangi 30 talik toʻplamlar and choose 6.4.

## 2.7.0

Select lesson 6.6 in Amaliy mashgʻulot for the new 30-task set workbook.

## 2.8.0

Lesson 6.7 adds 30 dictionary exercises with 94 grading cases.

## 2.9.0

Lesson 6.8 adds 30 counting and grouping problems. Each includes three worked input/output examples and a fourth grading case.

## 2.10.0

Lesson 6.9 adds 30 array and list exercises with four grading cases each.

## 2.11.0

Lesson 6.10 adds 30 stack exercises with four grading cases each.

## 2.12.0

Lesson 6.11 adds 30 queue and deque exercises with four grading cases each.

## 2.13.0

Adds 300 exercises across ten lessons (2.12, 3.6, 4.8, 6.1, 6.2, 6.3, 6.5, 6.12, 6.13 and 6.14). Each set has ten exercises per difficulty and four grading cases per exercise.

## 2.14.0

Adds 300 console programs across lessons 2.14, 2.15, 3.2, 3.3, 3.4, 3.7, 3.8, 3.9, 3.10 and 4.2. Use the 30-task collection filter in Amaliy mashgʻulot. Each task includes four fixed grading cases.

## 2.15.0

Adds 300 graded programs and functions for nested loops, iterables, recursion, paths, CSV, JSON, dates, math, regular expressions and exact arithmetic. Each lesson has 30 exercises with four fixed cases each.

## 2.16.0

300 Python function problems across ten applied lessons. Each has three visible examples and a fourth grading input. See PRACTICE-30-STATUS.md for all 143 topics. Run npm run content for reference judging and quiz-bank validation.
