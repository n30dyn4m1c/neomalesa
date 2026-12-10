# Site Review & Strategic Recommendations — neomalesa.com

**Reviewed:** 10 December 2026 (against `main` at `53689b4` and live `neomalesa.com`)

---

## Explicit Assumptions

1. **Primary commercial goal (2026+):** Per `POSITIONING_PLAN.md`, the site’s primary job is shifting from general reputation/job-seeking to **closing client work through Abide Tech**—specifically **data storytelling/visual reports** (as the proven, lower-friction entry offer) and **custom software/systems** (as the higher-value engagement)—while Neo continues full-time as software development lead at UPNG.
2. **Audience mix:** Dual audience of PNG/Pacific institutional decision-makers (universities, NGOs, donors, ministries, local enterprises) and remote/international organisations looking for Pacific domain expertise or publication-grade data storytelling, plus a secondary community of PNG students, developers, and readers.
3. **Engineering philosophy:** Vanilla HTML/CSS/JS, zero runtime third-party trackers/CDNs, and GitHub Pages static deployment are intentional brand values (not accidental limitations) and should be preserved unless a trade-off clearly justifies a lightweight dev-time addition.
4. **External story repos:** This repository and its live assets were audited directly; external story repos (`pacificdatavizchallenge26`, `png-calls-to-resign`) are referenced from their live URLs and `POSITIONING_PLAN.md`.

---

## 1. Executive Summary

`neomalesa.com` is already in the top tier of personal technologist sites on craft, restraint, and originality: its dark-slate-and-brass editorial aesthetic, zero-tracker vanilla architecture, on-demand three.js Pacific outrigger game, and publication-grade PNG data journalism make it genuinely memorable. Its core weakness is **strategic and operational disconnect**: the live site still opens like a job-seeker’s cold institutional dossier, shares an outdated white-background Open Graph card calling Neo an *"Algorithmic Trader"*, hides its strongest visual proof behind wireframe SVGs and unattributed story pages, and currently ships a broken automated `Now` page parser plus raw AI-credit pollution in its Medium excerpts. Executing—and strengthening—`POSITIONING_PLAN.md`, fixing the live automation/attribution leaks, and adding real systems proof will turn an impressive portfolio into a high-trust client conversion engine.

### Top 5 Recommendations

1. **Fix live brand leaks immediately (OG image, `now.html` parser, Medium excerpts, and story attribution):** Regenerate the stale light-mode `"Algorithmic Trader"` `assets/og-image.png`, repair `.github/scripts/update_now.py` (which currently mangles 8 items into one run-on span on `now.html`), clean Unsplash/AI-credit noise out of `.github/scripts/update_writing.py`, and put topbar branding + commission CTAs onto the standalone `dataviz/` pages (and backlinks on the external story repos).
2. **Execute `POSITIONING_PLAN.md` P1–P2—with one strategic upgrade:** Shift to first-person voice, lead with **Data Stories + Custom Software**, demote Hiring, add WhatsApp—but **do not hide the PNG local-ownership thesis** purely in Background. Reframe it as a durability credential (*lean systems built for real-world constraints, owned by the people who run them*).
3. **Close the "Systems proof" gap:** Section II.ii (`Systems`) currently links to a generic resume list (`UPNG`), a single bullet on `now.html` (`Klower’s — In build`), and a 2017 Messenger bot (`Eternal Realm`). Publish **1–2 concise engineering case studies** (problem, constraint, architecture diagram, handover outcome) and replace the abstract wireframe SVGs on the top two Data Story cards with real visual previews.
4. **Eliminate conversion friction in the Composer & `subscribe/` flows:** Resolve the `mailto:` dead-end (surface WhatsApp + one-click Copy + webmail fallback alongside email), route the 3D game’s victory button into `#connect` instead of raw `mailto:`, fix the JS-off HTTP 405 bug on `form[data-signup]`, and make `engagements/index.html` genuinely prospect-ready rather than a duplicate of Home Section III.
5. **Preserve no-build runtime while adding zero-dependency Python guardrails:** Keep 100% vanilla HTML/CSS/JS in production, but inject static fallback HTML for Writing (fixing JS-off & SEO), drop or defer the 115 KB synchronous GSAP payload where native CSS/`IntersectionObserver` suffices, split/prune the 97 KB monolithic `css/style.css`, and add a tiny stdlib Python CI validator to stop broken automation commits or metadata drift across the 12 HTML files.

---

## 2. Current Strengths

