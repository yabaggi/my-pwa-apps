# postermaker patch v2026-12-29.2 (tabs + sliders)

Two changes in one patch:
1. Writing-area sliders widened 35% -> 90%, so text can fit a
   speech bubble near the top of a custom image.
2. Page split into 2 tabs:
   - Tab 1 (default) "Text & image": text, font file, built-in
     frame, background image upload.
   - Tab 2 "Preview & position": canvas preview on top, then font
     size/colour/bold, writing-area sliders, Save PNG / Reset.
   The preview stays visible while you adjust text position.

## Apply (Termux, inside the postermaker folder)
    cd ~/githubreps/my-pwa-apps/postermaker
    python3 patch_tabs.py

Backs up index.html to index.html.bak-tabs first.
Delete the backup before `git add .` so it is not committed.
Safe to run once; it refuses if already patched.

## Laughing-men wide bubble settings
left 8, right 8, top 4, bottom 74
