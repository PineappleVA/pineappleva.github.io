# pineappleva.github.io

Web de **Pineapple VA** · *Making things a little bit better*.

Sitio estático multipágina (HTML + CSS + JS, sin frameworks) publicado en
`https://pineappleva.github.io/`.

## Páginas

| Página | Contenido |
| --- | --- |
| `index.html` | Portada editorial: proyectos, origen, estado actual y últimas entradas |
| `proyectos.html` | Índice de los dos proyectos |
| `proyectos/study-plus/` | Study+: organización del día a día en el Safa-Grial |
| `proyectos/better-discovery/` | Better Discovery: galería de creaciones HTML y planes |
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

- **Editorial + producto**: papel cálido en claro, negro cálido en oscuro.
  Space Grotesk para titulares y texto; Space Mono solo para fechas, cifras y
  etiquetas técnicas. La portada alterna el índice editorial con dos capítulos
  de producto, sin pantallas completas ni bloques oscuros sueltos.
- **Estructura**: listas con numeración y separadores finos (proyectos,
  canales, equipo, blog); fichas con datos concretos y ninguna rejilla de
  tarjetas con iconos.
- **Color**: tinta para las acciones y los enlaces. El ámbar de Pineapple
  queda para el foco, la selección y marcas pequeñas. Sin degradados
  decorativos ni brillos.
- **Movimiento**: la cabecera se queda quieta y el contenido hace un relevo
  corto (fundido + 6 px) con View Transitions; en el resto, aparición sobria
  al hacer scroll. «Ahora mismo» cambia solo, con contador y línea de
  progreso. Todo respeta `prefers-reduced-motion`.
- **Botones**: planos, en tinta; el contorno fino sustituye a los brillos.
- **Tema**: claro por defecto; si el usuario cambia a oscuro se guarda en
  `localStorage['pa-theme']`. Los colores viven en variables CSS.

Referencias de la revisión de diciembre de 2026: Things (producto y datos
de compra por delante), Linear (interfaz real y secciones concretas), Apple
(una idea por bloque) y Basecamp (lenguaje directo).

## Contenido

- Study+ se presenta como disponible **solo en el Safa-Grial**.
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
