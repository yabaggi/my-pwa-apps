# Stats Report — mobile app

A mobile-friendly, single-file web app version of `stats_report.py`
(version **2026-12-21.5**). Vanilla HTML/CSS/JS, no libraries, no build step.
It works fully offline: your data never leaves the device.

## Use it

- **On your phone:** open `index.html` in the browser. That is the
  hero/landing page; its buttons open `app.html`, the analyser itself
  (same split as the «مهنتي والمساعد الذكي» app). The analyser starts
  with the R `women` sample already analysed, and has a Home link back.
- **Load your data** three ways:
  - *Choose CSV file* (file picker)
  - drag & drop a CSV onto the dashed box (desktop)
  - paste CSV text and tap *Analyse pasted data*
- **Built-in samples:** `women` (the exact R dataset, 15 rows),
  a deterministic synthetic sales set (60 rows: date, city, temperature,
  humidity, sales), and a small synthetic iris-like set (3 species × 12).
- **View data & choose columns** (new in 2026-12-21.1): after loading,
  step 2 shows a scrollable preview of the data (first 10/20/50/100 rows
  or all) and a tick-box for every column, labelled with its detected
  type and missing-value count. Tick/untick columns there or in the
  preview table header; *Select all*, *Select none* and *Numeric only*
  buttons are provided. The analysis below re-runs immediately using
  only the ticked columns, so you can drop an ID, a name, or any column
  you do not want in correlations and regression. Excluded columns are
  greyed out in the preview. If you untick the current regression
  target, the target falls back to the last ticked numeric column.
- **Regression target:** pick which numeric column to predict;
  changing it re-runs everything. Default is the last numeric column,
  same as the Python script.
- **Copy interpretation** copies the plain-English findings as text.
- **Share / save report** (when the phone supports sharing files) saves
  the full report through the Android share sheet and works every time.
  **Download report HTML** also saves it as one standalone HTML file,
  but mobile Chrome blocks further downloads from the same page after
  the first unless the user allows multiple downloads in Chrome
  settings (Site settings → Additional permissions → Automatic
  downloads) — and Chrome does not tell the user. So after the first
  download the app explains this, and tapping Download again reloads
  the page with your data and column choices kept (sessionStorage,
  this tab only) so Chrome allows another download. Users who changed
  the Chrome setting can tap "My Chrome allows multiple downloads" to
  skip the reload. **Open report in new tab** is a third route.

CSV parsing handles quoted fields, commas and escaped quotes inside quotes,
`NA` / empty / `null` / `-` / `?` as missing, and comma, semicolon, tab or
pipe delimiters (auto-detected from the header row).

## What it computes

Same logic and rules as `stats_report.py`, ported to JavaScript:

- Column type detection: numeric / categorical / date
- Per column: mean, median, mode, quartiles, IQR, variance, std, CV,
  skewness, kurtosis, percentiles, IQR outliers, histogram;
  frequencies + entropy for categories; range/month/weekday for dates
- Every pair: Pearson + Spearman correlation with p-value, regression
  formula; group stats + one-way ANOVA (F, p, eta-squared) with boxplots;
  cross-tab + chi-square (p, Cramér's V, small-expected-count warning);
  date-vs-numeric trend and percent change
- Correlation matrix for all numeric columns
- Multiple regression with intercept, coefficients, standard errors, t,
  p-values, overall F, R² / adjusted R², and VIF — named like R's
  `summary(lm(...))` so you can compare line by line
- Rule-based plain-English interpretation (offline, no AI), including
  significance wording, skewness/spread/outlier/missing-value notes,
  correlation-vs-causation caution, and VIF warnings
- SVG charts with `viewBox` so they scale on phone screens: histograms,
  bar charts, scatter plots (ticks, axis labels, point values when
  ≤ 30 points, regression formula), boxplots (median, n per group)
- Dark mode follows your phone via `prefers-color-scheme`

P-values use the same incomplete beta/gamma implementations as the Python
script. Verified against R: t = 2.0, df = 10 → p = 0.0734;
F = 4.0 (2, 20) → p = 0.0346; chi-square 5.991, df = 2 → p = 0.0500.
On `women`: r = 0.995, `weight = 3.45 x height - 87.52`, R² = 0.991 —
identical to the Python output.

## Add it to GitHub Pages (`my-pwa-apps`)

Your existing repo is `yabaggi/my-pwa-apps`, with the job app in
`myjobandai/`. Add this app as a sibling folder, e.g. `stats/`:

```sh
# in Termux, inside your my-pwa-apps clone
mkdir -p stats
cp ~/storage/downloads/stats-app/index.html stats/
cp ~/storage/downloads/stats-app/app.html stats/
cp ~/storage/downloads/stats-app/README.md stats/
git add stats/index.html stats/app.html stats/README.md
git commit -m "Add Stats Report mobile app"
git push
```

After Pages rebuilds (about a minute) it is live at:

```
https://yabaggi.github.io/my-pwa-apps/stats/
```

No other files are needed; the app is `index.html` (hero) + `app.html` (analyser).

## Make it installable (PWA)

Optional, same pattern as your `myjobandai` PWA changes. Add to the
`stats/` folder:

- `manifest.json` with **relative** paths (important in a subfolder):
  `"start_url": "./index.html"`, `"scope": "./"`, plus 192×192 and
  512×512 icons so Chrome offers *Install app*
- `sw.js` caching `./index.html` and `./app.html` so both open offline after the first visit
- two lines in `index.html`: a `<link rel="manifest" href="manifest.json">`
  in the head and a small service-worker registration script

Keep your own `index.html` edits when updating: future versions of this app
should be merged in, not blindly overwritten, so your PWA lines survive.

## Files

| File | What |
|---|---|
| `index.html` | Hero/landing page, links to the app |
| `app.html` | The analyser (UI + statistics engine + charts) |
| `README.md` | This file |
