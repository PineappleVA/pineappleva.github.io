#!/usr/bin/env python3
"""Genera las páginas individuales de proyectos.

Son HTML estático: GitHub Pages devuelve 200 y el contenido no depende
de JavaScript. Los datos de cada proyecto viven en PROJECTS.

    python3 scripts/build_project_pages.py
"""
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent.parent
VERSION = "20261202g"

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
  <meta name="theme-color" content="#f7f6f2">
  <link rel="canonical" href="https://pineappleva.github.io/proyectos/$slug/">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Pineapple VA">
  <meta property="og:title" content="$title">
  <meta property="og:description" content="$description">
  <meta property="og:url" content="https://pineappleva.github.io/proyectos/$slug/">
  <meta property="og:image" content="https://pineappleva.github.io/assets/img/icon-512.png">
  <meta property="og:locale" content="es_ES">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:site" content="@pineapplevacorp">
  <link rel="icon" type="image/png" href="/assets/img/pineapple.png">
  <link rel="apple-touch-icon" href="/assets/img/icon-192.png">
  <link rel="manifest" href="/site.webmanifest">
  <meta name="color-scheme" content="light dark">
  <script>
    /* Claro por defecto; solo se recuerda la elección del usuario. */
    (function () {
      var t = null;
      try { t = localStorage.getItem('pa-theme'); } catch (e) {}
      if (t !== 'light' && t !== 'dark') t = 'light';
      document.documentElement.setAttribute('data-theme', t);
      var m = document.querySelector('meta[name="theme-color"]');
      if (m) m.setAttribute('content', t === 'light' ? '#f7f6f2' : '#0b0b09');
    })();
  </script>
  <link rel="stylesheet" href="/assets/css/style.css?v=$version">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
  <script type="application/ld+json">$schema</script>