- **Unmistakable editorial aesthetic:** The `#0d0f12` slate + `#c5a880` brass palette, self-hosted `Cormorant Garamond` + `Spectral` pairing, engraved ghost Roman numerals, and warm brass-toned portrait (`assets/images/neo_profilepic-800.webp`) harmonize seamlessly. It feels nothing like a generic Tailwind/Next.js developer template.
- **Rare, publication-grade data journalism:** Looking directly at `assets/images/work/pngpm-ages-thumb.webp` and `assets/images/work/png-passport-thumb.webp`, the visual hierarchy, annotations (*"Cairns · 850 km (Visa required)"* vs *"Lima · 14,600 km (Visa-free)"*), and primary-source rigor are genuinely *Economist* / *Our World in Data* caliber—backed by the **Grand Pacific Prize (Pacific Dataviz Challenge 2026)**.
- **Disciplined privacy-first engineering:** Zero third-party runtime requests on page load, self-hosted `.woff2` subsets (~90 KB total across 4 files), responsive WebP `<picture>` with `fetchpriority="high"` LCP preloading on the hero portrait, and WCAG AA/AAA-compliant token contrast (`#e2e8f0` on `#0d0f12` = 15.6:1; `#c5a880` = 8.5:1; `#8a909c` = 6.0:1).
- **Thoughtful progressive enhancement & lazy 3D architecture:** Scoping hidden reveal states under `.js` with `onerror="document.documentElement.classList.remove('js');"` (`index.html`), guarding every `init*()` in `try/catch` (`js/main.js`), respecting `prefers-reduced-motion` throughout, and lazy-loading the 692 KB `three.module.min.js` only on user click (`js/main.js`) reflect serious engineering judgement.
- **High-craft cultural originality:** The Port Moresby live clock (`initClock`), brass swell canvas (`initSwell`), and *Light the Islands* Pacific outrigger game (`js/game.js`) anchor the site in a specific place and identity instead of generic tech tropes.
- **Self-awareness already documented:** Having `STYLE_GUIDE.md`, `AGENTS.md`, and `POSITIONING_PLAN.md` shows unusually strong strategic discipline.

---

## 3. Critical Analysis by Dimension

### 3.1 Positioning, Messaging, and Differentiation

- **Conflicting identity across touchpoints:**
  - **Hero (`index.html` L204–210):** Opens with a manifesto (*"Builds the systems institutions run on — in Papua New Guinea, by Papua New Guineans"*) and buries the **Grand Pacific Prize 2026** third in the credentials line.
  - **Start Here (`index.html` L294–318):** Defaults to **`i Hiring` — *"For hiring managers and search firms"* / *"A team lead who still writes the code."*** That immediately frames Neo as a job applicant rather than a consultant/studio founder.
  - **Social link preview (`assets/og-image.png`):** A **critical, unnoticed brand leak**—the live 1200×630 OG card is an old white-background design reading **"Technologist · Consultant / Algorithmic Trader"**. Every share on LinkedIn, WhatsApp, Slack, or X contradicts the site’s institutional positioning. Even `POSITIONING_PLAN.md` missed this file.
  - **JSON-LD & Experience (`index.html` L124–126, `experience/index.html` L111–112):** Lists *"Ichimoku Trading Analysis"*, *"Algorithmic Trading"*, and *"Gold Trading"* alongside *"Institutional Technology Strategy"*, creating trust friction with institutional procurement buyers.
- **The pronoun-free "House-of-Cards" voice backfires:** `STYLE_GUIDE.md` mandates pronoun-free, declarative fragments (*"Leads… Directs… That is the work."*). In 2026, impersonal, subjectless aphorisms read as either overly theatrical or LLM-generated. `POSITIONING_PLAN.md` rightly retires this rule in favour of a grounded first-person voice.
- **Critique of `POSITIONING_PLAN.md` itself (blind spots to tighten before shipping):**
  1. *Don’t over-mute your sharpest differentiator:* Moving the PNG local-ownership conviction solely to Section V (`Background`) avoids manifesto fatigue, **but** risks making the hero (*"I turn data into stories people read to the end, and build the lean software institutions run on"*) sound interchangeable with thousands of global data freelancers. Keep **constraint-hardened Pacific ownership** as a *functional buyer benefit*, not a slogan: organisations get systems built to survive real operational constraints and run by their own teams without vendor lock-in.
  2. *The Systems half of "two offers" has almost no public proof yet:* Leading with Data Stories while naming Custom Software works only if a Systems buyer finds proof when they click. Right now, clicking UPNG goes to a 3-role resume, clicking Klower’s goes to a bullet on `now.html`, and Eternal Realm is from 2017.
  3. *AI-disclosure register clash:* Transparent disclosure in data stories builds credibility, whereas `now.html` L107 (*"Articles on PNG technology, researched with Grok"*) and `writing.json` L30 (*"Compiled by Grok (X AI)and Claude (Anthropic)"*) make Neo’s thought leadership look outsourced to chatbots.

