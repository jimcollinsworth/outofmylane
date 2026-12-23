---
name: pelican-obsidian-bridge
description: >-
  Configure and maintain the Markdown authoring flow between the Obsidian vault (jim-blog/) and the Pelican static site generator for outofmylane, enforcing read-only AI boundaries and AI provenance guardrails. Use whenever inspecting jim-blog/ or configuring Pelican/Obsidian integration.
---

# Pelican-Obsidian Bridge & Content Guardrails (`outofmylane`)

This skill governs how Obsidian Markdown in `jim-blog/` maps into Pelican (`pelicanconf.py`) and enforces authoring boundaries for AI agents.

---

## 1. Hard Content Guardrails (Non-Negotiable)

> [!CAUTION]
> 1. **`jim-blog/` is Strictly Read-Only for AI / Antigravity**:
>    - Only Jim ever writes to, edits, creates, or deletes files inside `jim-blog/` (`jim-blog/.obsidian/`, `posts/`, `pages/`, `lanes/`, `tags/`, `media/`).
>    - **Do NOT modify, reword, proofread, reformat, create, or delete any file in `jim-blog/`** — **do not even fix a misspelling, typo, capitalization, or punctuation**.
>    - AI / Antigravity has free reign over the rest of the repository (code, `themes/`, `tests/`, `tools/`, CI workflows, and governance docs).
> 2. **Mandatory Bracketed Placeholders for Scaffolding**:
>    - When scaffolding templates or empty template states without human copy, always use obvious bracketed placeholders (`[Placeholder summary]`, `[Reads page intro in progress]`, `[Lane notes in progress]`). Never invent simulated prose.
> 3. **Mandatory AI Provenance & `summary` Disclosure**:
>    - Whenever Jim places AI-assisted or AI-authored text into `jim-blog/`, frontmatter **must** include all three:
>      1. **Provenance Tag**: Include `ai` (or `ours`, or `ai, mine`) in `tags:`.
>      2. **Model Attribution**: Include the exact `LLM-<Model>` identifier in `author:` (e.g., `author: Jim Collinsworth, LLM-Carbon`).
>      3. **Summary Description**: Explicitly state the AI provenance/contribution inside `summary:` (e.g., `summary: "Hardware notes for XIAO nRF52840 Sense (synthesized from repo README by LLM-Argon)."`).

---

## 2. Obsidian Vault & Attachment Configuration

- **Vault Root**: `d:\projects\outofmylane\jim-blog` (`jim-blog/.obsidian/`) is opened directly in Obsidian as a standalone vault separated from blog code and docs.
- **Attachment Target (`jim-blog/.obsidian/app.json`)**: Managed exclusively by Jim inside Obsidian; assets land under `jim-blog/media/images`.
- **Plugin Resolution (`pelican-obsidian`)**: `PATH = "jim-blog"` and `PLUGINS = ["obsidian"]` in `pelicanconf.py` (with `IGNORE_FILES = ['.#*', '.obsidian']`). Resolves Obsidian `[[wikilinks]]` and `![[image.png]]` embeds, while `STATIC_PATHS = ["media", "extra"]` mirrors `jim-blog/media/` to `output/media/`.
- **Asset Size Limit**: Every file committed under `jim-blog/media/` must stay `<= 500 KB`. Host larger media externally.

---

## 3. Folder Organization & Pelican Routing

- **`jim-blog/posts/`** (`projects/`, `galleries/`, `reads/`):
  - Subfolders organize notes in Obsidian without altering URLs (`posts/{slug}.html`).
  - Articles with `type: project` or `template: project` are routed to root `{slug}.html` by `route_projects_to_root` in `pelicanconf.py`.
  - Articles with `template: read` or `type: read` automatically appear on `/reads.html`.
- **`jim-blog/pages/`**: Standalone pages (`about.md` -> `about.html`, `reads.md` -> `reads.html`). There is **no** `home.md`; setting `featured: true` (or numeric order `1..3`) places items in the top showcase of `index.html` silently (no visible `FEATURED` badge).
- **`jim-blog/lanes/<slug>.md`**: Defines Lanes (`category: <slug>`). Only lanes with a `.md` file in `jim-blog/lanes/` are emitted (`lanes/{slug}.html`, `lanes.html`).
- **`jim-blog/tags/<slug>.md`**: Optional Markdown prose merged into `tags/{slug}.html`.

---

## 4. Standard Frontmatter Schema

- **Draft by Default**: `DEFAULT_METADATA = {'status': 'draft'}` keeps Obsidian working notes private until `status: published` is added.

```yaml
---
title: "[Post Title]"
slug: post-slug
date: 2026-12-17
status: draft                       # Set to 'published' to emit in output/
category: taichi                    # Must match jim-blog/lanes/<slug>.md
tags: mine, topic                   # Add 'ai' or 'ours' if AI contributed
author: Jim Collinsworth            # Add ', LLM-<Model>' if AI contributed
template: post                      # post, project, wip, read, photo, link, idea, chat
type: read                          # Optional ('project' -> root URL; 'read' -> /reads.html)
summary: "[Placeholder summary]"    # Must describe AI contribution when AI is involved
---

[Post content in progress]
```
