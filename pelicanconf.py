"""
pelicanconf.py — Pelican Static Site Generator Configuration
for out of my lane (outofmylane)
Author: Jim Collinsworth & LLM-Gemini3.8, LLM-Argon, LLM-Hydrogen, LLM-Carbon, LLM-Neon
Version: 0.8.11.06
"""

import hashlib
from pathlib import Path
import re
import yaml
import markdown
from PIL import Image, ImageOps
from pelican import signals
from pelican.contents import Article
from pelican.urlwrappers import Category, Tag

AUTHOR = 'Jim Collinsworth'
SITENAME = 'Out of My Lane'
SITESUBTITLE = 'Jim Collinsworth'
SITEURL = ""

PATH = "jim-blog"
PAGE_PATHS = ["pages"]
ARTICLE_PATHS = ["posts"]
STATIC_PATHS = ["media", "extra"]

# Default all articles and pages to draft status
DEFAULT_METADATA = {
    'status': 'draft',
}

TIMEZONE = 'America/Chicago'
DEFAULT_LANG = 'en'

# Navigation Menu Configuration
MENUITEMS = (
    ('Home', '/index.html', 'index.html'),
    ('Reads', '/reads.html', 'reads'),
    ('About', '/about.html', 'about'),
)

# Clean URL structure
ARTICLE_URL = 'posts/{slug}.html'
ARTICLE_SAVE_AS = 'posts/{slug}.html'
PAGE_URL = '{slug}.html'
PAGE_SAVE_AS = '{slug}.html'
PAGE_HIDDEN_SAVE_AS = ''
INDEX_SAVE_AS = 'index.html'

# Category renamed to Lanes throughout the site
USE_FOLDER_AS_CATEGORY = False
DEFAULT_CATEGORY = ''
CATEGORY_URL = 'lanes/{slug}.html'
CATEGORY_SAVE_AS = 'lanes/{slug}.html'
CATEGORIES_URL = 'lanes.html'
CATEGORIES_SAVE_AS = 'lanes.html'

# Tags for provenance and topics
TAG_URL = 'tags/{slug}.html'
TAG_SAVE_AS = 'tags/{slug}.html'
TAGS_URL = 'tags.html'
TAGS_SAVE_AS = 'tags.html'

# Disable unneeded index files
ARCHIVES_SAVE_AS = ''
AUTHORS_SAVE_AS = ''
AUTHOR_SAVE_AS = ''

# Custom Theme
THEME = 'themes/lakefront'
_STYLE_CSS_PATH = Path(__file__).resolve().parent / THEME / 'static' / 'css' / 'style.css'
CSS_VERSION = hashlib.sha256(_STYLE_CSS_PATH.read_bytes()).hexdigest()[:8] if _STYLE_CSS_PATH.is_file() else '1'

# Feed generation disabled for development
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

DEFAULT_PAGINATION = False
RELATIVE_URLS = True

# special ignores due to obsidian/git use and raw camera files
IGNORE_FILES = ['.#*', '.obsidian', '*.ARW', '*.arw', '*.RAW', '*.raw', '*.DNG', '*.dng']

# Content template shortcodes and labels
TYPE_METADATA = {
    'post': {'code': 'POST', 'label': 'Post', 'icon': 'feather'},
    'idea': {'code': 'IDEA', 'label': 'Idea', 'icon': 'sparkle'},
    'link': {'code': 'LINK', 'label': 'Link', 'icon': 'link'},
    'photo': {'code': 'PHOTO', 'label': 'Photo', 'icon': 'camera'},
    'gallery': {'code': 'GALLERY', 'label': 'Photo Gallery', 'icon': 'gallery'},
    'chat': {'code': 'CHAT', 'label': 'Chat', 'icon': 'message'},
    'project': {'code': 'APP', 'label': 'Application / Project', 'icon': 'box'},
    'til': {'code': 'TIL', 'label': 'Today I Learned', 'icon': 'bulb'},
    'read': {'code': 'READ', 'label': 'Book / Reading Note', 'icon': 'book'},
    'view': {'code': 'VIEW', 'label': 'Media / View Note', 'icon': 'film'},
    'spec': {'code': 'SPEC', 'label': 'Specification', 'icon': 'file-text'},
    'wip': {'code': 'WIP', 'label': 'Work In Progress', 'icon': 'clock'},
}

PLUGINS = [
    "obsidian",
]