### 3.2 Design, Visual Identity, Typography, and Aesthetic

- **Visual whiplash in Section II.i (`Data Stories`):** The two static graphics (`assets/images/work/pngpm-ages-thumb.webp`, `assets/images/work/png-passport-thumb.webp`) are bright off-white paper rectangles sitting inside dark `#161820` cards right next to monochrome dark-wireframe SVG cards (*The Ocean Knows First*, *Told to Quit*). Worse, the **flagship Grand Pacific Prize winner** looks like an abstract placeholder wave instead of showcasing its rich interactive visuals.
  - *Fix:* Give *The Ocean Knows First* and *Told to Resign* real cropped dark-toned screenshots/art frames (720×450 WebP), and give light-paper chart thumbnails a subtle inset dark mat/vignette or frame padding so all four Data Story plates feel visually curated together.
- **Topbar collision with hero portrait on desktop:** Because `.hero__portrait` rises to `y = 0` inside `.hero` while `.topbar` is fixed and transparent at scroll `y = 0` (`css/style.css` L225–254), top-right navigation links and the primary CTA sit directly over the portrait’s warm ochre background and inset brass border. Adding a subtle top gradient scrim over `.hero__portrait` or slight topbar backdrop blur at rest solves this cleanly.
- **Mobile hero above-the-fold squeeze:** At `max-width: 899px` (`css/style.css` L225–236), `.hero__portrait` uses `order: -1; aspect-ratio: 1 / 1; max-height: 60vh;`, pushing Neo’s name, value proposition, and CTAs down past ~400px on a 375px phone screen. Capping mobile portrait height to ~`36–40vh` (with `object-position: center 22%`) puts the name, claim, and primary CTA immediately in view on mobile.
- **All-serif micro-UI & missing `tabular-nums`:** `Cormorant Garamond` + `Spectral` are gorgeous at display and body sizes, but uppercase tracked `0.68rem` micro-labels, form inputs, and live numerical readouts (Port Moresby clock, counting stats, 3D game timer/distance) slightly lose optical crispness. Adding `font-variant-numeric: tabular-nums` to `.stats__figure`, `.hero__clock`, `.connect__clock`, and `#game-time` / `#game-dist` stops jittering digits without adding any new font.
- **Design-token documentation drift:** `STYLE_GUIDE.md` L110 documents muted gold `#7E5F18`, whereas `css/style.css` L56 actually uses `#c5a880` brass.

### 3.3 Content Architecture, Storytelling, and Information Hierarchy

- **Long home page with delayed personal narrative:** `index.html` is 895 lines spanning Hero → Ticker → Thesis + Stats → I. Start Here → II. Work (11 cards) → III. Engagements (6 areas + 3 steps) → IV. Writing (+ Email Signup) → V. Background → VI. Interlude → VII. Correspondence. By the time a prospect reaches **Background**, they have scrolled ~75% of the page only to find two sparse sentences (`index.html` L655–660). Meanwhile, the compelling arc—*UPNG tutor → analyst programmer → MSc in South Korea (Handong) → UPNG lead → Grand Pacific Prize → Abide Tech*—is fragmented across tabs and subpages.
- **Thin / redundant index pages:**
  - `engagements/index.html` repeats the exact same five areas and three "How It Begins" steps from Home Section III with almost zero added depth. If Neo sends `/engagements/` to a prospective client, it currently gives them nothing they couldn’t read on the homepage (no sample deliverables, engagement shapes, handover terms, or FAQs—precisely why `POSITIONING_PLAN.md` Step 15 proposes "Plain Terms").
  - Clicking **Systems** cards on the homepage leads to dead-end summaries (`experience/` or `now.html`) rather than project pages.
