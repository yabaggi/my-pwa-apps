# Ayah Finder landing page patch v2026-12-28.1
Run inside ~/githubreps/my-pwa-apps/ayahfinder :
  python3 ~/storage/downloads/patch_landing.py   (adjust path)
Creates app.html (your current app, settings behind ⚙ button),
new landing index.html, read.html back link -> app.html,
sw.js shell + cache bump. Backups: *.bak-landing. Idempotent.
Then test, git add index.html app.html read.html sw.js, commit, push.
