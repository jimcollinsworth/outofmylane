# `JOURNAL.md` — Project History & Architectural Decision Records (ADRs)

Chronological record of milestones, architectural decisions, user steering, and technical refactorings for `outofmylane`.

---

## 2026-10-04 — Lakefront Theme Cleanup, Starter Templates & Lanes Pipeline Overhaul

> [!NOTE] User Instructions & Guidance:
> - *"need to clean up theme, AI put in too much actual content from the previous site, there should not be any more content in the site then is in the \content directory, right now i just have content\pages\about.md, but i see broken links for photos and others in the generated site. no categories, tags, links, archives, nothing should exist in the lakefront template or site. Should be Home About on menu. Home page should have short description/text/summary and then a list of all/any posts, of which there are currently none."*
> - *"style is a little off, attach a screen shot of previous site. fix up the lakeshore theme, fix styling and remove any and all content that isn't in the about page or home page now (you can fix up home.md now with summary and single list for small screen and double list for big screen)"*
> - *"give me simple templates to start with - too many in there now to start with, will circle back later for the complex ones like apps and gallery. For now lets start with page, post, idea, link, photo, chat."*
> - *"base.html shouldn't have all those page links in the footer, just about (and home). its a list generated from the pages. If needed the template should code for the empty edge cases."*
> - *"status should default to draft, not published"*
> - *"category will be used as my 'lanes' a key orientation of the site (and me), some starter ones would be 'ai', 'taichi', 'music', 'science', 'photography', 'art', 'crafts', 'diy'..."*
> - *"like the provenance concept - me, mine, ai, ours, theirs, lets simply make it a tag (with tag page override/enhance)"*
> - *"need a way to author prose and other content for specific tags/categories... from the /content/categories directory... (don't generate AI content for missing things, in fact add agent rules to always use obviously placeholder text instead of generating content, unless asked)."*
> - *"add custom 404 page - match theme"*
> - *"consider/how do we handle images, videos, midi and other files... In a media directory? next to the posts? what does pelican expect, what do we need"*

### Problem & Diagnosis
1. An earlier AI session had introduced hardcoded mock content directly into `themes/lakefront/templates/` (e.g., mock photo hero, mock "recent links" with fake AI books, dead links in the footer to ungenerated pages like `apps.html`, `photos.html`, `prompt-history.html`).
2. The UI styling diverged from the clean, open, typography-driven benchmark provided in the author's reference screenshot.
3. Category pages were unstyled and did not allow merging custom human-authored Markdown prose or introductory explanations.
4. Draft status was not defaulted, risking premature publication of working notes.
5. Media directory standards were undefined across Obsidian embeds and Pelican static copying.

### Root Cause & Technical Analysis
- Pelican's default behavior creates categories solely from article metadata tags without associating standalone Markdown documents or intro copy.
- The lakefront templates contained static HTML fixtures instead of relying solely on items present in `content/`.
- `pelicanconf.py` had `STATIC_PATHS` unspecified, preventing structured subfolders (`media/images`, `media/audio`, `media/video`) from being mirrored to `output/`.

### Solution & Standard Procedure
1. **Branch & Version**: Created working branch `feature/lakefront-theme-cleanup` and bumped version to `0.8.02` in `pyproject.toml`.
2. **Ghost Content Purge**: Removed all hardcoded mock content, unused templates (`about-this-site.html`, `apps.html`, `prompt-history.html`), and purged broken links from `base.html`.
3. **Starter Templates**: Consolidated templates to `page.html`, `article.html`, `idea.html`, `link.html`, `photo.html`, `chat.html`, and `404.html`.
4. **Header & Footer Restructure**: Realigned `base.html` to mirror the reference screenshot: prominent author name on left, horizontal nav below it, site moniker on the right in muted gray, separated by a crisp 1px rule. Footer strictly limited to Home and About plus accessibility toggles.
5. **Responsive Home Stream**: Configured `index.html` to pull intro text from `content/pages/home.md` and display a clean post list that adapts to a single column on mobile and a two-column grid on desktop/TV displays, with clean empty-state handling for 0 posts.
6. **Lanes & Tags Prose-Merge Hook**: Implemented a Pelican signal handler (`merge_lane_and_tag_metadata`) in `pelicanconf.py` that merges frontmatter and Markdown body from `content/categories/<lane>.md` and `content/tags/<tag>.md` into Pelican `Category` and `Tag` objects (`category.name`, `category.title`, `category.summary`, `category.intro_html`).
7. **Draft by Default**: Configured `DEFAULT_METADATA = {'status': 'draft'}` in `pelicanconf.py`.
8. **Media Directory Architecture**: Structured `content/media/` (`images/`, `audio/`, `video/`, `docs/`) with `STATIC_PATHS = ["media", "extra"]`. Deleted redundant `content/attachments/` directory to maintain a single canonical media source.
9. **Mandatory Placeholder Rule**: Codified the rule into `AGENTS.md` and `.agents/agent_rules.md` requiring obvious placeholder text (e.g. `[Placeholder summary]`) for missing content, strictly prohibiting fabricated AI prose.
10. **Featured Content Pipeline**: Implemented `collect_featured_items` signal in `pelicanconf.py` scanning pages, articles, categories, and tags for `featured: true` or numeric order, capped at 3 items. Populated user's sample post `content/posts/photo-lakeshore.md` pointing to `content/media/images/sky-clouds.jpg`.
11. **Governance Documentation**: Updated `README.md`, `PLANNING.md`, `ROADMAP.md`, and this journal.

---

## 2026-10-05 — Pure Content-Driven Lanes, Directory Relocation & Featured Showcase Primacy

> [!NOTE] User Instructions & Guidance:
> - *"i removed the home.md we don't need that to feed the index page, instead the featured posts do the same purpose, let me display arbitrary content at the top of the index page. better and more consistent than home.md->index"*
> - *"where did all the category pages come from, we only have taichi in content, so there should only be a taichi category in output."*
> - *"just lanes, not pursuit lanes"*
> - *"we can use /content/lanes, instead of content/categories"*

### Problem & Diagnosis
1. An artificial list of starter lanes (`STARTER_LANES`) in `pelicanconf.py` injected 8 categories into `generator.categories` during the build, producing unauthored category output files (`lanes/ai.html`, `lanes/art.html`, etc.) when only `taichi.md` existed in content.
2. The category prose folder was named `/content/categories` rather than the canonical `/content/lanes`.
3. The Lanes index template (`categories.html`) contained the label "Pursuit Lanes" and an unrequested editorial paragraph.
4. The Home page template (`index.html`) contained an intro prose block and fallback copy rather than letting featured posts sit directly at the top.

### Root Cause & Technical Analysis
- `pelicanconf.py` populated starter categories programmatically to demonstrate taxonomies, violating the principle of generating only what exists in `content/`.
- In Pelican's `URLWrapper` / `Category`, assigning `cat.name` directly resets `_slug` to regenerate from the name via `slugify()` unless `cat.slug = slug` is invoked explicitly through the property setter, causing `valid_lanes` filtering mismatches.

### Solution & Standard Procedure
1. **Remove Starter Categories**: Deleted `STARTER_LANES` from `pelicanconf.py`.
2. **Relocate to `/content/lanes/`**: Pointed the lane metadata merge hook to `content/lanes/`.
3. **Strict Lane Output Enforcement**: Configured `merge_lane_and_tag_metadata` to prune `generator.categories` to only categories authored in `content/lanes/*.md`. For unassigned articles, cleared `art.category = None` to prevent broken links.
4. **Remove `home.md` Pipeline**: Deleted `extract_home_page_intro` from `pelicanconf.py` and removed the `<div class="page-intro">` block from `themes/lakefront/templates/index.html`. Featured posts now render immediately at the top of the Home page.
5. **Rename "Pursuit Lanes" to "Lanes"**: Updated `categories.html` header to `Lanes` and removed the fabricated explanatory paragraph.
6. **Automated Verification**: Added `test_lanes_strictly_from_content` to `tests/test_pelican_e2e.py` verifying that `output/lanes/` contains exactly 1 lane (`taichi.html`). All 8 tests pass in 0.22s.
7. **Version Bump**: Incremented version to `0.8.03` in `pyproject.toml` and `pelicanconf.py`.