- **Orphaned viral landing pages:** `dataviz/pngpm-ages/index.html` and `dataviz/png-passport/index.html` are the pages most likely to be shared directly on social/WhatsApp, yet **neither has `<header class="topbar">`, author attribution at the top, or a commission CTA**. A visitor arriving on a viral chart has to scroll past three 2160×2700 graphics + Sources + Signup to discover who made it.
- **Credibility details out of sync:**
  - **Title mismatch:** `index.html` L390 and `dataviz/index.html` L114 say *"Told to Quit. Almost No One Does."*, while the live story is *"Told to Resign. Almost No One Does."*
  - **Source-rule violation:** `dataviz/png-passport/index.html` L88 cites Wikipedia despite `AGENTS.md` L70 explicitly requiring *"checked primary sources only — no Wikipedia, no Gazette."*
  - **Inflated headline metric:** Claiming **`11 · Tools released free to the public`** (`index.html` L268) when 8 of the 11 are shared Gemini Gem / ChatGPT links (`resources/index.html` L83–140) risks undermining trust with technical buyers who expect 11 engineered tools. Split into **3 open-source apps/tools** and **8 AI thinking frameworks** (or lead with concrete outcomes: *1 Grand Pacific Prize*, *4 PNG Data Stories*, *3 Open Apps*, *8 Years Publishing*).

### 3.4 UX, Navigation, Interactivity, and Conversion Paths

- **Default intent mismatch:** On page load, Start Here activates **`Hiring`** (`data-path="role"`), while the Composer at the bottom defaults to **`A project`** (`value="project" checked`, `index.html` L784).
- **`mailto:` conversion cliff:** The composer’s live preview and copy button (`js/main.js` L808–904) are clever, zero-backend craftsmanship. However, `window.location.href = 'mailto:...'` fails silently for a huge share of desktop webmail users (Gmail/Outlook in browser without a registered OS handler) and mobile users—yet the UI displays `"Opening email"` regardless (`js/main.js` L872).
  - Adding **WhatsApp** (`POSITIONING_PLAN.md` Step 10) is a major win for PNG/Pacific clients.
  - Adding a quiet `"Open in Gmail"` / `"Copy the message"` fallback alongside `"Open in email"`—or a privacy-minimal form endpoint (e.g., Formspree/Cloudflare Worker/Postmark webhook if Neo ever relaxes zero-third-party on form submit, just as Kit is already used for `subscribe/`)—eliminates silent drop-offs.
- **Unconnected 3D game reward loop:** `js/game.js` L603 dispatches `crossing:complete` and `js/main.js` L900–903 appends `(All six beacons lit in X:XX.)` to the composer—yet the game’s own victory button `#game-signal` (`js/game.js` L597–600) bypasses `#connect` and triggers a raw `mailto:` link. Pointing `#game-signal` to `#connect` (presetting the composer with the crossing time) completes the loop cleanly.
- **Navigation model split:** Desktop has three different navigation layers: an auto-hiding topbar (6 home-section anchors), a floating Roman-numeral right rail (`I`–`VII`), and a footer nav (8 pages—the only place `Now`, `Subscribe`, `Data Visualisations`, `Resources`, `Experience`, and `Engagements` appear as direct page links). On subpages, clicking topbar items jumps back to `index.html#section` rather than peer index pages.
- **JS-off breakage in `subscribe` form:** In `index.html` L633 and `dataviz/pngpm-ages/index.html` L127, `form[data-signup]` sets `action="subscribe/" method="post"`, and `js/main.js` L1030–1036 rewrites `form.action` to `https://app.kit.com/forms/10178356/subscriptions` (also running outside `DOMContentLoaded`). With JS disabled, submitting sends a `POST` to GitHub Pages’ static `/subscribe/`, returning **HTTP 405 Method Not Allowed**. Putting the Kit action URL directly in HTML fixes JS-off submission immediately while keeping zero runtime third-party requests until the user intentionally clicks Subscribe.
- **Scroll-reveal latency:** In `js/main.js` L94–125, `duration: 1.1s` with `start: 'top 90%'` means brisk scrollers briefly hit blank areas before cards fade in. Tightening to `duration: 0.65s`, `y: 16`, `start: 'top 96%'` keeps the calm editorial feel without making content feel sluggish.

### 3.5 Technical Quality (Code, Performance, A11y, SEO, Maintainability)

