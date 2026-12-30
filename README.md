# Out of My Lane (`outofmylane`)

Static site and Obsidian-backed notebook for Jim Collinsworth (`https://jimcollinsworth.com/`), built with Pelican (Python 3.12+, `uv`), HTML5/CSS (`themes/lakefront/`), and zero client-side JavaScript.

## 1. End-to-End Authoring & Build Flow

1. **Author in Obsidian**: Open `jim-blog/` (`jim-blog/.obsidian/`) as an Obsidian vault, separated from the blog code and docs. `jim-blog/` is written to only by Jim (strictly read-only for AI / Antigravity); Antigravity has free reign on the rest of the repository.
2. **Parse & Route (`pelicanconf.py`)**: `PATH = "jim-blog"` and `DEFAULT_METADATA = {'status': 'draft'}` keep notes unpublished until `status: published` is set. The `pelican-obsidian` plugin (`PLUGINS = ["obsidian"]`) resolves `[[wikilinks]]` and `![[image.png]]` embeds.
3. **Compile & Test**: Pelican compiles `jim-blog/` + `themes/lakefront/` into `output/`. `pytest` runs 37 checks (zero-JS, WCAG landmarks/skip-links, internal link resolution, category landing pages, gallery derivatives, and Playwright viewports).
4. **Deploy**: Pushing `main` triggers `.github/workflows/deploy.yml` (`publishconf.py`, `RELATIVE_URLS = True`) to publish `output/` to GitHub Pages (`jimcollinsworth.com`).

## 2. Content Directory, Lanes, Tags & Pages (`jim-blog/`)

- **`jim-blog/posts/`** (`projects/`, `galleries/`, `reads/`): Subfolders organize notes in Obsidian without changing URLs (`posts/{slug}.html`). Setting `type: project` or `template: project` triggers `route_projects_to_root` to output at root `{slug}.html`.
- **`jim-blog/pages/`**: Standalone pages (`about.md` -> `about.html`, `reads.md` -> `reads.html`). There is **no** `home.md`; setting `featured: true` (or numeric priority `1..3`) places up to 3 items in the top showcase of `index.html` without displaying a `FEATURED` label.
- **`jim-blog/categories/<slug>.md`** (`category`): Standard Pelican categories (`category/{slug}.html`, `categories.html`). `load_category_and_tag_metadata` loads frontmatter and Markdown prose from `jim-blog/categories/<slug>.md` into Pelican `Category` objects while keeping reader-facing "Lanes" wording in templates.
- **`jim-blog/tags/<slug>.md`** (`tags`): Tags track **provenance** (`me`, `mine`, `ai`, `ours`, `theirs`) and **topics** (`hardware`, `music`, `taichi-108`). Optional files in `jim-blog/tags/<slug>.md` merge intro prose into `tags/{slug}.html`.
- **`jim-blog/media/`** (`images/`, `audio/`, `video/`, `docs/`): Copied to `output/media/`. Git-tracked assets must remain `<= 500 KB`; larger media links to external storage.

### Frontmatter Keys
```yaml
---
title: Post or Page Title
slug: url-slug                      # Output slug
date: 2026-12-17                    # Required for posts (modified: optional)
status: published                   # Defaults to 'draft' if omitted
category: taichi                    # Standard Pelican category (predefined landing pages in jim-blog/categories/<slug>.md)
tags: mine, hardware                # Provenance (me, mine, ai, ours, theirs) + topic tags
author: Jim Collinsworth            # Add LLM-<Model> when AI contributes
template: post                      # Maps to themes/lakefront/templates/<template>.html
type: project                       # 'project' routes to root <slug>.html; 'read' lists on /reads.html
summary: "Teaser; must describe AI role if AI edited or authored content."
featured: true                      # Selects item for top of index.html (max 3, no visible badge)
photo_url: media/images/example.jpg # Used by photo, read, reads, and featured items (caption: optional)
external_url: https://example.com   # Used by link and read templates (original_author:, isbn: optional)
---
```

## 3. How Templates Live & Work (`themes/lakefront/`)

Frontmatter `template: <name>` selects `themes/lakefront/templates/<name>.html` (`post` maps to `article.html`):
- **`base.html`**: Zero-JS shell (`#theme-toggle`, `#contrast-toggle`, `#text-size-toggle` checkboxes + CSS `:has()`), header (`Out of My Lane` left, `Jim Collinsworth` right, `<details>` hamburger inside `nav.site-nav` on Phone Portrait), and `MENUITEMS` (`Home`, `Reads`, `About`).
- **`index.html` & `static/css/style.css`**: `.home-layout` 3-tier shaded grid (using `var(--bg-subtle)` shading instead of divider lines):
  1. *Phone Portrait (`<= 640px`)*: 1-line header with hamburger menu, `0.94rem` text, `145px` max photo height, shaded alternating rows.
  2. *Phone Landscape (`<= 500px` height)*: 1-line inline nav header + `50% / 50%` two-up split (photo left, post cards right).
  3. *Tablet (`>= 768px`) & Desktop (`>= 1200px`)*: Shaded left featured column + right post stream (1 column on Tablet, 2-column grid on Desktop).
- **Page Templates**: `page.html` (standard prose), `reads.html` (intro photo/prose + filtered list of `template: read` or `type: read` posts).
- **Post & Taxonomy Templates**: `article.html` (`POST`), `project.html` (`APP`), `wip.html` (`WIP`), `read.html` (`READ`), `photo.html` (`PHOTO`), `gallery.html` (`GALLERY`), `link.html` (`LINK`), `idea.html` (`IDEA`), `chat.html` (`CHAT`), `category.html`, `categories.html`, `tag.html`, `tags.html`, `category_icon.html` (SVG provenance/type badges), `404.html`.

## 4. Content Guardrails & AI Provenance Rules (Strict)

- **Read-Only `jim-blog/` for AI**: Only Jim writes to, edits, creates, or deletes files in `jim-blog/` (`jim-blog/.obsidian/`, `posts/`, `pages/`, `categories/`, `tags/`, `media/`) — **do not even fix a misspelling or punctuation**. AI / Antigravity has free reign on the rest of the repository.
- **Placeholder Scaffolding**: Use bracketed placeholders (`[Placeholder summary]`, `[Reads page intro in progress]`) for missing copy.
- **Mandatory AI Provenance**: Whenever AI edits are requested or original content is generated by AI, frontmatter **must**: (1) tag provenance (`ai` or `ours` / `ai, mine`), (2) credit `LLM-<Model>` in `author:`, and (3) **describe the AI provenance/contribution in `summary:`**.

## 5. Maintainer CLI & Release Workflow

```powershell
uv sync                                                            # Install dependencies
uv run --no-sync pelican jim-blog -s pelicanconf.py -o output -d   # Build local output/
uv run --no-sync pelican --listen -r                              # Live preview at http://localhost:8000
uv run --no-sync pytest -v                                        # Run all 37 verification tests
```
- Work on `feature/*` or `bug/*` branches (`main` is production-only; push only when explicitly instructed).
- Increment version in `pyproject.toml` and `pelicanconf.py` on every commit set; keep `README.md`, `PLANNING.md`, `ROADMAP.md`, `JOURNAL.md`, `AGENTS.md`, and `TESTING.md` updated; verify UI edits with a `full_page=False` 3-viewport × 2-page browser-framed contact sheet.
