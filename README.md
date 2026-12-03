# pineappleva.github.io

Web de **Pineapple VA** · *Making things a little bit better*.

Sitio estático multipágina (HTML + CSS + JS, sin frameworks) publicado en
`https://pineappleva.github.io/`.

## Páginas

| Página | Contenido |
| --- | --- |
| `index.html` | Portada con Study+ destacado, enlaces y últimas entradas |
| `proyectos.html` | Directorio editorial de Study+, Better Discovery y el archivo de Y |
| `proyectos/study-plus/` | Study+: en uso en el Safa-Grial, con acceso piloto |
| `proyectos/better-discovery/` | Better Discovery: próximamente, sin fecha |
| `blog.html` | Índice del blog, con portada en todas las entradas |
| `entrada.html` → `blog/<slug>/` | Página individual de cada entrada |
| `comunidad.html` | Origen y vías de participación |
| `equipo.html` | Jaime Gaming, Founder & CEO, y formulario para colaborar |
| `contacto.html` | Canales, formulario y preguntas frecuentes |
| `estado.html` | Estado del servicio consultado desde la API pública |
| `terminos.html` | Términos y condiciones de uso |
| `404.html` | Error y respaldo de rutas heredadas |

Navegación: **Inicio · Proyectos · Blog · Información ▾** (Comunidad, Equipo, Contacto).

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

- `posts.json` es el manifiesto que leen el generador estático y la ruta de
  respaldo. Guarda `banner`, `banner_alt` y dimensiones.
- `scripts/build_blog_pages.py` genera el índice, cada artículo y el feed RSS
  a partir del manifiesto y el Markdown. El contenido principal no depende de
  JavaScript ni de la API de GitHub.
- `assets/js/blog.js` queda para `entrada.html?p=...`: lee el manifiesto local,
  descarga la entrada y la renderiza con un subconjunto seguro de Markdown.
- Las imágenes relativas se resuelven dentro de la carpeta de la entrada. Si
  hay `assets/banner.*`, se usa como portada de la tarjeta y del hero.
- El índice es una retícula uniforme de dos columnas: **todas** las entradas
  llevan imagen, fecha, tiempo de lectura y extracto. En móvil pasa a una.
- La Y inicial del comunicado «Y termina después de ocho meses» se compone
  con Archivo Black mediante `::first-letter`.

### Páginas estáticas y URLs limpias

GitHub Pages necesita un `index.html` real en cada URL limpia. Las entradas del
blog se generan desde Markdown; las fichas de producto se mantienen como HTML
estático en sus carpetas. Para regenerar las entradas y sincronizar las páginas
principales:

```bash
python3 scripts/sync_pages.py       # cabecera, pie, tema y copias limpias
python3 scripts/build_blog_pages.py  # índice y blog/<slug>/index.html
```

`build_blog_pages.py` genera tanto el índice como cada artículo con su contenido,
portada, metadatos y enlaces anterior/siguiente en HTML estático. El blog se lee
sin JavaScript y no necesita pedir títulos o artículos a servicios externos;
`blog.js` queda para la ruta de respaldo `entrada.html?p=...`, mientras que
`main.js` mantiene la acción de compartir en los artículos estáticos.

El workflow `.github/workflows/blog-pages.yml` sincroniza primero la cabecera
compartida y después genera las páginas estáticas de las entradas cuando cambian
el contenido o las plantillas; commitea el resultado con `[skip ci]`. Las URLs
del sitemap usan la barra final de las carpetas.

## Diseño

`assets/css/style.css` define el sistema visual:

- **Marca Pineapple**: fondo cálido oscuro (`#131007`) y ámbar (`#f5a623`).
  El tema claro usa un blanco roto (`#fbfbfa`) con el mismo ámbar como relleno
  y un ámbar tostado (`#a35f00`) para texto pequeño, que pasa contraste AA.
- **Tipografía autoalojada** en `assets/fonts/`: **Space Grotesk** (300–700)
  para el texto y **Archivo Black** (400) para la firma y el titular de
  portada. Sin peticiones a Google Fonts; las dos fuentes se precargan.
- **Portada**: la identidad de Pineapple aparece también junto al titular;
  el rotor cambia despacio y mantiene la línea «para …» en una línea base fija,
  sin mover el resto del hero. Los CTA llevan a Proyectos y Contacto.
- **Study+**: su presentación y su ficha usan una tipografía propia, el
  wordmark y la paleta azul de la marca, acotados a las zonas de Study+.
- **Navegación**: cabecera de cristal difuminado, con hoja móvil a pantalla
  completa; Proyectos es un enlace directo y el isotipo acompaña a Pineapple.
- **Componentes**: listas editoriales, fichas de datos, formularios grandes,
  acordeones nativos y un único acento. El ámbar nunca se usa como texto
  pequeño sobre blanco.
- **Tema**: sigue `prefers-color-scheme`; el botón guarda la elección en
  `localStorage['pa-theme']`. Todos los colores viven en variables CSS; las
  ilustraciones y los rótulos cambian con el tema, sin mezclar superficies.
- **Movimiento**: entradas breves, respuesta discreta en botones y rotor cada
  6,5 segundos, lento y estable. Se respeta `prefers-reduced-motion` y se pausa
  fuera de pantalla.
- **Estado**: `/estado/` consulta la API pública y presenta aquí el resumen y
  las incidencias; no redirige a la página externa.
- **Sin JavaScript**: la navegación se muestra en línea, el índice y las
  entradas del blog siguen en HTML estático, y el titular conserva «colegios».

## SEO y accesibilidad

- Títulos y descripciones únicos; canonical, Open Graph y Twitter Card. Las
  páginas generales usan `assets/img/og-pineapple.png` (1200×630) y cada entrada
  emplea su portada cuando tiene una.
- JSON-LD: `Organization` + `WebSite` en la portada, `BlogPosting` +
  `BreadcrumbList` en cada entrada, `Blog`, `CollectionPage`, `AboutPage`,
  `ContactPage` + `FAQPage`, `WebApplication` en Study+ y
  `SoftwareApplication` en Better Discovery.
- `sitemap.xml` con las fichas de producto, `/estado/`, `/terminos/` y fechas
  reales; `robots.txt` excluye la plantilla de respaldo `entrada.html`.
- Accesibilidad: enlace de salto, foco visible, contraste comprobado en ambos
  temas, formularios con `label`, aviso `role="status"`, menú con foco
  atrapado, `aria-expanded`, cierre con Escape, jerarquía de encabezados sin
  saltos y enlaces externos anunciados al lector de pantalla.

## Contenido

- Study+ está en marcha y se usa en el Safa-Grial, con acceso piloto y sin registro público.
- Better Discovery es un producto en preparación: aparece en la portada, en
  `/proyectos/`, en el pie y en el sitemap, con el estado «Próximamente» y sin
  fecha inventada.
- **Y** ya no es un producto activo: el directorio conserva una fila de archivo
  con estado cerrado, enlazada al comunicado `blog/posts/adios-a-y/`.
- `/estado/` consulta `https://statuspage.incident.io/pineappleva/api/v1/summary`
  dentro del sitio, sin redirigir; si la API no responde, la página lo indica.
- Las entradas antiguas y sus notas de archivo conservan sus referencias
  históricas (School Utilities, Pineapple Games y la web original).
- El pie mantiene copyright, ubicación y enlaces útiles; incluye el acceso a
  `/terminos/` y no publica una fecha de actualización.

## Probar en local

```bash
python3 serve.py 8080
# http://localhost:8080
```

`serve.py` sirve los archivos reales y mantiene el respaldo de rutas limpias.