---

## 2026-10-05 — GitHub Pages Automated Deployment Pipeline (v0.8.04)

> [!NOTE] User Instructions & Guidance:
> - *"Lets push it all now to my github io site"*
> - Deployment preference: Set up GitHub Actions workflow to automatically build and deploy the site to GitHub Pages on push to `main`. Target URL: `https://jimcollinsworth.github.io`.

### Problem & Diagnosis
- The repository lacked an automated CI/CD deployment pipeline to build Pelican and publish artifacts to GitHub Pages upon pushing to `main`.
- `publishconf.py` had an empty `SITEURL` setting.

### Root Cause & Technical Analysis
- Without `.github/workflows/deploy.yml` configuring GitHub Pages deployment via `actions/deploy-pages@v4`, pushes to `main` do not automatically publish live static HTML to GitHub Pages.

### Solution & Standard Procedure
1. **GitHub Pages Actions Workflow**: Created `.github/workflows/deploy.yml` with `actions/checkout@v4`, `astral-sh/setup-uv@v5`, `uv run pelican content -s publishconf.py -o output -d`, `actions/upload-pages-artifact@v3`, and `actions/deploy-pages@v4`.
2. **Production Site URL Configuration**: Set `SITEURL = "https://jimcollinsworth.github.io"` and `RELATIVE_URLS = False` in `publishconf.py`.
3. **Version Synchronization**: Incremented project version to `0.8.04` in `pyproject.toml`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`.

---

## 2026-11-17 — Add AI Metronome and Sensor Net Pages & Deploy to Main (v0.8.05)

> [!NOTE] User Instructions & Guidance:
> - *"Add pages for ai-metronome.md and sensor-net.mk, merge deploy"*
> - *"SensorNet and AI Metronome are in the projects directory and GitHub repos"*
> - *"What's the problem? What do we know now? Can we continue and deploy?"*

### Problem & Diagnosis
1. `content/pages/` contained only `about.md`; neither `ai-metronome.md` nor `sensor-net.md` existed in the repository.
2. `themes/lakefront/templates/index.html` iterated only over `articles`, so published standalone pages in `content/pages/` other than `about.md` were not listed on the home page.
3. `themes/lakefront/templates/category_icon.html` accessed `article.tags` unconditionally inside `article_icons()`, which fails on Pelican `Page` objects that lack a `tags` attribute unless guarded.
4. `sensor-net` had no local folder in `d:\projects`, requiring inspection of the GitHub repository `jimcollinsworth/sensor-net`.

### Root Cause & Technical Analysis
- Pelican stores `content/pages/*.md` items in `pages` rather than `articles` and omits the `tags` attribute from `Page` instances by default.
- The `feature/update-pelican-skills` branch had not yet been merged into `main` to trigger `.github/workflows/deploy.yml`.

### Solution & Standard Procedure
1. **Added Project Pages**: Created `content/pages/ai-metronome.md` (from `d:\projects\ai-metronome\README.md`) and `content/pages/sensor-net.md` (from `jimcollinsworth/sensor-net`) with `status: published` and `type: project` (authored by `Jim Collinsworth, LLM-Argon`).
2. **Updated Lakefront Templates**: Added a `tags` guard to `article_icons()` in `themes/lakefront/templates/category_icon.html` and appended non-`about`/`home`/non-featured `pages` to `stream_items` in `themes/lakefront/templates/index.html`.
3. **Updated Tests & Version**: Added `ai-metronome.html` and `sensor-net.html` checks to `tests/test_pelican_e2e.py` and `tests/test_playwright_responsive.py`, and incremented the version to `0.8.05` in `pyproject.toml`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`.
4. **Build, Verify, Merge & Push**: Built output with Pelican, executed `uv run pytest -v`, captured screenshots, merged `feature/update-pelican-skills` into `main`, and pushed `main` to `origin`.

---

## 2026-11-17 — Relocate Project Posts to `content/posts/` with `wip` Template & Fix Screenshot Previews (v0.8.05.01)

> [!NOTE] User Instructions & Guidance:
> - *"Move the 2 new pages into posts, mark as wip template, fix visual verification,  no previews"*

### Problem & Diagnosis
1. `ai-metronome.md` and `sensor-net.md` were placed in `content/pages/` (`/<slug>.html`) instead of `content/posts/` (`/posts/<slug>.html`).
2. Lakefront lacked a `wip.html` template and `wip` clock icon inside `category_icon.html` for articles specifying `template: wip`.
3. Visual verification images in the v0.8.05 response used nested subdirectories and Windows backslashes (`C:\...`), causing preview embeds not to render in the chat UI.

### Root Cause & Technical Analysis
- Pelican routes files under `content/posts/` to `posts/{slug}.html` and selects the template matching frontmatter `template: wip` (`themes/lakefront/templates/wip.html`).
- Markdown image rendering requires forward-slash paths pointing to files located directly in the artifact directory (`<appDataDir>/brain/<conversation-id>/`).

### Solution & Standard Procedure
1. **Moved Content to Posts**: Removed `content/pages/ai-metronome.md` and `content/pages/sensor-net.md`, created `content/posts/ai-metronome.md` and `content/posts/sensor-net.md` with `template: wip`, `status: published`, and removed duplicate body H1 titles.
2. **Added `wip` Template & Icon**: Created `themes/lakefront/templates/wip.html`, added the `wip` clock SVG icon and `article_icons()` guard in `themes/lakefront/templates/category_icon.html`, and restored `stream_articles` iteration in `themes/lakefront/templates/index.html`.
3. **Updated Tests & Version**: Updated `tests/test_pelican_e2e.py` and `tests/test_playwright_responsive.py` to check `posts/ai-metronome.html` and `posts/sensor-net.html`, and incremented version to `0.8.05.01`.
4. **Fixed Visual Verification**: Rebuilt output, executed `pytest`, copied `.png` screenshots into the root artifact directory, created `walkthrough.md`, and committed changes locally on `feature/update-pelican-skills`.

---

## 2026-11-17 — Deploy `outofmylane` to Root Repository `jimcollinsworth.github.io` (v0.8.05.02)

> [!NOTE] User Instructions & Guidance:
> - *"Why is thd new site deployed to jimcollinsworth.github.io/outofmylane,  but there is old content at root"*
> - *"New site should be at root"*

### Problem & Diagnosis
1. GitHub Pages serves the root site (`https://jimcollinsworth.github.io/` / `https://jimcollinsworth.com/`) from `jimcollinsworth/jimcollinsworth.github.io`, while `jimcollinsworth/outofmylane` deploys as a Project Site at `/outofmylane/`.
2. `publishconf.py` set `RELATIVE_URLS = False` with `SITEURL = "https://jimcollinsworth.github.io"`, while `jimcollinsworth.github.io` has custom domain `jimcollinsworth.com` configured (`cname: "jimcollinsworth.com"`).

### Root Cause & Technical Analysis
- `origin` in `d:\projects\outofmylane` pointed only to `jimcollinsworth/outofmylane.git`.
- Pushing `main` to `jimcollinsworth/outofmylane` triggered GitHub Pages at `/outofmylane/` without updating `jimcollinsworth/jimcollinsworth.github.io`.

### Solution & Standard Procedure
1. **Relative Production URLs**: Set `RELATIVE_URLS = True` in `publishconf.py` and bumped version to `0.8.05.02` in `pyproject.toml`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`.
2. **Legacy Root Archive**: Added `root-pages` remote (`jimcollinsworth/jimcollinsworth.github.io.git`), fetched `root-pages/main`, and pushed its previous commit state to `archive/legacy-site-2026-10`.
3. **Dual-Remote Root Deployment**: Merged `feature/update-pelican-skills` into `main`, pushed `main` to both `jimcollinsworth/outofmylane` and `jimcollinsworth/jimcollinsworth.github.io`, and disabled Project Site Pages on `jimcollinsworth/outofmylane`.

---

## 2026-11-18 — Root-Level Routing for Project Posts & Multi-Viewport Snapshot Verification (v0.8.05.03)

> [!NOTE] User Instructions & Guidance:
> - *"update our project repo, this is my new personal blog."*
> - *"update the sensor-net and ai-metronome posts so they appear at the root, i assume we can override with meta data? all projects will at root level and these are projects, not posts, not pages i guess. do the updates, also need to see a snapshot series of the site (phone, tablet, desktop.., portrait/landscape)."*

### Problem & Diagnosis
1. The local working copy was behind `origin/main` at commit `f0a6073`, while `origin/main` had advanced to `0938a2b` (`v0.8.05.02`) containing `content/posts/ai-metronome.md`, `content/posts/sensor-net.md`, `themes/lakefront/templates/wip.html`, `tests/test_playwright_responsive.py`, and `tools/screenshots.py`.
2. `pelicanconf.py` routed all `content/posts/*.md` articles to `posts/{slug}.html` via `ARTICLE_URL` and `ARTICLE_SAVE_AS`, so `ai-metronome` and `sensor-net` were emitted under `output/posts/` instead of the root directory.
3. Neither project metadata (`url`, `save_as`, `type: project`) nor a signal hook existed to route `project` entries from `content/posts/` to root `{slug}.html`, and `themes/lakefront/templates/project.html` did not exist.
4. `tests/test_pelican_e2e.py` and `tests/test_playwright_responsive.py` asserted `posts/ai-metronome.html` and `posts/sensor-net.html` and `test_no_unauthored_or_corrupt_pages()` only checked `content/pages/*.md` for root HTML files.

### Root Cause & Technical Analysis
- Pelican applies `ARTICLE_URL = 'posts/{slug}.html'` and `ARTICLE_SAVE_AS = 'posts/{slug}.html'` globally to files in `ARTICLE_PATHS = ['posts']` unless overridden per article via `url` and `save_as` frontmatter keys or `override_url` / `override_save_as` during `signals.content_object_init`.
- Setting `type: project` without a `project.html` template risks `TemplateNotFound` if an author sets `template: project` directly instead of `template: wip`.

### Solution & Standard Procedure
1. **Sync & Branch**: Fast-forwarded `main` from `f0a6073` to `0938a2b` via `git pull --ff-only origin main` and created working branch `feature/project-root-urls`.
2. **Project Frontmatter Overrides**: Added `type: project`, `url: <slug>.html`, and `save_as: <slug>.html` (keeping `template: wip` and `status: published`) to `content/posts/ai-metronome.md` and `content/posts/sensor-net.md`.
3. **Automatic Root Project Routing & Template**: Added `route_projects_to_root` connected to `signals.content_object_init` in `pelicanconf.py` to default `override_url` and `override_save_as` to `{slug}.html` for any `Article` with `type: project` or `template: project`. Created `themes/lakefront/templates/project.html` (attributed to `Jim Collinsworth & LLM-Gemini3.8, LLM-Argon`).
4. **Tests & Documentation**: Updated `tests/test_pelican_e2e.py` (root file assertions, negative `output/posts/` checks, and `content/posts/*.md` stem inclusion in `test_no_unauthored_or_corrupt_pages`) and `tests/test_playwright_responsive.py`. Documented `type`, `url`, and `save_as` in `README.md` and incremented version to `0.8.05.03` in `pyproject.toml`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`.
5. **Build & Verification**: Built static output via `uv run pelican content -s pelicanconf.py -o output -d` (`0.19s`, 3 articles, 1 page), verified all `29` tests pass via `uv run pytest -v` (`8.98s`), and captured 24 screenshots via `tools/screenshots.py` across 8 viewports (`phone`, `tablet`, `laptop`, `desktop_tv` in `portrait` and `landscape`) for `index.html`, `ai-metronome.html`, and `sensor-net.html`.

---

## 2026-11-18 — `/learn` Visual Verification Standard, Docs Update & Release to `main` (v0.8.05.04)

> [!NOTE] User Instructions & Guidance:
> - *"wow, those were not screenshots you just rendered all the content, dumb. i need to see scrreen shots of each example page running in a browser/playwrite in various orientations and then combined onto a document maybe 4 per page."*
> - *"ok, just 3 variations on the screen sizes/orientations, and then 2 different pages. i assume ai-metronome and sensor-net are at root now. /learn update lessons, journal, other docs, merge to main, push to origin. done for the day on this"*

### Problem & Diagnosis
1. `tools/screenshots.py` defaulted to `full_page=True`, which expanded screenshots vertically to full document scroll height, removing portrait vs. landscape viewport proportions.
2. Embedding 24 unframed full-scroll PNGs vertically in Markdown caused the UI to render them as raw repeated page text instead of browser viewport previews.
3. Inside flexbox browser window frames (`inline-flex` column), an unconstrained `.browser-chrome` header stretched narrow portrait `<img>` elements horizontally until `.browser-chrome` used `width: 0; min-width: 100%` and `img` used `object-fit: contain`.
4. Running `uv run` without `--frozen` on `uv 0.6.10` downgraded `uv.lock` from `revision = 3` to `revision = 1` across package entries.

### Root Cause & Technical Analysis
- Viewport verification requires `full_page=False` with proportional scaling (`object-fit: contain`) inside a constrained browser chrome header (`width: 0; min-width: 100%`) grouped onto composite multi-up contact sheets rather than full-scroll dumps.
- Keeping `uv.lock` aligned requires bumping only the `outofmylane` package version entry and passing `--frozen` to `uv run`.

### Solution & Standard Procedure
1. **Viewport Contact Sheets**: Captured `full_page=False` browser-framed viewport screenshots for `index.html`, `ai-metronome.html`, `sensor-net.html`, and `about.html` across 8 viewports combined 4 per page into `responsive_snapshots_4up.pdf` / `.html` and 3 variations (`390x844`, `1180x820`, `1920x1080`) × 2 pages (`index.html`, `ai-metronome.html`) into `sheet_3x2_summary.png`.
2. **Persisted Rules & Skills (`/learn`)**:
   - Updated `AGENTS.md` (Section 11) and `.agents/agent_rules.md` (Section 8) to require `full_page=False` browser-framed composite contact sheets across 3 viewport variations × 2 pages.
   - Updated `.agents/skills/pelican-site-manager/SKILL.md` (Section 5 item 9 for root-level project routing from `content/posts/`, Section 6 item 4 for viewport-only composite checks).
   - Updated `TESTING.md` (Section 6) with gotchas for `full_page=True` distortion, `content/posts/*.md` root allowlist checks, and `uv.lock` `--frozen` usage.
3. **Version, Build, Merge & Push**: Incremented version to `0.8.05.04` in `pyproject.toml`, `uv.lock`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`; verified `pelican` build and `29` passing `pytest` checks; committed on `feature/project-root-urls`; merged `--no-ff` into `main`; and pushed `main` to `origin`.

---

## 2026-11-21 — Obsidian Image Embeds (`pelican-obsidian`), Nested Post Tests & Website Deploy (v0.8.05.05)

> [!NOTE] User Instructions & Guidance:
> - *"check the photo link in ai-metronome.md, it shows in obsidian but not the generated site. i've installed an obsidican-pelican plug in check that config first (don't read source code) debug using docs, config, tests and ask me if needed"*
> - *"#1"* (move pasted images into `content/media/images/` and update `.obsidian/app.json`)
> - *"ok update the tests, i deleted the extra line, rerun content, merge to main, push site to origin, update website"*

### Problem & Diagnosis
1. `.obsidian/app.json` set `"attachmentFolderPath": "draft/attachments"`, saving pasted PNGs outside Pelican's `PATH = "content"`. `pelican-obsidian` (`PLUGINS = ["obsidian"]`) could not locate them under `content/` and omitted `![[...]]` embeds from generated HTML.
2. `pelican-obsidian` was installed in `.venv` but missing from `pyproject.toml`, which would cause GitHub Actions `uv sync` to fail during deployment.
3. Moving posts into `content/posts/projects/` and `content/posts/galleries/` caused `test_no_unauthored_or_corrupt_pages` in `tests/test_pelican_e2e.py` to fail because `glob("*.md")` did not traverse subdirectories.

### Solution & Standard Procedure
1. **Obsidian Attachments Alignment**: Moved `Pasted image 20261121150657.png` and `Pasted image 20261121150803.png` from `draft/attachments/` into `content/media/images/` and updated `.obsidian/app.json` `"attachmentFolderPath"` to `"content/media/images"`.
2. **Dependency Declaration**: Added `pelican-obsidian` (`git+https://github.com/jonathan-s/pelican-obsidian.git`) to `pyproject.toml` and `uv.lock` via `uv add`.
3. **Recursive Post Discovery in E2E Test**: Updated `tests/test_pelican_e2e.py` (`pages_dir.rglob("*.md")`, `posts_dir.rglob("*.md")`).
4. **Build, Verify, Merge & Deploy**: Rebuilt static output via `pelican`, verified all `29` tests pass in `pytest`, bumped version to `0.8.05.05`, merged `feature/obsidian-images-update` into `main`, and pushed `main` to `origin` (`jimcollinsworth/outofmylane`) and `root-pages` (`jimcollinsworth/jimcollinsworth.github.io`).

---

## 2026-12-17 — Add Reads Page & Read Post Template (v0.8.06)

> [!NOTE] User Instructions & Guidance:
> - *"ok lets add a books review page - will have intro section/photo like all main pages should, and then list of all book review posts. My reviews will be short, a few photos. thinking more about naming, maybe each book post name should just start with book-title/auth, and projects with proj, apps with app or site, idea, read... either that or just catchy url/title and let the frontmatter/tags define what. thoughts?"*
> - *"yes option B. what is feature/books-page? isn't it just pages/books.md and html? lets make it all reads, not books, could be articles and sites, not just books"*

### Problem & Diagnosis
1. No `reads` index page (`content/pages/reads.md` / `themes/lakefront/templates/reads.html`) or `read` article template (`themes/lakefront/templates/read.html`) existed in `outofmylane`.
2. `category_icon.html` had no `read` book icon, and `MENUITEMS` in `pelicanconf.py` listed only `Home` and `About`.

### Solution & Standard Procedure
1. **Reads Page & Templates**: Created `content/pages/reads.md` (`template: reads`, `status: published`, placeholder intro `[Reads page intro in progress]`), `themes/lakefront/templates/reads.html` (intro photo + intro body + filtered list of `template: read` / `type: read` posts), and `themes/lakefront/templates/read.html` (individual review/reading note layout with `original_author`, `isbn`, `external_url`, and optional photo).
2. **Icon & Navigation**: Added the `read` book SVG icon to `themes/lakefront/templates/category_icon.html` and added `('Reads', '/reads.html', 'reads')` to `MENUITEMS` in `pelicanconf.py`.
3. **Tests & Versioning**: Updated `tests/test_pelican_e2e.py` and `tests/test_playwright_responsive.py` for `reads.html`, and bumped version to `0.8.06` in `pyproject.toml`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`.

---

## 2026-12-17 — Swap Header Branding & Remove Visible `FEATURED` Label (v0.8.06.01)

> [!NOTE] User Instructions & Guidance:
> - *"switch outofmylane and jim collinsworth on top line, both bold, but out of left flush and jim collinsworht right flush."*
> - *"don't display 'featured' label on the page for user, just used for internal selection of posts on the page, no need to make it 'special or featured' to the user."*

### Problem & Diagnosis
1. `base.html` rendered `{{ AUTHOR }}` on the left and `{{ SITENAME }}` on the right with `font-weight: 400` and `color: var(--text-muted)` on `.site-title-badge`.
2. `index.html` rendered `<span class="featured-tag">FEATURED</span>` on top-positioned items.

### Solution & Standard Procedure
1. **Header Swap & Bold Weight**: Swapped `{{ SITENAME }}` (left-flush) and `{{ AUTHOR }}` (right-flush) in `themes/lakefront/templates/base.html`, and updated `.site-title-badge` and `.site-title-text` in `themes/lakefront/static/css/style.css` to `font-weight: 700` and `color: var(--text)`.
2. **Removed Visible Featured Badge**: Removed `<span class="featured-tag">FEATURED</span>` from `themes/lakefront/templates/index.html` while keeping `collect_featured_items` selection in `pelicanconf.py`.
3. **Versioning**: Incremented version to `0.8.06.01` in `pyproject.toml`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`.

---

## 2026-12-17 — 3-Tier Responsive Layouts & Mobile Hamburger Navigation (v0.8.07)

> [!NOTE] User Instructions & Guidance:
> - *"make jim collinsworth the same font as out of."*
> - *"i should see obvious differences in the 3 layouts, we purposely want to utilitize space and think of user model - vertical mobile - hamberger menu/icon, one line title/menu, small text, min white space, consise tight lists, color but small photos or bars, landscape mobile photo viewing/two up split. tablet - two column, more stuff, bigger lists, more whitespace but not much on bigger screens.  two column might mean two of text or a list, or could be tags/stuff on left, posts on right, or two photos, or one photo and text.   can also consider split half on vertical too - like 2 columns except rows. Can use shading to differenenciate columns instead of lines too."*
> - *"lets do A although i can see using different options based on page/lane/... consider that later."*

### Problem & Diagnosis
1. `.site-title-badge` used `1.15rem` / `0.9rem` while `.author-brand .author-name` used `1.65rem` / `1.2rem`.
2. `index.html` stacked `.featured-section` vertically above `.posts-container` at all viewports, leaving Tablet and Desktop with single-column top bands and Phone Portrait with a two-row header and full-height photo block.

### Solution & Standard Procedure
1. **Header Font Parity & Mobile Hamburger**: Matched `.site-title-badge` / `.site-title-text` to `.author-brand .author-name` (`var(--font-sans)`, `font-weight: 700`, `letter-spacing: -0.02em`), added `<details class="mobile-nav-dropdown">` inside `nav.site-nav` in `base.html`, and collapsed the Phone Portrait header onto a single top row.
2. **3-Tier Shaded Layouts (`style.css`)**:
   - **Phone Portrait (`<= 640px`, portrait)**: Minimal padding, `0.94rem` text, compact photo (`max-height: 150px`), and shaded alternating post rows (`var(--bg-subtle)`).
   - **Phone Landscape (`max-height: 500px`, landscape)**: Single-line header with inline links and `50% / 50%` two-up split (left shaded photo/summary, right compact post list).
   - **Tablet (`>= 768px`) & Desktop (`>= 1200px`)**: Option A shaded left featured column (`var(--bg-subtle)`) + right post stream (1-column on Tablet, 2-column grid on Desktop `>= 1200px`).
3. **Versioning**: Bumped version to `0.8.07` in `pyproject.toml`, `pelicanconf.py`, `PLANNING.md`, and `JOURNAL.md`.

---

## 2026-12-17 — `/learn` Maintainer `README`, `ROADMAP`, and Content Provenance Guardrails (v0.8.07.01)

> [!NOTE] User Instructions & Guidance:
> - *"/learn update readme, roadmap etc.  reduce content by 50% in readme but increase the unique concepts covered, focus for readme is for the content developer and site maintainer, including ai agent - il use obsidian primarily on the repo content directory. Explain the flow, pelican, tags/categories, page authoring, how templates live and work. need a skills document for the site so agents can  help - hard solid gardrails to avoide any un-requested or unapproved text changes, don't even fix a misspelling. when changes are requested or original content from ai, the content providence must always be marked, and described in summary. then commit, push, deploy"*

### Problem & Diagnosis
1. `README.md` (171 lines) contained legacy references (`content/attachments/`, `content/categories/`, `home.md`) while omitting `.obsidian/app.json`, `pelican-obsidian`, `content/posts/` subfolders, root project routing, silent `featured` placement, `reads.html` / `read.html`, and 3-tier shaded layouts.
2. `.agents/skills/pelican-obsidian-bridge/SKILL.md` still referenced `content/images/` and `content/attachments/` and lacked explicit text-immutability and `summary` provenance disclosure rules.

### Solution & Standard Procedure
1. **Condensed Maintainer `README.md`**: Reduced `README.md` from 171 lines to 81 lines (-52.6%) covering the Obsidian -> `pelican-obsidian` -> Pelican -> `pytest` -> GitHub Pages flow, Lanes/Tags/Pages/Posts routing, Lakefront template mapping, 3-tier shaded CSS grids, and strict provenance rules.
2. **Updated `ROADMAP.md`**: Documented per-page/per-lane layout variants (Option B sidebar, photo/prose splits, vertical half-splits), shipped vs. planned templates, and Pixeltable/MIDI pipeline items.
3. **Hard Guardrails in Rules & Skills**: Updated `AGENTS.md`, `.agents/agent_rules.md`, `.agents/skills/pelican-obsidian-bridge/SKILL.md`, and `.agents/skills/pelican-site-manager/SKILL.md` to forbid any unrequested/unapproved human text edit (including misspellings/punctuation) and require `tags` (`ai`/`ours`), `author` (`LLM-<Model>`), and `summary` provenance disclosure whenever AI edits or authors content.
4. **Release (`v0.8.07.01`)**: Verified Pelican build and 31 `pytest` checks, committed on `feature/header-swap-no-featured`, merged into `main`, pushed `origin/main`, deleted the working branch, and verified GitHub Actions deployment.







---

## 2026-12-21 — Minimal Obsidian Templates, 8 New Lanes & Photo Gallery Template (`v0.8.08`)

> [!NOTE] User Instructions & Guidance:
> - "i want to add some book reviews, where is the read/book template"
> - "what are the 9 templates, where did this list come from sounds like too many but not sure, where/what are the general requirements for site you are working from. tell me about our general use of tags, categories, types, status, etc. Note a 'read' can be a book, paper, site. should have a gallery, project (code, woodworking) /grill-me"
> - "ok lets keep templates minimal for now, i'll add more as we go. so blog post (short is a til, idea is longer, long is an article, but all just posts), photo-gallery (essay sounds too self important), read (for book, url, paper reviews) add some more lanes - art, science, history, law, gov, engineering, law, computing, music."
> - "do we need another field item_kind, seems like type would work, #1"
> - "saying it's a gallery is better than saying it's a photo. make sure we have new ui work too, consider lakefront template"

### Problem & Diagnosis
- No `.obsidian/templates/` directory or `.obsidian/templates.json` existed on disk; the earlier `tools/LLM_generate_obsidian_templates.py` defined 10 out-of-sync templates (using legacy `category: Mine` and `read_author`/`isbn13` keys that did not match `read.html`).
- Only 1 lane (`taichi.md`) existed in `content/lanes/`.
- `gallery.html` was listed in `ROADMAP.md` but not yet implemented in `themes/lakefront/`.

### Solution & Standard Procedure
1. Created branch `feature/templates-lanes-gallery` and bumped version to `0.8.08` in `pyproject.toml` and `pelicanconf.py`.
2. Added `.obsidian/templates.json` (`"folder": ".obsidian/templates"`) and 4 minimal Obsidian templates: `post.md`, `read.md` (`template: read`, `type: book`/`paper`/`url`, optional `original_author`, `isbn`, `doi`, `external_url`), `photo-gallery.md` (`template: gallery`), and `project.md` (`type: project`, `template: project`).
3. Scaffolded 8 new lane files in `content/lanes/` with bracketed placeholders per `AGENTS.md`: `art.md`, `science.md`, `history.md`, `law.md`, `gov.md`, `engineering.md`, `computing.md`, `music.md`.
4. Added `gallery` to `TYPE_METADATA` in `pelicanconf.py`, SVG icon in `themes/lakefront/templates/category_icon.html`, `themes/lakefront/templates/gallery.html`, and Lakefront `.gallery-*` responsive CSS grid rules in `themes/lakefront/static/css/style.css`.
5. Updated `themes/lakefront/templates/read.html` and `reads.html` to display `doi` and `type` (`book` / `paper` / `url`) badges when set.
6. Updated `tests/test_pelican_e2e.py` (`test_lanes_strictly_from_content` dynamic parity + `test_obsidian_templates_configured`), ran `uv run --no-sync pelican content -s pelicanconf.py -o output -d` (`0.25s`), verified `32 passed` in `pytest`, and captured a `full_page=False` 3×2 browser-framed contact sheet (`reads.html` and `lanes.html`).

---

## 2026-12-21 — Update Twitter(X) and Instagram Links (`v0.8.08.01`)

> [!NOTE] User Instructions & Guidance:
> - "fix my instagram and twitter links jimcollinswort7 for X and https://www.instagram.com/jim.collinsworth/"

### Solution
- Updated Twitter(X) (`https://x.com/jimcollinswort7`) and Instagram (`https://www.instagram.com/jim.collinsworth/`) links in `content/pages/about.md` on branch `bug/fix-social-links`, bumped version to `0.8.08.01`, rebuilt Pelican, and verified `pytest`.

---

## 2026-12-22 — Rename Content Directory to `jim-blog` & Read-Only Obsidian Boundary (v0.8.09)

> [!NOTE] User Instructions & Guidance:
> - *"i renamed the content directory to jim-blog, mainly to stay consistent with jim-pkb, jim-keep etc, and to differenciate the obsidian managed content from the blog code/docs. obsidian directory will only ever be written to by jim, never ai, antigravity. antigravity has free reign on the rest of the repo. fix up the directory, any rules commit push and deploy"*

### Problem & Diagnosis
1. Jim renamed `content/` to `jim-blog/` and moved the Obsidian vault config into `jim-blog/.obsidian/`, while `pelicanconf.py`, `.github/workflows/deploy.yml`, `Makefile`, `tests/test_pelican_e2e.py`, `tools/`, and documentation still referenced `content/`.
2. `jim-blog/.obsidian/workspace.json` was staged in Git because `.gitignore` only matched root `.obsidian/workspace.json`.
3. `origin/main` had advanced to `v0.8.08.01` with `gallery.html`, 8 new lanes, and updates to `about.md` and `reads.md`.
4. Agent rules and skills needed explicit boundaries stating that `jim-blog/` is strictly read-only for AI / Antigravity and only Jim writes to it, while Antigravity has free reign on the rest of the repository.

### Solution & Standard Procedure
1. **Gitignore & Index Hygiene**: Updated `.gitignore` to ignore `**/.obsidian/workspace.json` and `**/.obsidian/workspace-mobile.json`, and ran `git rm --cached jim-blog/.obsidian/workspace.json` without modifying any disk file in `jim-blog/`.
2. **Merge with `origin/main` (`v0.8.08.01`)**: Merged `origin/main` into `feature/rename-content-to-jim-blog` with Jim's explicit approval to pull the remote `about.md`, `reads.md`, and 8 lane updates into `jim-blog/`.
3. **Build, CI, Tests & Tools**: Updated `pelicanconf.py` (`PATH = "jim-blog"`, `merge_lane_and_tag_metadata`), `.github/workflows/deploy.yml`, `Makefile`, `tests/test_pelican_e2e.py`, `tools/screenshots.py`, `tools/LLM_generate_obsidian_templates.py` (default `draft/templates`), `tools/LLM_generate_site_summary.py` (`data/site-summary.json`), and `tools/LLM_sync_dev_prompts.py` (`data/dev-prompts.json`).
4. **Rules, Skills & Docs**: Updated `AGENTS.md`, `.agents/agent_rules.md`, `.agents/skills/pelican-obsidian-bridge/SKILL.md`, `.agents/skills/pelican-site-manager/SKILL.md`, `README.md`, `TESTING.md`, `docs/pelican-testing-reference.md`, `ROADMAP.md`, `PLANNING.md`, and `JOURNAL.md`, and bumped version to `0.8.09` in `pyproject.toml` and `pelicanconf.py`.
5. **Verification & Release**: Built local dev and production Pelican outputs, passed all 32 `pytest` checks, merged `feature/rename-content-to-jim-blog` into `main`, pushed `origin main`, and verified GitHub Actions deployment.

---

## 2026-12-27 — `gallery_dir` Multi-Photo Loader & Build-Time Pillow Resizing (`v0.8.10`)

> [!NOTE] User Instructions & Guidance:
> - "i added a photos-chicago-sunrises gallery, make sure the photos in meda/photos-chicago-sunrises are being used"
> - "i will have many galleries, so lets do the gallery_dir key and you can edit jim-blog photos-chicago-sunrises.md. we should still have a photo_url for the post/gallery"

### Problem & Diagnosis
- `jim-blog/posts/galleries/photos-chicago-sunrises.md` used `template: photo` and `photo_url: media/images/sky-clouds.jpg`, without referencing the 44 files in `jim-blog/media/blog-chicago-sunrises/` (43 JPEGs + 1 24.8 MB Sony `.ARW` raw file, totaling 98.4 MB).

### Solution & Standard Procedure
1. Created branch `feature/gallery-dir-loader` and bumped version to `0.8.10` in `pyproject.toml` and `pelicanconf.py`.
2. Added `*.ARW`/`*.RAW`/`*.DNG` to `IGNORE_FILES` in `pelicanconf.py` and implemented `collect_gallery_images` (`signals.article_generator_finalized`) + `write_gallery_web_derivatives` (`signals.finalized`) using Pillow (`ImageOps.exif_transpose`, `<= 1400px` max edge, JPEG quality 82) into `output/media/gallery-web/`.
3. Updated `themes/lakefront/templates/gallery.html` and `themes/lakefront/static/css/style.css` to render `article.gallery_images` in a responsive 1/2/3-column `.gallery-grid` with explicit `width`/`height` attributes and `#contrast-toggle` image hiding.
4. With explicit user permission, updated `jim-blog/posts/galleries/photos-chicago-sunrises.md` to `template: gallery` and `gallery_dir: media/blog-chicago-sunrises` while preserving `photo_url: media/images/sky-clouds.jpg` and all human prose verbatim; added `gallery_dir:` to `.obsidian/templates/photo-gallery.md`.