| Area | Specific Finding (Repo / Live Evidence) | Severity |
|---|---|---|
| **Live Automation Bug** | `now.html` L85–92 is **visibly broken in production**: `.github/scripts/update_now.py` L48–59 splits only on `·`/`&middot;` and greedily matches `<sub>(.*?)</sub>`, mashing 8 Exploring entries into one `<span class="now__when">` string and printing `<li>24 entries</li>` under *Recently explored*. | **Critical** |
| **JS-off Content Loss** | `<ul class="writing__list" id="writing-list">` is empty in `index.html` L626 and `writing/index.html` L79. With JS disabled (or for non-JS crawlers), the Writing section shows **zero posts**, contradicting `README.md` L27. | **High** |
| **Medium Excerpt Pollution** | `.github/scripts/update_writing.py` L94–97 strips HTML blindly from `content:encoded`, injecting `"Photo by Janis Rozenfelds on Unsplash"`, `"Screenshot of EA code on Github"`, and `"Compiled by Grok (X AI)and Claude (Anthropic)"` into `writing.json`. | **High** |
| **SEO / Social Metadata** | Stale white `"Algorithmic Trader"` `assets/og-image.png` (285 KB); `og:image`, `og:description`, and `twitter:card` missing on `dataviz/index.html` and `now.html`; `twitter:card` missing on 6 other subpages; `og:locale` is `en_US` instead of `en_GB`/`en_PG`; no `Article`/`Dataset` JSON-LD on `dataviz/` story pages; stale `lastmod` dates in `sitemap.xml` L11. | **High** |
| **Payload & Render Cost** | `css/style.css` is **97.2 KB (4,302 lines)** loaded on every page (with dead `.timeline` styles + orphaned `.timeline` GSAP hook in `js/main.js` L169–185); `gsap.min.js` + `ScrollTrigger.min.js` add **115.6 KB of synchronous `<script>`** on `index.html` without `defer`; `body::after` fixed SVG `feTurbulence` noise overlay (`css/style.css` L138–147) adds mobile GPU compositing cost. | **Medium** |
| **3D Game Performance** | `js/game.js` L238–247 updates `91 × 91 = 8,281` sea vertices on the CPU every frame (~25k `Math.sin` calls/frame) and allocates `new THREE.Vector3()` per frame inside `step()` (`js/game.js` L735, L742). Reducing `SEA_SEGMENTS` to `56` (or moving waves to a 10-line vertex shader) and reusing a module-level `Vector3` cuts CPU/GC dramatically on phones. | **Medium** |
| **Accessibility** | Missing `.skip-link` and `<header>` navigation on `dataviz/pngpm-ages/index.html` and `dataviz/png-passport/index.html`; `setTimeout(..., 1100)` focus steal in `initBrief()` (`js/main.js` L892); no `Escape` key shortcut to exit/pause the 3D game cleanly. | **Medium** |
| **Repo & No-Build Hygiene** | Shared topbar/footer/head duplicated across 12 HTML files (already drifting); `404.html` L12–17 uses root-absolute `/assets/...` paths (breaks on `github.io/neomalesa/`); no `.gitignore`, and `.github/scripts/__pycache__/update_writing.cpython-313.pyc` is tracked in Git. | **Medium** |

### 3.6 Unique Features — How Effectively They Are Leveraged

- **Data Stories (Crown Jewel — Under-monetized):** Easily the single highest-signal asset on the site. Currently leaking traffic because external repos don’t link back to `neomalesa.com`, on-site story pages lack topbar/author headers and commission CTAs, and homepage cards hide the best interactive pieces behind wireframes.
- **3D Interlude (*Light the Islands* — Delightful but Siloed):** Brilliant concept (a Pacific outrigger connecting dark islands into a lit brass network—a literal visual metaphor for Neo’s PNG systems conviction) and impeccably lazy-loaded. Currently sits near the bottom as a novelty whose six beacon toasts echo cold resume bullets. Rewriting the six beacons as **first-person milestones** (UPNG → Handong/Korea → Grand Pacific Prize → Abide Tech) and wiring victory directly into the `#connect` composer makes it an unforgettable narrative device.
- **Free Tools (`resources/`) — Mixed Signal:** Grouping *UPNG GPA Calculator* (a real student utility) and *Photo Sphere* (an Android app) with 8 shared Gemini/ChatGPT links and an MT5 Gold Bot creates category confusion. Separating **Open-Source Software** from **AI Thinking Prompts** (and moving the trading bot off the home page, as `POSITIONING_PLAN.md` Step 16 suggests) sharpens credibility.
- **Now Page (`now.html`) & GitHub Actions Automation — High Potential, Fragile Execution:** Weekly zero-dependency GitHub Actions syncing Medium + GitHub Profile README is smart—**but** committing scraped HTML straight to `main` without sanity assertions shipped broken markup live. Adding a strict schema/count check (fail fast instead of committing corrupted output) makes automation safe.

### 3.7 Personal vs. Professional Balance and Long-Term Sustainability

