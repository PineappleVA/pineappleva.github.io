#!/usr/bin/env python3
"""OBSOLETO: no ejecutar.

Las fichas de /proyectos/study-plus/ y /proyectos/better-discovery/ se
mantienen a mano; este generador conserva la plantilla antigua y las
sobrescribiría con el diseño anterior. Se deja solo como referencia.
"""
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent.parent
VERSION = "20261202m"

HEADER = """<!DOCTYPE html>
<html lang="es">
<head>
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-TTN7X5RM');</script>
<!-- End Google Tag Manager -->
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>$title</title>
  <meta name="description" content="$description">
  <meta name="author" content="Pineapple VA">
$indexrobots
  <meta name="theme-color" content="#131007">
  $robots
  <link rel="canonical" href="https://pineappleva.github.io/proyectos/$slug/">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Pineapple VA">
  <meta property="og:title" content="$title">
  <meta property="og:description" content="$description">
  <meta property="og:url" content="https://pineappleva.github.io/proyectos/$slug/">
  <meta property="og:image" content="https://pineappleva.github.io/assets/img/og-pineapple.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Pineapple VA: webs y herramientas para colegios">
  <meta property="og:locale" content="es_ES">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@pineapplevacorp">
  <meta name="twitter:title" content="$title">
  <meta name="twitter:description" content="$description">
  <meta name="twitter:image" content="https://pineappleva.github.io/assets/img/og-pineapple.png">
  <meta name="twitter:image:alt" content="Pineapple VA: webs y herramientas para colegios">
  <link rel="icon" type="image/png" href="/assets/img/pineapple.png">
  <link rel="apple-touch-icon" href="/assets/img/icon-192.png">
  <link rel="manifest" href="/site.webmanifest">
  <meta name="color-scheme" content="light dark">
  <script>
    /* Oscuro de marca; respeta la preferencia clara y recuerda la elección. */
    (function () {
      var t = null;
      try { t = localStorage.getItem('pa-theme'); } catch (e) {}
      if (t !== 'light' && t !== 'dark') {
        t = (window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches) ? 'light' : 'dark';
      }
      document.documentElement.setAttribute('data-theme', t);
      var m = document.querySelector('meta[name="theme-color"]');
      if (m) m.setAttribute('content', t === 'light' ? '#fbfbfa' : '#131007');
    })();
  </script>
  <link rel="stylesheet" href="/assets/css/style.css?v=$version">
  $structured
  <script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Inicio","item":"https://pineappleva.github.io/"},{"@type":"ListItem","position":2,"name":"Proyectos","item":"https://pineappleva.github.io/proyectos/"},{"@type":"ListItem","position":3,"name":"$name"}]}</script>
</head>
<body class="project-page project-$slug">
<noscript><iframe title="Google Tag Manager" src="https://www.googletagmanager.com/ns.html?id=GTM-TTN7X5RM" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
  <a class="skip-link" href="#main">Saltar al contenido</a>
  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="/" aria-label="Pineapple — inicio">
        <img src="/assets/img/pineapple.png" alt="" width="22" height="22" decoding="async">
        <span translate="no">Pineapple</span>
      </a>
      <nav id="siteNav" class="main-nav" aria-label="Navegación principal">
        <ul>
          <li><a href="/">Inicio</a></li>
          <li><a href="/blog/">Blog</a></li>
          <li class="dropdown">
            <button type="button" class="drop-btn" aria-expanded="false" aria-controls="infoMenu">
              Información
              <svg class="caret" viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>
            </button>
            <ul id="infoMenu" class="dropdown-menu" hidden>
              <li><a href="/proyectos/">Proyectos</a></li>
              <li><a href="/comunidad/">Comunidad</a></li>
              <li><a href="/equipo/">Equipo</a></li>
              <li><a href="/contacto/">Contacto</a></li>
            </ul>
          </li>
        </ul>
      </nav>
      <div class="header-actions">
        <button id="themeToggle" class="theme-toggle" type="button" aria-label="Cambiar entre tema oscuro y claro" title="Cambiar tema">
          <svg class="ico-sun" viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M4.9 4.9l1.6 1.6M17.5 17.5l1.6 1.6M19.1 4.9l-1.6 1.6M6.5 17.5l-1.6 1.6"/></svg>
          <svg class="ico-moon" viewBox="0 0 24 24" width="17" height="17" fill="currentColor" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
        </button>
        <button type="button" id="navToggle" class="nav-toggle" aria-expanded="false" aria-controls="siteNav" aria-label="Abrir menú">
          <svg class="ico-menu" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
          <svg class="ico-close" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>
        </button>
      </div>
    </div>
  </header>

  <main id="main">
    <div class="wrap"><a class="back-link" href="/proyectos/">← Proyectos</a></div>

    <section class="project-hero">
      <div class="wrap project-hero-grid">
        <div class="project-hero-copy" data-reveal>
          <div class="project-topline">
            <span>$topline $number</span>
            <span class="status-dot">$status</span>
          </div>
          <h1 translate="no">$name</h1>
          <p class="lead">$lead</p>
          <div class="hero-actions">$hero_actions</div>
        </div>
        <div class="project-stage" data-reveal="media">$stage</div>
      </div>
    </section>

    <section class="project-facts-strip" aria-label="Datos del proyecto" data-reveal>
      <div class="wrap facts-grid">$facts</div>
    </section>

    <section class="section">
      <div class="wrap project-layout">
        <article class="project-body">
$body
        </article>
        <aside class="project-sidebar" data-reveal>
          <span class="mono">$side_label</span>
          <h2>$side_title</h2>
          <p>$side_text</p>
          $cta
          $side_extra
        </aside>
      </div>
    </section>

    <section class="section project-log">
      <div class="wrap">
        <div class="work-head" data-reveal>
          <h2>En el blog</h2>
          <a class="text-link" href="/blog/">Todas las entradas</a>
        </div>
        <div class="log-list">$related</div>
      </div>
    </section>

    <section class="next-project-section">
      <div class="wrap">
        <span class="mono">$next_kicker</span>
        <a class="next-project-link" href="$next_href">
          <span>$next_label</span>
          <span class="next-arrow" aria-hidden="true">→</span>
        </a>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap footer-grid">
      <h2 class="sr-only">Más en el sitio</h2>
      <div class="footer-brand">
        <a class="brand" href="/"><span translate="no">Pineapple</span></a>
        <p class="footer-note">Hecho en Valladolid por <strong>Pineapple VA</strong>.<br>Webs y herramientas para clase, en español.</p>
      </div>
      <nav class="footer-col" aria-label="Enlaces del sitio">
        <h3>Explora</h3>
        <ul>
          <li><a href="/">Inicio</a></li>
          <li><a href="/proyectos/">Proyectos</a></li>
          <li><a href="/blog/">Blog</a></li>
          <li><a href="/comunidad/">Comunidad</a></li>
          <li><a href="/equipo/">Equipo</a></li>
          <li><a href="/contacto/">Contacto</a></li>
          <li><a href="https://statuspage.incident.io/pineappleva" target="_blank" rel="noopener">Estado del servicio ↗</a></li>
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Nuestros proyectos">
        <h3>Proyectos</h3>
        <ul>
          <li><a href="/proyectos/study-plus/">Study+</a></li>
          <li><a href="/proyectos/better-discovery/">Better Discovery</a></li>
        </ul>
      </nav>
      <nav class="footer-col" aria-label="Síguenos">
        <h3>Síguenos</h3>
        <ul>
          <li><a href="https://github.com/PineappleVA" target="_blank" rel="noopener">GitHub ↗</a></li>
          <li><a href="https://x.com/pineapplevacorp" target="_blank" rel="noopener">X (Twitter) ↗</a></li>
          <li><a href="https://www.youtube.com/@pacorp-oficial" target="_blank" rel="noopener">YouTube ↗</a></li>
          <li><a href="mailto:pineapplevacorp@gmail.com">Email</a></li>
        </ul>
      </nav>
    </div>
    <div class="wrap footer-bottom">
      <p>© <span id="year">2026</span> <span translate="no">Pineapple</span> · <span translate="no">Making things a little bit better</span></p>
      <p>Valladolid, España</p>
    </div>
  </footer>
  <button type="button" id="toTop" class="to-top" aria-label="Volver arriba">
    <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m18 15-6-6-6 6"/></svg>
  </button>
  <script src="/assets/js/main.js?v=$version" defer></script>
</body>
</html>
"""