---

## 2026-12-30 — Gallery Responsive WebP, Option A Adaptive Grid & Zero-JS `:target` Lightbox (`v0.8.11`)

> [!NOTE] User Instructions & Guidance:
> - "lets clean up the gallery some, what do you think about this" (shared 5-part zero-JS HTML/CSS gallery proposal: responsive `srcset`/`<picture>`, adaptive grid, `:target` lightbox, `:has()` year filter, and `content-visibility`/hover rules)
> - "lets do option A, quick win and bandwidth (with update check). interactiity do the target but no year filter"

### Problem & Diagnosis
- Gallery cards in `themes/lakefront/templates/gallery.html` served a single `1400px` JPEG to all viewports, re-encoded all derivatives on every Pelican build without an mtime check, used `loading="lazy"` without `width`/`height` on hero images, left vertical row gaps on mixed-aspect photos, and had no full-size lightbox view.
- During visual verification, `.post-content figure`, `.post-content figure img`, and `.post-content figure figcaption` in `themes/lakefront/static/css/style.css` (lines 1683–1703) overrode `.gallery-card`, `.gallery-card-img`, `.lightbox-content`, `.lightbox-img`, and `.lightbox-bar` due to higher selector specificity.

### Solution & Standard Procedure
1. Created branch `feature/gallery-cleanup` and bumped version to `0.8.11` in `pyproject.toml` and `pelicanconf.py`.
2. Updated `pelicanconf.py`:
   - Added `_read_oriented_size` to attach `lead_image_width` and `lead_image_height` on articles with local `photo_url` / `featured_image`.
   - Extended `collect_gallery_images` and `write_gallery_web_derivatives` to emit `480w`/`900w`/`1400w` `.webp` variants (deduplicated by pixel width) plus the `1400px` `.jpg` fallback, skipping any derivative whose `mtime >= src_path.stat().st_mtime`.
   - Added `is_portrait` (`rh > rw`) and `is_pano` (`rw / rh > 1.7`) flags to each gallery item.
