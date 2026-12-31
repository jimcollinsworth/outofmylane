# `PLANNING.md` — Active Backlog & Sprint Milestones

Active backlog and task tracking for `outofmylane`.

---

## Active Sprint: Lakefront Theme Cleanup & Lanes Architecture (v0.8.03)

- [x] Branch setup: `feature/lakefront-theme-cleanup` and version bump to `0.8.03`
- [x] Media directory structure (`content/media/` consolidated)
- [x] Pelican configuration updates (`pelicanconf.py`):
  - [x] Default status to draft
  - [x] Static paths configured (`media`, `extra`)
  - [x] Clean navigation (`Home`, `About`)
  - [x] Category renamed to Lanes URL structure (`lanes/{slug}.html`, `lanes.html`)
  - [x] Relocate lane definition directory to `content/lanes/`
  - [x] Pelican signal hook for merging `content/lanes/<lane>.md` and `content/tags/<tag>.md`
  - [x] Remove artificial `STARTER_LANES` to emit only lanes present in `content/lanes/`
  - [x] Remove `home.md` intro hook; featured posts serve top-of-index display
  - [x] Featured items signal hook (`featured: true`, limit 3)
  - [x] Type metadata mapping dictionary
- [x] Lakefront theme cleanup and template consolidation:
  - [x] Purge obsolete templates (`about-this-site.html`, `apps.html`, `prompt-history.html`, `links.html`, `photos.html`, `ideas.html`)
  - [x] Rebuild `base.html` matching reference screenshot header and clean footer
  - [x] Rebuild `index.html` with featured showcase and responsive post stream (single on small screen, double on big screen)
  - [x] Rebuild `page.html`
  - [x] Rebuild `article.html`
  - [x] Create starter `idea.html`
  - [x] Create starter `link.html`
  - [x] Create starter `photo.html`
  - [x] Create starter `chat.html`
  - [x] Rebuild `category.html` (Lane detail)
  - [x] Rebuild `categories.html` (Lanes overview)
  - [x] Rebuild `category_icon.html` with SVG provenance and type badges
  - [x] Create custom `404.html`
- [x] Restyle `style.css` to match reference screenshot typography and layout
- [x] Sample content: `content/posts/photo-lakeshore.md` with featured status and sunrise photo
- [x] Governance and rule updates:
  - [x] Add mandatory obvious placeholder rule to `AGENTS.md` and `.agents/agent_rules.md`
  - [x] Update `README.md`
  - [x] Create `JOURNAL.md`
  - [x] Create `PLANNING.md`
  - [x] Create `ROADMAP.md`
  - [x] Create `TESTING.md`
- [x] Build execution and verification:
  - [x] Run Pelican static build with `uv run pelican content -s pelicanconf.py -o output -d`
  - [x] Validate 0 broken links and 0 ghost content (8 pytest tests passing)
  - [x] Responsive inspection across mobile and desktop viewports
  - [x] Capture visual evidence for user walkthrough

## Active Sprint: GitHub Pages Automated Deployment (v0.8.04)

- [x] Configure production `publishconf.py` (`SITEURL = "https://jimcollinsworth.github.io"`)
- [x] Create GitHub Actions automated deployment workflow (`.github/workflows/deploy.yml`)
- [x] Version bump to `0.8.04` across manifests and configs
- [x] Update governance docs (`PLANNING.md`, `JOURNAL.md`)
- [x] Push to `main` branch to trigger GitHub Pages build and deployment (merged in v0.8.05)

## Active Sprint: Project Pages & Main Deployment (v0.8.05)

- [x] Create standalone published page `content/pages/ai-metronome.md` sourced from `d:\projects\ai-metronome\README.md`
- [x] Create standalone published page `content/pages/sensor-net.md` sourced from `jimcollinsworth/sensor-net`
- [x] Update `themes/lakefront/templates/index.html` and `themes/lakefront/templates/category_icon.html` to list published standalone pages on the index stream
- [x] Update `tests/test_pelican_e2e.py` and `tests/test_playwright_responsive.py` for `ai-metronome.html` and `sensor-net.html`
- [x] Bump version to `0.8.05` in `pyproject.toml`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`
- [x] Run Pelican static build (`0.13s`), `pytest` (`29 passed`), and capture visual verification screenshots
- [x] Merge `feature/update-pelican-skills` to `main` and push to `origin/main`

## Active Sprint: Relocate Project Posts & WIP Template (v0.8.05.01)

- [x] Move `ai-metronome.md` and `sensor-net.md` from `content/pages/` to `content/posts/` with `template: wip`
- [x] Add `themes/lakefront/templates/wip.html` and `wip` clock SVG icon in `category_icon.html`
- [x] Restore `themes/lakefront/templates/index.html` stream to `stream_articles`
- [x] Update `tests/test_pelican_e2e.py` and `tests/test_playwright_responsive.py` for `/posts/ai-metronome.html` and `/posts/sensor-net.html`
- [x] Bump version to `0.8.05.01` in `pyproject.toml`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`
- [x] Run Pelican build (`0.07s`), `pytest` (`29 passed`), capture root-artifact screenshots and `walkthrough.md`, and commit on `feature/update-pelican-skills`

