---
name: pelican-site-manager
description: >-
  Manage, configure, build, test, and deploy the outofmylane Pelican static site and Lakefront theme while enforcing strict human-text immutability and AI provenance rules. Use when modifying pelicanconf.py, Lakefront templates/CSS, running builds/tests, or deploying to GitHub Pages.
---

# Pelican Site Manager (`outofmylane`)

Operational guide and guardrails for building, theming, testing, and deploying `outofmylane` (`https://jimcollinsworth.com/`).

---

## 1. Hard Content & Provenance Guardrails (Strict)

> [!CAUTION]
> 1. **`jim-blog/` is Strictly Read-Only for AI / Antigravity**: Only Jim writes to, edits, creates, or deletes files in `jim-blog/` (`jim-blog/.obsidian/`, `posts/`, `pages/`, `lanes/`, `tags/`, `media/`). Do **NOT** edit, reword, reformat, proofread, create, or delete any file in `jim-blog/` — **do not even fix a misspelling, typo, capitalization, or punctuation**. AI / Antigravity has free reign on the rest of the repository.
> 2. **Bracketed Placeholders Only**: Never fabricate editorial copy. Use bracketed placeholders (`[Placeholder summary]`, `[Reads page intro in progress]`, `[No reads published yet.]`) for scaffolding and empty template states.
> 3. **Mandatory AI Provenance & `summary` Disclosure**: Whenever Jim places AI-assisted or AI-authored content into `jim-blog/`, frontmatter **must**:
>    - Include `ai` (or `ours`, or `ai, mine`) in `tags:`.
>    - Credit the exact `LLM-<Model>` ID in `author:` (e.g., `author: Jim Collinsworth, LLM-Carbon`).
>    - **Explicitly describe the AI provenance/contribution in `summary:`**.
> 4. **Zero Client-Side JavaScript**: Zero `<script>` tags on published editorial HTML pages (`tests/test_accessibility.py::test_zero_js_policy`).

---

## 2. Architecture, Routing & Templates

```text
├── jim-blog/                   # Standalone Obsidian vault (read-only for AI)
│   ├── .obsidian/              # Obsidian vault config (managed by Jim)
│   ├── posts/                  # Subfolders (projects/, galleries/, reads/) -> posts/{slug}.html
│   ├── pages/                  # Standalone pages (about.md -> about.html, reads.md -> reads.html)
│   ├── lanes/                  # Authored Lanes (<slug>.md -> lanes/{slug}.html & lanes.html)
│   ├── tags/                   # Optional tag prose (<slug>.md -> tags/{slug}.html)
│   └── media/                  # Static assets <= 500 KB (images/, audio/, video/, docs/)
├── themes/lakefront/
│   ├── static/css/style.css    # Zero-JS theme toggles & 3-tier shaded responsive grids
│   └── templates/              # base, index, page, reads, article, project, wip, read, photo, link, idea, chat, category, categories, tag, tags, category_icon, 404
├── pelicanconf.py              # Dev config (PATH = "jim-blog", draft default, obsidian plugin, hooks)
├── publishconf.py              # Prod config (SITEURL, RELATIVE_URLS = True)
└── output/                     # Compiled static HTML
```

