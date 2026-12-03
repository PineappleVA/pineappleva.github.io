#!/usr/bin/env python3
"""Sincroniza cabecera, pie y tema de las páginas principales.

Toma como referencia index.html. No toca el contenido de cada página.
También copia cada página.html a su carpeta limpia (p. ej. blog.html →
blog/index.html). Ejecutar desde la raíz:
    python3 scripts/sync_pages.py
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
VERSION = "20261202w"
PAGES = ["blog", "proyectos", "comunidad", "equipo", "contacto", "estado", "terminos"]

index = (ROOT / "index.html").read_text(encoding="utf-8")
header = re.search(r'  <header class="site-header">.*?</header>', index, re.S).group(0)
footer = re.search(r'  <footer class="site-footer">.*?</footer>', index, re.S).group(0)
theme = re.search(r'  <script>\n    /\* Tema:.*?\n  </script>', index, re.S).group(0)


def current(page):
    h = header
    if page == "blog":
        h = h.replace('<a href="/blog/">Blog</a>', '<a href="/blog/" aria-current="page">Blog</a>', 1)
    elif page in {"proyectos", "comunidad", "equipo", "contacto"}:
        h = h.replace(f'<a href="/{page}/">{page.capitalize()}</a>', f'<a href="/{page}/" aria-current="page">{page.capitalize()}</a>', 1)
        # etiquetas con tilde / nombre compuesto
        label = {"comunidad": "Comunidad", "equipo": "Equipo", "contacto": "Contacto", "proyectos": "Proyectos"}[page]
        h = h.replace(f'<a href="/{page}/">{label}</a>', f'<a href="/{page}/" aria-current="page">{label}</a>', 1)
    return h


for page in PAGES:
    source = ROOT / f"{page}.html"
    if not source.exists():
        continue
    html = source.read_text(encoding="utf-8")

    # Tema claro/oscuro coherente (por defecto, oscuro de marca).
    # Primero fuera cualquier versión anterior; después se inserta una sola.
    html = re.sub(r'  <script>\s*/\* Tema:.*?</script>\n', '', html, flags=re.S)
    html = re.sub(r"  <script>\s*\(function \(\) \{.*?localStorage\.getItem\('pa-theme'\).*?</script>\n", '', html, flags=re.S)
    html = html.replace('  <link rel="stylesheet" href="/assets/css/style.css', theme + '\n  <link rel="stylesheet" href="/assets/css/style.css', 1)

    html = re.sub(r'(<meta name="theme-color" content=")[^"]*(">)', r'\1#131007\2', html, count=1)
    html = re.sub(r'/assets/css/style\.css\?v=[^"\']+', f'/assets/css/style.css?v={VERSION}', html)
    html = re.sub(r'/assets/js/main\.js\?v=[^"\']+', f'/assets/js/main.js?v={VERSION}', html)
    html = re.sub(r'/assets/js/blog\.js(\?v=[^"\']+)?', f'/assets/js/blog.js?v={VERSION}', html)
    html = re.sub(r'/assets/js/status\.js(\?v=[^"\']+)?', f'/assets/js/status.js?v={VERSION}', html)

    html = re.sub(r'  <header class="site-header">.*?</header>', current(page), html, count=1, flags=re.S)
    html = re.sub(r'  <footer class="site-footer">.*?</footer>', footer, html, count=1, flags=re.S)

    source.write_text(html, encoding="utf-8")
    target = ROOT / page / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    print(f"sincronizada {page}.html → {page}/index.html")

# Plantilla de cada entrada: mantiene la navegación y el pie compartidos.
entry = ROOT / "entrada.html"
if entry.exists():
    html = entry.read_text(encoding="utf-8")
    html = re.sub(r'  <script>\s*/\* Tema:.*?</script>\n', '', html, flags=re.S)
    html = html.replace('  <link rel="stylesheet" href="/assets/css/style.css', theme + '\n  <link rel="stylesheet" href="/assets/css/style.css', 1)
    html = re.sub(r'  <header class="site-header">.*?</header>', current("blog"), html, count=1, flags=re.S)
    html = re.sub(r'  <footer class="site-footer">.*?</footer>', footer, html, count=1, flags=re.S)
    html = re.sub(r'/assets/css/style\.css\?v=[^"\']+', f'/assets/css/style.css?v={VERSION}', html)
    html = re.sub(r'/assets/js/main\.js\?v=[^"\']+', f'/assets/js/main.js?v={VERSION}', html)
    html = re.sub(r'/assets/js/blog\.js(\?v=[^"\']+)?', f'/assets/js/blog.js?v={VERSION}', html)
    entry.write_text(html, encoding="utf-8")
    print("sincronizada entrada.html")

# Fichas de producto: navegación y pie iguales al resto del sitio.
for slug in ("study-plus", "better-discovery"):
    product = ROOT / "proyectos" / slug / "index.html"
    if not product.exists():
        continue
    html = product.read_text(encoding="utf-8")
    html = re.sub(r'  <header class="site-header">.*?</header>', current("proyectos"), html, count=1, flags=re.S)
    html = re.sub(r'  <footer class="site-footer">.*?</footer>', footer, html, count=1, flags=re.S)
    html = re.sub(r'/assets/css/style\.css\?v=[^"\']+', f'/assets/css/style.css?v={VERSION}', html)
    html = re.sub(r'/assets/js/main\.js\?v=[^"\']+', f'/assets/js/main.js?v={VERSION}', html)
    product.write_text(html, encoding="utf-8")
    print(f"sincronizada ficha de proyecto: {slug}")

# 404: cabecera común, sin página activa, y el mismo pie.
p404 = ROOT / "404.html"
if p404.exists():
    html = p404.read_text(encoding="utf-8")
    html = re.sub(r'  <header class="site-header">.*?</header>', header, html, count=1, flags=re.S)
    html = re.sub(r'  <footer class="site-footer">.*?</footer>', footer, html, count=1, flags=re.S)
    html = re.sub(r'/assets/css/style\.css\?v=[^"\']+', f'/assets/css/style.css?v={VERSION}', html)
    html = re.sub(r'/assets/js/main\.js\?v=[^"\']+', f'/assets/js/main.js?v={VERSION}', html)
    html = html.replace('<li><span>Study+ · Próximamente</span></li>', '<li><a href="/proyectos/study-plus/">Study+ · Centro piloto</a></li>')
    p404.write_text(html, encoding="utf-8")
    print("sincronizada 404.html")