def merge_lane_and_tag_metadata(generator):
    """
    Merge Markdown prose and YAML frontmatter from jim-blog/lanes/<lane>.md
    and jim-blog/tags/<tag>.md into Pelican Category and Tag objects.
    Lanes are strictly defined by files present in jim-blog/lanes/.
    Zero phantom or starter categories are injected.
    """
    content_path = Path(generator.settings.get('PATH', 'jim-blog'))
    lanes_dir = content_path / 'lanes'
    if not lanes_dir.exists():
        lanes_dir = content_path / 'categories'
    tags_dir = content_path / 'tags'

    # Build category lookup from current generator categories
    cat_dict = {}
    for cat, arts in generator.categories:
        cat_dict[cat.slug] = (cat, arts)

    valid_lanes = set()
    if lanes_dir.exists():
        for lane_file in lanes_dir.glob('**/*.md'):
            raw = lane_file.read_text(encoding='utf-8')
            meta = {}
            body = raw
            if raw.startswith('---'):
                parts = raw.split('---', 2)
                if len(parts) >= 3:
                    try:
                        meta = yaml.safe_load(parts[1]) or {}
                    except Exception:
                        meta = {}
                    body = parts[2].strip()

            slug = meta.get('slug', lane_file.stem)
            title = meta.get('title', slug.replace('-', ' ').title())
            summary = meta.get('summary', '')
            if isinstance(summary, list):
                summary = ' '.join(str(s) for s in summary)
            intro_html = markdown.markdown(body) if body else ''

            valid_lanes.add(slug)

            if slug in cat_dict:
                cat, _ = cat_dict[slug]
            else:
                cat = Category(slug, generator.settings)
                cat_dict[slug] = (cat, [])
                generator.categories.append((cat, []))

            cat.slug = slug
            cat.name = title
            cat.title = title
            cat.summary = summary
            cat.intro_html = intro_html
            cat.meta = meta

            valid_lanes.add(slug)
            valid_lanes.add(cat.slug)

    # Strictly retain only categories that exist in jim-blog/lanes/
    generator.categories = [(cat, arts) for cat, arts in generator.categories if cat.slug in valid_lanes]

    # For any article whose category is not a valid lane, clear article.category to prevent 404 links
    if hasattr(generator, 'articles'):
        for art in generator.articles:
            if hasattr(art, 'category') and art.category and art.category.slug not in valid_lanes:
                art.category = None

    # Process tags similarly
    if hasattr(generator, 'tags') and tags_dir.exists():
        tag_dict = {tag.slug: tag for tag in generator.tags.keys()}
        for tag_file in tags_dir.glob('**/*.md'):
            raw = tag_file.read_text(encoding='utf-8')
            meta = {}
            body = raw
            if raw.startswith('---'):
                parts = raw.split('---', 2)
                if len(parts) >= 3:
                    try:
                        meta = yaml.safe_load(parts[1]) or {}
                    except Exception:
                        meta = {}
                    body = parts[2].strip()

            slug = meta.get('slug', tag_file.stem)
            title = meta.get('title', slug.replace('-', ' ').title())
            summary = meta.get('summary', '')
            if isinstance(summary, list):
                summary = ' '.join(str(s) for s in summary)
            intro_html = markdown.markdown(body) if body else ''

            if slug in tag_dict:
                tag = tag_dict[slug]
            else:
                tag = Tag(slug, generator.settings)
                tag_dict[slug] = tag
                generator.tags[tag] = []

            tag.slug = slug
            tag.name = title
            tag.title = title
            tag.summary = summary
            tag.intro_html = intro_html
            tag.meta = meta


signals.article_generator_finalized.connect(merge_lane_and_tag_metadata)


