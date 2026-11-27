/* =========================================================
   UNSTUCK · Plataforma
   Menú lateral + páginas generadas a partir de temario.js.
   Sin dependencias: funciona abriendo index.html en Safari.
   Rutas:  #/inicio · #/recursos · #/errores
           #/tema/t01 · #/tema/t01/teoria
   ========================================================= */
(function () {
  'use strict';

  var U = window.UNSTUCK;
  var $ = function (sel) { return document.querySelector(sel); };
  var esc = function (t) {
    return String(t).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  };

  // Lista plana de temas, cada uno con una referencia a su bloque
  var temas = [];
  U.bloques.forEach(function (b) {
    b.temas.forEach(function (t) { t.bloque = b; temas.push(t); });
  });

  var buscarTema = function (id) { return temas.filter(function (t) { return t.id === id; })[0]; };
  var buscarApartado = function (id) { return U.apartados.filter(function (a) { return a.id === id; })[0]; };
  var contenido = function (temaId, apId) { return (U.contenido[temaId] || {})[apId]; };
  var publicados = function (t) { return U.apartados.filter(function (a) { return contenido(t.id, a.id); }).length; };
  var ruta = function () { return '#/' + Array.prototype.slice.call(arguments).join('/'); };

  function vacio(texto) {
    return '<div class="vacio"><span class="label">// sin contenido</span><p>' + esc(texto) + '</p></div>';
  }

  function enlacesPdf(t) {
    return '<p class="files">' +
      '<a class="file" href="' + encodeURI(t.pdf.teoria) + '" target="_blank">T' + t.num + '.pdf · teoría</a>' +
      '<a class="file" href="' + encodeURI(t.pdf.workbook) + '" target="_blank">W' + t.num + '.pdf · workbook</a>' +
      '</p>';
  }

  function migas(partes) {
    $('#crumbs').innerHTML = partes.map(function (p) {
      return p[1] ? '<a href="' + p[1] + '">' + esc(p[0]) + '</a>' : '<span>' + esc(p[0]) + '</span>';
    }).join('<span class="sep">/</span>');
  }

  /* ---------------- Menú lateral ---------------- */
  function menu(vista, temaId, apId) {
    var marca = function (cond) { return cond ? ' class="on"' : ''; };
    var html =
      '<a class="brand" href="#/inicio"><img src="img/icono.png" alt=""><div><b>Unstuck</b><span>// inglés</span></div></a>' +
      '<div class="nav-group"><div class="nav">' +
        '<a href="#/inicio"' + marca(vista === 'inicio') + '><span class="n">~</span>Inicio</a>' +
        '<a href="#/recursos"' + marca(vista === 'recursos') + '><span class="n">↓</span>Dosieres PDF</a>' +
        '<a href="#/errores"' + marca(vista === 'errores') + '><span class="n">!</span>Registro de errores</a>' +
      '</div></div>';

    U.bloques.forEach(function (b) {
      var abierto = b.num === 1 || b.temas.some(function (t) { return t.id === temaId; });
      html += '<div class="nav-group' + (abierto ? '' : ' closed') + '">' +
        '<button class="nav-title" type="button"><span>bloque ' + b.num + ' · ' + esc(b.titulo.toLowerCase()) + '</span><small>' + esc(b.nivel) + '</small></button>' +
        '<div class="nav">';
      b.temas.forEach(function (t) {
        var activo = t.id === temaId;
        var n = publicados(t);
        var estado = n ? n + '/5' : (t.pdf ? 'pdf' : '');
        html += '<a href="' + ruta('tema', t.id) + '"' + marca(activo && !apId) + '>' +
          '<span class="n">' + t.num + '</span>' + esc(t.titulo) +
          '<span class="dot' + (estado ? ' ok' : '') + '">' + estado + '</span></a>';
        if (activo) {
          html += '<div class="sub">' + U.apartados.map(function (a) {
            var lleno = contenido(t.id, a.id) ? ' ●' : '';
            return '<a href="' + ruta('tema', t.id, a.id) + '"' + marca(apId === a.id) + '>' + esc(a.nombre) + lleno + '</a>';
          }).join('') + '</div>';
        }
      });
      html += '</div></div>';
    });

    $('#side').innerHTML = html;
    Array.prototype.forEach.call(document.querySelectorAll('.nav-title'), function (btn) {
      btn.addEventListener('click', function () { btn.parentElement.classList.toggle('closed'); });
    });
  }

  /* ---------------- Páginas ---------------- */
  function tarjetaTema(t) {
    var n = publicados(t);
    return '<a class="card wide" href="' + ruta('tema', t.id) + '">' +
      '<span class="k">T' + t.num + ' · bloque ' + t.bloque.num + '</span>' +
      '<b>' + esc(t.titulo) + '</b>' +
      '<span class="small">' + esc(t.resumen) + '</span>' +
      '<span class="states"><span class="state' + (n ? ' ok' : '') + '">web ' + n + '/5</span>' +
      '<span class="state' + (t.pdf ? ' ok' : '') + '">pdf ' + (t.pdf ? 'listos' : 'pendientes') + '</span></span></a>';
  }

  function paginaInicio() {
    migas([['unstuck', '#/inicio'], ['inicio']]);
    var conPdf = temas.filter(function (t) { return t.pdf; }).length;
    var enWeb = temas.filter(function (t) { return publicados(t); }).length;
    var siguiente = temas.filter(function (t) { return publicados(t) < 5; })[0] || temas[0];
    return '' +
      '<header class="page-head"><div class="kicker">// plataforma</div><h1>Unstuck</h1>' +
      '<p>Gramática inglesa paso a paso. La plataforma empieza vacía y se va llenando tema a tema.</p></header>' +
      '<div class="stats">' +
        '<div class="stat"><b>' + temas.length + '</b><span>temas en el temario</span></div>' +
        '<div class="stat"><b>' + conPdf + '</b><span>con dosieres PDF</span></div>' +
        '<div class="stat"><b>' + enWeb + '</b><span>con contenido en la web</span></div>' +
      '</div>' +
      '<h2 class="blk"><span class="mono">// cómo funciona</span>Cada tema tiene cinco apartados</h2>' +
      '<div class="cards">' + U.apartados.map(function (a) {
        return '<div class="card"><span class="k">' + a.id + '</span><b>' + esc(a.nombre) + '</b><span class="small">' + esc(a.desc) + '</span></div>';
      }).join('') + '</div>' +
      '<h2 class="blk"><span class="mono">// continuar</span>Siguiente tema</h2>' + tarjetaTema(siguiente);
  }

  function paginaTema(t) {
    migas([['unstuck', '#/inicio'], ['bloque ' + t.bloque.num], ['T' + t.num + ' ' + t.titulo.toLowerCase()]]);
    var n = publicados(t);
    return '' +
      '<header class="page-head"><div class="kicker">// bloque ' + t.bloque.num + ' · ' + esc(t.bloque.titulo.toLowerCase()) + '</div>' +
      '<h1><span class="num">' + t.num + '</span>' + esc(t.titulo) + '</h1><p>' + esc(t.resumen) + '</p>' +
      '<div class="meta"><span><span class="k">nivel</span>' + esc(t.bloque.nivel) + '</span>' +
      '<span><span class="k">web</span>' + n + ' / 5 apartados</span>' +
      '<span><span class="k">pdf</span>' + (t.pdf ? 'disponibles' : 'pendientes') + '</span></div></header>' +
      '<h2 class="blk"><span class="mono">// apartados</span>Contenido del tema</h2>' +
      '<div class="cards">' + U.apartados.map(function (a) {
        var ok = !!contenido(t.id, a.id);
        return '<a class="card" href="' + ruta('tema', t.id, a.id) + '"><span class="k">' + a.id + '</span><b>' + esc(a.nombre) + '</b>' +
          '<span class="state' + (ok ? ' ok' : '') + '">' + (ok ? 'publicado' : 'vacío') + '</span></a>';
      }).join('') + '</div>' +
      '<h2 class="blk"><span class="mono">// materiales</span>Dosieres para imprimir</h2>' +
      (t.pdf ? enlacesPdf(t) : vacio('Los dosieres de este tema todavía no están hechos.'));
  }

  function paginaApartado(t, a) {
    migas([['unstuck', '#/inicio'], ['bloque ' + t.bloque.num], ['T' + t.num + ' ' + t.titulo.toLowerCase(), ruta('tema', t.id)], [a.nombre.toLowerCase()]]);
    var html = contenido(t.id, a.id);
    return '<header class="page-head"><div class="kicker">// T' + t.num + ' · ' + esc(t.titulo.toLowerCase()) + '</div>' +
      '<h1>' + esc(a.nombre) + '</h1><p>' + esc(a.desc) + '</p></header>' +
      (html ? '<article class="contenido">' + html + '</article>'
            : vacio('Este apartado todavía está vacío. Se rellenará cuando subamos el tema a la plataforma.'));
  }

  function paginaRecursos() {
    migas([['unstuck', '#/inicio'], ['dosieres pdf']]);
    var conPdf = temas.filter(function (t) { return t.pdf; });
    return '<header class="page-head"><div class="kicker">// recursos</div><h1>Dosieres PDF</h1>' +
      '<p>Teoría (tríptico horizontal) y workbook (vertical) de cada tema, listos para imprimir.</p></header>' +
      (conPdf.length
        ? '<table class="tbl temas"><thead><tr><th>Tema</th><th>Título</th><th>Teoría</th><th>Workbook</th></tr></thead><tbody>' +
          conPdf.map(function (t) {
            return '<tr><td class="id">' + t.num + '</td><td>' + esc(t.titulo) + '</td>' +
              '<td><a class="file" href="' + encodeURI(t.pdf.teoria) + '" target="_blank">T' + t.num + '.pdf</a></td>' +
              '<td><a class="file" href="' + encodeURI(t.pdf.workbook) + '" target="_blank">W' + t.num + '.pdf</a></td></tr>';
          }).join('') + '</tbody></table>'
        : vacio('Todavía no hay dosieres.'));
  }

  function paginaErrores() {
    migas([['unstuck', '#/inicio'], ['registro de errores']]);
    return '<header class="page-head"><div class="kicker">// repaso</div><h1>Registro de errores</h1>' +
      '<p>Aquí irán tus fallos corregidos de cada tema, para repasarlos.</p></header>' +
      vacio('Todavía no hay errores registrados. Este apartado se activará más adelante.');
  }

  /* ---------------- Router ---------------- */
  function pintar() {
    var partes = location.hash.replace(/^#\/?/, '').split('/').filter(Boolean);
    var vista = partes[0] || 'inicio', temaId = partes[1], apId = partes[2];
    var t = buscarTema(temaId), a = buscarApartado(apId);
    var html, titulo = 'Unstuck · Inglés';

    if (vista === 'tema' && t) {
      if (a) { html = paginaApartado(t, a); titulo = a.nombre + ' · T' + t.num + ' · Unstuck'; }
      else { html = paginaTema(t); titulo = 'T' + t.num + ' ' + t.titulo + ' · Unstuck'; apId = null; }
    } else if (vista === 'recursos') { html = paginaRecursos(); temaId = null; }
    else if (vista === 'errores') { html = paginaErrores(); temaId = null; }
    else { vista = 'inicio'; temaId = null; html = paginaInicio(); }

    menu(vista, temaId, a ? apId : null);
    $('#page').innerHTML = html;
    document.title = titulo;
    window.scrollTo(0, 0);
  }

  window.addEventListener('hashchange', pintar);
  pintar();
})();