- **Current tension:** The site swings between **overly austere institutional marble** (pronoun-free "Presidential dossier") and **unfiltered tinkerer logs** (*"Qwen uncensored local models"*, *"Opus 5.5 optimizing PC"*, *"Algorithmic Trader"* OG card, *"Chutzpah Mirror"*).
- **Better model — Intentional Zoning:** Preserve Neo’s polymathic range (mathematics, PNG history, language preservation, AI workflows, 3D graphics)—that range is what makes him human and memorable. Separate zones cleanly:
  - **Zone 1 — Commercial Front Door** (`OG card`, `Hero`, `Start Here`, `Work`, `Engagements`, `Composer`): Crisp, trustworthy, outcome-led client positioning for Abide Tech & data storytelling.
  - **Zone 2 — Human Depth & Lab** (`Background`, `Writing`, `Now`, `Interlude`, `Resources/AI Lab`): Warm first-person voice, intellectual curiosity, open experiments, and PNG cultural detail.
- **Long-term sustainability of no-build:** Keep **zero runtime frameworks/bundlers**—this site will still load cleanly in 2036. However, maintaining 12 copy-pasted HTML files by hand is already causing metadata and chrome drift. The pragmatic middle ground (explicit trade-off): add a **~100-line zero-dependency Python helper** in `.github/scripts/` (using only stdlib, just like `update_writing.py`) that (a) validates metadata, relative links, JSON-LD, and `now.html` structure on every PR, and (b) optionally syncs shared `<!-- CHROME:TOPBAR -->` / `<!-- CHROME:FOOTER -->` blocks and static Writing HTML—still zero `node_modules`, zero build pipeline required to serve from disk.

### 3.8 Opportunities to Stand Out vs. Typical Developer Portfolios

1. **Make "Low-Bandwidth, Zero-Tracker Craft" an explicit proof point:** Most developers claim they build lean systems on a 3 MB React site full of trackers. Adding a quiet 2-line **Colophon / Technical Note** in the footer or `engagements/` (*"Built in plain HTML/CSS/JS, zero trackers, readable with scripts off — the same restraint I bring to institutional software in PNG"*) turns your architecture into a sales argument.
2. **Publish 2 "Editorial Architecture Notes" for Systems:** Present UPNG’s in-house systems (within confidentiality bounds) and Klower’s Moodle+SIS in the exact same publication-grade visual diagram language as your data stories: *Context → Constraint → Architecture SVG → Handover & Ownership*. Almost no developer portfolio bridges data journalism aesthetics with systems engineering case studies.
3. **Interactive Data-Story Mini-Teaser or "How It Was Made" Drawer:** Pair *The Ocean Knows First* card with both a real visual thumbnail and a direct link to the behind-the-scenes essay (*"What I Learned About El Niño While Building This Project"*), showcasing process, source verification, and storytelling craft—not just final screenshots.
4. **Upgrade the Composer into a Micro-Brief Assistant:** Keep it 100% client-side, but add optional quick-toggle scope chips when `A data story` or `A system` is selected (e.g., *Have a dataset / Need research*, *Static report / Interactive story / Dashboard*) that auto-format a crisp, executive-ready brief for Email, WhatsApp, or Copy.
5. **Claim the PNG Civic Data Niche via SEO/GEO:** Adding `Dataset` / `Article` JSON-LD + clean OG images + static HTML essays turns `neomalesa.com` into the canonical search and AI-assistant source for Papua New Guinea data journalism.

---

## 4. Prioritized Recommendations

