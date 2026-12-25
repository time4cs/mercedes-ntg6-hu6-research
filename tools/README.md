# Site generator

The `/docs` GitHub Pages site is generated from these scripts.

- `gen_i18n.py` — builds every page for all languages (homepage, Android Auto
  / CarPlay keyword pages, plain-language page, per-model pages, how-it-works,
  security research, status), plus
  `sitemap.xml`, `robots.txt` and `llms.txt`. Edit the templates and the
  translation dictionary `S` here, then run it.
- `extra_langs.py` — additional language packs merged in at run time
  (NL, PL, PT, TR, ZH, UK, CS, SV). Keys missing from a pack fall back to English.
- `plain_pack.py` — plain-language page, task list, measured data point and credits
  in all languages.

Regenerate:

    python3 tools/gen_i18n.py

Output goes to the `docs/` folder of the same checkout. Every page loads
`docs/home.css` (shared cinematic theme: backdrop, pill header, menus, buttons,
focus styles); interior pages add `docs/style.css` for their content components.
`docs/main.js` drives the animated background, count-up stats, mobile menu and
language menu. Header, hero and closing markup come from the shared `header()`,
`inner_top()` and `page_end()` helpers; screen-reader labels are in `A11Y`.