def collect_featured_items(generators):
    """
    Collect featured items across articles, pages, lanes (categories), and tags.
    Selects up to 3 items and injects featured_items and featured_slugs into template context.
    """
    featured_list = []

    for gen in generators:
        # Check articles
        if hasattr(gen, 'articles'):
            for art in gen.articles:
                feat = art.metadata.get('featured')
                if feat and str(feat).lower() not in ('false', '0', 'none', ''):
                    featured_list.append({
                        'type': 'article',
                        'title': art.title,
                        'slug': art.slug,
                        'url': art.url,
                        'date': art.date,
                        'template': getattr(art, 'template', getattr(art, 'type', 'post')),
                        'summary': getattr(art, 'summary', ''),
                        'photo_url': getattr(art, 'photo_url', getattr(art, 'featured_image', '')),
                        'caption': getattr(art, 'caption', ''),
                        'provenance': getattr(art, 'provenance', ', '.join(t.name for t in art.tags) if art.tags else ''),
                        'author': art.author,
                        'order': int(feat) if isinstance(feat, int) or (isinstance(feat, str) and str(feat).isdigit()) else 999,
                        'raw': art,
                    })

        # Check pages (excluding home and hidden)
        if hasattr(gen, 'pages'):
            for pg in gen.pages:
                if pg.slug == 'home':
                    continue
                feat = pg.metadata.get('featured')
                if feat and str(feat).lower() not in ('false', '0', 'none', ''):
                    featured_list.append({
                        'type': 'page',
                        'title': pg.title,
                        'slug': pg.slug,
                        'url': pg.url,
                        'date': getattr(pg, 'date', None),
                        'template': getattr(pg, 'template', 'page'),
                        'summary': getattr(pg, 'summary', ''),
                        'photo_url': getattr(pg, 'photo_url', getattr(pg, 'featured_image', '')),
                        'caption': getattr(pg, 'caption', ''),
                        'provenance': getattr(pg, 'provenance', ''),
                        'author': pg.author,
                        'order': int(feat) if isinstance(feat, int) or (isinstance(feat, str) and str(feat).isdigit()) else 999,
                        'raw': pg,
                    })

        # Check categories (lanes)
        if hasattr(gen, 'categories'):
            for cat, _ in gen.categories:
                meta = getattr(cat, 'meta', {})
                feat = meta.get('featured')
                if feat and str(feat).lower() not in ('false', '0', 'none', ''):
                    featured_list.append({
                        'type': 'lane',
                        'title': cat.name,
                        'slug': cat.slug,
                        'url': cat.url,
                        'date': None,
                        'template': 'lane',
                        'summary': getattr(cat, 'summary', ''),
                        'photo_url': meta.get('featured_image', meta.get('photo_url', '')),
                        'caption': '',
                        'provenance': '',
                        'author': None,
                        'order': int(feat) if isinstance(feat, int) or (isinstance(feat, str) and str(feat).isdigit()) else 999,
                        'raw': cat,
                    })

        # Check tags
        if hasattr(gen, 'tags'):
            for tag in gen.tags.keys():
                meta = getattr(tag, 'meta', {})
                feat = meta.get('featured')
                if feat and str(feat).lower() not in ('false', '0', 'none', ''):
                    featured_list.append({
                        'type': 'tag',
                        'title': tag.name,
                        'slug': tag.slug,
                        'url': tag.url,
                        'date': None,
                        'template': 'tag',
                        'summary': getattr(tag, 'summary', ''),
                        'photo_url': meta.get('featured_image', meta.get('photo_url', '')),
                        'caption': '',
                        'provenance': '',
                        'author': None,
                        'order': int(feat) if isinstance(feat, int) or (isinstance(feat, str) and str(feat).isdigit()) else 999,
                        'raw': tag,
                    })

    # Sort by order ascending, then date descending
    featured_list.sort(key=lambda x: (x['order'], -(x['date'].timestamp() if x['date'] else 0)))

    # Limit to top 3
    featured_items = featured_list[:3]
    featured_slugs = {item['slug'] for item in featured_items}

    # Inject into generator contexts
    for gen in generators:
        gen.context['featured_items'] = featured_items
        gen.context['featured_slugs'] = featured_slugs


signals.all_generators_finalized.connect(collect_featured_items)


def route_projects_to_root(content):
    """Route any article with type: project or template: project to root {slug}.html."""
    if isinstance(content, Article):
        t_type = str(content.metadata.get('type', '')).strip().lower()
        t_tmpl = str(content.metadata.get('template', '')).strip().lower()
        if t_type == 'project' or t_tmpl == 'project':
            if 'url' not in content.metadata:
                content.override_url = f"{content.slug}.html"
            if 'save_as' not in content.metadata:
                content.override_save_as = f"{content.slug}.html"


signals.content_object_init.connect(route_projects_to_root)


GALLERY_IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp', '.gif'}
GALLERY_MAX_EDGE = 1400
GALLERY_WEBP_EDGES = (480, 900, 1400)
_GALLERY_RESIZE_TASKS: dict[Path, list[tuple[str, int, str]]] = {}


def _extract_photo_caption(img_path: Path, im: Image.Image) -> str:
    """Return YYYY-MM-DD from EXIF DateTimeOriginal or PXL filename, else stem."""
    try:
        exif = im.getexif()
        dt = exif.get(36867) or exif.get(306)
        if dt and isinstance(dt, str) and len(dt) >= 10:
            return dt[:10].replace(':', '-')
    except Exception:
        pass
    m = re.match(r'^PXL_(\d{4})(\d{2})(\d{2})_', img_path.stem)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    return img_path.stem


def _compute_resized_dims(width: int, height: int, max_edge: int) -> tuple[int, int]:
    """Compute target dimensions preserving aspect ratio within max_edge."""
    longest = max(width, height)
    if longest <= max_edge:
        return width, height
    scale = max_edge / longest
    return max(1, round(width * scale)), max(1, round(height * scale))


def _read_oriented_size(img_path: Path) -> tuple[int, int] | None:
    """Return EXIF-oriented (width, height) for a local image file, or None."""
    try:
        with Image.open(img_path) as im:
            orientation = im.getexif().get(274, 1)
            w, h = im.size
            if orientation in (5, 6, 7, 8):
                w, h = h, w
            return w, h
    except Exception:
        return None


