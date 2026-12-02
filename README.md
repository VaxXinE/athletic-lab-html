# Athletic Lab — Installable HTML Edition v1.8.2

Standalone workout tracker, separate from the native Athletic Lab project. No build step, server-side database, external JavaScript dependencies, or service worker. Manifest-based installation is supported by compatible browsers over HTTPS; no offline guarantee.

## Features
Training tracker, warm-up and cool-down, schematic exercise animations, muscle maps and form checks, routine customization, analytics, progressive overload assistant, personal records, training history, JSON backup and restore.

## Run locally
Open index.html in a modern browser, or run `python3 -m http.server 8000 --bind 127.0.0.1` and visit http://localhost:8000/. Local file storage and installation depend on browser restrictions.

## GitHub Pages and installation
Publish main / (root) through Settings > Pages. Open https://vaxxine.github.io/athletic-lab-html/ in Chrome on Android, reload after deployment, then menu > Add to Home screen > Install. On iOS Safari, Share > Add to Home Screen, enable Open as Web App if available. Standalone display is requested by the manifest; actual install eligibility depends on browser/device. If unavailable, Create shortcut remains an option.

The manifest uses relative id, start_url and scope, display standalone, and PNG icons 192 and 512 px; existing favicon and Apple touch icon remain. No service worker or caching policy is added. Internet access is required for reliable reload.

## Privacy and backup
Public source excludes private historical training records. Data remains in localStorage under the unchanged key `athletic-lab-v18-local-1`, schema version 1. Export JSON before updating, switching browser/origin/device, installing, or clearing data; import via History if needed. Backups contain private plaintext data; do not commit them. No application-level encryption, authentication or cloud sync.

## Verification and limitations
The local v1.8.1 baseline was matched to its Git blob SHA. The only HTML changes are three version label replacements and the manifest link; application logic remains identical. Node syntax check, manifest structure and PNG dimension checks passed. Chromium 390px viewport: synthetic v1.8.1 set logging and session snapshot, reload into v1.8.2 using a mocked localStorage contract, and Train/Analytics/Routine/History navigation passed with no uncaught page errors. HTTPS navigation was blocked by the test environment; real storage persistence, browser installability, hosted runtime, and actual mobile standalone launch remain unverified. Exercise visuals are schematic, not professional biomechanical validation.
