# Changelog

All notable changes to this project. Format based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), versions follow [SemVer](https://semver.org/). German version: [CHANGELOG.md](CHANGELOG.md).

## [1.12.1] – 2026-12-15

### Changed
- **Starts in your browser's language.** On the first visit the page now appears in the language of your browser: German for a German browser, otherwise English. A choice with **DE | EN** still applies and stays saved.

## [1.12.0] – 2026-12-15

### Added
- **“What's new?” in English.** In the English view the changelog now reads in English, all versions back to 1.0.0. The link at the bottom leads to the English file on GitHub.

## [1.11.0] – 2026-12-10

### Added
- **“⇄ Sync with storage” button** in the stock area (only visible if there is an inventory from the trade planner or the cockpit): copies the stored amounts of every Wikelo ingredient into “My resource stock”. What is in storage replaces the number you entered; ingredients without a storage entry stay as entered. Afterwards a note says “N taken from storage, M changed” with **Undo**. Syncing only happens when you press the button.

### Changed
- The switch **Include inventory** is gone: the storage no longer counts on top of the stock but comes in through the sync, so nothing counts twice. Each ingredient still says how much of it is stored where (“12 in storage: Levski 8 · …”).

## [1.10.2] – 2026-12-06

### Changed
- The fan notice now uses the wording CIG requires for fan works (Fankit Agreement, section 2.7: “This site is not endorsed by or affiliated with …”) instead of a sentence of our own; it names the rights holders Cloud Imperium Rights LLC and Ltd.

## [1.10.1] – 2026-12-06

### Changed
- Sources brought up to date: new file `QUELLEN.md` (data, terms, fonts), linked from the README and the page footer.
- Fan notice in the wording of the RSI terms of service (“Unofficial fan site … game content © CIG”). Until now the page had no such notice.

## [1.10.0] – 2026-12-02

### Added
- **Remember offers (rest of stage G3):** in the player cockpit, offer cards with missing ingredients have the button **☑ remember**. The missing ingredients of all remembered offers, added up and set against stock plus inventory, become reminders (“Basketball: 1 to go · Wikelo (R97 “Crimson Camo” Shotgun)”), with place to buy and price where the trade planner knows one. They follow the stock (`SCData.syncAuto`). Acquired offers do not count. Switching it off removes the open reminders.

## [1.9.0] – 2026-12-01

### Added
- **Include inventory (stage G3 of the “items” concept):** the planner reads the inventory of the trade planner or cockpit (`sc_inventar_v1`, same origin jaegerfeld.github.io, in the cockpit the same storage) and adds it to the stock you entered. Matching goes by the English name; 103 of 118 ingredients are in the game's catalogue, the rest (for example MG Scrip, comp boards) only count if they have the same name in the inventory. Each ingredient shows “+N in inventory” with the places. Offers, chips and the filter for what you have work with the sum. Wikelo asks for no quality, so every band counts.
  - Switch **Include inventory** (default: on); it appears as soon as there is an inventory. Changes in the inventory show up at once, also from another tab.

## [1.8.0] – 2026-11-30

### Changed
- **Next to “Load stock” you can see which file it was.** After loading “✓ Loaded: “SC_Wikelo_Bestand.json” (30.11., 21:10) · 42 resources”, after saving “✓ Saved to “…”” or “✓ Downloaded as “…””. The line stays after reloading the page; an unreadable file is listed there with ⚠ and its name. No browser shows a full path; what you see is the file name.
- An unreadable file is no longer remembered as the place to save to; “Save stock” then does not write into it.

## [1.7.2] – 2026-11-26

### Changed
- **This tool's address now redirects to the SC Cockpit.** The Wikelo Planner has moved into the [SC Cockpit](https://jaegerfeld.github.io/sc-cockpit/): Workshop (Wikelo). If you open https://jaegerfeld.github.io/StarCitizen-Wikelo-Planer/, you land in the matching area there; online your data is the same because cockpit and tool use the same browser storage.
- This page itself can still be reached: https://jaegerfeld.github.io/StarCitizen-Wikelo-Planer/app.html. Nothing has changed in the tool.

## [1.7.1] – 2026-11-22

### Fixed
- The hint on amounts now matches how it works: a single click on an ingredient row switches between 0 and 1 (it used to say “click +1”); +1 is on the **+** button. Corrected in the README too.

## [1.7.0] – 2026-11-21

### Added
- **“Manual + how-to” button in the header** (before “What's new?”): opens a dialog with tabs – quick guide, step-by-step tutorials and questions – in German and English; it follows the language setting even while it is open. The texts are in `ANLEITUNG.md` and `MANUAL.md` and are baked into the page like the changelog, so they also work in the offline copy.
- Shared header kit 4 (`kopfzeile.py`, byte-identical in all five tools); the small Markdown reader now also knows numbered lists.

## [1.6.3] – 2026-11-10

### Changed
- **“More tools” now also lists the new ship purchase planner.** The shared files `kopfzeile.py` and `sc_design.py` now apply to five tools.

## [1.6.2] – 2026-11-01

### Fixed
- **Ore prices are shown again.** The build reported “0 ore prices” because it discarded all prices above 100,000 aUEC/SCU as placeholders. But Jaclium, Saldynium and Sadaryx really sell for 0.5 to 34 million aUEC/SCU (Sadaryx confirmed by a screenshot in Orison on 28 Oct).

### Changed
- **Ore prices now come from star-head.de** instead of UEX, the same source as in the trade planner. The hint names the best place to sell with the date and the number of places to sell. No source reports a price for Carinite; there the hint stays empty.
- The choice “Prices: both / UEX only / star-head only” is removed. It was saved but had no effect.

## [1.6.1] – 2026-11-01

### Changed
- **Comments and docstrings** follow the standard of [situation-report](https://github.com/Jaegerfeld/situation-report): a header block with author, license and purpose in every source file, English docstrings in Google style with `Args`/`Returns`/`Raises`, `#:` comments on constants, one sentence above every JavaScript function of the page. Nothing changes in behaviour.
- `CONTRIBUTING.md` revised: now with the shared rules of all four SC tools (checks, comments, versions, shared files).

## [1.6.0] – 2026-11-01

### Added
- **Shared design** of all four SC tools in `sc_design.py` (identical in all four repositories, like `kopfzeile.py`): colours for light and dark, fonts (Rajdhani for headings, Exo 2 for text), buttons, input fields, focus frames, delete button style.
- **Phone and tablet:** on narrow screens (below 920 px) tools with several areas show tabs at the top instead of columns side by side; the main content comes first. On touch devices buttons, fields and checkboxes are at least 44 px. No more sideways scrolling at 390 px width; wide tables only scroll inside their frame.
- More compact header on the phone: the one-liner is cut to two lines, “More tools” folds out.
- **Light design** and a light/dark button; the choice is saved.
- Tabs on the phone: **Offers · My inventory**; the matching groups of the toolbar move along.

### Changed
- **Family colours and fonts** instead of navy/gold and Segoe UI; main buttons in turquoise as in the other tools, gold/amber stays the highlight colour.
- **Toolbar in three labelled groups:** View · Stock · Data. “clear” stands apart and is styled as a delete button (it still asks first).
- Amount buttons are 44 px on touch devices; the toolbar no longer scrolls along on narrow screens.

## [1.5.0] – 2026-11-01

### Added
- **“What's new?”** in the header: shows this changelog in a dialog, with the current version in the title and a link to the file on GitHub. The text is taken from `CHANGELOG.md` at build time and also works in the offline copy. Close it with Esc, a click outside or ✕.

### Changed
- **Uniform header** in all four SC tools (blueprint, Wikelo and trade planner, screenshot reader): kicker, title with version, one-liner, action row (language DE | EN with the active language visible, light/dark, “What's new?”, tool actions, “Load latest build”), a separate row “More tools” with the same targets in the same order, data line. The source is `kopfzeile.py`, identical in all four repositories.
- The control bar (mode, reputation, filters, stock, prices) is a toolbar of its own below the header that scrolls along. “What's new?” uses the shared dialog. There is no light/dark button because the Wikelo planner has no light design yet.

### Fixed
- The source of the button “Load latest build” still contained the leftover “lisieren”.

## [1.4.1] – 2026-10-25

### Added
- Header: links to the **trade planner** and the **guide overview** (jaegerfeld.github.io/sc-guides), so that you can get back to the overview page from every planner.

## [1.4.0] – 2026-10-25

### Changed
- **Updates run through GitHub:** the online version is rebuilt daily (05:00 UTC) with GitHub Actions; next to the HTML this creates a `data.json` with the same data (without your personal stock).
- **Button “Update data” → “Load latest build (GitHub)”:** loads the `data.json` of the last build from GitHub Pages instead of seeknd, `api.star-head.de/blueprint` and UEX directly from the browser. That spares the community sources (one request per day instead of one per click). It also works from the offline copy; a right-click resets to the built-in data as before. It tells you if you are already up to date.

## [1.3.1] – 2026-09-27

### Added
- **Switch button** in the header to the [blueprint planner](https://jaegerfeld.github.io/StarCitizen-Bauplan-Planer/) (sister tool for craftable blueprints).

## [1.3.0] – 2026-09-12

### Added
- **In-app changelog:** the button “🆕 What's new?” opens a window with this history of changes – baked into the HTML for offline use (the generator reads `CHANGELOG.md`), plus a link to the full version on GitHub.

### Fixed
- The procurement hint for ores promised “(price see below)” although there is currently no price (UEX only delivers placeholders for the new ores, which the plausibility filter discards). The addition is gone; a price is only shown if there really is one.

## [1.2.0] – 2026-09-11

### Added
- **Mark and hide acquired offers:** the button “✓ acquired” on every offer card marks a Wikelo product you already have and hides it. This is kept (in a `localStorage` key of its own) and saved along in the stock file. The header switch “show acquired” brings them back so that you can remove the mark. They are identified by the stable `mission_name` (not by the `id`, which depends on the position), so that the mark survives an in-app update; entries that can no longer be found after a refresh are kept and shown as a tooltip instead of being silently dropped.
- **Free choice of where to save:** where available (Chromium, secure context), saving and loading use the File System Access API, so that place and file name are up to you and a loaded file is written back when you save again (right-click on “Save” = choose a new place). Fallback to download/file choice where the API is missing (for example Firefox, `file://`).

### Changed
- The stock file format is extended to `{schema, inventory, acquired}`; the old flat `{name: menge}` is still read (backwards compatible). Generator and app read both formats.

## [1.1.1] – 2026-08-22

### Changed
- Reputation badges labelled more clearly: reward “reward +N rep” (green) versus requirement “needs rep N ⚠” (red) – previously both just “rep N”. DE + EN.

## [1.1.0] – 2026-08-22

### Added
- **In-app data update:** the button “Update data” loads offers (seeknd), blueprints (star-head) and ore prices (UEX) live in the browser – without a new build. The result is cached in `localStorage` with a schema version (separate from the stock); not fatal (if it fails, the existing data stays). Right-click = reset to the built-in data. The price source can be chosen (both / UEX / star-head).
- **Bilingual interface (DE/EN)** with a switch in the header; categories, sources and status are stable keys, labels are only localised when drawing.
- **Ore prices through UEX** (fills the gap at star-head) with a plausibility filter.

### Changed
- The preparation logic now lives once in the browser (`transform()`); the generator only bundles raw data. A golden diff confirms output identical to the previous version.

## [1.0.0] – 2026-08-22

### Added
- First public version of the **StarCitizen-Wikelo-Planer**.
- Standalone offline GUI (`SC_Wikelo_Planer.html`) – one file, no server, no installation.
- Clickable resource stock; amounts by +/− button, mouse wheel, right-click and steps with modifier keys (click +1 · Shift +10 · Ctrl +50 · Alt +100).
- **Quick entry** (command bar): for example `carinite 50` sets, `name +10` adds, with autocompletion and keyboard selection.
- Wikelo offers **graded by effort** (available now / 1 missing / 2 missing / 3+ missing), optionally grouped by type of item.
- **Effort stars weighted by amount** (1–5): sum of missing amount × cost of procurement per source, log-compressed (calibrated: “Wikelo Arrive” ≈ 1★, Idris ≈ 5★).
- Detail view “Get missing” per offer: blueprint recipes for craftable ingredients, conversion of Wikelo favours and currencies, hints on ore prices and places to buy.
- Reputation filter and hiding of retired offers.
- Keeping the stock: browser `localStorage` + **save/load as `SC_Wikelo_Bestand.json`**; an existing stock file is preloaded automatically on a new build.
- The generator `wikelo_planer_bauen.py` fetches offers (community Wikelo database) and blueprint recipes (star-head.de) and bakes them into the HTML.

### Experimental
- `experimental/ocr/` – groundwork with Windows OCR for reading the inventory. Currently blocked because the SC inventory only shows icons without names (see the README there).

[1.3.0]: https://github.com/Jaegerfeld/StarCitizen-Wikelo-Planer/releases/tag/v1.3.0
[1.2.0]: https://github.com/Jaegerfeld/StarCitizen-Wikelo-Planer/releases/tag/v1.2.0
[1.1.1]: https://github.com/Jaegerfeld/StarCitizen-Wikelo-Planer/releases/tag/v1.1.1
[1.1.0]: https://github.com/Jaegerfeld/StarCitizen-Wikelo-Planer/releases/tag/v1.1.0
[1.0.0]: https://github.com/Jaegerfeld/StarCitizen-Wikelo-Planer/releases/tag/v1.0.0