## Active Sprint: Root Domain Deployment (`jimcollinsworth.github.io`, v0.8.05.02)

- [x] Set `RELATIVE_URLS = True` in `publishconf.py` so links and CSS resolve on `jimcollinsworth.github.io` and `jimcollinsworth.com`
- [x] Bump version to `0.8.05.02` in `pyproject.toml`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`
- [ ] Rebuild Pelican, run `pytest`, merge `feature/update-pelican-skills` into `main`, archive legacy `jimcollinsworth.github.io` `main`, push `main` to both repos, and disable Project Pages on `outofmylane`

## Active Sprint: Root-Level Project Routing & Multi-Viewport Snapshots (v0.8.05.03 - v0.8.05.04)

- [x] Fast-forward local `main` to `origin/main` (`0938a2b`) and create branch `feature/project-root-urls`
- [x] Add `type: project`, `url: <slug>.html`, and `save_as: <slug>.html` to `content/posts/ai-metronome.md` and `content/posts/sensor-net.md`
- [x] Add `route_projects_to_root` (`signals.content_object_init`) in `pelicanconf.py` and create `themes/lakefront/templates/project.html`
- [x] Update `tests/test_pelican_e2e.py` and `tests/test_playwright_responsive.py` for root-level project paths
- [x] Build Pelican output (`0.14s`, 3 articles, 1 page), run `pytest` (`29 passed in 7.27s`), and capture viewport-only (`full_page=False`) browser-framed sheets (4-up PDF/HTML sheets + 3-variation × 2-page summary PNG)
- [x] Persist `/learn` rules and skill notes to `AGENTS.md`, `.agents/agent_rules.md`, `.agents/skills/pelican-site-manager/SKILL.md`, and `TESTING.md`
- [x] Bump version to `0.8.05.04` in `pyproject.toml`, `uv.lock`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`, merge `feature/project-root-urls` into `main`, and push `main` to `origin`

## Active Sprint: Obsidian Image Embeds, Nested Post Discovery & Deploy (v0.8.05.05)

- [x] Move pasted PNG attachments from `draft/attachments/` into `content/media/images/` and point `.obsidian/app.json` `"attachmentFolderPath"` to `"content/media/images"`
- [x] Add `pelican-obsidian` (`git+https://github.com/jonathan-s/pelican-obsidian.git`) to `pyproject.toml` and `uv.lock` for GitHub Actions `uv sync`
- [x] Update `tests/test_pelican_e2e.py` to use `rglob("*.md")` so nested posts (`content/posts/projects/`, `content/posts/galleries/`) are recognized
- [x] Rebuild Pelican, verify `29` passing `pytest` checks, bump version to `0.8.05.05`, merge `feature/obsidian-images-update` to `main`, and push to `origin` and `root-pages` (`jimcollinsworth.github.io`)

## Active Sprint: Reads Page & Read Post Template (v0.8.06)

- [x] Create `content/pages/reads.md` (`template: reads`, `status: published`) with placeholder intro
- [x] Add `themes/lakefront/templates/reads.html`, `themes/lakefront/templates/read.html`, and `read` book SVG icon in `category_icon.html`
- [x] Add `Reads` (`/reads.html`) to `MENUITEMS` in `pelicanconf.py`
- [x] Update `tests/test_pelican_e2e.py` and `tests/test_playwright_responsive.py` for `reads.html`
- [x] Run Pelican build (`0.54s`), `pytest` (`31 passed in 7.62s`), and capture browser-framed 3×2 viewport contact sheet (`reads_3x2_summary.png`)

## Active Sprint: Header Swap & Featured Label Removal (v0.8.06.01)