def collect_gallery_images(generator):
    """
    Discover browser-displayable images from article `gallery_dir` frontmatter,
    attach lead-image dimensions for hero images, and schedule Pillow WebP/JPEG
    derivatives for `signals.finalized`.
    """
    content_path = Path(generator.settings.get('PATH', 'jim-blog'))
    _GALLERY_RESIZE_TASKS.clear()

    for art in getattr(generator, 'articles', []):
        lead_raw = str(art.metadata.get('photo_url') or art.metadata.get('featured_image') or '').strip().lstrip('/')
        if lead_raw and not lead_raw.startswith(('http://', 'https://')):
            lead_dims = _read_oriented_size(content_path / lead_raw)
            if lead_dims:
                art.lead_image_width, art.lead_image_height = lead_dims

        gallery_dir_raw = str(art.metadata.get('gallery_dir', '')).strip().strip('/')
        if not gallery_dir_raw:
            art.gallery_images = []
            continue

        src_dir = content_path / gallery_dir_raw
        if not src_dir.is_dir():
            art.gallery_images = []
            continue

        rel_subdir = gallery_dir_raw
        if rel_subdir.startswith('media/'):
            rel_subdir = rel_subdir[len('media/'):]

        items = []
        since_last_wide = 2
        image_files = sorted(
            (p for p in src_dir.iterdir() if p.is_file() and p.suffix.lower() in GALLERY_IMAGE_EXTENSIONS),
            key=lambda p: p.name.lower(),
        )
        for img_path in image_files:
            web_rel = f"media/gallery-web/{rel_subdir}/{img_path.stem}.jpg"
            try:
                with Image.open(img_path) as im:
                    orientation = im.getexif().get(274, 1)
                    w, h = im.size
                    if orientation in (5, 6, 7, 8):
                        w, h = h, w
                    rw, rh = _compute_resized_dims(w, h, GALLERY_MAX_EDGE)
                    caption = _extract_photo_caption(img_path, im)
            except Exception:
                continue

            tasks = _GALLERY_RESIZE_TASKS.setdefault(img_path, [])
            tasks.append((web_rel, GALLERY_MAX_EDGE, 'JPEG'))

            webp_variants: list[dict[str, object]] = []
            seen_widths: set[int] = set()
            for edge in GALLERY_WEBP_EDGES:
                vw, _vh = _compute_resized_dims(w, h, edge)
                if vw in seen_widths:
                    continue
                seen_widths.add(vw)
                webp_rel = f"media/gallery-web/{rel_subdir}/{img_path.stem}-{vw}w.webp"
                tasks.append((webp_rel, edge, 'WEBP'))
                webp_variants.append({'url': webp_rel, 'width': vw})

            is_portrait = rh > rw
            ratio = (rw / rh) if rh > 0 else 1.0
            is_pano = ratio > 2.0
            is_wide = is_pano or (not is_portrait and ratio >= 1.5 and since_last_wide >= 4)
            if is_wide:
                since_last_wide = 0
            else:
                since_last_wide += 1

            items.append({
                'url': web_rel,
                'webp_variants': webp_variants,
                'alt': f"{art.title} — {caption}",
                'caption': caption,
                'width': rw,
                'height': rh,
                'is_portrait': is_portrait,
                'is_wide': is_wide,
            })

        art.gallery_images = items


def write_gallery_web_derivatives(pelican_obj):
    """Emit EXIF-transposed WebP and JPEG derivatives into OUTPUT_PATH, skipping up-to-date files."""
    output_path = Path(pelican_obj.settings.get('OUTPUT_PATH', 'output'))
    for src_path, targets in _GALLERY_RESIZE_TASKS.items():
        try:
            src_mtime = src_path.stat().st_mtime
        except OSError:
            continue

        stale_targets = []
        for web_rel, max_edge, fmt in targets:
            dst_path = output_path / web_rel
            if dst_path.exists():
                try:
                    if dst_path.stat().st_mtime >= src_mtime:
                        continue
                except OSError:
                    pass
            stale_targets.append((dst_path, max_edge, fmt))

        if not stale_targets:
            continue

        try:
            with Image.open(src_path) as im:
                base_im = ImageOps.exif_transpose(im)
                if base_im.mode not in ('RGB', 'L'):
                    base_im = base_im.convert('RGB')
                for dst_path, max_edge, fmt in stale_targets:
                    dst_path.parent.mkdir(parents=True, exist_ok=True)
                    variant = base_im.copy()
                    variant.thumbnail((max_edge, max_edge), Image.Resampling.LANCZOS)
                    if fmt == 'WEBP':
                        variant.save(dst_path, format='WEBP', quality=80, method=4)
                    else:
                        variant.save(dst_path, format='JPEG', quality=82, optimize=True)
        except Exception:
            continue


signals.article_generator_finalized.connect(collect_gallery_images)
signals.finalized.connect(write_gallery_web_derivatives)

