# QA — v3.3.7 Animation-first guide

Baseline commit e4a1fc424a1405891f3bd80203395dd71609afbc / index blob 08b257bda9a050ea8d797ac679c1adb9fd284f8f. Tested index blob f430ef065ca56b1689d70d0b8073dcc6664e5eb3.

## Executed
- All 70 distinct exercise guides share one animation-first layout: tabs, demonstration, play/speed/scrub controls, then the collapsed full guide (Langkah, napas & referensi). No static guide or reference removed. Scoped visual events to the outer exercise details; retained existing animation, map and form check.
- tests/compact-guide.py: 320 and 390 px Chromium synthetic storage; March animation starts 166/146 px below the opened guide heading, ends at 376/356 px in the test viewport when the guide is aligned to the top (bottom navigation starts at 650/774 px respectively). All 70 guide structures, disclosure reveal/collapse, mode switching and guided save passed. Inspected 390px screenshot. Actual visible position depends on preceding content and viewport.
- tests/motion-browser.py: 70 x 25 coordinate samples at each of 320/390 px, 10 closed cycles, March alternation, playback, controls and reduced motion passed. tests/visual-coaching.py and tests/hardening-browser.py passed. Node inline syntax and embedded/CSP sync passed.
- All seven historical browser regression suites exited 0; initial combined run timed out during the final suite, which was rerun separately and passed. Updated release string expectations and scoped selectors for nested disclosures. Existing data schema, storage key, routine, app install identity and manifest unchanged.

## Limits / acceptance
Layout change only; this does not revise or medically validate movement content. No actual Android/HTTPS/offline/storage test for this release; Chromium harness uses mock localStorage. Refresh online, verify 3.3.7, expand Teknik & Instruksi and check that the animation is first, switch tabs, open/close Langkah, napas & referensi. Preserve private backups. Actual screen fit depends on device, zoom and scroll position. Motion renderer and previous isolated preview unchanged.

