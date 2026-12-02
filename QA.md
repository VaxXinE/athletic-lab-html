# QA record — v1.8.6

Baseline: 7c0ce4e15d6829997018a5866d7de86a092d9d3a. Tested index.html Git blob: f2a3f5e70a833aff8eccfb1f3d53e14316ad6880.

## Executed
- Node --check of the extracted inline JavaScript: pass.
- Chromium, viewport 390×844, HTML set_content and mock localStorage (HTTPS navigation blocked by test environment):
  - Create v1.8.2 synthetic set and snapshot, load v1.8.6 with old storage, confirm history retained: pass.
  - Guided completion and auto-rest, reload content with saved state, resume next set and timer: pass.
  - Fixed dumbbell/kettlebell and plate inventory save, one/two-handle combinations displayed: pass.
  - 60 exercise catalog, search Side Plank, add to routine with timed unilateral target: pass.
  - Daily check-in with pain/low sleep, progression blocked: pass.
  - Inventory increment for 5 kg kettlebell to 6 kg populates overload input without applying a change: pass.
  - JSON export contains history, inventory and check-in; import via confirmation: pass.
  - External storage modification simulated, write blocked and external value unchanged: pass.
  - History viewport width check, no uncaught page errors in exercised flow: pass.

## Pending
Physical phone acceptance, actual localStorage across browser termination, audio and vibration permissions, screen wake lock and installed standalone lifecycle, full all-exercise content review, automated exhaustive regression and real concurrency test. No offline cache added. The new 40 entries have technique text and muscle map but no movement-specific animation/form comparison; existing visual guides remain. Timers and alerts are best-effort in foreground, not guaranteed while locked.

## References
- https://developer.mozilla.org/en-US/docs/Web/API/Screen_Wake_Lock_API
- https://www.acefitness.org/resources/everyone/exercise-library/
- https://pubmed.ncbi.nlm.nih.gov/41843416/

## Phone acceptance checklist
1. Export old JSON; refresh app and verify version 1.8.6 and prior history.
2. Open Train, enable Guided mode, log one actual set and confirm timer; switch away and return. Reopen app and check next set.
3. Fill actual inventory and inspect balanced configurations; do not exceed mechanical limits. In Analytics test the inventory action after saved comparable training.
4. Search a new exercise, review instructions, add optional exercise only if desired.
5. Save readiness check-in and verify flags in Train/Analytics. Export JSON and store privately.
