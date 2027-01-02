"""
test_pelican_e2e.py — Tier 2 End-to-End Build & Static Link Integrity Tests
Author: Jim Collinsworth & LLM-Gemini3.8
"""

from pathlib import Path
import re
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = REPO_ROOT / "output"


def test_core_pages_exist():
    """Verify essential pages are generated in output/."""
    assert (OUTPUT_DIR / "index.html").exists(), "index.html must exist"
    assert (OUTPUT_DIR / "reads.html").exists(), "reads.html must exist"
    assert (OUTPUT_DIR / "about.html").exists(), "about.html must exist"
    assert (OUTPUT_DIR / "ai-metronome.html").exists(), "ai-metronome.html must exist at root"
    assert (OUTPUT_DIR / "sensor-net.html").exists(), "sensor-net.html must exist at root"
    assert not (OUTPUT_DIR / "posts" / "ai-metronome.html").exists(), "posts/ai-metronome.html must not exist"
    assert not (OUTPUT_DIR / "posts" / "sensor-net.html").exists(), "posts/sensor-net.html must not exist"
    assert (OUTPUT_DIR / "categories.html").exists(), "categories.html must exist"
    assert not (OUTPUT_DIR / "lanes.html").exists(), "legacy lanes.html must not exist"
    assert (OUTPUT_DIR / "tags.html").exists(), "tags.html must exist"
    assert (OUTPUT_DIR / "theme" / "css" / "style.css").exists(), "style.css must exist"


def test_no_unauthored_or_corrupt_pages():
    """Ensure all root HTML files correspond to source content or standard entry points, and no corrupt artifacts exist."""
    content_dir = REPO_ROOT / "jim-blog"
    pages_dir = content_dir / "pages"
    posts_dir = content_dir / "posts"
    authored_pages = {f"{p.stem}.html" for p in pages_dir.rglob("*.md")} if pages_dir.exists() else set()
    authored_posts = {f"{p.stem}.html" for p in posts_dir.rglob("*.md")} if posts_dir.exists() else set()
    standard_entry_points = {"index.html", "categories.html", "tags.html", "search.html", "404.html"}
    expected_root_html = authored_pages | authored_posts | standard_entry_points

    # 1. Corrupt artifact check
    corrupt_filenames = ["false", "''", '""', "none", "null"]
    for corrupt in corrupt_filenames:
        assert not (OUTPUT_DIR / corrupt).exists(), f"Corrupt artifact '{corrupt}' found in output/"

    # 2. Check that root HTML pages only come from authored content or standard entry points
    root_html_files = {p.name for p in OUTPUT_DIR.glob("*.html")}
    unexpected_html = root_html_files - expected_root_html
    assert not unexpected_html, f"Unexpected unauthored HTML pages found in output/: {unexpected_html}"


def test_internal_links_resolve():
    """Crawl all relative internal href links in HTML files and verify targets exist."""
    href_pattern = re.compile(r"href=[\"']([^\"'#]+)(?:#[^\"']*)?[\"']", re.IGNORECASE)
    html_files = list(OUTPUT_DIR.glob("**/*.html"))

    for html_file in html_files:
        content = html_file.read_text(encoding="utf-8")
        matches = href_pattern.findall(content)
        for link in matches:
            # Skip external links, mailto, and fragment-only links
            if link.startswith(("http://", "https://", "mailto:", "tel:", "javascript:")):
                continue

            # Resolve relative link relative to the current file's parent directory (strip query string)
            clean_link = link.split("?", 1)[0]
            target_path = (html_file.parent / clean_link).resolve()

            # Ignore missing favicon if not provided yet
            if "favicon" in link:
                continue

            assert target_path.exists(), (
                f"Broken internal link '{link}' in {html_file.relative_to(REPO_ROOT)}: "
                f"Resolved target does not exist at {target_path}"
            )