## Reproduce
python3 scripts/sync-embedded.py --check; python3 tests/compact-guide.py; python3 tests/motion-browser.py; python3 tests/visual-coaching.py; python3 tests/hardening-browser.py; each tests/regression/*.py except fixtures.py. Python Playwright/Chromium required for dev only. Full Git history or exact AL_FIXTURES required for historical baselines.

---
Historical QA below.

# QA — v3.3.6 Motion Renderer

Baseline v3.3.5 commit 4b69ec2e5f974bf9c3e77836f1fb19a7a28393cf / index blob 9ab22315d6fdd8b1d738e76cf46a3d6b3fd38f9e. Final tested index blob 08b257bda9a050ea8d797ac679c1adb9fd284f8f.

## Executed
- Shared Animation panel now uses motion.js for all 70 distinct guides (60 main + 10 warm/cool; practice reuses the exercise). New illustrated body contours, profile, clothes/shoes, differentiated limbs, equipment/support, fixed per-exercise framing, motion label and focus cue. No storage/engine changes. Existing static Quick Visual Guide, Form Check and muscle maps retained.
- 10 continuous cycles (march, slow, carry, suitcase, kbcarry, circle, altcurl, bug, bird, heelTap): gait uses alternating stance/swing, circles use periodic orbit, alternate movements use phased pose sequences. Other exercises use prior endpoints with a shared renderer; selected free limb arcs use polar interpolation; selected press/calf endpoints adjusted. Not a calibrated joint rig. References: https://www.nhs.uk/live-well/exercise/how-to-warm-up-before-exercising/ and https://www.nasm.org/resource-center/exercise-library.
- tests/motion-browser.py: Chromium 320/390 px, synthetic storage, instrumented test copy with recalculated CSP. 70 x 25 finite, nonstatic, in-frame coordinate samples at each width (3,500 samples total); 10 continuous loop closures; marching stance/lift alternation; actual play/pause, scrubbing, mode switch, reduced motion, no overflow/page errors. Inspected sample March and Goblet Squat screenshots. Frame test checks joint coordinates, not every visual contour or physical accuracy.
- Node inline syntax and embedded/CSP sync: pass. tests/visual-coaching.py all 70 guides and guided set/save at both widths: pass on final source.
- Seven historical browser regression suites and hardening-browser.py all exit 0 on candidate before final CSS max-height and gait stance coordinate adjustment. Motion and visual-coaching suites re-run after final adjustment: pass. Existing tests' release string expectations updated where present. Node crypto and mock local-first tests pass on candidate before final presentation adjustment.

## Limits / acceptance
This is vector 2D artwork, not photorealistic human video, motion capture or a professional biomechanics review. 60 noncontinuous motion paths still rely on prior endpoints; per-exercise physical technique, all angles/support contacts, projected rotation and first-glance comprehension require human review. Generic direction arrows indicate the selected moving joint's displacement, not an exact movement path. Static comparisons remain legacy diagrams. Real Android/HTTPS/IndexedDB/offline tests remain open; browser harness uses mock localStorage. No change to training routine, data schema, backup policy or installation identity. Preserve private backup and refresh the existing app; verify release number. Try Animation for March, Arm Circles, then main and cool-down exercises; report any unclear exercise by exact name. The old isolated preview is intentionally unchanged.

## Reproduce
python3 scripts/sync-embedded.py --check; python3 tests/motion-browser.py; python3 tests/visual-coaching.py; python3 tests/hardening-browser.py; node tests/backup-crypto.test.cjs; node tests/local-first.test.cjs; each regression script except fixtures.py. Python Playwright/Chromium required for dev only.

---
Historical QA below.

# QA — v3.3.5 Visual Coaching

Baseline live v3.3.0 bf493e6454edd59e58bc4f65804d52a891046e6b. Isolated v3.3.1 preview commit 0bb29956ed2c4434725a333732323f993362eb58; Pages deployment success observed. Final tested index.html Git blob 9ab22315d6fdd8b1d738e76cf46a3d6b3fd38f9e.

## Executed
- Baseline live HTML matches Git blob 064a0e3e62421b676a2e0e176e6fdf72ca56cb95. JavaScript syntax and embedded/CSP synchronization passed.
- Chromium set_content, mock localStorage, viewport 320 and 390 px: all 60 main exercise guides and 10 distinct warm-up/cool-down guides present with two SVG frames, three Indonesian steps, focus, breathing, caution and external reference link. Light practice uses first enabled exercise guide. Links HTTPS, no opener/referrer; no auto-loaded iframe/video/audio. 26 main exercises have direct video or titled video-guide links; 7 additional main exercises have specific guide or variant reference; 27 main exercises have catalog fallback. Four warm-up/cool-down guides have grouped NHS reference; other six catalog fallback. Source titles/URLs checked via public web search; video playback and precise form match not tested.
- Sample guide per library page: reduced motion, scrub state, muscle map, form modes, mobile width. Guided cue before logging, synthetic set completion, snapshot and no page errors. tests/visual-coaching.py.
- Seven regression suites re-run on final source, all exit 0: migration/guided timer/equipment, calendar/sports/analytics/CSV, adaptive Coach, profile/program/conditioning, UI/theme/backup/undo, multiweek planner, lifecycle. Version assertions updated to 3.3.5; one wall-push-up SVG count assertion scoped to Form Check because static pair now persists; familiar Kesalahan umum label retained.
- tests/hardening-browser.py passed: escaped custom target, reduced motion, form pressed state, quota failure/retry, checkpoint unsupported context, 14 modules, timer cap, 500-snapshot smoke test and structural 60 pose pairs / 38 visual comparisons / 22 written-only.
- Node backup-crypto.test.cjs and local-first.test.cjs passed (native Web Crypto, mock IndexedDB and cache/fetch).
- Inspected sample Goblet Squat screenshot at 390 px, increased pilot viewbox framing; final SVG illustration remains schematic, not a motion-capture model. Visual inspection did not cover every individual pose.

## Pending / scope
- First-glance comprehension is a human acceptance criterion, not demonstrated by structural tests. Need user to interpret preparation, movement, return, breathing and error before playback. Seven main pilot figures redesigned and manually cropped; remaining 63 guides use prior schematic geometry with new instructions, not new professional human animations. Only the seven pilot guides have hand-placed directional arrows; remaining guides use movement caption/steps. 38/60 main visual form comparisons preserved, selected body region markers; 22/60 still textual correction only. Anatomical map labels localized; existing anatomy/classifications retained, not newly calibrated. No new original human video assets or embedded external player. No unsupported claim that all links have playable exact-variant video; external internet/provider access required. No professional biomechanical review, full accessibility/actual Android acceptance, actual storage, real service worker or browser encrypted backup lifecycle verification. V3.3 audit residual risks remain.

## Reproduce
Run python3 scripts/sync-embedded.py --check; node tests/backup-crypto.test.cjs; node tests/local-first.test.cjs; python3 tests/visual-coaching.py; python3 tests/hardening-browser.py; each tests/regression/*.py except fixtures.py. Python Playwright/Chromium required for development only; full Git history or exact AL_FIXTURES directory required for baseline fixtures.

## Mobile acceptance
Backup privately. Refresh main to 3.3.5. In Train or Library open Teknik & Instruksi, inspect static pair before animation. Explain setup, movement and return in own words; check breathing and caution. Open reference manually to compare the exact variation; never follow a variant that conflicts with available equipment or comfort. Check Guided mode next exercise and saved history. If a guide is confusing, report its exact name and what part was unclear. Preview at /preview/ stays isolated from live storage key; no import of actual backups. Same origin is not a separate security boundary.