- [x] Swap `Out of My Lane` (left-flush) and `Jim Collinsworth` (right-flush) in `themes/lakefront/templates/base.html`, both set to `font-weight: 700` in `style.css`
- [x] Remove visible `FEATURED` badge from `themes/lakefront/templates/index.html` while keeping internal `featured` selection
- [x] Bump version to `0.8.06.01` in `pyproject.toml`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`
- [x] Run Pelican build (`0.09s`), `pytest` (`31 passed in 5.45s`), capture 3×2 viewport contact sheet (`header_3x2_summary.png`), and commit on `feature/header-swap-no-featured`

## Active Sprint: 3-Tier Responsive Layouts & Mobile Hamburger Nav (v0.8.07)

- [x] Match `Jim Collinsworth` header font size/weight/tracking to `Out of My Lane` in `style.css`
- [x] Add pure-CSS `<details class="mobile-nav-dropdown">` hamburger menu in `base.html` for single-line mobile portrait header
- [x] Implement 3-tier `.home-layout` CSS grids in `style.css` (Phone Portrait compact shaded list, Phone Landscape 50/50 split, Tablet shaded left featured + right stream, Desktop shaded left featured + 2-column post stream)
- [x] Rebuild Pelican (`0.09s`), run `pytest` (`31 passed in 5.41s`), and verify 4×2 responsive viewport evidence (`layouts_4x2_summary.png`)

## Active Sprint: `/learn` Docs Consolidation & Content Guardrails (v0.8.07.01)

- [x] Condense `README.md` by >50% (171 -> 81 lines) focused on Obsidian authoring flow, Pelican routing, Lanes/Tags, template mapping, and maintainer CLI
- [x] Update `ROADMAP.md` with per-page/per-lane layout variants, template status, and Pixeltable/MIDI backlog
- [x] Codify hard text-immutability (never even fix a misspelling) and AI provenance + `summary:` disclosure guardrails across `AGENTS.md`, `.agents/agent_rules.md`, `.agents/skills/pelican-obsidian-bridge/SKILL.md`, and `.agents/skills/pelican-site-manager/SKILL.md`
- [x] Bump version to `0.8.07.01`, verify Pelican build & `pytest`, merge to `main`, push, and deploy

## Active Sprint: Obsidian Templates, 8 New Lanes & Gallery Template (v0.8.08)

- [x] Create `.obsidian/templates.json` and 4 minimal Obsidian templates in `.obsidian/templates/`: `post.md`, `read.md` (`type: book`/`paper`/`url`), `photo-gallery.md` (`template: gallery`), `project.md` (`type: project`, `template: project`)
- [x] Scaffold 8 new lanes in `content/lanes/` with bracketed placeholders: `art.md`, `science.md`, `history.md`, `law.md`, `gov.md`, `engineering.md`, `computing.md`, `music.md`
- [x] Add `gallery` to `TYPE_METADATA` in `pelicanconf.py`, SVG icon in `category_icon.html`, `themes/lakefront/templates/gallery.html`, and Lakefront `.gallery-*` responsive CSS grid in `style.css`
- [x] Update `themes/lakefront/templates/read.html` and `reads.html` to display `doi` and `type` (`book` / `paper` / `url`) badges when present
- [x] Update `tests/test_pelican_e2e.py` for dynamic lane parity and Obsidian template checks
- [x] Run Pelican build (`0.25s`), `pytest` (`32 passed`), and capture `full_page=False` multi-viewport contact sheet

## Active Sprint: Rename Content Directory to jim-blog & Read-Only Obsidian Boundary (v0.8.09)

- [x] Create `feature/rename-content-to-jim-blog`, update `.gitignore` for `**/.obsidian/workspace.json`, and unstage `jim-blog/.obsidian/workspace.json`
- [x] Merge `origin/main` (`v0.8.08.01`) into `feature/rename-content-to-jim-blog` and relocate `about.md`, `reads.md`, and 8 new lanes into `jim-blog/`
- [x] Update `pelicanconf.py` (`PATH = "jim-blog"`, `merge_lane_and_tag_metadata`), `.github/workflows/deploy.yml`, `Makefile`, `tests/test_pelican_e2e.py`, and `tools/*.py`
- [x] Codify read-only `jim-blog/` AI boundary and free-reign repo scope across `AGENTS.md`, `.agents/agent_rules.md`, `.agents/skills/pelican-obsidian-bridge/SKILL.md`, and `.agents/skills/pelican-site-manager/SKILL.md`
- [x] Update `README.md`, `TESTING.md`, `docs/pelican-testing-reference.md`, `ROADMAP.md`, `PLANNING.md`, and `JOURNAL.md`, and bump version to `0.8.09`
- [x] Build Pelican (`jim-blog`), pass `pytest` (32 checks), merge to `main`, push, and verify GitHub Pages deployment

## Active Sprint: `gallery_dir` Auto-Loader & Build-Time Pillow Resizing (v0.8.10)

- [x] Add `gallery_dir` signal hook (`collect_gallery_images` + `write_gallery_web_derivatives` via Pillow, `<= 1400px` JPEG, skipping `.ARW`/`.RAW`/`.DNG`) in `pelicanconf.py`
- [x] Update `themes/lakefront/templates/gallery.html` and `style.css` with responsive `.gallery-grid` (1/2/3 columns, `width`/`height` CLS prevention, `#contrast-toggle` compatibility)
- [x] Update `jim-blog/posts/galleries/photos-chicago-sunrises.md` (explicit user permission) to `template: gallery` and `gallery_dir: media/blog-chicago-sunrises` while keeping `photo_url`
- [x] Add `gallery_dir:` to `.obsidian/templates/photo-gallery.md`
- [x] Run Pelican build (`19.85s`), `pytest` (`35 passed in 22.40s`), and capture `full_page=False` 3×2 viewport contact sheet (`index.html` + `posts/photos-chicago-sunrises.html`)

## Active Sprint: Gallery Responsive WebP, Adaptive Grid & Zero-JS Lightbox (v0.8.11)

- [x] Emit `480w`/`900w`/`1400w` WebP derivatives alongside `1400px` JPEG fallback in `pelicanconf.py` with mtime skip check (`0.25s` incremental rebuilds)
- [x] Attach EXIF-oriented `lead_image_width`/`lead_image_height`, `is_portrait`, and `is_pano` metadata in `pelicanconf.py`
- [x] Update `gallery.html` and `photo.html`: hero `fetchpriority="high"` + explicit `width`/`height` (removed `loading="lazy"`), `<picture>` WebP `srcset` matching `640px`/`1080px` breakpoints, in-place checkbox full-screen zoom (click to open, click anywhere to close, zero duplicate DOM), and removed date figcaptions from gallery grid (`v0.8.11.02`)
- [x] Update `style.css`: full-width `.gallery-lead-figure` hero and full-width `.gallery-entries p`, zero card padding + tight `0.4rem–0.65rem` grid gaps, Option A dense grid (`grid-auto-rows: 260px`, `.is-portrait` `grid-row: span 2`, `.is-pano` `grid-column: span 2`), hover scale, `prefers-reduced-motion`, and in-place fixed full-screen zoom overlay
- [x] Add automatic SHA-256 `CSS_VERSION` query parameter (`style.css?v={{ CSS_VERSION }}`) in `pelicanconf.py` + `base.html` to prevent stale browser-cached CSS (`v0.8.11.03`)
- [x] Expand `tests/test_pelican_e2e.py`, verify `35 passed` + Playwright click-to-open/click-to-close zoom toggle, and capture viewport-only composite contact sheet (`index.html`, gallery hero/text, gallery grid, and full-screen zoom)

## Active Sprint: Standard Pelican Categories Loader (`v0.8.12`)

- [x] Create `feature/standard-categories` branch and verify merge status of all local/remote branches
- [x] Point `pelicanconf.py` category loader to `jim-blog/categories/`, switch to standard Pelican `CATEGORY_URL = 'category/{slug}.html'` and `CATEGORIES_URL = 'categories.html'`, and remove custom lane whitelist/featured-lane metadata hooks
- [x] Update Lakefront templates (`category.html`, `article.html`, `chat.html`, `gallery.html`, `idea.html`, `link.html`, `photo.html`, `project.html`, `read.html`, `wip.html`) to use `{{ SITEURL }}/{{ article.category.url }}` and `{{ SITEURL }}/{{ CATEGORIES_URL }}`
- [x] Update `tests/test_pelican_e2e.py` and `tests/test_playwright_responsive.py` for `categories.html` and `output/category/`
- [x] Bump version to `0.8.12` in `pyproject.toml` and `pelicanconf.py`, rebuild (`21.60s`), and verify `37 passed in 8.19s`

## Active Sprint: Gallery Hero-First Header Layout (`v0.8.12.01`)

- [x] Move hero `<figure class="single-photo-figure gallery-lead-figure">` above `<header class="post-header-full">` in `themes/lakefront/templates/gallery.html`
- [x] Remove back arrow, `article_icons`, `article.summary`, and `article.caption` from `gallery.html`, leaving only `<h1 class="post-title">` on the left and `GALLERY` + date on the right
- [x] Update `themes/lakefront/static/css/style.css` (`.site-container:has(.gallery-body) header.site-header` `margin-bottom: 0.25rem !important`, `.gallery-body` `margin-top: 0`, `.gallery-body .gallery-lead-figure` `margin: 0 0 0.85rem`)
- [x] Bump version to `0.8.12.01`, rebuild (`0.36s`), verify `37 passed in 8.28s`, and capture 3×2 viewport-only contact sheet

---

## Near-Term Backlog

- [ ] Authoring initial content notes for active Lanes: `taichi.md`, `ai.md`, `music.md`
- [ ] Minimal javascript - or toggle/debug - optional tracking and analytics
- [ ] Implement client-side audio player for MIDI/MP3 audio posts
- [ ] Add RSS / Atom feed generation for published posts once content volume grows
- [ ] Implement static search index (e.g. Pagefind or Stork zero-overhead search)