3. Updated `themes/lakefront/templates/gallery.html` and `themes/lakefront/templates/photo.html`:
   - Removed `loading="lazy"` on hero `.single-photo-img` and added `fetchpriority="high"`, `decoding="async"`, and explicit `width`/`height`.
   - Wrapped gallery cards in `<a href="#photo-N" class="gallery-zoom-link"><picture>...</picture></a>` with `sizes="(max-width: 640px) 100vw, (max-width: 1080px) 50vw, 33vw"`.
   - Emitted zero-JS `:target` `.css-lightbox` dialogs outside `.gallery-grid` with `#_` close anchors and wrap-around prev/next links.
4. Updated `themes/lakefront/static/css/style.css`:
   - Qualified `.gallery-content` selectors to override `.post-content figure` defaults.
   - Configured Option A dense grid (`>= 640px`: `grid-auto-rows: 260px`, `grid-auto-flow: dense`, `.is-portrait` `grid-row: span 2`, `.is-pano` `grid-column: span 2`, `object-fit: cover`).
   - Added `content-visibility: auto`, `@media (hover: hover) and (pointer: fine)` scale, `@media (prefers-reduced-motion: reduce)`, and `:target` lightbox rules with `44px` nav links and `#contrast-toggle` compatibility.
5. Expanded `tests/test_pelican_e2e.py::test_gallery_dir_images_rendered_and_exist` to assert WebP `srcset` files on disk, hero `fetchpriority="high"` + dimensions, and `:target` lightbox markup.
6. Verified clean build (`19.81s`), incremental build (`0.25s`), `pytest` (`35 passed in 7.88s`), and viewport-only composite contact sheet (`index.html`, gallery grid at `390x844`/`1180x820`/`1920x1080`, and `#photo-1` lightbox).


