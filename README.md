# pineappleva.github.io

Web de **Pineapple VA** · *Making things a little bit better*.

Sitio estático multipágina (HTML + CSS + JS, sin frameworks) publicado en
`https://pineappleva.github.io/`.

## Páginas

| Página | Contenido |
| --- | --- |
| `index.html` | Portada: Study+, origen y últimas entradas |
| `proyectos.html` | Study+ y las explorazioni aparcadas |
| `proyectos/study-plus/` | Study+: organización del día a día en el Safa-Grial |
| `proyectos/better-discovery/` | Exploración aparcada (noindex): qué probamos y qué aprendimos |
| `blog.html` | Índice del blog |
| `entrada.html` → `blog/<slug>/` | Página individual de cada entrada |
| `comunidad.html` | Origen y vías de participación |
| `equipo.html` | Jaime, David y formulario para colaborar |
| `contacto.html` | Canales, formulario y preguntas frecuentes |
| `404.html` | Error y respaldo de rutas heredadas |

Navegación: **Inicio · Blog · Información ▾** (Proyectos, Comunidad, Equipo, Contacto).

## Blog

Cada entrada vive en `blog/posts/<slug>/` con un Markdown cuyo nombre empieza
por la fecha:

```
blog/posts/
  posts.json
  adios-a-y/
    2026-12-02.md
  septiembre-ya-esta-aqui/
    2026-09-15.md
    assets/banner.png
```

- `posts.json` es el manifiesto que usa la vista previa local y el respaldo si
  la API de GitHub falla. Hay que añadir cada entrada nueva.
- `assets/js/blog.js` obtiene el índice (árbol de GitHub en producción,
  manifiesto en local), descarga el Markdown y lo renderiza con un subconjunto
  seguro: primero escapa el HTML y después convierte títulos, listas, citas,
  código, enlaces e imágenes.
- Las imágenes relativas se resuelven dentro de la carpeta de la entrada. Si
  hay `assets/banner.*`, se usa como portada.
- Las tarjetas del índice no llevan iconos repetidos: solo número de edición,
  fecha, tiempo de lectura y extracto.

### Páginas estáticas y URLs limpias

GitHub Pages no sirve `/blog/<slug>` ni `/proyectos/<slug>` si solo existe una
plantilla. Por eso se generan archivos reales:

```bash
python3 scripts/build_blog_pages.py     # blog/<slug>/index.html
python3 scripts/build_project_pages.py  # proyectos/<slug>/index.html
python3 scripts/sync_pages.py           # páginas principales y copias limpias
```

`build_blog_pages.py` incrusta el artículo y sus metadatos en el HTML, de modo
que el contenido existe aunque JavaScript no se ejecute. `blog.js` lo actualiza
en cliente y añade canonical, Open Graph, JSON-LD y navegación entre entradas.

El workflow `.github/workflows/blog-pages.yml` ejecuta los generadores en cada
push a `main` que toque entradas o páginas, y commitea el resultado con
`[skip ci]`. Las URLs del sitemap usan la barra final de las carpetas.

## Diseño

`assets/css/style.css` define el sistema visual:

- **Marca Pineapple**: fondo cálido oscuro (`#131007`) y ámbar (`#f5a623`).
  El tema claro usa un blanco roto (`#fbfbfa`) con el mismo ámbar como relleno
  y un ámbar tostado (`#8a5a00`) para texto pequeño, que sí pasa contraste.
- **Tipografía del sistema** (`-apple-system`, `SF Pro`, `Segoe UI`): cero
  peticiones a Google Fonts, carga inmediata y aspecto nativo en cada sistema.
- **Jerarquía tipo producto**: titular grande y centrado en la portada, mucho
  aire, filetes finos, tarjetas de 20–26 px y botones en píldora. La cabecera
  es de cristal (`backdrop-filter`) y se vuelve opaca en móvil.
- **Componentes**: listas editoriales, fichas de datos, formularios grandes,
  acordeones nativos y un único acento. El ámbar nunca se usa como texto
  pequeño sobre blanco.
- **Tema**: sigue `prefers-color-scheme`; el botón guarda la elección en
  `localStorage['pa-theme']`. Todos los colores viven en variables CSS.
- **Movimiento**: aparición corta al hacer scroll y transiciones de 150–250 ms.
  Todo se desactiva con `prefers-reduced-motion`.
- **Sin JavaScript**: la navegación se muestra en línea, los esqueletos del
  blog se ocultan y las entradas siguen siendo HTML estático.

## SEO y accesibilidad

- Títulos y descripciones únicos; canonical, Open Graph y Twitter Card con
  imagen 1200×630 (`assets/img/og-pineapple.png`) en todas las páginas.
- JSON-LD: `Organization` + `WebSite` en la portada, `BlogPosting` +
  `BreadcrumbList` en cada entrada, `Blog`, `CollectionPage`, `AboutPage`,
  `ContactPage` + `FAQPage` y `WebApplication` en Study+.
- `sitemap.xml` con fechas reales, `robots.txt` con el sitemap y
  `blog/feed.xml` (RSS) generado por `build_blog_pages.py`.
- Better Discovery y `entrada.html` llevan `noindex`; no están en el sitemap.
- Accesibilidad: enlace de salto, foco visible, contraste comprobado en ambos
  temas, formularios con `label`, aviso `role="status"`, menú con foco
  atrapado, `aria-expanded`, cierre con Escape, jerarquía de encabezados sin
  saltos y enlaces externos anunciados al lector de pantalla.

## Contenido
## Contenido

- Study+ es el único proyecto que se presenta como activo y disponible
  **solo en el Safa-Grial**.
- Better Discovery se cuenta como exploración aparcada: aparece al final de
  `/proyectos/` y en el pie, nunca como protagonista.
- El comunicado de cierre de 𝕐 está en el blog: `blog/posts/adios-a-y/`.
  𝕐 no forma parte del índice de proyectos.
- Las entradas antiguas conservan su texto original, con una nota de
  actualización al principio. Las que no tratan sobre 𝕐 no la mencionan.
- No hay secciones de relleno ni proyectos presentados como activos cuando ya
  terminaron.

## Probar en local

```bash
python3 serve.py 8080
# http://localhost:8080
```

`serve.py` sirve los archivos reales y mantiene el respaldo de rutas limpias.
