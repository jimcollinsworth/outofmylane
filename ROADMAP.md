# `ROADMAP.md` — Long-Term Vision & Feature Backlog

Feature backlog, layout proposals, and pipeline explorations for `outofmylane`.

---

## 1. Core Principles

1. **Static & Local-First**: Markdown authored in Obsidian (`content/`), compiled by Pelican to static HTML/CSS without proprietary lock-in.
2. **Zero Client-Side JavaScript**: Published editorial pages ship zero `<script>` tags; theme controls and responsive menus use HTML5 (`<input type="checkbox">`, `<details>`) and CSS (`:has()`, Grid, media queries).
3. **Explicit Provenance**: Verbatim human text ownership with frontmatter tags (`me`, `mine`, `ai`, `ours`, `theirs`), `LLM-<Model>` author attribution, and `summary` disclosure whenever AI contributes.

---

## 2. Responsive Layout & Template Backlog

### A. Per-Page & Per-Lane Layout Variants
- **Option B Sidebar Split**: Shaded left column (`~26%`, `var(--bg-subtle)`) displaying active Lanes and topic/provenance tags paired with a right content stream (`~74%`), selectable per page or Lane via frontmatter (`layout: sidebar`).
- **Media & Vertical Splits**: Two-photo side-by-side comparison blocks, photo-left / prose-right editorial blocks, and vertical half-split shaded row bands.

### B. Remaining Content Templates
- **Shipped**: `page.html`, `reads.html`, `article.html` (`post`), `project.html` (`APP`), `wip.html` (`WIP`), `read.html` (`READ`), `photo.html` (`PHOTO`), `link.html` (`LINK`), `idea.html` (`IDEA`), `chat.html` (`CHAT`), `404.html`.
- **Planned**:
  - `til.html` (`TIL`), `view.html` (`VIEW`), `spec.html` (`SPEC`).
  - `gallery.html`: Multi-photo mosaic viewer with EXIF fields and links to external full-resolution albums.
  - Interactive `apps` sandbox: Isolated iframe/embed container for standalone tools, kept separate from zero-JS editorial templates.

---

## 3. Content & Data Pipeline Enhancements

1. **Pixeltable & Data-File Integration**: Expose structured JSON/YAML sidecar data (`content/data/*.json`, synced from `pipeline-tools` / Pixeltable) to Jinja2 templates for photo telemetry and tag lookups.
2. **Audio & MIDI Playback**: HTML5 `<audio>` support for MP3 posts and static notation/MIDI download blocks for music and `.obsidian/plugins/midi-logger` sessions.
3. **Build-Time Image Processing**: Automated WebP/AVIF derivative generation and `<= 500 KB` size checks via Pillow in `pelicanconf.py`.
4. **Feeds & Search**: Atom/RSS feed activation once post count grows, and optional static search index generation.

---

## 4. Zero-JS Reader Feedback & Traffic Proposals

### A. Build-Time Form Commenting (Zero Client JS)
1. **HTML5 `<form method="POST">`**: Posts reader comments to a Google Apps Script webhook writing to a private Google Sheet.
2. **Build-Time Sync (`tools/sync_comments.py`)**: Filters spam and renders approved comments as static HTML blocks on rebuild.

### B. Zero-JS Traffic Archiving
- **GitHub Pages**: Periodic Python script (`tools/fetch_github_traffic.py`) archiving 14-day GitHub REST API traffic views (`/repos/{owner}/{repo}/traffic/views`) into `content/data/traffic.json`.
- **Self-Hosted Server Option**: HTTP server access log analysis (AWStats) if mirrored outside GitHub Pages.