---

## 2026-12-30 — Drop `:target` Lightbox in Favor of Direct Full-Size Image Links (`v0.8.11.01`)

> [!NOTE] User Instructions & Guidance:
> - "photos are duplicated at the end of the page, lets drop the lightbox, but just have a simple click on photo to zoom full screen"

### Problem & Diagnosis
- The `:target` lightbox emitted a second copy of every gallery `<img>` in `<div class="css-lightbox">` at the end of the page; when the browser served a cached `style.css` without `.css-lightbox { display: none; }`, those duplicate photos appeared below the gallery grid.

### Solution & Standard Procedure
1. Removed the `.css-lightbox` loop from `themes/lakefront/templates/gallery.html` and pointed each `.gallery-zoom-link` directly to `{{ SITEURL }}/{{ img.url }}` so clicking opens the `1400px` image full-screen with zero duplicate DOM.
2. Removed all `.css-lightbox` / `.lightbox-*` rules from `themes/lakefront/static/css/style.css` and dropped unused `webp_full` metadata from `pelicanconf.py`.
3. Updated `tests/test_pelican_e2e.py` to assert `class="css-lightbox"` is absent and every `.gallery-zoom-link` points to an existing generated image file.
4. Bumped version to `0.8.11.01` in `pyproject.toml` and `pelicanconf.py`, rebuilt in `0.76s`, verified `35 passed`, and recaptured the 3×2 viewport contact sheet.


