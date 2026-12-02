# Athletic Lab — Installable HTML Edition v1.8.6

Personal, nonproduction training workspace, separate from the native Athletic Lab project. HTML/CSS/JS with localStorage, no backend, runtime dependencies, service worker, or paid service. GitHub Pages serves public source only.

## Release scope
- 1.8.3 Smart Workout: guided one-exercise mode, per-set completion, optional auto-rest, previous comparable set reference, elapsed duration (includes time away), timer/context resume, best-effort optional audio/vibration and screen wake lock.
- 1.8.4 Equipment: fixed dumbbell pairs and kettlebell inventory, handle/collar mass, manufacturer load limit, plate counts, balanced per-handle combinations for one or two identical handles. Overload assistant can fill the next available increment, subject to existing progression rules. Physical compatibility, sleeve space, and ratings must be checked by the user.
- 1.8.5 Library: 60 main exercise entries (20 original visual guides and 40 new text guides with qualitative muscle maps). Search and filters, optional addition to routine, substitution by movement group. New entries do not have individual validated animations/form illustrations; no automatic changes to default workout volume. Additional guidance is provisional, not coach-validated.
- 1.8.6 Recovery: daily subjective sleep, energy, soreness, stress and unusual pain check-in, history, conservative flags to defer progression; no medical score or automatic routine adjustment.
- Existing Train, Analytics, Routine, History, animations, PR, backup and overload features retained.

## Run
Open https://vaxxine.github.io/athletic-lab-html/ after Pages publishes main. Use Chrome Install or the existing home screen app. No reinstall expected at the same origin. Local testing: `python3 -m http.server 8000 --bind 127.0.0.1` and http://localhost:8000/. Offline reload not guaranteed.

## Data and privacy
Existing localStorage key `athletic-lab-v18-local-1` and schema version 1 retained; optional extra contains equipment, readiness, session timing, preferences and resume context. Old backups are accepted with empty defaults for extras. New backups with new exercise IDs are not guaranteed to load in earlier versions. Export a private JSON backup before updating or rolling back; previous versions can discard extension fields. Data is not application-encrypted or cloud-synced. Do not commit backups. Storage conflict guard compares the current serialized value before writes and blocks on detected external changes; this is best-effort, not atomic cross-tab locking. On blocked storage export both the in-memory backup and raw starting data (if offered), then resolve the conflict before continuing. No data from private historical logs is embedded in the source.

## Verification
See QA.md. Real Android installation was reported working for 1.8.2; v1.8.6 mobile acceptance, device audio/vibration, wake lock and persistent browser storage remain unverified.