STUDY_STAGE = """
<div class="stage-study">
  <span class="stage-caption">School Utilities → Study+</span>
  <div class="study-board" aria-label="Contenido de Study+">
    <div class="study-board-top"><span>Hoy en clase</span><span>Safa-Grial</span></div>
    <ul>
      <li><span>01</span><strong>Calendario de exámenes</strong></li>
      <li><span>02</span><strong>Apuntes y archivo</strong></li>
      <li><span>03</span><strong>Temporizador</strong></li>
      <li><span>04</span><strong>Utilidades de clase</strong></li>
    </ul>
  </div>
  <div class="study-lockup">
    <img class="logo-on-light" src="/assets/img/study-plus-dark.png" alt="" width="296" height="151">
    <img class="logo-on-dark" src="/assets/img/study-plus-light.png" alt="" width="296" height="151">
  </div>
</div>
"""

BD_STAGE = """
<div class="stage-bd">
  <div class="browser-bar">
    <b>pineappleva.github.io/Better-Discovery</b>
  </div>
  <div class="bd-gallery">
    <div class="bd-gallery-head">
      <strong>Descubre creaciones HTML</strong>
      <span>Comparte tu HTML</span>
    </div>
    <div class="bd-tags"><span>Todo</span><span>Juegos</span><span>Arte</span><span>Herramientas</span></div>
    <div class="bd-cards" aria-hidden="true">
      <div class="bd-card bd-card-a"><i></i><span>Juegos</span><small>Páginas para jugar</small></div>
      <div class="bd-card bd-card-b"><i></i><span>Arte</span><small>Dibujo y color</small></div>
      <div class="bd-card bd-card-c"><i></i><span>Interactivos</span><small>Cosas que responden</small></div>
    </div>
  </div>
</div>
"""