---

## 2026-12-30 — Gallery In-Place Click-to-Close Zoom, Full-Width Hero/Text & Tighter Grid (`v0.8.11.02`)

> [!NOTE] User Instructions & Guidance:
> - "click to open photo is good, does full screen,  but then needs a click to close and return to gallery. lets remove some of the whitespace around the photos, and remove the dates in gallery. the hero photo needs to fill width also. and the text looks a little funny left aligng with dead space on right (at least for desktop view)"

### Problem & Diagnosis
- Direct image links opened full screen in the browser tab without an in-page click-to-close action.
- `.post-content figure` (`max-width: 640px`) constrained `.gallery-lead-figure`, and `article p` (`max-width: 76ch`) left dead space to the right of intro prose on desktop.
- `.gallery-card` padding (`0.6rem`), grid gaps (`1.25rem`), and `<figcaption>` dates added extra whitespace around grid photos.

### Solution & Standard Procedure
1. Replaced `<a class="gallery-zoom-link">` with an in-place hidden `<input type="checkbox" class="gallery-zoom-toggle">` + `<label class="gallery-zoom-label">` wrapping the single `<picture>` per card in `themes/lakefront/templates/gallery.html`, and removed `<figcaption>` dates from `.gallery-grid`.
2. Updated `themes/lakefront/static/css/style.css`:
   - Set `.gallery-content .gallery-lead-figure` to `max-width: none; width: 100%; padding: 0; background: transparent;` and `.gallery-body .gallery-entries p` to `max-width: none;`.
   - Removed `.gallery-card` padding/background, tightened `.gallery-grid` gap to `clamp(0.4rem, 1vw, 0.65rem)`, and removed `content-visibility: auto` on `.gallery-card` so `position: fixed` spans the viewport when checked.
   - Styled `.gallery-zoom-toggle:checked + .gallery-zoom-label` as a `position: fixed; inset: 0` dark full-screen overlay (`cursor: zoom-out`) so clicking once opens full screen and clicking anywhere closes back to the exact scroll position.
