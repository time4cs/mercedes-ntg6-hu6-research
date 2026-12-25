# Site generator

The `/docs` GitHub Pages site is generated from these scripts.

- `gen_i18n.py` — builds every page for all languages (homepage, Android Auto
  / CarPlay keyword pages, per-model pages, how-it-works, status), plus
  `sitemap.xml`, `robots.txt` and `llms.txt`. Edit the templates and the
  translation dictionary `S` here, then run it.
- `extra_langs.py` — additional language packs merged in at run time
  (NL, PL, PT, TR, ZH, UK, CS, SV). Keys missing from a pack fall back to English.

Regenerate:

    python3 tools/gen_i18n.py

`OUT` at the top of `gen_i18n.py` points at the `docs/` folder. Shared visual
theme lives in `docs/home.css` (cinematic homepage) and `docs/style.css`
(interior pages); `docs/main.js` drives the animated background, count-up
stats, mobile menu and language switcher.