PROJECTS = [
    {
        "slug": "study-plus",
        "number": "01",
        "name": "Study+",
        "title": "Study+ · web del Safa-Grial · Pineapple VA",
        "description": "Study+ es la web de estudio del Safa-Grial: calendarios, apuntes, tareas y utilidades de clase. Antes se llamaba School Utilities.",
        "status": "En uso en el Safa-Grial",
        "lead": "La web de estudio del Safa-Grial. Reúne calendarios, apuntes, tareas y las utilidades que antes estaban en School Utilities.",
        "hero_actions": '<a class="btn primary" href="/contacto/">Preguntar por Study+</a><a class="btn ghost" href="/blog/de-school-utilities-a-study-plus/">El cambio de nombre</a>',
        "stage": STUDY_STAGE,
        "facts": """
          <div class="fact"><span>Acceso</span><strong>Solo Safa-Grial</strong></div>
          <div class="fact"><span>Para</span><strong>Alumnos y profesores</strong></div>
          <div class="fact"><span>Antes</span><strong>School Utilities</strong></div>
          <div class="fact"><span>Precio</span><strong>Gratis</strong></div>
        """,
        "body": """
          <h2 id="que-es">Qué es</h2>
          <p>Study+ es el nombre actual de School Utilities, la web que usamos en el Safa-Grial. En vez de tener calendarios, apuntes y herramientas repartidos en páginas distintas, todo está en una misma dirección.</p>

          <h2 id="dentro">Qué hay dentro</h2>
          <ul class="feature-list">
            <li><strong>Calendarios y exámenes.</strong> Las fechas del curso y el temario actualizado.</li>
            <li><strong>Apuntes y archivo.</strong> Los materiales de cursos anteriores siguen disponibles en el archivo.</li>
            <li><strong>Tareas y tiempos.</strong> Lo pendiente y los temporizadores que se usan en clase.</li>
            <li><strong>Utilidades.</strong> Las herramientas pequeñas de siempre, dentro del mismo sitio.</li>
          </ul>

          <h2 id="acceso">Quién puede usarlo</h2>
          <p>Study+ está hecho para el Safa-Grial y de momento solo se usa allí. No hay un registro abierto para otros centros. Si quieres que tu colegio entre en la lista, escríbenos y cuéntanos qué utilizáis ahora.</p>

          <h2 id="nombre">Por qué cambió el nombre</h2>
          <p>School Utilities describía una página de utilidades. Con el tiempo se convirtió en un sitio de estudio más amplio y el nombre se quedó corto. En octubre de 2026 pasó a llamarse Study+. Los marcadores antiguos siguen llevando al mismo sitio.</p>

          <h2 id="preguntas">Dudas de otros centros</h2>
          <div class="faq project-faq">
            <details>
              <summary>¿Puedo usarlo si no soy del Safa-Grial?</summary>
              <p>Todavía no. De momento el acceso y el contenido están pensados para ese centro.</p>
            </details>
            <details>
              <summary>¿Siguen estando las utilidades antiguas?</summary>
              <p>Sí. Temporizadores, contadores y generadores forman parte de Study+.</p>
            </details>
            <details>
              <summary>¿Hay que pagar?</summary>
              <p>No. Study+ es gratis para el alumnado y el profesorado del Safa-Grial.</p>
            </details>
          </div>
        """,
        "side_label": "Para otros centros",
        "side_title": "¿Lo quieres en tu colegio?",
        "side_text": "Dinos qué usáis ahora para organizar la clase y qué os falta. Si abrimos Study+ a más centros, hablaremos primero con quienes nos lo hayan pedido.",
        "cta": '<a class="btn primary" href="/contacto/">Hablar con nosotros</a>',
        "side_extra": '<p class="side-note">También puedes escribir a <a href="mailto:pineapplevacorp@gmail.com">pineapplevacorp@gmail.com</a>.</p>',
        "related": """
          <a class="log-row" href="/blog/de-school-utilities-a-study-plus/">
            <span class="log-date">4 oct 2026</span>
            <span><strong>De School Utilities a Study+</strong><small>El cambio de nombre y lo que pasó con las utilidades.</small></span>
            <span aria-hidden="true">→</span>
          </a>
        """,
        "next_href": "/proyectos/",
        "next_label": "Volver a proyectos",
        "next_kicker": "Proyectos",
        "schema": '{"@context":"https://schema.org","@type":"WebApplication","name":"Study+","url":"https://pineappleva.github.io/proyectos/study-plus/","applicationCategory":"EducationalApplication","operatingSystem":"Web","inLanguage":"es","description":"Web de estudio del Safa-Grial con calendarios, apuntes, tareas y utilidades de clase.","offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"}}',
    },
    {
        "slug": "better-discovery",
        "number": "02",
        "topline": "Exploración",
        "name": "Better Discovery",
        "title": "Better Discovery · una exploración · Pineapple VA",
        "description": "Better Discovery fue una exploración de Pineapple VA: una galería para compartir creaciones HTML. No es un producto terminado ni tiene fecha.",
        "robots": '<meta name="robots" content="noindex, follow">',
        "indexrobots": "",
        "status": "Exploración aparcada",
        "lead": "Una idea que probamos y aparcamos: compartir creaciones HTML sin enviar archivos. No hay producto definitivo ni fecha de lanzamiento.",
        "hero_actions": '<a class="btn ghost" href="/proyectos/">Volver a proyectos</a>',
        "stage": '''<div class="explore-stage">
  <span class="mono">Cuaderno de ideas</span>
  <strong>Enseñar una página HTML<br>sin enviar archivos.</strong>
  <p>2026 · sin demo pública</p>
</div>''',
        "facts": """
          <div class="fact"><span>Estado</span><strong>Aparcada</strong></div>
          <div class="fact"><span>Naturaleza</span><strong>Exploración</strong></div>
          <div class="fact"><span>Producto</span><strong>No hay</strong></div>
          <div class="fact"><span>Fecha</span><strong>Sin definir</strong></div>
        """,
        "body": """
          <h2 id="que-probamos">Qué probamos</h2>
          <p>La idea era sencilla: alguien escribe una página HTML, la publica y las demás personas pueden abrirla en el navegador sin descargar nada. Una galería para enseñar pruebas de clase, juegos pequeños o experimentos.</p>

          <h2 id="que-aprendimos">Qué aprendimos</h2>
          <p>Montar la galería fue la parte fácil. Lo difícil era lo de siempre: moderar lo que se publica, explicar los límites y decidir quién paga por ello. No encontramos una versión que nos convenciera.</p>

          <h2 id="que-queda">Qué queda</h2>
          <p>El código sigue en GitHub por si sirve de punto de partida, pero no lo presentamos como un producto. Si retomamos la idea, lo contaremos primero en el blog.</p>
        """,
        "side_label": "Estado",
        "side_title": "Una exploración, no un producto",
        "side_text": "No hay demo pública ni registro. Si tienes una idea parecida y quieres comentarla, escríbenos: nos interesa más el problema que la galería.",
        "cta": '<a class="btn primary" href="/contacto/">Escribirnos</a>',
        "side_extra": '<p class="side-note"><a href="https://github.com/PineappleVA/Better-Discovery" target="_blank" rel="noopener">Código en GitHub ↗</a></p>',
        "related": """
          <a class="log-row" href="/blog/septiembre-ya-esta-aqui/">
            <span class="log-date">15 sep 2026</span>
            <span><strong>Septiembre ya está aquí</strong><small>El repaso de proyectos con el que empezó el curso.</small></span>
            <span aria-hidden="true">→</span>
          </a>
        """,
        "schema": "",
    }
]