</head>
<body class="project-page project-$slug">
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-TTN7X5RM" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
  <a class="skip-link" href="#main">Saltar al contenido</a>
  <header class="site-header">
    <div class="wrap">
      <a class="brand" href="/" aria-label="Pineapple — inicio">
        <span translate="no">Pineapple</span>
      </a>
      <nav id="siteNav" class="main-nav" aria-label="Navegación principal">
        <ul>
          <li><a href="/">Inicio</a></li>
          <li><a href="/blog/">Blog</a></li>
          <li class="dropdown">
            <button type="button" class="drop-btn" aria-expanded="false" aria-haspopup="true">
              Información
              <svg class="caret" viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>
            </button>
            <ul class="dropdown-menu" hidden>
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
            <span>Proyecto $number</span>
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
        <span class="mono">Siguiente proyecto</span>
        <a class="next-project-link" href="/proyectos/$next_slug/">
          <span translate="no">$next_name</span>
          <span class="next-arrow" aria-hidden="true">→</span>
        </a>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap footer-grid">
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
    <span translate="no">Study+</span>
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
        "schema": '{"@context":"https://schema.org","@type":"WebApplication","name":"Study+","url":"https://pineappleva.github.io/proyectos/study-plus/","applicationCategory":"EducationalApplication","operatingSystem":"Web","inLanguage":"es","description":"Web de estudio del Safa-Grial con calendarios, apuntes, tareas y utilidades de clase.","offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"}}',
    },
    {
        "slug": "better-discovery",
        "number": "02",
        "name": "Better Discovery",
        "title": "Better Discovery · galería de creaciones HTML · Pineapple VA",
        "description": "Better Discovery es una galería para publicar creaciones HTML y descubrir las de otras personas. Explorar es gratis; para publicar hace falta una cuenta.",
        "status": "Abierto en la web",
        "lead": "Una galería comunitaria para publicar creaciones HTML y descubrir las de otras personas. Se abren en el navegador, con likes y comentarios.",
        "hero_actions": '<a class="btn primary" href="https://pineappleva.github.io/Better-Discovery/" target="_blank" rel="noopener">Abrir Better Discovery ↗</a><a class="btn ghost" href="#planes">Ver planes</a>',
        "stage": BD_STAGE,
        "facts": """
          <div class="fact"><span>Explorar</span><strong>Sin cuenta</strong></div>
          <div class="fact"><span>Publicar</span><strong>Con cuenta gratis</strong></div>
          <div class="fact"><span>Plan gratis</span><strong>1 MB por creación</strong></div>
          <div class="fact"><span>Discovery+</span><strong>3,99 € al mes</strong></div>
        """,
        "body": """
          <h2 id="que-es">Qué es</h2>
          <p>Better Discovery es una galería de creaciones hechas con HTML. Alguien sube su página y las demás personas pueden abrirla en una vista previa, ver cómo está hecha, copiar el código o dejar un comentario.</p>
          <p>No hace falta instalar un editor ni montar un proyecto para enseñar una prueba. La creación se publica con un enlace y se ve en el navegador.</p>

          <h2 id="hacer">Qué se puede hacer</h2>
          <ul class="feature-list">
            <li><strong>Explorar.</strong> La galería se puede ver sin cuenta. Hay creaciones recientes, mejor valoradas y ordenadas por título.</li>
            <li><strong>Publicar.</strong> Con una cuenta gratis se puede subir HTML, ponerle título y descripción y compartirlo.</li>
            <li><strong>Reaccionar.</strong> Las creaciones tienen likes y comentarios, y cada autor tiene un perfil.</li>
            <li><strong>Probar el código.</strong> Cada creación se abre en una vista previa con sandbox, a pantalla completa o copiando su HTML.</li>
          </ul>

          <h2 id="planes">Planes y límites</h2>
          <div class="plan-table" role="table" aria-label="Comparación de planes">
            <div class="plan-row plan-head" role="row">
              <span role="columnheader">Plan</span><span role="columnheader">Precio</span><span role="columnheader">Qué incluye</span>
            </div>
            <div class="plan-row" role="row">
              <strong role="cell">Gratis</strong><span role="cell">0 €</span><span role="cell">Ver la galería, publicar hasta 1 MB por creación, likes, comentarios y perfil público.</span>
            </div>
            <div class="plan-row" role="row">
              <strong role="cell">Discovery+</strong><span role="cell">3,99 € / mes</span><span role="cell">Todo lo gratis y además 5 MB por creación, feed de seguidos, filtros por categoría, guardadas y estadísticas.</span>
            </div>
          </div>
          <p class="table-note">Discovery+ se activa al canjear una solicitud y dura 30 días. Las creaciones publicadas siguen siendo visibles aunque termine la suscripción.</p>

          <h2 id="publicar">Cómo publicar una creación</h2>
          <ol class="steps-list">
            <li><strong>Crea una cuenta.</strong> El registro es gratis y se hace con un email.</li>
            <li><strong>Sube tu HTML.</strong> Pega el código y revisa que no supere el límite de tu plan.</li>
            <li><strong>Ponle título y publícalo.</strong> Aparecerá en la galería y tendrás un enlace para compartirlo.</li>
          </ol>

          <h2 id="preguntas">Cuenta, tamaño y vista previa</h2>
          <div class="faq project-faq">
            <details>
              <summary>¿Hace falta una cuenta para mirar?</summary>
              <p>No. La galería se puede explorar sin registrarse. La cuenta hace falta para publicar, comentar o seguir a otras personas.</p>
            </details>
            <details>
              <summary>¿Cuánto puedo subir?</summary>
              <p>Hasta 1 MB por creación con la cuenta gratis y hasta 5 MB con Discovery+.</p>
            </details>
            <details>
              <summary>¿Mi HTML se ejecuta dentro de la galería?</summary>
              <p>Sí, dentro de una vista previa con sandbox. También puedes abrirla a pantalla completa o copiar el código.</p>
            </details>
          </div>
        """,
        "side_label": "Acceso directo",
        "side_title": "Abre la galería",
        "side_text": "Puedes mirar sin cuenta. Si quieres enseñar algo tuyo, el registro es gratis y solo pide un email.",
        "cta": '<a class="btn primary" href="https://pineappleva.github.io/Better-Discovery/" target="_blank" rel="noopener">Abrir Better Discovery ↗</a>',
        "side_extra": '<p class="side-note"><a href="https://pineappleva.github.io/Better-Discovery/discovery-plus.html" target="_blank" rel="noopener">Ver Discovery+ ↗</a><br><a href="https://github.com/PineappleVA/Better-Discovery" target="_blank" rel="noopener">Código en GitHub ↗</a></p>',
        "related": """
          <a class="log-row" href="/blog/septiembre-ya-esta-aqui/">
            <span class="log-date">15 sep 2026</span>
            <span><strong>Septiembre ya está aquí</strong><small>El repaso de proyectos con el que empezó el curso.</small></span>
            <span aria-hidden="true">→</span>
          </a>
          <a class="log-row" href="https://github.com/PineappleVA/Better-Discovery" target="_blank" rel="noopener">
            <span class="log-date">GitHub</span>
            <span><strong>Repositorio de Better Discovery</strong><small>El código de la galería y sus notas de funcionamiento.</small></span>
            <span aria-hidden="true">↗</span>
          </a>
        """,
        "schema": '{"@context":"https://schema.org","@type":"WebApplication","name":"Better Discovery","url":"https://pineappleva.github.io/proyectos/better-discovery/","applicationCategory":"DeveloperApplication","operatingSystem":"Web","inLanguage":"es","description":"Galería comunitaria para publicar y descubrir creaciones HTML.","offers":[{"@type":"Offer","name":"Gratis","price":"0","priceCurrency":"EUR"},{"@type":"Offer","name":"Discovery+","price":"3.99","priceCurrency":"EUR"}]}',
    },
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
            next_slug=next_project["slug"],
            next_name=escape(next_project["name"]),
            schema=project["schema"],
        )
        out = ROOT / "proyectos" / project["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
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
