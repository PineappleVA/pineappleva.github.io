# pineappleva.github.io

Web de **Pineapple VA** · *Making things a little bit better*.

Sitio estático multipágina (HTML + CSS + JS, sin frameworks) publicado en
`https://pineappleva.github.io/`.

## Páginas

| Página | Contenido |
| --- | --- |
| `index.html` | Portada: los dos productos, principios y últimas entradas |
| `proyectos.html` | Study+ y Better Discovery, con el mismo peso |
| `proyectos/study-plus/` | Study+: en marcha en el Safa-Grial |
| `proyectos/better-discovery/` | Better Discovery: próximamente, sin fecha |
| `blog.html` | Índice del blog, con portada en todas las entradas |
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
    assets/banner.jpg
```

- `posts.json` es el manifiesto que usa la vista previa local y el respaldo si
  la API de GitHub falla. Guarda `banner`, `banner_alt` y dimensiones.
- `assets/js/blog.js` obtiene el índice (árbol de GitHub en producción,
  manifiesto en local), descarga el Markdown y lo renderiza con un subconjunto
  seguro: primero escapa el HTML y después convierte títulos, listas, citas,
  código, enlaces e imágenes.
- Las imágenes relativas se resuelven dentro de la carpeta de la entrada. Si
  hay `assets/banner.*`, se usa como portada de la tarjeta y del hero.
- El índice es una retícula uniforme de dos columnas: **todas** las entradas
  llevan imagen, fecha, tiempo de lectura y extracto. En móvil pasa a una.
- La Y inicial del comunicado «Y termina después de ocho meses» se compone
  con Archivo Black mediante `::first-letter`, sin sustituirla por un glifo
  matemático.

### Páginas estáticas y URLs limpias

GitHub Pages necesita un `index.html` real en cada URL limpia. Las entradas del
blog se generan desde Markdown; las fichas de producto se mantienen como HTML
estático en sus carpetas. Para regenerar las entradas y sincronizar las páginas
principales:

```bash
python3 scripts/build_blog_pages.py  # blog/<slug>/index.html
python3 scripts/sync_pages.py       # cabecera, pie, tema y copias limpias
```

`build_blog_pages.py` incrusta el artículo y sus metadatos en el HTML, de modo
que el contenido existe aunque JavaScript no se ejecute. `blog.js` lo actualiza
en cliente y añade canonical, Open Graph, JSON-LD y navegación entre entradas.

El workflow `.github/workflows/blog-pages.yml` genera las páginas estáticas de
las entradas y sincroniza las páginas principales cuando cambian las entradas
o sus plantillas; commitea el resultado con `[skip ci]`. Las URLs del sitemap
usan la barra final de las carpetas.

## Diseño

`assets/css/style.css` define el sistema visual:

- **Marca Pineapple**: fondo cálido oscuro (`#131007`) y ámbar (`#f5a623`).
  El tema claro usa un blanco roto (`#fbfbfa`) con el mismo ámbar como relleno
  y un ámbar tostado (`#a35f00`) para texto pequeño, que pasa contraste AA.
- **Tipografía autoalojada** en `assets/fonts/`: **Space Grotesk** (300–700)
  para el texto y **Archivo Black** (400) para la firma y el titular de
  portada. Sin peticiones a Google Fonts; las dos fuentes se precargan.
- **Jerarquía tipo producto**: titular grande y centrado en la portada, mucho
  aire, filetes finos, tarjetas de 16–18 px y botones en píldora. La cabecera
  es de cristal (`backdrop-filter`) y se vuelve opaca en móvil.
- **Productos**: las dos fichas comparten estructura, altura y jerarquía.
  Study+ lleva el estado «En marcha en el Safa-Grial»; Better Discovery,
  «Próximamente». Ninguna se presenta como nota al margen.
- **Componentes**: listas editoriales, fichas de datos, formularios grandes,
  acordeones nativos y un único acento. El ámbar nunca se usa como texto
  pequeño sobre blanco.
- **Tema**: sigue `prefers-color-scheme`; el botón guarda la elección en
  `localStorage['pa-theme']`. Todos los colores viven en variables CSS; las
  ilustraciones y los rótulos cambian con el tema, sin mezclar superficies.
- **Movimiento**: aparición corta al hacer scroll, transiciones de 150–250 ms
  y la palabra del titular (`colegios / escuelas / institutos / aulas`), que
  cambia con desenfoque. Todo se desactiva con `prefers-reduced-motion`.
- **Sin JavaScript**: la navegación se muestra en línea, los esqueletos del
  blog se ocultan, la palabra del titular se queda en «colegios» y las
  entradas siguen siendo HTML estático.

## SEO y accesibilidad

- Títulos y descripciones únicos; canonical, Open Graph y Twitter Card con
  imagen 1200×630 (`assets/img/og-pineapple.png`) en todas las páginas.
- JSON-LD: `Organization` + `WebSite` en la portada, `BlogPosting` +
  `BreadcrumbList` en cada entrada, `Blog`, `CollectionPage`, `AboutPage`,
  `ContactPage` + `FAQPage`, `WebApplication` en Study+ y
  `SoftwareApplication` en Better Discovery.
- `sitemap.xml` con las dos fichas de producto y fechas reales; `robots.txt`
  solo excluye la plantilla `entrada.html`.
- Accesibilidad: enlace de salto, foco visible, contraste comprobado en ambos
  temas, formularios con `label`, aviso `role="status"`, menú con foco
  atrapado, `aria-expanded`, cierre con Escape, jerarquía de encabezados sin
  saltos y enlaces externos anunciados al lector de pantalla.

## Contenido

- Study+ está en marcha y solo se usa en el Safa-Grial.
- Better Discovery es un producto en preparación: aparece en la portada, en
  `/proyectos/`, en el pie y en el sitemap, con el estado «Próximamente» y sin
  fecha inventada.
- El comunicado de cierre de Y está en el blog: `blog/posts/adios-a-y/`.
  Y no forma parte del índice de productos.
- Las entradas antiguas conservan su texto original, con una nota de
  actualización al principio. Las que no tratan sobre Y no la mencionan.
- Las páginas se revisan con fecha visible en el pie: última actualización,
  2 de diciembre de 2026.

## Probar en local

```bash
python3 serve.py 8080
# http://localhost:8080
```

`serve.py` sirve los archivos reales y mantiene el respaldo de rutas limpias.