def main():
    for index, project in enumerate(PROJECTS):
        next_project = PROJECTS[(index + 1) % len(PROJECTS)]
        html = Template(HEADER).substitute(
            title=escape(project["title"]),
            description=escape(project["description"]),
            slug=project["slug"],
            version=VERSION,
            number=project["number"],
            topline=project.get("topline", "Proyecto"),
            status=escape(project["status"]),
            name=escape(project["name"]),
            lead=escape(project["lead"]),
            hero_actions=project["hero_actions"],
            stage=project["stage"],
            facts=project["facts"],
            body=project["body"],
            side_label=escape(project["side_label"]),
            side_title=escape(project["side_title"]),
            side_text=escape(project["side_text"]),
            cta=project["cta"],
            side_extra=project["side_extra"],
            related=project["related"],
            next_href=project.get("next_href", f'/proyectos/{next_project["slug"]}/'),
            next_label=escape(project.get("next_label", next_project["name"])),
            next_kicker=escape(project.get("next_kicker", "Siguiente proyecto")),
            robots=project.get("robots", ""),
            indexrobots=project.get("indexrobots", '  <meta name="robots" content="index, follow, max-image-preview:large">'),
            structured=(f'<script type="application/ld+json">{project["schema"]}</script>' if project.get("schema") else ""),
        )
        out = ROOT / "proyectos" / project["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        html = "\n".join(line.rstrip() for line in html.splitlines()) + "\n"
        out.write_text(html, encoding="utf-8")
        print(f"escrito {out.relative_to(ROOT)}")

    slugs = {p["slug"] for p in PROJECTS}
    projects_dir = ROOT / "proyectos"
    for directory in projects_dir.iterdir():
        if directory.is_dir() and directory.name not in slugs:
            for child in directory.iterdir():
                if child.is_file():
                    child.unlink()
            try:
                directory.rmdir()
            except OSError:
                pass
            print(f"eliminado proyectos/{directory.name}/")


if __name__ == "__main__":
    main()
