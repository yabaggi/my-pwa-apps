#!/usr/bin/env python3
"""Ayah Finder landing page + settings button — v2026-12-28.1

Run inside your ayahfinder folder:
    python3 patch_landing.py

What it does (idempotent, keeps .bak-landing backups):
 1. Copies current index.html -> app.html, with the settings card hidden
    behind a new ⚙ Settings button (all existing behaviour unchanged).
 2. Writes a new index.html landing page (hero, like myjobandai) linking
    to app.html (recite/find) and read.html (المصحف).
 3. read.html back link ./ -> app.html.
 4. sw.js: adds app.html + read.html to the shell cache, bumps cache name.
Refuses to run if index.html does not look like Ayah Finder.
"""
import pathlib, re, shutil, sys

here = pathlib.Path.cwd()
index = here / "index.html"
if not index.exists():
    sys.exit("No index.html here — run inside your ayahfinder folder.")
html = index.read_text(encoding="utf-8")
if "AYAH FINDER" not in html and "Ayah Finder" not in html:
    sys.exit("index.html does not look like Ayah Finder — nothing changed.")
if "landing-hero" in html:
    print("Landing page already installed — nothing to do.")
    sys.exit(0)

def backup(p):
    b = p.with_suffix(p.suffix + ".bak-landing")
    if p.exists() and not b.exists():
        shutil.copy2(p, b)
        print("backup:", b.name)

# 1) app.html from current index, settings behind a button
app = html
if 'id="settingsBtn"' not in app:
    app = app.replace(
        '<div class="card settings">',
        '<button id="settingsBtn" type="button" aria-expanded="false" '
        'style="width:100%;padding:13px;border-radius:14px;border:1px solid #35574a;'
        'background:rgba(255,255,255,.05);color:var(--text);font-size:.95rem;cursor:pointer">'
        '⚙ Settings · الإعدادات</button>\n'
        '  <div class="card settings hidden" id="settingsCard">',
        1)
    app = app.replace(
        "</main>",
        "</main>\n<script>\n"
        "document.getElementById('settingsBtn').addEventListener('click', function () {\n"
        "  var c = document.getElementById('settingsCard');\n"
        "  var open = c.classList.toggle('hidden') === false;\n"
        "  this.setAttribute('aria-expanded', open);\n"
        "  if (open) c.scrollIntoView({behavior: 'smooth', block: 'nearest'});\n"
        "});\n</script>",
        1)
backup(here / "app.html")
(here / "app.html").write_text(app, encoding="utf-8")
print("wrote app.html (settings behind ⚙ button)")

# 2) landing index.html
landing = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0f2a22">
<link rel="manifest" href="manifest.json">
<link rel="icon" href="icon.svg">
<title>Ayah Finder — باحث الآيات</title>
<meta name="description" content="اتلُ جزءًا من الآية واسمع الآية كاملة، مع التفسير ومفردات الراغب، ومصحف للقراءة بخط يبقى كما اخترته.">
<meta property="og:title" content="Ayah Finder — باحث الآيات">
<meta property="og:description" content="اتلُ جزءًا من الآية واسمع الآية كاملة، مع التفسير ومفردات الراغب.">
<meta property="og:image" content="https://yabaggi.github.io/my-pwa-apps/ayahfinder/icon.svg">
<style>
:root{--bg:#0f2a22;--bg2:#173b30;--card:#1d4538;--gold:#e3c27a;--text:#f1efe6;--muted:#9db8ac}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{margin:0;min-height:100vh;background:radial-gradient(120% 80% at 50% 0%,var(--bg2),var(--bg));
 color:var(--text);font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
 display:flex;flex-direction:column;align-items:center;padding:36px 18px 24px;text-align:center}
.landing-hero{max-width:560px;width:100%}
.icon{font-size:64px;line-height:1}
h1{color:var(--gold);font-size:34px;margin:14px 0 4px;letter-spacing:.02em}
.sub{color:var(--muted);margin:0 0 8px;font-size:16px}
.lead{font-size:19px;line-height:1.9;margin:14px 0 22px}
a.btn{display:block;text-decoration:none;border-radius:16px;padding:17px;margin:12px 0;font-size:19px;font-weight:700}
a.primary{background:linear-gradient(145deg,#f0d28f,#c79d4a);color:#1b2a1f}
a.ghost{background:rgba(255,255,255,.06);color:var(--text);border:1px solid #35574a}
.features{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:22px 0;text-align:right}
.f{background:var(--card);border-radius:14px;padding:14px;font-size:15px;line-height:1.7}
.f b{color:var(--gold);display:block;margin-bottom:4px}
footer{color:var(--muted);font-size:13px;margin-top:auto;padding-top:20px}
</style>
</head>
<body>
<div class="landing-hero">
<div class="icon">🎙️</div>
<h1>باحث الآيات</h1>
<p class="sub">AYAH FINDER</p>
<p class="lead">اتلُ جزءًا من الآية بصوتك، واسمع الآية كاملة —<br>مع التفسير ومفردات الراغب الأصفهاني</p>
<a class="btn primary" href="app.html">🎙️ ابدأ التلاوة والبحث</a>
<a class="btn ghost" href="read.html">📖 المصحف — قراءة القرآن</a>
<div class="features">
<div class="f"><b>بحث بالصوت</b>تعرّف على الآية من تلاوتك أو بكتابة جزء منها</div>
<div class="f"><b>تلاوة كاملة</b>اسمع الآية بصوت العفاسي وتابع الآيات التالية</div>
<div class="f"><b>التفسير</b>السعدي وابن عاشور تحت الآية مباشرة</div>
<div class="f"><b>المفردات</b>ابحث عن معنى أي كلمة في مفردات الراغب</div>
</div>
</div>
<footer>باحث الآيات · يعمل دون اتصال بعد أول فتح · الإعدادات داخل التطبيق ⚙</footer>
<script>
if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(function(){});
</script>
</body>
</html>
"""
backup(index)
index.write_text(landing, encoding="utf-8")
print("wrote index.html (landing page)")

# 3) read.html back link -> app.html
read = here / "read.html"
if read.exists():
    r = read.read_text(encoding="utf-8")
    if 'href="./"' in r:
        backup(read)
        read.write_text(r.replace('href="./"', 'href="app.html"', 1), encoding="utf-8")
        print("read.html back link -> app.html")

# 4) sw.js shell + cache bump
sw = here / "sw.js"
if sw.exists():
    s = sw.read_text(encoding="utf-8")
    if "'app.html'" not in s:
        backup(sw)
        s = s.replace("'index.html',", "'index.html', 'app.html', 'read.html',", 1)
        s = re.sub(r"(ayah-finder-v)(\d+)",
                   lambda m: m.group(1) + str(int(m.group(2)) + 1), s, count=1)
        sw.write_text(s, encoding="utf-8")
        print("sw.js shell updated, cache bumped")

print("\nDone. Test locally, then git add index.html app.html read.html sw.js, commit, push.")
print("Undo: restore the .bak-landing files and delete app.html.")