def test_categories_from_content():
    """Verify that every predefined category in jim-blog/categories/ is emitted in output/category/."""
    import yaml

    categories_content_dir = REPO_ROOT / "jim-blog" / "categories"
    categories_output_dir = OUTPUT_DIR / "category"
    assert categories_output_dir.exists(), "output/category/ directory must exist"
    expected_categories = set()
    for p in categories_content_dir.glob("*.md"):
        raw = p.read_text(encoding="utf-8")
        slug = p.stem
        if raw.startswith("---"):
            parts = raw.split("---", 2)
            if len(parts) >= 3:
                meta = yaml.safe_load(parts[1]) or {}
                slug = str(meta.get("slug", p.stem)).strip()
        expected_categories.add(f"{slug}.html")
    actual_categories = {p.name for p in categories_output_dir.glob("*.html")}
    missing = expected_categories - actual_categories
    assert not missing, (
        f"Missing category landing pages in output/category/: {sorted(missing)}"
    )
    assert ".html" not in actual_categories, "Empty category '.html' must not be generated"

    # Verify categories.html lists links to every predefined category landing page
    categories_index_html = (OUTPUT_DIR / "categories.html").read_text(encoding="utf-8")
    for fname in expected_categories:
        assert f"category/{fname}" in categories_index_html, (
            f"categories.html missing link to category/{fname}"
        )


def test_obsidian_templates_configured():
    """Verify the 4 Obsidian authoring templates and templates.json exist."""
    templates_dir = REPO_ROOT / ".obsidian" / "templates"
    assert (REPO_ROOT / ".obsidian" / "templates.json").exists(), ".obsidian/templates.json must exist"
    for name in ("post.md", "read.md", "photo-gallery.md", "project.md"):
        assert (templates_dir / name).exists(), f"Missing Obsidian template: {name}"


def test_gallery_dir_images_rendered_and_exist():
    """Verify photos-chicago-sunrises gallery renders all web-displayable photos and excludes RAW files."""
    gallery_html = OUTPUT_DIR / "posts" / "photos-chicago-sunrises.html"
    assert gallery_html.exists(), "output/posts/photos-chicago-sunrises.html must exist"
    html = gallery_html.read_text(encoding="utf-8")
    assert ".ARW" not in html and ".arw" not in html, "RAW .ARW files must not appear in gallery HTML"

    src_dir = REPO_ROOT / "jim-blog" / "media" / "blog-chicago-sunrises"
    expected_count = sum(
        1 for p in src_dir.iterdir() if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".gif"}
    )
    img_matches = re.findall(r'class="gallery-card-img"', html)
    assert len(img_matches) == expected_count, (
        f"Expected {expected_count} gallery images, found {len(img_matches)}"
    )

    for rel_src in re.findall(r'<img[^>]+src="([^"]+)"[^>]*class="gallery-card-img"', html):
        target = (gallery_html.parent / rel_src).resolve()
        assert target.exists(), f"Missing generated gallery derivative: {target}"

    # Verify responsive WebP srcset derivatives exist on disk
    srcsets = re.findall(r'<source\s+type="image/webp"\s+srcset="([^"]+)"', html)
    assert len(srcsets) >= expected_count, (
        f"Expected at least {expected_count} WebP <source> elements, found {len(srcsets)}"
    )
    for srcset in srcsets:
        for entry in srcset.split(","):
            rel_webp = entry.strip().split()[0]
            webp_target = (gallery_html.parent / rel_webp).resolve()
            assert webp_target.exists(), f"Missing generated WebP derivative: {webp_target}"

    # Verify hero image uses fetchpriority="high", explicit dimensions, and no lazy loading
    hero_match = re.search(r'<img[^>]+class="single-photo-img"[^>]*>', html)
    assert hero_match, "Gallery hero image not found"
    hero_tag = hero_match.group(0)
    assert 'fetchpriority="high"' in hero_tag, "Gallery hero image must set fetchpriority=\"high\""
    assert 'loading="lazy"' not in hero_tag, "Gallery hero image must not use loading=\"lazy\""
    assert 'width="' in hero_tag and 'height="' in hero_tag, "Gallery hero image must include width and height"

    # Verify stylesheet cache-busting query string is rendered
    assert re.search(r'theme/css/style\.css\?v=[0-9a-f]{8}', html), (
        "Built HTML must include 8-char SHA-256 CSS_VERSION cache-buster on style.css"
    )

    # Verify no duplicate lightbox DOM, no date captions in grid, and in-place checkbox zoom toggles
    assert 'class="css-lightbox"' not in html, "Gallery must not emit duplicate lightbox DOM"
    grid_match = re.search(r'<section class="gallery-grid"[^>]*>(.*?)</section>', html, re.S)
    assert grid_match, "Gallery grid section not found"
    assert "<figcaption" not in grid_match.group(1), "Gallery grid cards must not render date figcaptions"
    zoom_toggles = re.findall(r'class="[^"]*gallery-zoom-toggle[^"]*"', grid_match.group(1))
    assert len(zoom_toggles) == expected_count, (
        f"Expected {expected_count} in-place zoom toggles, found {len(zoom_toggles)}"
    )