### Template & Signal Mechanics (`pelicanconf.py`)
- **`MENUITEMS`**: `Home` (`/index.html`), `Reads` (`/reads.html`), `About` (`/about.html`). Header shows `Out of My Lane` left-flush and `Jim Collinsworth` right-flush in matching bold sans-serif (`font-weight: 700`).
- **Lanes (`merge_lane_and_tag_metadata`)**: Merges frontmatter + Markdown prose from `jim-blog/lanes/*.md` into Pelican `Category` objects (`cat.slug` must be reassigned after `cat.name`), prunes any category without an authored file in `jim-blog/lanes/`, and clears `article.category = None` on unassigned articles to prevent 404s.
- **Top Showcase (`collect_featured_items`)**: Collects up to 3 items with `featured: true` (or numeric order) across articles/pages/lanes/tags for the top slot of `index.html`. Do **not** render a visible `FEATURED` label in the UI; `featured` is strictly an internal placement selector.
- **Root Project Routing (`route_projects_to_root`)**: Any `Article` in `jim-blog/posts/` with `type: project` or `template: project` defaults `override_url` and `override_save_as` to `{slug}.html` at the site root while remaining in article streams and tag indexes.
- **Reads Page (`reads.html` + `read.html`)**: `jim-blog/pages/reads.md` (`template: reads`) renders an optional intro photo (`photo_url` / `featured_image`), intro prose, and all published articles where `template == 'read'` or `type == 'read'`.

### 3-Tier Shaded Responsive Layout (`index.html` & `style.css`)
- **Phone Portrait (`<= 640px`, portrait)**: Single-line header with `<details class="mobile-nav-dropdown">` hamburger inside `nav.site-nav` (keeping `nav.site-nav` visible for Playwright checks), compact `145px` max photo height, `0.94rem` text, and shaded alternating post rows (`var(--bg-subtle)`).
- **Phone Landscape (`max-height: 500px`, landscape)**: Single-line inline nav header + `50% / 50%` two-up split (left shaded photo/summary, right shaded post cards).
- **Tablet (`>= 768px`) & Desktop (`>= 1200px`)**: Shaded left featured column + right shaded post cards (1 column on Tablet, 2-column grid on Desktop `>= 1200px`).

---

## 3. Reproducible CLI & Release Checklist

```powershell
uv sync                                                            # Sync dependencies (includes pelican-obsidian)
uv run --no-sync pelican jim-blog -s pelicanconf.py -o output -d   # Build local static site without churning uv.lock
uv run --no-sync pelican --listen -r                              # Local preview at http://localhost:8000
uv run --no-sync pytest -v                                        # Run all 31 Tier 1-3 verification tests
```

1. **Branching**: Develop on `feature/*` or `bug/*`; merge and push `main` (`jimcollinsworth/outofmylane`, serving `https://jimcollinsworth.com/`) **only** when explicitly instructed by Jim.
2. **Versioning**: Increment version in `pyproject.toml` and `pelicanconf.py` on every commit set, and update `PLANNING.md` and `JOURNAL.md`.
3. **Visual Verification**: For UI/layout edits, capture **viewport-only (`full_page=False`)** Playwright screenshots across 3+ viewport variations (e.g., `390x844`, `844x390` / `1180x820`, `1920x1080`) for 2 pages, framed with browser headers (`object-fit: contain`) on a composite contact sheet before merging to `main`.


---

## 4. Durable CSS & Build Patterns (`/learn`)

- **Automatic CSS Cache-Busting (`CSS_VERSION`)**: `pelicanconf.py` computes an 8-character SHA-256 hash of `themes/lakefront/static/css/style.css` (`Path(__file__).resolve().parent / THEME / ...`) and `base.html` links `theme/css/style.css?v={{ CSS_VERSION }}` so Chrome and GitHub Pages never serve stale cached CSS alongside updated HTML.
- **Selector Specificity in `style.css`**: `.post-content figure` (`max-width: 640px`), `.post-content figure img` (`height: auto`), and `article p` (`max-width: 76ch`) have higher specificity than bare class selectors; qualify gallery/layout overrides under `.gallery-content` or `.gallery-body`.
- **High-Contrast Mode (`#contrast-toggle:checked`) & `.sr-only` Toggles**: `style.css` reveals `.sr-only` elements in assistive high-contrast mode (`body:has(#contrast-toggle:checked) .sr-only:not(.mode-toggle-input)...`). Any new `.sr-only` `<input>` toggle added to templates must be excluded with `:not(.<class>)` and hidden under `#contrast-toggle:checked`.
