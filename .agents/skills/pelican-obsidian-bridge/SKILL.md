---
name: pelican-obsidian-bridge
description: >-
  Configure and maintain the Markdown authoring flow between the Obsidian vault and the Pelican static site generator for outofmylane, enforcing hard text-immutability and AI provenance guardrails. Use whenever inspecting, scaffolding, or modifying files in content/ or .obsidian/.
---

# Pelican-Obsidian Bridge & Content Guardrails (`outofmylane`)

This skill governs how Obsidian Markdown in `content/` maps into Pelican (`pelicanconf.py`) and enforces hard authoring guardrails for AI agents.

---

## 1. Hard Content Guardrails (Non-Negotiable)

> [!CAUTION]
> 1. **Zero Unrequested or Unapproved Text Changes**:
>    - Never modify, reword, proofread, reformat, or "clean up" existing human-authored prose in `content/` (`posts/`, `pages/`, `lanes/`, `tags/`).
>    - **Do NOT even fix a misspelling, typo, capitalization, or punctuation** unless Jim explicitly asks for that specific text edit and approves it.
> 2. **Mandatory Bracketed Placeholders for Scaffolding**:
>    - When scaffolding a page, post, lane, or empty template state without human copy, always use obvious bracketed placeholders (`[Placeholder summary]`, `[Reads page intro in progress]`, `[Lane notes in progress]`). Never invent simulated prose.
> 3. **Mandatory AI Provenance & `summary` Disclosure**:
>    - Whenever Jim explicitly requests AI text edits or AI-authored/co-authored content in `content/`, frontmatter **must** include all three:
>      1. **Provenance Tag**: Include `ai` (or `ours`, or `ai, mine`) in `tags:`.
>      2. **Model Attribution**: Include the exact `LLM-<Model>` identifier in `author:` (e.g., `author: Jim Collinsworth, LLM-Carbon`).
>      3. **Summary Description**: Explicitly state the AI provenance/contribution inside `summary:` (e.g., `summary: "Hardware notes for XIAO nRF52840 Sense (synthesized from repo README by LLM-Argon)."`).

---

## 2. Obsidian Vault & Attachment Configuration

- **Vault Root**: The repository root (`d:\projects\outofmylane`) is opened directly in Obsidian.
- **Attachment Target (`.obsidian/app.json`)**: `"attachmentFolderPath": "content/media/images"` ensures pasted screenshots/photos save inside Pelican's `PATH = "content"`.
- **Plugin Resolution (`pelican-obsidian`)**: Enabled via `PLUGINS = ["obsidian"]` in `pelicanconf.py` (with `IGNORE_FILES = ['.#*', '.obsidian']`). Resolves Obsidian `[[wikilinks]]` and `![[image.png]]` embeds, while `STATIC_PATHS = ["media", "extra"]` mirrors `content/media/` to `output/media/`.
- **Asset Size Limit**: Every file committed under `content/media/` must stay `<= 500 KB`. Host larger media externally.

---

## 3. Folder Organization & Pelican Routing

- **`content/posts/`** (`projects/`, `galleries/`, `reads/`):
  - Subfolders organize notes in Obsidian without altering URLs (`posts/{slug}.html`).
  - Articles with `type: project` or `template: project` are routed to root `{slug}.html` by `route_projects_to_root` in `pelicanconf.py`.
  - Articles with `template: read` or `type: read` automatically appear on `/reads.html`.
- **`content/pages/`**: Standalone pages (`about.md` -> `about.html`, `reads.md` -> `reads.html`). There is **no** `home.md`; setting `featured: true` (or numeric order `1..3`) places items in the top showcase of `index.html` silently (no visible `FEATURED` badge).
- **`content/lanes/<slug>.md`**: Defines Lanes (`category: <slug>`). Only lanes with a `.md` file in `content/lanes/` are emitted (`lanes/{slug}.html`, `lanes.html`).
- **`content/tags/<slug>.md`**: Optional Markdown prose merged into `tags/{slug}.html`.

---

## 4. Standard Frontmatter Schema

- **Draft by Default**: `DEFAULT_METADATA = {'status': 'draft'}` keeps Obsidian working notes private until `status: published` is added.

```yaml
---
title: "[Post Title]"
slug: post-slug
date: 2026-12-17
status: draft                       # Set to 'published' to emit in output/
category: taichi                    # Must match content/lanes/<slug>.md
tags: mine, topic                   # Add 'ai' or 'ours' if AI contributed
author: Jim Collinsworth            # Add ', LLM-<Model>' if AI contributed
template: post                      # post, project, wip, read, photo, link, idea, chat
type: read                          # Optional ('project' -> root URL; 'read' -> /reads.html)
summary: "[Placeholder summary]"    # Must describe AI contribution when AI is involved
---

[Post content in progress]
```
