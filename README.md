# Athletic Lab — Installable HTML Edition v2.0.0

Local-only personal training prototype. Separate from the official native Athletic Lab project. HTML/CSS/JavaScript, localStorage, GitHub Pages; no backend, paid service, runtime dependency, service worker or external AI API.

## V2.0 scope
- Coach: daily advisory recommendation for the selected draft, including actual date, planned date/phase, daily subjective recovery check-in and completed sport flags. No recommendation that training is medically safe.
- Equipment-aware progression: same-day-slot past sessions, two distinct comparable dates, matching current targets, uniform load, RIR where applicable, inventory increment, confirmation of technique/recovery, conservative maximum 10% increment. Coach does not increase load in Adaptation, Deload, missing check-in, flagged recovery, recent hard sport, date/phase mismatch. Suggestions do not prefill actual load. Existing Analytics progression assistant retains its previous controls/rules.
- Adaptive volume preview: after a Deload or recent completed sport RPE >=7, with today's check-in present and no pain/other recovery flags, offers one fewer set for each nonoptional exercise with >1 set and turns off optional accessories, retaining at least one active set. No reduction applied to started, logged, saved or timed drafts, mismatched calendar date/phase or blocked storage. Explicit checkbox approval required. One application per draft ID; audit before/after count, date, reason. Not a validated deload dosage. No automatic schedule/phase changes, no volume increases, and no changes to historical records.
- Sport-specific conditioning: curated references to existing exercise guides; not individual sport programs, no automatic additions, equipment and technique must be checked.
- Navigation: Train, Coach, Analytics, History on primary bar; expandable More modules (Routine, Equipment, Library, Recovery, Calendar, Sports). Train includes Coach shortcut. All prior modules retained.

## Existing features
Guided workout, auto-rest, timer/context recovery, best-effort alerts/wake lock; inventory and balanced plate combinations; 60 exercise catalog; 29 schematic animations, 28 form comparisons, 31 text-only movement guides with qualitative muscle maps; warm-up/cool-down, custom routines/templates; calendar and phases; planned/completed sport logs and session-RPE; analytics, PRs, JSON backup and CSV export. Visual guides are not professionally validated. Remaining visual enrichment is not part of this release.

## Usage
Open https://vaxxine.github.io/athletic-lab-html/ after Pages publishes main, refresh existing installation. Export JSON before upgrade. Select current week/day in Train or Calendar, confirm date/phase, complete today's Recovery check-in, record sports, configure equipment, open Coach. Review reasons, optionally confirm technique for progression, and approve volume preview only if desired. A preview changes the selected empty routine draft, not historical snapshots, nor actual weights/reps. The audit is not an undo facility; restore from backup or edit routine manually if needed.

## Storage/privacy
Existing key `athletic-lab-v18-local-1` and schema version 1 retained, with optional validated extra.coach (up to 500 decisions). Old backups accepted with empty coach defaults; downgrade may drop extension fields. Same origin retains compatible storage, subject to browser behavior. Best-effort cross-tab guard, not atomic locking. Local data and backup not application-encrypted. No private logs embedded in public code. Keep backups private. No offline guarantee.

## Verification
See QA.md. V1.8.9 Pages deployment succeeded. V2.0 tests used mocked localStorage in Chromium; physical phone acceptance and real persistence still pending. No claim of clinical/biomechanical validation or production readiness.
