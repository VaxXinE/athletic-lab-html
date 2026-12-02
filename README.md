# Athletic Lab — Installable HTML Edition v1.8.9

Local-only personal training prototype, separate from the native Athletic Lab repository. HTML/CSS/JS, localStorage, static HTTPS hosting. No backend, paid service, runtime dependency or service worker.

## Release scope
- V1.8.7 Calendar & Periodization: explicit Monday anchor for week 1 (2000–2090), seven-day plan, phase per week, saved-session dates shown separately, open planned session, apply plan to empty draft only, reusable routine templates stripped of actual set data. Deload is a planning label; there is no automatic reduction or schedule mutation.
- V1.8.8 Multi-Sport: planned/completed sport logs, dates, minutes, session-RPE (0–10), note, edit/delete, calendar overlay and conditioning references. High subjective RPE (>=7) on current or previous day triggers a conservative advisory progression hold; not a validated risk model. Planned entries never count as completed load.
- V1.8.9 Advanced Analytics: primary muscle set exposure, valid and completed set counts, mean RIR and sample size, separately recorded reps and seconds, per-exercise kg×rep index, completed sport minutes and session-RPE AU, week filter, separate workout/sport CSV exports with formula-injection guard. No sum of incompatible quantities or estimated 1RM.
- Visual enrichment: 9 additional exercise-specific schematic movement guides, 8 also have a visual form comparison; shrug has written form check. Overall 29/60 main exercises have schematic animation, 28/60 have a visual comparison, 31 remain text + qualitative muscle map. Existing warm-up/cool-down visuals and all 60 entries retained. No claim of validated biomechanics or professional content review.

## Usage
Open https://vaxxine.github.io/athletic-lab-html/ after Pages publishes main. Use the existing home screen installation. No reinstall expected. Calendar: save Monday anchor; choose week and planned phase; open a session or explicitly apply date/phase to an empty draft. Saved history and active drafts with work are not relabeled. Templates capture the currently selected training day's routine, not logged actuals; applying requires confirmation and an unused draft. Sports: choose Planned or Completed; update planned record after activity. For completed activities record actual duration and whole-session perceived exertion. Analytics: the advanced filter groups resistance logs by logged week; sports by anchor date interval (requires anchor for week filter). Separate from existing analytics filter.
Session-RPE reference: https://pubmed.ncbi.nlm.nih.gov/29163016/ . Muscle exposure is not unique total sets or EMG; kg×rep uses recorded convention without bilateral multiplication; sport AU is not comparable to kg×rep.

## Storage and privacy
Key `athletic-lab-v18-local-1`, schema version 1 preserved. Optional extra.schedule contains anchor, phase plan, templates and sports. Old backups load with empty schedule defaults; downgrade can discard new extension fields. Backup before updating and avoid simultaneous tabs. Cross-tab write guard is best effort, not an atomic lock. JSON backup includes all new fields; CSV is a reporting export, not restore format. Data is not application-encrypted or synced. Public code contains no private historical logs. Keep exported files private, never commit them.

## Verification
See QA.md for executed checks and remaining gates. Actual phone install/storage lifecycle, offline reload, sound/vibration/wake lock and all exercise content remain subject to device or professional acceptance. The prior release's Pages deployment succeeded. No change to hosting architecture or native repository.