3. Updated `tests/test_pelican_e2e.py`, bumped version to `0.8.11.02` in `pyproject.toml` and `pelicanconf.py`, rebuilt in `0.83s`, verified `35 passed` plus Playwright click-to-open / click-to-close check, and captured an 8-panel viewport contact sheet.


---

## 2026-12-30 — Automatic CSS Cache-Busting (`CSS_VERSION`) for Local & Production Browsers (`v0.8.11.03`)

> [!NOTE] User Instructions & Guidance:
> - "there are now checkboxes on each photo, remove that, click doesn't work. still see lots of whitespace between rows.  gallery viewport contact sheet doesn't match my view, does the layout much better. im on chrome windows"
> - "and hero image is not full width"

### Problem & Diagnosis
- `output/theme/css/style.css` contained all new gallery/hero/zoom rules, but `themes/lakefront/templates/base.html` linked `theme/css/style.css` with no cache-busting query string, so Chrome on Windows served a cached pre-edit `style.css` alongside the new HTML (showing unstyled checkboxes, old `640px` hero width, old `76ch` text width, and old `0.6rem` card padding).

### Solution & Standard Procedure
1. Computed an 8-character SHA-256 `CSS_VERSION` of `themes/lakefront/static/css/style.css` in `pelicanconf.py` and updated `themes/lakefront/templates/base.html` to load `{{ SITEURL }}/theme/css/style.css?v={{ CSS_VERSION }}`.
2. Added `sr-only` alongside `gallery-zoom-toggle` in `themes/lakefront/templates/gallery.html`.
3. Bumped version to `0.8.11.03` in `pyproject.toml` and `pelicanconf.py`, rebuilt Pelican, and verified all 35 `pytest` checks.


---

## 2026-12-30 — Pre-Merge Code Review Fixes, `/learn` & Merge to `main` (`v0.8.11.04`)

> [!NOTE] User Instructions & Guidance:
> - "ok now we got it, do all the merging /learn /requesting-code-review"

### Review Findings & Fixes
1. **Critical (`#contrast-toggle:checked` regression)**: Excluded `.gallery-zoom-toggle` from the assistive `.sr-only` reveal selector in `themes/lakefront/static/css/style.css` and hid `.gallery-zoom-toggle`/`.gallery-zoom-label` under `#contrast-toggle:checked` so high-contrast mode cannot expose raw checkboxes or open an empty overlay.
2. **Important (`sizes` & test coverage)**: Added conditional `sizes` for `.is-pano` (`(max-width: 1080px) 100vw, 66vw`) and raised desktop card `sizes` to `50vw` in `themes/lakefront/templates/gallery.html` so 1x desktop full-screen zoom uses `900w`+ WebP; added a `style.css?v=<8-hex>` assertion in `tests/test_pelican_e2e.py`.
3. **Minor**: Resolved `_STYLE_CSS_PATH` relative to `Path(__file__).resolve().parent` in `pelicanconf.py` and added a `44px` `×` close indicator (`::after`) on `.gallery-zoom-toggle:checked + .gallery-zoom-label`.
4. **`/learn`**: Recorded the `CSS_VERSION` cache-buster, `.post-content figure` / `article p` specificity, and `#contrast-toggle:checked` `.sr-only` exclusion patterns in `.agents/skills/pelican-site-manager/SKILL.md`.


---

## 2026-12-30 — Reduce Vertical Cropping on Gallery Grid Rows (`v0.8.11.05`)

> [!NOTE] User Instructions & Guidance:
> - "too much cropping on height of photos, need to back off"

### Problem & Diagnosis
- Measured aspect ratios across the 28 photos in `jim-blog/media/blog-chicago-sunrises/` (`0.76` to `1.79`). With `is_pano` set to `> 1.7` and `grid-auto-rows: 260px`, every `16:9` (`1.76–1.79`) photo spanned 2 columns (`~910×260px`, `3.5:1`), cropping roughly half of its height, and `4:3` (`1.33`) photos in `450×260px` lost ~23% vertically.

### Solution & Standard Procedure
1. Raised `is_pano` threshold in `pelicanconf.py` from `> 1.7` to `> 2.0` so `16:9` photos stay in a single column and only true panoramas span 2 columns.
2. Raised `grid-auto-rows` in `themes/lakefront/static/css/style.css` from `260px` to `340px` (`>= 640px`) and `360px` (`>= 1080px`).
3. Bumped version to `0.8.11.05` in `pyproject.toml` and `pelicanconf.py`, rebuilt in `0.74s`, verified `35 passed in 21.13s`, and recaptured the viewport contact sheet.


---

## 2026-12-30 — Rhythmic Wide (`2×3`) & Small (`1×2`) Interlocking Gallery Grid (`v0.8.11.06`)

> [!NOTE] User Instructions & Guidance:
> - "better but not as interesting, would like mix of landscape wide and small. should go from one column, to 2 to 3. cropping seemed agressive. do i need to precrop, what can pelican do, or more css, do we need javascript"
> - "sure"

### Solution & Standard Procedure
1. Updated `collect_gallery_images` in `pelicanconf.py` to assign `is_wide` to true panoramas (`ratio > 2.0`) and rhythmically promote landscape photos (`ratio >= 1.5`) spaced at least 4 cards apart (`since_last_wide >= 4`, starting at `2`).
2. Updated `themes/lakefront/templates/gallery.html` to apply `.is-wide` and matching `sizes` (`(max-width: 1080px) 100vw, 66vw`).
3. Updated `themes/lakefront/static/css/style.css` to use finer base rows (`grid-auto-rows: 160px` at `>= 640px`, `175px` at `>= 1080px`) with `1 col × 2 rows` small cards, `1 col × 3 rows` portrait cards, and `2 cols × 3 rows` wide feature cards (`~1.68:1` box ratio on desktop, `< 6%` crop on `16:9`/`3:2`).
4. Bumped version to `0.8.11.06` in `pyproject.toml` and `pelicanconf.py`, rebuilt in `0.27s`, verified `35 passed in 7.53s`, and captured the updated viewport contact sheet.