| # | Recommendation | Impact | Effort | Priority / Tier | Notes & Trade-offs |
|---|---|---|---|---|---|
| **1** | **Regenerate `assets/og-image.png`** in dark slate/brass matching the new Data Storytelling + Custom Software positioning (kill `"Algorithmic Trader"`), and add missing OG/Twitter tags to `dataviz/`, `now.html`, and subpages. | **Very High** | **Low** (<1 hr) | **P0 — Immediate** | Highest ROI fix; immediately upgrades every LinkedIn, X, and WhatsApp share. |
| **2** | **Fix `.github/scripts/update_now.py` & `.github/scripts/update_writing.py`:** repair `now.html` item parsing + add sanity assertions; strip `<figcaption>` / Unsplash / raw AI-credit boilerplate from Medium RSS excerpts; inject static Writing `<li>` HTML into `index.html` and `writing/index.html` for JS-off & SEO. | **High** | **Low** (1–2 hrs) | **P0 — Immediate** | Fixes a visible live bug on `now.html`, cleans excerpt noise on the home page, and makes Writing truly JS-off readable. |
| **3** | **Add topbar/author bar + commission CTA to `dataviz/pngpm-ages/` & `dataviz/png-passport/`** (and add `neomalesa.com` backlinks to external repos `pacificdatavizchallenge26` and `png-calls-to-resign`); replace Wikipedia citation in `png-passport` with IATA/Timatic or primary government sources; fix `"Told to Quit"` → `"Told to Resign"`. | **Very High** | **Low** (1–2 hrs) | **P0 — Immediate** | Captures the highest-intent organic traffic you already generate. |
| **4** | **Execute `POSITIONING_PLAN.md` P1 + P2 (revised):** Switch to first-person voice, lead Hero & Start Here with Data Stories + Custom Software, add WhatsApp + Copy/webmail resilience to Composer, fix `form[data-signup]` HTML `action` for JS-off, and keep PNG local-ownership framed as a durability credential rather than burying it. | **Very High** | **Medium** (1–2 days, incl. Neo’s copy) | **P1 — Core Repositioning** | *Trade-off:* Requires Neo to supply authentic first-person copy (don’t leave `INTERIM` AI prose live for long) and a WhatsApp business number. |
| **5** | **Upgrade Work visuals & hero polish:** Replace wireframe SVGs on *The Ocean Knows First* & *Told to Resign* with real dark-framed visual previews; mat the light chart thumbnails; fix desktop topbar-over-portrait overlap; cap mobile hero portrait height so CTA is above the fold; add `tabular-nums`. | **High** | **Low–Med** (2–4 hrs) | **P1 — Visual Polish** | Immediately elevates first-5-second perception on both desktop and mobile. |
| **6** | **Build 1–2 concise Systems Case Studies + flesh out `engagements/` ("Plain Terms"):** Document UPNG (in-house architecture & ownership) and Klower’s Moodle+SIS (once shipped or as an architecture preview) with clean diagrams, plus buyer FAQs on `engagements/` (how UPNG + Abide Tech coexist, handover, IP ownership, AI disclosure). | **Very High** | **Medium** (1–2 weekends) | **P2 — Conversion Depth** | Closes the single biggest credibility gap for higher-ticket software contracts. |
| **7** | **Refactor `resources/` taxonomy & refine `Interlude` loop:** Separate *Open-Source Apps (3)* from *AI Thinking Frameworks (8)*; adjust the `"11 Tools"` thesis stat so it never over-promises; rewrite *Light the Islands* beacons in first person and wire `#game-signal` into `#connect`; optimize `game.js` sea loop & per-frame `Vector3` allocations. | **Medium** | **Low–Med** (3–4 hrs) | **P2 — Craft & Cohesion** | Turns two clever features into cohesive brand assets. |
| **8** | **Lightweight performance & maintainability hygiene:** Add `.gitignore` and `git rm --cached` the tracked `.pyc`; fix `404.html` relative paths; add `defer` (or replace GSAP with native CSS/IO to shed 115 KB JS); prune unused `.timeline` CSS/JS; add a tiny stdlib Python PR check script (JSON-LD, meta tags, broken relative links, `now.html` sanity); add `Article`/`Dataset` JSON-LD to `dataviz/` pages. | **Medium** | **Medium** (3–5 hrs) | **P3 — Sustainability** | *Trade-off:* Dropping GSAP saves 115 KB and simplifies JS, at the cost of rewriting the word-lit thesis scrub (~25 lines of vanilla scroll listener / CSS scroll timeline). |

---

## 5. Quick-Win Implementation Ideas

1. **30-minute repo & live-bug cleanup PR:**
   - Remove `.github/scripts/__pycache__/update_writing.cpython-313.pyc` from Git tracking and add a minimal `.gitignore` (`__pycache__/`, `*.pyc`, `.DS_Store`).
   - Update `form[data-signup]` HTML `action` attributes in `index.html`, `subscribe/index.html`, `dataviz/pngpm-ages/index.html`, and `dataviz/png-passport/index.html` directly to `https://app.kit.com/forms/10178356/subscriptions`, and fold the signup initializer into `DOMContentLoaded` in `js/main.js`.
   - Wire `#game-signal` in `js/game.js` L597 to close fullscreen / scroll to `#connect` with the crossing time prefilled instead of bypassing the composer.
2. **Repair `.github/scripts/update_now.py` + add a fail-safe:**
   - Update `parse_items()` to match the current HTML structure of `n30dyn4m1c/n30dyn4m1c/README.md` (splitting on `<br>`, `<li>`, or repeated `<sub>` blocks, not just `·`), strip summary lines like `"24 entries"`, and abort with non-zero exit if any single `when` string exceeds 40 characters so malformed markup can never auto-commit to `main`.
