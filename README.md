# Athletic Lab — HTML Edition v1.8.1

Standalone workout tracker, separate from the native Athletic Lab project. No build step, server-side database, external JavaScript dependencies, service worker, or PWA installation required.

## Features
Training tracker, warm-up and cool-down, schematic exercise animations, muscle maps and form checks, routine customization, analytics, progressive overload assistant, personal records, training history, JSON backup and restore.

## Run locally
Open index.html in a modern browser, or run `python3 -m http.server 8000 --bind 127.0.0.1` from the repository and visit http://localhost:8000/. Browser restrictions may affect local file storage.

## GitHub Pages and mobile shortcut
1. Open repository Settings > Pages.
2. Under Build and deployment, choose Deploy from a branch, main, / (root), and Save.
3. After Pages confirms publication, open the URL displayed in Settings. Expected URL: https://vaxxine.github.io/athletic-lab-html/
4. Android Chrome: menu > Add to Home screen > Create shortcut (labels vary). iPhone Safari: Share > Add to Home Screen; use the normal shortcut option if offered.

SVG favicon and 180px Apple touch icon are included; actual launcher appearance depends on the browser and OS. Offline reload is not guaranteed.

## Privacy and backup
Public source intentionally excludes private historical training records. Training data is stored in browser localStorage, not transmitted to a backend; it is not application-encrypted. Export JSON before switching browser, origin, device, or clearing site data. Import JSON through History. Backup files contain private plaintext data; do not commit them. The source is public, and no authentication or cloud synchronization is provided.

## Verification and limitations
The original v1.8.1 HTML was adapted by removing the embedded historical reference and adding shortcut metadata/icons. JavaScript syntax and targeted privacy pattern checks were performed on the adapted source. Hosted runtime, storage persistence, mobile shortcut appearance and mobile acceptance testing remain unverified. Exercise visuals are schematic, not professional biomechanical validation. This is a nonproduction personal prototype, not a medical or coaching service.
