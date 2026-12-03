#!/usr/bin/env python3
"""Genera una página HTML real por entrada del blog.

Lee blog/posts/posts.json y el Markdown de cada entrada, y escribe
blog/<slug>/index.html a partir de entrada.html. El artículo queda
también en el HTML (no solo lo pinta JavaScript) y cada URL tiene sus
metadatos. Ejecutar desde la raíz:
    python3 scripts/build_blog_pages.py
"""
from pathlib import Path
from html import escape
import json
import re
import unicodedata

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "entrada.html"
POSTS = ROOT / "blog" / "posts"
BASE = "https://pineappleva.github.io"


def title_of(md):
    m = re.search(r"^#{1,3}\s+(.+)$", md, re.M)
    return re.sub(r"[*_`]+", "", m.group(1)).strip() if m else ""


def excerpt_of(md, limit=170):
    lines = md.splitlines()
    seen_title = False
    buf = []
    for line in lines:
        t = line.strip()
        if not t:
            if buf:
                break
            continue
        if not seen_title:
            if re.match(r"^#{1,3}\s+", t):
                seen_title = True
            continue
        if t.startswith("> **Nota de actualización"):
            continue
        if re.match(r"^[-*#>|!]", t) or re.match(r"^(-{3,}|\*{3,})$", t) or t.startswith("```"):
            break
        buf.append(t)
        if len(" ".join(buf)) > limit:
            break
    text = " ".join(buf)
    text = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[*_`]+", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    cut = text[:limit]
    sp = cut.rfind(" ")
    return (cut[:sp] if sp > 90 else cut).rstrip(",;:.—-") + "…"


def heading_id(text, used):
    base = unicodedata.normalize("NFD", text)
    base = "".join(c for c in base if unicodedata.category(c) != "Mn")
    base = re.sub(r"[^a-z0-9\s-]", "", base.lower()).strip()
    base = re.sub(r"\s+", "-", base)[:60] or "seccion"
    result, n = base, 2
    while result in used:
        result = f"{base}-{n}"
        n += 1
    used.add(result)
    return result


def inline(text, slug):
    """Subconjunto de Markdown en línea, con el HTML ya escapado."""
    text = re.sub(
        r"!\[([^]]*)\]\(([^)\s]+)\)",
        lambda m: f'<img src="{escape(resolve(m.group(2), slug), quote=True)}" alt="{escape(m.group(1), quote=True)}" loading="lazy" decoding="async">',
        text,
    )
    text = re.sub(
        r"\[([^]]+)\]\((https?:[^)\s]+)\)",
        lambda m: f'<a href="{escape(m.group(2), quote=True)}" target="_blank" rel="noopener">{m.group(1)}</a>',
        text,
    )
    text = re.sub(
        r"\[([^]]+)\]\((?!https?:)([^)\s]+)\)",
        lambda m: f'<a href="{escape(resolve(m.group(2), slug), quote=True)}">{m.group(1)}</a>',
        text,
    )
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(^|[^*])\*([^*\n]+)\*", r"\1<em>\2</em>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def resolve(url, slug):
    url = url.strip()
    if re.match(r"^(https?:|/|#|mailto:|data:|tel:)", url, re.I):
        return url
    return f"/blog/posts/{slug}/{url.removeprefix('./')}"


def render_markdown(md, slug):
    """Render suficiente para las entradas del blog, sin HTML en crudo."""
    lines = md.replace("\r\n", "\n").split("\n")
    out, para, quote, items = [], [], [], []
    list_type = None
    in_code = False
    code = []
    used = set()
    first_heading = True

    def flush_para():
        nonlocal para
        if not para:
            return
        if len(para) == 1:
            m = re.fullmatch(r'<img src="([^"]*)" alt="([^"]*)" loading="lazy" decoding="async">', para[0])
            if m:
                if m.group(2):
                    out.append(f'<figure><img src="{m.group(1)}" alt="{m.group(2)}" loading="lazy" decoding="async"><figcaption>{m.group(2)}</figcaption></figure>')
                else:
                    out.append(f"<p>{para[0]}</p>")
                para = []
                return
        out.append("<p>" + " ".join(para) + "</p>")
        para = []

    def flush_list():
        nonlocal list_type, items
        if list_type:
            out.append("".join(f"<li>{inline(x, slug)}</li>" for x in items) + f"</{list_type}>")
            list_type = None
            items = []

    def flush_quote():
        nonlocal quote
        if quote:
            out.append("<blockquote>" + " ".join(inline(x, slug) for x in quote) + "</blockquote>")
            quote = []

    def flush_all():
        flush_para()
        flush_list()
        flush_quote()

    for raw in lines:
        t = raw.strip()
        if t.startswith("```"):
            if in_code:
                out.append("<pre><code>" + escape("\n".join(code)) + "</code></pre>")
                code = []
                in_code = False
            else:
                flush_all()
                in_code = True
            continue
        if in_code:
            code.append(raw)
            continue
        if not t:
            flush_all()
            continue
        if re.fullmatch(r"(-{3,}|\*{3,})", t):
            flush_all()
            out.append("<hr>")
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", t)
        if m:
            flush_all()
            level = len(m.group(1))
            text = m.group(2)
            if first_heading and level == 1:
                first_heading = False
                continue  # el h1 lo pone el hero de la página
            inner = inline(escape(text), slug)
            if level >= 2:
                out.append(f'<h{level} id="{heading_id(text, used)}">{inner}</h{level}>')
            else:
                out.append(f"<h{level}>{inner}</h{level}>")
            continue
        m = re.match(r"^>\s?(.*)$", t)
        if m:
            flush_para()
            flush_list()
            quote.append(escape(m.group(1)))
            continue
        m = re.match(r"^[-*•]\s+(.*)$", t)
        if m:
            flush_para()
            flush_quote()
            if list_type != "ul":
                flush_list()
                list_type = "ul"
                out.append("<ul>")
            items.append(escape(m.group(1)))
            continue
        m = re.match(r"^\d+[.)]\s+(.*)$", t)
        if m:
            flush_para()
            flush_quote()
            if list_type != "ol":
                flush_list()
                list_type = "ol"
                out.append("<ol>")
            items.append(escape(m.group(1)))
            continue
        if list_type:
            items[-1] += " " + escape(t)
            continue
        if quote:
            quote.append(escape(t))
            continue
        para.append(inline(escape(t), slug))
    if in_code:
        out.append("<pre><code>" + escape("\n".join(code)) + "</code></pre>")
    flush_all()
    return "\n        ".join(out)


def replace_once(text, old, new):
    if old not in text:
        raise SystemExit(f"no encuentro en la plantilla: {old[:70]}")
    return text.replace(old, new, 1)


def main():
    template = TEMPLATE.read_text(encoding="utf-8")
    data = json.loads((POSTS / "posts.json").read_text(encoding="utf-8"))
    slugs = set()
    for entry in data.get("posts", []):
        slug, filename = entry["slug"], entry["file"]
        md_path = POSTS / slug / filename
        if not md_path.exists():
            print(f"aviso: falta {md_path}")
            continue
        md = md_path.read_text(encoding="utf-8")
        title = title_of(md) or slug.replace("-", " ")
        desc = entry.get("description") or excerpt_of(md) or "Una entrada del blog de Pineapple."
        url = f"{BASE}/blog/{slug}/"
        date = filename[:10]
        html = template
        if slug == "adios-a-y":
            html = replace_once(html, "<body>", '<body class="post-y">')
        html = replace_once(html, "  <meta name=\"robots\" content=\"noindex\">\n", "  <meta name=\"robots\" content=\"index, follow, max-image-preview:large\">\n")
        html = replace_once(html, "<title>Entrada · Blog · Pineapple VA</title>", f"<title>{escape(title)} · Blog · Pineapple VA</title>")
        html = replace_once(html, '<meta name="description" content="Una entrada del blog de Pineapple.">', f'<meta name="description" content="{escape(desc, quote=True)}">')
        html = replace_once(html, '<link rel="canonical" href="https://pineappleva.github.io/blog/">', f'<link rel="canonical" href="{url}">')
        html = replace_once(html, '<meta property="og:title" content="Entrada · Blog · Pineapple VA">', f'<meta property="og:title" content="{escape(title, quote=True)}">')
        html = replace_once(html, '<meta property="og:description" content="Una entrada del blog de Pineapple.">', f'<meta property="og:description" content="{escape(desc, quote=True)}">')
        html = replace_once(html, '<meta property="og:url" content="https://pineappleva.github.io/blog/">', f'<meta property="og:url" content="{url}">')
        html = replace_once(html, '<meta name="twitter:title" content="Entrada · Blog · Pineapple VA">', f'<meta name="twitter:title" content="{escape(title, quote=True)}">')
        html = replace_once(html, '<meta name="twitter:description" content="Una entrada del blog de Pineapple.">', f'<meta name="twitter:description" content="{escape(desc, quote=True)}">')
        html = replace_once(html, '<meta property="article:published_time" content="2026-01-01T00:00:00+01:00">', f'<meta property="article:published_time" content="{date}T09:00:00+01:00">')
        image = f"{BASE}/assets/img/og-pineapple.png"
        banner = entry.get("banner", "")
        if banner:
            image = f"{BASE}/blog/posts/{slug}/assets/{banner}"
        jsonld = {
            "@context": "https://schema.org",
            "@type": "BlogPosting",
            "headline": title,
            "description": desc,
            "datePublished": date,
            "dateModified": date,
            "inLanguage": "es",
            "url": url,
            "mainEntityOfPage": {"@type": "WebPage", "@id": url},
            "image": [image],
            "author": {"@type": "Organization", "name": "Pineapple VA", "url": f"{BASE}/"},
            "publisher": {
                "@type": "Organization",
                "name": "Pineapple VA",
                "logo": {"@type": "ImageObject", "url": f"{BASE}/assets/img/icon-512.png", "width": 512, "height": 512},
            },
        }
        breadcrumb = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{BASE}/"},
                {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{BASE}/blog/"},
                {"@type": "ListItem", "position": 3, "name": title},
            ],
        }
        ld = (
            '<script type="application/ld+json">'
            + json.dumps(jsonld, ensure_ascii=False).replace("</", "<\\/")
            + "</script>\n  <script type=\"application/ld+json\">"
            + json.dumps(breadcrumb, ensure_ascii=False).replace("</", "<\\/")
            + "</script>"
        )
        html = replace_once(html, "  <!-- post-jsonld -->", "  " + ld)
        html = replace_once(html, '<meta name="twitter:image" content="https://pineappleva.github.io/assets/img/og-pineapple.png">', f'<meta name="twitter:image" content="{image}">')
        html = replace_once(html, '<h1 id="postTitle">Cargando…</h1>', f'<h1 id="postTitle">{escape(title)}</h1>')
        html = replace_once(html, '<p class="post-hero-meta" id="postMeta" hidden></p>', f'<p class="post-hero-meta" id="postMeta"><span class="pill">{date}</span></p>')
        skeleton = re.search(r'          <div class="skel-post".*?          </div>\n', html, re.S)
        if not skeleton:
            raise SystemExit("no encuentro el esqueleto del artículo")
        html = html[:skeleton.start()] + "          " + render_markdown(md, slug) + "\n" + html[skeleton.end():]
        if banner:
            banner_url = f"{BASE}/blog/posts/{slug}/assets/{banner}"
            html = html.replace(
                '<meta property="og:image" content="https://pineappleva.github.io/assets/img/og-pineapple.png">',
                f'<meta property="og:image" content="{banner_url}">',
                1,
            )
            dims_w = entry.get("banner_w") or 1200
            dims_h = entry.get("banner_h") or 630
            html = replace_once(html, '<meta property="og:image:width" content="1200">', f'<meta property="og:image:width" content="{dims_w}">')
            html = replace_once(html, '<meta property="og:image:height" content="630">', f'<meta property="og:image:height" content="{dims_h}">')
            html = replace_once(html, '<meta property="og:image:alt" content="Pineapple VA: webs y herramientas para colegios">', f'<meta property="og:image:alt" content="{escape(entry.get("banner_alt") or title, quote=True)}">')
            old_banner = '<img id="postBanner" class="post-banner" src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="" hidden>'
            alt = entry.get("banner_alt") or f"Ilustración de «{title}»"
            w = entry.get("banner_w")
            h = entry.get("banner_h")
            dims = f' width="{w}" height="{h}"' if w and h else ""
            new_banner = (
                f'<img id="postBanner" class="post-banner" src="/blog/posts/{slug}/assets/{banner}"'
                f'{dims} alt="{escape(alt, quote=True)}" decoding="async" fetchpriority="high">'
            )
            html = replace_once(html, old_banner, new_banner)
        img_alt = escape(entry.get("banner_alt") or title, quote=True) if banner else "Pineapple VA: webs y herramientas para colegios"
        html = replace_once(html, '<meta name="twitter:image:alt" content="Pineapple VA: webs y herramientas para colegios">', f'<meta name="twitter:image:alt" content="{img_alt}">')
        html = html.replace('data-md-dir="/blog/posts" data-api-dir="blog/posts"', f'data-md-dir="/blog/posts" data-api-dir="blog/posts" data-static-post="{slug}"', 1)
        out = ROOT / "blog" / slug / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        slugs.add(slug)
        print(f"escrito blog/{slug}/index.html")

    # feed RSS del blog (mismo contenido que la lista)
    items = []
    for entry in data.get("posts", []):
        slug, filename = entry["slug"], entry["file"]
        md_path = POSTS / slug / filename
        if not md_path.exists():
            continue
        md = md_path.read_text(encoding="utf-8")
        title = title_of(md) or slug.replace("-", " ")
        desc = excerpt_of(md, limit=220) or ""
        date = filename[:10]
        items.append((date, title, desc, f"{BASE}/blog/{slug}/"))
    items.sort(reverse=True)
    def rfc822(d):
        return f"{d}T09:00:00+01:00"
    feed = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">',
        "  <channel>",
        "    <title>Blog de Pineapple VA</title>",
        f"    <link>{BASE}/blog/</link>",
        "    <description>Cambios, decisiones y cierres de Pineapple VA, contados con fechas.</description>",
        "    <language>es-ES</language>",
        f"    <lastBuildDate>{rfc822(items[0][0])}</lastBuildDate>" if items else "",
        f'    <atom:link href="{BASE}/blog/feed.xml" rel="self" type="application/rss+xml"/>',
    ]
    for date, title, desc, url in items:
        feed += [
            "    <item>",
            f"      <title>{escape(title)}</title>",
            f"      <link>{url}</link>",
            f'      <guid isPermaLink="true">{url}</guid>',
            f"      <pubDate>{rfc822(date)}</pubDate>",
            f"      <description>{escape(desc)}</description>",
            "    </item>",
        ]
    feed += ["  </channel>", "</rss>", ""]
    (ROOT / "blog" / "feed.xml").write_text("\n".join(feed), encoding="utf-8")
    print("escrito blog/feed.xml")

    # borra páginas de entradas que ya no existen
    for directory in (ROOT / "blog").iterdir():
        if not directory.is_dir() or directory.name == "posts":
            continue
        if directory.name not in slugs and (directory / "index.html").exists():
            (directory / "index.html").unlink()
            try:
                directory.rmdir()
            except OSError:
                pass
            print(f"eliminada blog/{directory.name}/")


if __name__ == "__main__":
    main()