3. **Clean `.github/scripts/update_writing.py` + static HTML injection:**
   - Strip `<figure>...</figure>` and `<figcaption>...</figcaption>` *before* stripping remaining HTML tags (eliminating Unsplash/screenshot credits), filter lines starting with `"Compiled by"` / `"Written with assistance"` / `"Research compiled"`, and write the top 3 posts between `<!-- WRITING-HOME:START/END -->` markers in `index.html` (and all posts into `writing/index.html`).
4. **Dark-mode `assets/og-image.png` refresh:**
   - Render a 1200×630 dark `#0d0f12` slate card with `#c5a880` brass rule, Neo’s portrait on the right, `NEO MALESA` in `Cormorant Garamond`, and a crisp two-line subtitle: *"Data Storytelling & Custom Software / Port Moresby · Papua New Guinea · Grand Pacific Prize 2026"*.
5. **10-line CSS polish wins in `css/style.css`:**
   - Add `font-variant-numeric: tabular-nums;` to `.stats__figure, .hero__clock, .connect__clock, .game__hud`.
   - Cap mobile `.hero__portrait` to `max-height: 38vh;` under `@media (max-width: 899px)` so the hero heading and primary CTA sit above the fold on 360–375px phones.
   - Add a subtle top gradient scrim (`linear-gradient(180deg, rgba(13,15,18,0.72) 0%, rgba(13,15,18,0) 24%)`) on `.hero__portrait::after` so topbar nav links remain crisp over the portrait on desktop.

---

## 6. Open Questions for Neo

1. **Strategic primary buyer (next 12 months):** Between **PNG/Pacific institutional clients** (ministries, universities, local corporates, donor-funded NGOs) and **international/remote data-storytelling commissions**, which one is higher priority—and does Abide Tech already have a registered business profile / WhatsApp Business number ready to publish?
2. **UPNG boundary & public proof:** What specific non-sensitive outcomes from UPNG (e.g., student/staff scale served, legacy vendor cost replaced, systems maintained in-house) can be stated publicly in a 1-page architecture case study without crossing employer policy?
3. **Klower’s Axiological Institute timeline:** When is Klower’s Moodle + SIS expected to launch, and will the client allow a named case study and short quote?
4. **Personal handle vs. institutional brand:** LinkedIn, X, and GitHub all use `n30dyn4m1c` (and `README.md` includes `$N30`). Do you want to keep `n30dyn4m1c` as a deliberate personal signature across channels, or transition client-facing channels (LinkedIn, custom email like `hello@neomalesa.com` or `neo@abidetech.pg`) to your real name?
5. **Zero-backend vs. frictionless enquiry:** Since you already use Kit for mailing-list POSTs on `/subscribe/`, are you open to a zero-tracker static form endpoint (or keeping 100% client-side Email + WhatsApp + Copy, accepting slightly higher desktop webmail friction)?
6. **Public `Now` page curation:** Should `now.html` continue auto-syncing raw daily AI model tinkering from your GitHub profile README, or should `update_now.py` only sync a curated subset (or move raw tinkering to a separate `"Lab / Notes"` block)?
7. **Story title & rules check:** Should `"Told to Quit. Almost No One Does."` be updated everywhere to `"Told to Resign. Almost No One Does."`, and do the Pacific Dataviz Challenge 2026 rules permit adding a subtle `"Neo Malesa · neomalesa.com"` footer link on `pacificdatavizchallenge26`?

---

## Self-Check Against Success Criteria

- **Specific, evidence-based, and critical:** Every strength and flaw cites exact files, line numbers, assets, and contrast/size figures (including newly uncovered issues not in `POSITIONING_PLAN.md`, such as the stale `"Algorithmic Trader"` OG image, live `now.html` parser corruption, Medium excerpt noise, JS-off Writing/signup gaps, and `png-passport` Wikipedia citation).
- **Prioritized, actionable, and faithful to the vanilla/no-build philosophy:** Recommendations are tiered (`P0`–`P3`) with explicit Impact/Effort ratings and preserve the zero-framework runtime while offering a realistic stdlib Python guardrail option for maintainability.
- **Explicit trade-offs and assumptions:** Assumptions are stated upfront; trade-offs (PNG sovereignty vs. global appeal, zero-backend `mailto:` vs. conversion rate, GSAP vs. native CSS, copy-paste chrome vs. Python sync helper) are called out directly.
- **Self-contained and immediately useful:** Follows all six required sections cleanly with concrete next steps Neo can execute immediately.
