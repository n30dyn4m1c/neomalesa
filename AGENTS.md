# AGENTS.md

Personal site and portfolio of Neo Malesa (neomalesa.com). Static HTML/CSS/vanilla JS served by
GitHub Pages from `main`, folder `/`. No build step, no package manager, no `node_modules`, no tests.
What you commit is exactly what ships.

## Commands

Nothing to install. There is no build, test suite or linter.

```bash
python3 -m http.server 8000             # preview at http://localhost:8000 (the game needs HTTP, not file://)
node --check js/main.js                 # syntax check
node --check js/game.js                 # ES module; fine for a syntax check
python3 .github/scripts/update_writing.py   # refresh writing.json + writing-data.js from Medium RSS (needs network)
python3 .github/scripts/update_now.py       # refresh now.html Exploring block from the GitHub profile README (needs network)
# Validate JSON-LD in index.html after editing <head>:
python3 - <<'EOF'
import re, json
for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', open('index.html').read(), re.S): json.loads(b)
print("JSON-LD ok")
EOF
python3 -m json.tool writing.json                  # validate an edited JSON file
grep -l topbar -r --include=*.html .               # pages that carry the shared top bar
grep -rn "INTERIM" --include=*.html .              # placeholder copy still waiting for Neo
```

Where Playwright + Chromium are available, use them for screenshots at 360px and desktop widths.

## Layout and architecture

- `index.html` — home: seven sections I–VII (Start Here, Work, Engagements, Writing, Background, Interlude, Correspondence).
- Index pages live in folders as `<name>/index.html` (`writing/`, `dataviz/`, `resources/`, `experience/`,
  `engagements/`, `subscribe/` with its `thanks/` and `confirmed/` pages); one-off data stories in `dataviz/<slug>/`. `now.html` and `404.html` sit at root.
- `css/style.css` — the only stylesheet (~4500 lines): tokens at the top, then components by section.
- `js/main.js` — the only shared script, loaded by every page except `404.html`. `DOMContentLoaded` runs a list of `init*`
  functions, each wrapped in try/catch and each returning early if its elements are absent. Add new behaviour
  as another guarded `initX()` appended to that list; never assume an element exists.
- `js/game.js` — three.js interlude, ES module, dynamically imported by `initGame()` only when the reader starts it.
  Beacon text is the `BEACONS` array at the top.
- `assets/vendor/` — self-hosted GSAP, ScrollTrigger, three.js. GSAP is loaded only on `index.html`; code must
  check `hasGsap()` and degrade without it.
- Mailing list: forms with `data-signup` post to Kit (`KIT_FORM_ID` at the bottom of `main.js`).
- Composer (`initBrief`, `INTENTS`) only builds a `mailto:` / clipboard text; nothing is sent or stored. Links
  with `data-intent="role|project|advice|question|other"` or `index.html?about=<intent>#connect` preset its subject.

## Conventions and hard constraints

- NEVER add a framework, bundler, `package.json`, CDN script, Google Fonts link, analytics or other third-party
  runtime request. Vendor any new library into `assets/vendor/` and load it only on the page that needs it.
- All asset and page links are **relative** (`../css/style.css`, `../../js/main.js`, `../index.html`) so the site
  works from disk and under `github.io/neomalesa/`. Match the depth of the page you are editing. The exception
  is `404.html`, which uses root paths (`/favicon.svg`) because it is served at any depth.
- The topbar, footer and `<head>` boilerplate are duplicated in every page (no includes). A change to shared chrome
  must be made in every HTML file that has it (command above); `404.html` and the `dataviz/<slug>/` story pages
  have their own markup, so check them by hand.
- Pages must read fully with JS off: `<html>` gets class `js` from an inline script, and hidden/animated states are
  scoped under `.js ...` in CSS. Keep that pattern for any new reveal. All motion goes behind
  `prefers-reduced-motion` (see `prefersReducedMotion()` and the CSS media queries).
- New pages: add a `<url>` to `sitemap.xml`, a canonical URL, OG/Twitter meta, and the same favicon/font preload block.
- Images: ship `.webp` (plus a `-1080.webp` variant for large charts) with explicit `width`/`height`; work-card
  thumbnails are 720×450 in `assets/images/work/`.
- Home section numerals appear twice each (rail `.rail__list` and heading `data-ghost` + `.section__index`); keep
  them sequential. Subsections are indexed `II.i`, `II.ii`.

## Copy and voice

- Read `STYLE_GUIDE.md` before writing or editing any visible copy: first person ("I") in prose, British
  spelling, no hype words, calls to act of three words or fewer, every section ends in a next step. Machine-read
  fields (`<meta>`, JSON-LD) stay in third person.
- Mark placeholder copy with `<!-- INTERIM: Neo to rewrite -->` directly above it. Install Neo's text verbatim,
  changing only mechanics (entities, British spelling). Never invent facts such as a WhatsApp number.
- `POSITIONING_PLAN.md` is only **partly implemented**. Do not treat it as a description of the site; check the
  code. For a plan step, follow its rules (one PR per priority tier) and locate targets by id/class, not line number.
- Do not write new marketing prose on your own initiative; Neo supplies copy. Only change mechanics when installing it.
- Data stories cite checked primary sources only — no Wikipedia, no Gazette.

## Generated files (do not hand-edit)

- `writing.json` and `writing-data.js` are overwritten weekly by `update-writing.yml`. To add a post Medium's feed
  misses, add it to `writing-pinned.json` (`title`, `url`, `date` as RFC-822 or `""`, `excerpt`).
  If you change the post schema, update both `update_writing.py` and the `render` closure in `initWriting()`.
- `now.html`: the block between `NOW-EXPLORING:START/END` and the `NOW-UPDATED` date are rewritten by
  `update-now.yml`; edit only outside those markers. Building/Writing on that page are hand-edited.
- Both workflows run Mondays and also on push to `main` when their script changes; they commit straight to `main`,
  so pull before pushing.
- The fetch scripts need network access and rewrite tracked files. Commit those changes only if that is the task.
- Never commit `__pycache__/` (one `.pyc` is already tracked by mistake; there is no `.gitignore`).

## Verification before you finish

1. `node --check` on any edited JS; JSON-LD check above if `<head>` changed; `python3 -m json.tool` on edited JSON.
2. Serve locally and load every page you touched plus the home page; browser console must show no `failed:` errors.
3. Check at 360px width, with reduced motion emulated, and with JS disabled (content still visible).
4. If you touched links or paths, open the page from a subfolder to confirm relative paths resolve.
5. For composer/CTA changes: `?about=project#connect` etc. preset the right chip and subject.

## Git and deploys

- Work on a branch and open a PR to `main`; merging deploys immediately. Keep commits scoped and messages in the
  imperative ("Add …", "Fix …"), matching existing history.

## Other docs

- [docs/DECISIONS.md](docs/DECISIONS.md): what Neo has decided. Read it before starting, and add an entry when Neo makes a decision.
- `README.md` — features, file structure, hosting and DNS, how to add posts and edit the home page.
- `STYLE_GUIDE.md` — voice, mechanics and visual identity.
- `POSITIONING_PLAN.md` — repositioning plan (see Copy and voice).
- `SITE_REVIEW.md` — dated site review; check the code before acting on it.
