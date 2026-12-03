/* ============================================================
   Pineapple — Scripts comunes
   Tema claro/oscuro, menú móvil a pantalla completa,
   desplegable de Información, aparición al scroll, contadores
   y formulario de contacto. Sin dependencias.
   (El blog tiene su propio script: blog.js)
   ============================================================ */
(function () {
  'use strict';

  document.documentElement.classList.add('js');

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Tema claro/oscuro ----------
     El tema se aplica antes de pintar con el script inline del <head>
     (oscuro de marca; localStorage 'pa-theme' recuerda la elección).
     Aquí solo está el botón que alterna y guarda. */
  var themeToggle = document.getElementById('themeToggle');
  if (themeToggle) {
    var startTheme = document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
    themeToggle.setAttribute('aria-label', startTheme === 'dark' ? 'Cambiar a tema claro' : 'Cambiar a tema oscuro');
    themeToggle.addEventListener('click', function () {
      var current = document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
      var next = current === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      themeToggle.setAttribute('aria-label', next === 'dark' ? 'Cambiar a tema claro' : 'Cambiar a tema oscuro');
      try { localStorage.setItem('pa-theme', next); } catch (e) {}
      var meta = document.querySelector('meta[name="theme-color"]');
      if (meta) meta.setAttribute('content', next === 'light' ? '#fbfbfa' : '#131007');
    });
  }

  /* ---------- Marcar la página actual en el menú ----------
     Funciona con URLs limpias (/proyectos) y con .html de respaldo. */
  var here = location.pathname.replace(/\/+$/, '') || '/';
  if (/\.html$/.test(here)) here = here.replace(/\.html$/, '');
  document.querySelectorAll('.main-nav a, .dropdown-menu a').forEach(function (a) {
    var h = a.getAttribute('href');
    if (!h) return;
    h = h.replace(/\/+$/, '') || '/';
    if (h === here || (h !== '/' && here.indexOf(h + '/') === 0)) {
      a.setAttribute('aria-current', 'page');
    }
  });

  /* ---------- Menú móvil a pantalla completa ---------- */
  var navToggle = document.getElementById('navToggle');
  var siteNav = document.getElementById('siteNav');

  function setNav(open) {
    if (!siteNav || !navToggle) return;
    siteNav.classList.toggle('open', open);
    document.body.classList.toggle('nav-open', open);
    navToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    navToggle.setAttribute('aria-label', open ? 'Cerrar menú' : 'Abrir menú');
    if (open && window.innerWidth <= 820) {
      var firstLink = siteNav.querySelector('a[href]');
      if (firstLink) setTimeout(function () { firstLink.focus(); }, 30);
    }
  }

  if (navToggle && siteNav) {
    navToggle.addEventListener('click', function () {
      setNav(!siteNav.classList.contains('open'));
    });
    siteNav.addEventListener('click', function (e) {
      if (e.target && e.target.closest && e.target.closest('a')) setNav(false);
    });
    document.addEventListener('keydown', function (e) {
      if (!siteNav.classList.contains('open')) return;
      if (e.key === 'Escape') {
        setNav(false);
        navToggle.focus();
        return;
      }
      if (e.key !== 'Tab') return;
      /* Mantiene el foco dentro de la cabecera mientras la hoja está abierta. */
      var focusables = navToggle.closest('.site-header').querySelectorAll(
        'a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])'
      );
      var list = Array.prototype.filter.call(focusables, function (el) {
        return el.offsetParent !== null || el === navToggle;
      });
      if (!list.length) return;
      var first = list[0], last = list[list.length - 1];
      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault(); last.focus();
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault(); first.focus();
      }
    });
    /* Al pasar a escritorio, el overlay no debe quedarse abierto. */
    window.addEventListener('resize', function () {
      if (window.innerWidth > 820 && siteNav.classList.contains('open')) setNav(false);
    });
  }

  /* ---------- Desplegable de Información ----------
     Escritorio: se abre al pasar el ratón o enfocar, y se cierra con
     un pequeño retardo. Táctil/móvil: manda el clic. */
  document.querySelectorAll('.dropdown').forEach(function (dd) {
    var btn = dd.querySelector('.drop-btn');
    var menu = dd.querySelector('.dropdown-menu');
    if (!btn || !menu) return;
    var closeTimer = null;

    function cancelClose() {
      if (closeTimer) { clearTimeout(closeTimer); closeTimer = null; }
    }

    function setOpen(open) {
      cancelClose();
      if (open) {
        if (!menu.hasAttribute('hidden')) return;
        menu.removeAttribute('hidden');
        btn.setAttribute('aria-expanded', 'true');
        dd.setAttribute('data-open', 'true');
      } else {
        if (menu.hasAttribute('hidden')) return;
        menu.setAttribute('hidden', '');
        btn.setAttribute('aria-expanded', 'false');
        dd.setAttribute('data-open', 'false');
      }
    }

    function scheduleClose() {
      cancelClose();
      closeTimer = setTimeout(function () { setOpen(false); }, 180);
    }

    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      setOpen(menu.hasAttribute('hidden'));
    });

    dd.addEventListener('mouseenter', function () {
      if (window.innerWidth > 820) setOpen(true);
    });
    dd.addEventListener('mouseleave', function () {
      if (window.innerWidth > 820) scheduleClose();
    });
    dd.addEventListener('focusout', function (e) {
      if (!dd.contains(e.relatedTarget)) scheduleClose();
    });

    document.addEventListener('click', function (e) {
      if (!dd.contains(e.target)) setOpen(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !menu.hasAttribute('hidden')) {
        setOpen(false);
        btn.focus();
      }
    });
  });

  /* ---------- «Ahora mismo»: cambia solo mientras se está leyendo ----------
     Fundido breve, contador y una línea de progreso. Se detiene al pasar
     el ratón, al enfocar un enlace, fuera de pantalla o si se pide menos
     movimiento; en ese último caso se muestran todos los avisos. */
  var now = document.querySelector('.now[data-now]');
  if (now) {
    var nowItems = Array.prototype.slice.call(now.querySelectorAll('.now-item'));
    var nowCount = now.querySelector('.now-count');
    var nowBar = now.querySelector('.now-progress i');
    var nowIndex = 0;
    var nowTimer = null;
    var nowDelay = 5600;
    var nowElapsed = 0;
    var nowStartedAt = 0;

    function pad(n) { return String(n).padStart(2, '0'); }

    function paintNow(next) {
      nowItems[nowIndex].classList.remove('is-active');
      nowIndex = (next + nowItems.length) % nowItems.length;
      nowItems[nowIndex].classList.add('is-active');
      if (nowCount) nowCount.textContent = pad(nowIndex + 1) + ' / ' + pad(nowItems.length);
      if (nowBar) {
        nowBar.classList.remove('run');
        void nowBar.offsetWidth;
        nowBar.classList.add('run');
      }
    }

    function clearTimer() {
      if (nowTimer) { clearTimeout(nowTimer); nowTimer = null; }
    }

    function scheduleNow() {
      clearTimer();
      var remaining = Math.max(700, nowDelay - nowElapsed);
      nowStartedAt = Date.now();
      nowTimer = setTimeout(function () {
        nowElapsed = 0;
        paintNow(nowIndex + 1);
        scheduleNow();
      }, remaining);
    }

    function runTimer() {
      if (reduceMotion || nowTimer || nowItems.length < 2 || document.hidden) return;
      if (nowBar) nowBar.classList.add('run');
      scheduleNow();
    }

    function pauseNow() {
      if (nowTimer) {
        nowElapsed += Date.now() - nowStartedAt;
        clearTimer();
      }
      now.classList.add('is-paused');
    }

    function resumeNow() {
      if (reduceMotion || nowItems.length < 2) return;
      if (!nowTimer && nowElapsed >= nowDelay - 700) nowElapsed = 0;
      now.classList.remove('is-paused');
      runTimer();
    }

    function stopNow() {
      clearTimer();
      nowElapsed = 0;
      now.classList.remove('is-paused');
      if (nowBar) nowBar.classList.remove('run');
    }

    if (nowCount) nowCount.textContent = pad(1) + ' / ' + pad(nowItems.length);

    if (!reduceMotion && nowItems.length > 1) {
      now.addEventListener('mouseenter', pauseNow);
      now.addEventListener('mouseleave', resumeNow);
      now.addEventListener('focusin', pauseNow);
      now.addEventListener('focusout', function (e) {
        if (!now.contains(e.relatedTarget)) resumeNow();
      });
      document.addEventListener('visibilitychange', function () {
        if (document.hidden) pauseNow(); else resumeNow();
      });
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) resumeNow(); else stopNow();
          });
        }, { threshold: 0.35 }).observe(now);
      } else {
        runTimer();
      }
    }
  }

  /* ---------- Año del pie ---------- */
  var year = document.getElementById('year');
  if (year) year.textContent = String(new Date().getFullYear());

  /* ---------- Compartir en artículos estáticos ---------- */
  var staticPost = document.querySelector('#mdPost[data-static-post]');
  var shareButton = staticPost && document.getElementById('shareBtn');
  if (shareButton) {
    shareButton.addEventListener('click', function () {
      var slug = staticPost.getAttribute('data-static-post');
      var url = location.origin + '/blog/' + encodeURIComponent(slug) + '/';
      function copied() {
        var previous = shareButton.textContent;
        shareButton.textContent = '¡Copiado!';
        window.setTimeout(function () { shareButton.textContent = previous; }, 1600);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(copied, function () { window.prompt('Copia el enlace:', url); });
      } else {
        window.prompt('Copia el enlace:', url);
      }
    });
  }

  /* ---------- Sombra/borde del header + volver arriba ---------- */
  var header = document.querySelector('.site-header');
  var toTop = document.getElementById('toTop');

  var scrollFrame = 0;
  function updateScrollState() {
    scrollFrame = 0;
    var y = window.scrollY || document.documentElement.scrollTop;
    if (header) header.classList.toggle('scrolled', y > 8);
    if (toTop) toTop.classList.toggle('show', y > 480);
  }
  function onScroll() {
    if (scrollFrame) return;
    scrollFrame = window.requestAnimationFrame(updateScrollState);
  }
  updateScrollState();
  window.addEventListener('scroll', onScroll, { passive: true });

  if (toTop) {
    toTop.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
    });
  }

  /* ---------- Aparición suave al hacer scroll ---------- */
  var revealEls = document.querySelectorAll('.reveal, [data-reveal]');
  if (!reduceMotion && 'IntersectionObserver' in window) {
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          obs.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { obs.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('visible'); });
  }

  /* ---------- Contadores animados ---------- */
  var counters = document.querySelectorAll('[data-count]');
  function animateCounter(el) {
    var target = parseInt(el.getAttribute('data-count'), 10);
    if (isNaN(target)) return;
    if (reduceMotion || !('requestAnimationFrame' in window)) { el.textContent = String(target); return; }
    var dur = 1200, start = null;
    function frame(ts) {
      if (start === null) start = ts;
      var t = Math.min((ts - start) / dur, 1);
      var eased = 1 - Math.pow(1 - t, 3);
      el.textContent = String(Math.round(eased * target));
      if (t < 1) requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }
  if (counters.length) {
    if ('IntersectionObserver' in window && !reduceMotion) {
      var cObs = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            animateCounter(entry.target);
            cObs.unobserve(entry.target);
          }
        });
      }, { threshold: 0.4 });
      counters.forEach(function (el) { cObs.observe(el); });
    } else {
      counters.forEach(animateCounter);
    }
  }

  /* ---------- Enlaces externos ----------
     Añade al lector de pantalla el aviso de pestaña nueva. */
  document.querySelectorAll('a[target="_blank"]').forEach(function (a) {
    if (a.querySelector('.sr-only')) return;
    var span = document.createElement('span');
    span.className = 'sr-only';
    span.textContent = ' (se abre en una pestaña nueva)';
    a.appendChild(span);
  });

  /* ---------- Formulario de contacto → mailto ---------- */
  var form = document.getElementById('contactForm');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = (form.elements['nombre'] || {}).value || '';
      var topic = (form.elements['tema'] || {}).value || 'Consulta';
      var msg = ((form.elements['mensaje'] || {}).value || '').trim();
      var subject = '[web] ' + topic + ' — ' + (name || 'sin nombre');
      var body = 'Hola Pineapple:\n\n' + msg + '\n\n— ' + (name || 'anónimo');
      location.href = 'mailto:pineapplevacorp@gmail.com' +
        '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(body);
      var status = document.getElementById('formStatus');
      if (status) {
        status.textContent = 'Hemos abierto tu aplicación de correo con el mensaje preparado. Si no se abre, escribe a pineapplevacorp@gmail.com.';
      }
    });
  }

  /* ---------- Rotación de palabras: cambia solo la última línea ---------- */
  var rotor = document.querySelector('[data-rotor]');
  if (rotor) {
    var words = String(rotor.getAttribute('data-rotor') || '').split('|').filter(Boolean);
    var original = Array.prototype.slice.call(rotor.querySelectorAll('.rotor-word'));
    var all = words.map(function (word) {
      var span = original.find(function (item) { return item.textContent.trim() === word; });
      if (!span) {
        span = document.createElement('span');
        span.className = 'rotor-word';
        span.textContent = word;
        rotor.appendChild(span);
      }
      span.setAttribute('data-word', word);
      span.setAttribute('aria-hidden', 'true');
      return span;
    });

    if (all.length > 1) {
      var active = Math.max(0, all.findIndex(function (word) { return word.classList.contains('is-on'); }));
      var measure = document.createElement('span');
      measure.className = 'rotor-sizer';
      measure.setAttribute('aria-hidden', 'true');
      document.body.appendChild(measure);
      rotor.classList.add('is-js');

      function refreshWidth() {
        var font = getComputedStyle(rotor);
        measure.style.font = font.font;
        measure.style.letterSpacing = font.letterSpacing;
        measure.textContent = all[active].textContent;
        rotor.style.width = Math.ceil(measure.getBoundingClientRect().width * 100) / 100 + 'px';
      }
      function setWidth(word) {
        measure.textContent = word;
        rotor.style.width = Math.ceil(measure.getBoundingClientRect().width * 100) / 100 + 'px';
      }
      function paint(next) {
        all[active].classList.remove('is-on');
        active = (next + all.length) % all.length;
        setWidth(all[active].textContent);
        all[active].classList.add('is-on');
      }

      all.forEach(function (word, index) { word.classList.toggle('is-on', index === active); });
      refreshWidth();
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(refreshWidth);
      if ('ResizeObserver' in window) new ResizeObserver(refreshWidth).observe(rotor.parentElement);
      else window.addEventListener('resize', refreshWidth, { passive: true });

      if (!reduceMotion) {
        var timer = null;
        var inView = true;
        function stop() { if (timer) { clearTimeout(timer); timer = null; } }
        function tick() {
          stop();
          if (!inView || document.hidden) return;
          timer = setTimeout(function () { paint(active + 1); tick(); }, 6500);
        }
        if ('IntersectionObserver' in window) {
          inView = false;
          new IntersectionObserver(function (entries) {
            inView = entries.some(function (entry) { return entry.isIntersecting; });
            if (inView) tick(); else stop();
          }, { threshold: 0.15 }).observe(rotor);
        } else tick();
        document.addEventListener('visibilitychange', function () { if (document.hidden) stop(); else tick(); });
      }
    }
  }
})();