---

## 2026-12-30 — Standard Pelican Categories Loader & Branch Audit (`v0.8.12`)

> [!NOTE] User Instructions & Guidance:
> - "Point the category loader in pelicanconf.py from jim-blog/lanes/ to jim-blog/categories/ (using standard Pelican CATEGORY_URL / CATEGORIES_URL or keeping reader-facing \"Lanes\" wording as you prefer)."
> - "Drop any extra custom lane metadata/routing so categories work as standard Pelican categories with your predefined category landing pages in jim-blog/categories/."
> - "Update templates and tests to match."
> - "also confirm/merge/check other branches"

### Problem & Diagnosis
- `jim-blog/lanes/` was moved to `jim-blog/categories/`, while `pelicanconf.py` still emitted custom `lanes/{slug}.html` / `lanes.html` URLs, pruned categories not in `jim-blog/lanes/`, and attached custom `cat.meta` / featured-lane handling.
- Article templates hardcoded `{{ SITEURL }}/lanes/{{ article.category.slug }}.html` and `category.html` hardcoded `{{ SITEURL }}/lanes.html`.
- During verification, reassigning `generator.categories = [...]` inside `article_generator_finalized` desynchronized `generator.context['categories']`, causing `output/categories.html` to render an empty grid.

### Solution & Standard Procedure
1. Created working branch `feature/standard-categories` from `main` without modifying `jim-blog/`.
2. Audited all local and remote branches: `bug/fix-social-links`, `feature/gallery-dir-loader`, `feature/obsidian-images-update`, `feature/project-root-urls`, `feature/templates-lanes-gallery`, and `origin/feature/update-pelican-skills` are already merged into `main`; `feature/lakefront-theme-cleanup` (`6654e8b`, v0.8.03) is already present in `main` as `4207052` (no unmerged work remains).
3. Updated `pelicanconf.py`: switched to `CATEGORY_URL = 'category/{slug}.html'`, `CATEGORY_SAVE_AS = 'category/{slug}.html'`, `CATEGORIES_URL = 'categories.html'`, `CATEGORIES_SAVE_AS = 'categories.html'`; replaced `merge_lane_and_tag_metadata` with `load_category_and_tag_metadata` reading `jim-blog/categories/*.md`, mutating `generator.categories[:]` in place, syncing `generator.context['categories']`, and dropping only empty `DEFAULT_CATEGORY = ''` placeholders; removed custom `cat.meta` featured-lane logic from `collect_featured_items`.
4. Updated 10 Lakefront templates (`category.html`, `article.html`, `chat.html`, `gallery.html`, `idea.html`, `link.html`, `photo.html`, `project.html`, `read.html`, `wip.html`) to use `{{ SITEURL }}/{{ article.category.url }}` and `{{ SITEURL }}/{{ CATEGORIES_URL }}` while keeping reader-facing "Lanes" wording.
5. Updated `tests/test_pelican_e2e.py` (verifying `categories.html`, `output/category/*.html`, non-existence of `lanes.html`, and links in `categories.html`) and `tests/test_playwright_responsive.py` (`categories.html` and `category/taichi.html`).
6. Bumped version to `0.8.12` in `pyproject.toml` and `pelicanconf.py`, rebuilt `output/` (`21.60s`), and verified `37 passed in 8.19s`.


---

## 2026-12-30 — Gallery Hero-First Layout (`v0.8.12.01`)

> [!NOTE] User Instructions & Guidance:
> - "move the hero photo to first spot, even before the title/nav line, to right under the nav bar bottom border."
> - "move the title/nav line (chicago lakefront studies) down below the hero photo, remove the back arrow, icons, sunrise chicago july 11,  2022 and chicago sunrise photo title. just the gallery title on left"

### Solution & Standard Procedure
1. Created working branch `feature/gallery-hero-first` from `main`.
2. Updated `themes/lakefront/templates/gallery.html` to place `<figure class="single-photo-figure gallery-lead-figure">` as the first element inside `<article class="post-body gallery-body">` without `<figcaption>`, followed by `<header class="post-header-full">` containing only `<h1 class="post-title">{{ article.title }}</h1>` on the left and `GALLERY` + date on the right (removed back arrow, `article_icons`, `article.summary`, and `article.caption`).
3. Updated `themes/lakefront/static/css/style.css`: added `.site-container:has(.gallery-body) header.site-header { margin-bottom: 0.25rem !important; }`, `.gallery-body { margin-top: 0; }`, moved `.gallery-lead-figure` selectors from `.gallery-content` to `.gallery-body`, and set `.gallery-body .post-header-full` bottom margin/padding (`1rem` / `0.6rem`).
4. Bumped version to `0.8.12.01` in `pyproject.toml` and `pelicanconf.py`, rebuilt in `0.36s`, verified `37 passed in 8.28s`, and captured a 3×2 viewport-only (`full_page=False`) contact sheet (`index.html` and `posts/photos-chicago-sunrises.html` across `390×844`, `844×390`, `1920×1080`).

---

## 2027-01-02 — v0.8.13: Favicon, Header & Nav Cleanup, Search Page, and Link Affordance

> [!NOTE] User Instructions & Guidance:
> - "add a favicon, getting an error, just a simple JC works as icon" / "change the background color to a chicago sunrise red, use smaller font"
> - "move title/author to left side - Out of My Lane - Jim Collinsworth. and then the menu justified on right side. Menu will be Home, reads, About, search (with icon). We don't have text search yet so the search is tags/categories/dates, etc, could be word cloud type view"
> - "too much styling stuff in home view should just be title, category/type, date (dec 26), no icons. same simplicity is carried to the next page with the post header. not sure about the light brown background color on some home page items, not clear or consistent. lets try without the color"
> - "lets just use sans serif site wide. ... lets remove the light/dark/accessible support, doesn't make much sense yet without javascript, will consider it again later along with overal theming and accessible/agent access."
> - "lanes page has too much stylining, should be more like home page. lets add lanes to the menu also"
> - "on search the dates don't work, should be links just like the lanes/categories and tags. and split up the lists into tags, lanes and dates."
> - "not clear what clickable links are here - only the post/read title is clickable, not even the text is clickable. ... still seeing some icons to the left of titles (indirect procedures) take all out or put in footer. all/any meta data can go after content along with tags, lanes. on the reads listing, just title, type and date, no summary"

### Changes
- Added `themes/lakefront/static/favicon.svg` (sunrise red `#c83e2b`, `JC` monogram) and updated `base.html` to reference `{{ SITEURL }}/theme/favicon.svg`.
- Updated `base.html` and `style.css` to place `Out of My Lane - Jim Collinsworth` on the left (linking to Home and About) and right-aligned navigation (`Home`, `Lanes`, `Reads`, `About`, `Search`) with a sunrise-red mobile burger icon and fixed right-aligned dropdown positioning.
- Removed `#theme-toggle`, `#contrast-toggle`, `#text-size-toggle`, and `.footer-controls`, locking the site to the `#faf8f5` light palette and unified system sans-serif stack.
- Added `search.html` (split into Tags, Lanes, and Dates) and `period_archives.html` with `MONTH_ARCHIVE_SAVE_AS = 'dates/{date:%Y}-{date:%m}.html'` so date links resolve to monthly archive pages.
- Simplified `index.html`, `categories.html`, `category.html`, `article.html`, `reads.html`, and `read.html`: removed title icons, back arrows, card backgrounds, and reads listing summaries; moved read metadata into `.post-footer`; made entire `.post-item` and `.featured-item` rows clickable via stretched links with subtle underlines on inline/cloud links.
- Verified with `uv run pelican jim-blog -o output -s pelicanconf.py -d` and `uv run pytest -q --tb=short`.
