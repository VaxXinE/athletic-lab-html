# QA — v3.3.0
Baseline 896f4db6d11e93babf353b6d3a4bde3cbab92231 (Pages success verified). Final HTML Git blob 064a0e3e62421b676a2e0e176e6fdf72ca56cb95.

## Executed
- Baseline local Git blob matched remote. Node --check inline script and sw.js; sync-embedded.py --check: pass.
- Seven previous Chromium suites re-run on final HTML: V1.8.2–V1.8.6 guided timer, equipment, recovery and backup; V1.8.9 calendar/sports/CSV; V2.0 Coach; V2.5 profile/generator/conditioning; V2.7 UI, undo, backup and restore; V2.9 flexible multiweek/conditioning; V3.0 lifecycle/weekly review. All pass. Synthetic baseline files match exact Git blob IDs; portable tests/regression scripts executed with AL_FIXTURES pointing to those files. One fixture-path conversion bug fixed and its suite re-run. No user training data used.
- tests/hardening-browser.py: Chromium 320px, set_content, mock localStorage, synthetic payload: escaped custom target in Guided mode, reduced-motion final frame, aria-pressed and labels, storage failure feedback and retry, insecure-context checkpoint rejection, 14 modules without horizontal overflow, simulated storage event conflict, running timer cap 3600 seconds, startup/Analytics with 500 synthetic snapshots, 60 finite distinct pose pairs (26 coordinates), 38 visual comparisons and 22 written corrections: pass. Structural visual check, not joint-motion accuracy or full accessibility audit.
- tests/local-first.test.cjs: simulated IndexedDB transaction completion, two-generation checkpoint, duplicate suppression, abort/quota and conflict rollback, record rejection, connection close; simulated service worker install/activate, scoped cleanup, network-first, offline fallback, 404 not cached, URL/method allowlist, missing cache 503, invalid install rejection: pass. No real IndexedDB, Cache API or service worker lifecycle test.
- tests/backup-crypto.test.cjs: real Node Web Crypto, Unicode roundtrip, random salt/IV, wrong passphrase, tamper, KDF/IV validation and size/length guards: pass.
- Hosted localhost navigation attempted normally; Chromium returned ERR_BLOCKED_BY_ADMINISTRATOR. No bypass attempted. Real storage, offline reload and secure-context browser crypto remain pending.

## Reproduce
From a full Git checkout (not a shallow clone):
```
python3 scripts/sync-embedded.py --check
node tests/backup-crypto.test.cjs
node tests/local-first.test.cjs
python3 tests/hardening-browser.py
for test in tests/regression/*.py; do
  [ "$test" = tests/regression/fixtures.py ] || python3 "$test" || exit 1
done
```
Browser tests require Python Playwright and a local Chromium executable (CHROMIUM_PATH, defaults to /usr/bin/chromium). These are development tools, not runtime dependencies. Test suites use synthetic fixtures and mock localStorage. The baseline Git history is the default fixture source; AL_FIXTURES is an optional verified development fixture directory.

## Residual risk / pending
Actual installed Android/iOS and HTTPS acceptance; real IndexedDB transactions, quota, eviction and service-worker install/update/offline/unregister; true concurrent tabs; benchmark on phone and high-volume data; full accessibility review, manual content and biomechanical review of 60 movements; 22 individual visual form comparisons still text-only; independent security audit. Checkpoint is explicit, not authoritative migration or automatic recovery. localStorage compare-before-write is non-atomic. Both stores are plaintext, origin-scoped, may be erased together, not a substitute for encrypted external backup. Offline is optional experimental HTML shell only; no background sync, no cached personal data and no guarantee of offline availability. Network failures may serve an older cached version; check version and do not train in stale versions when updating. See AUDIT.md.

## Physical-device acceptance before trusting the experimental features
Export private JSON/encrypted backup before refresh. Verify V3.3 data and routines. More > History > Local-first recovery: save checkpoint, make a harmless test change, save again, download latest/previous and validate in existing restore preview without applying. Enable offline only if desired; check worker status, close/reopen, test airplane mode/reload, restore connectivity and verify version. Disable offline if update issues occur; close all app tabs and reopen online. Verify actual data across termination and failed/incorrect passphrase on encrypted backup. Do not clear site data merely to test offline. Test animation and guided input with representative exercises; stop if pain or discomfort.
