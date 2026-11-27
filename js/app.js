/* =========================================================
   UNSTUCK · Plataforma
   Menú lateral + páginas generadas a partir de temario.js.
   Sin dependencias: funciona como archivo local y en GitHub Pages.
   Rutas:  #/inicio · #/recursos · #/errores
           #/nivel/a2 · #/tema/a2-01 · #/tema/a2-01/teoria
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

  // Lista plana de temas, cada uno con una referencia a su nivel
  var temas = [];
  U.niveles.forEach(function (nv) {
    nv.temas.forEach(function (t) { t.nivel = nv; temas.push(t); });
  });

  var buscar = function (lista, id) { return lista.filter(function (x) { return x.id === id; })[0]; };
  var contenido = function (temaId, apId) { return (U.contenido[temaId] || {})[apId]; };
  var publicados = function (t) { return U.apartados.filter(function (a) { return contenido(t.id, a.id); }).length; };
  var conPdf = function (lista) { return lista.filter(function (t) { return t.pdf; }).length; };
  var ruta = function () { return '#/' + Array.prototype.slice.call(arguments).join('/'); };
  var etiqueta = function (nv) { return nv.codigo + ' · ' + nv.nombre; };

  function vacio(texto) {
    return '<div class="vacio"><span class="label">// sin contenido</span><p>' + esc(texto) + '</p></div>';
  }

  function enlace(href, texto) {
    return '<a class="file" href="' + encodeURI(href) + '" target="_blank">' + esc(texto) + '</a>';
  }

  function migas(partes) {
    $('#crumbs').innerHTML = partes.map(function (p) {
      return p[1] ? '<a href="' + p[1] + '">' + esc(p[0]) + '</a>' : '<span>' + esc(p[0]) + '</span>';
    }).join('<span class="sep">/</span>');
  }

  /* ---------------- Menú lateral ---------------- */
  function menu(vista, nivelId, temaId, apId) {
    var marca = function (cond) { return cond ? ' class="on"' : ''; };
    var html =
      '<a class="brand" href="#/inicio"><img src="img/icono.png" alt=""><div><b>Unstuck</b><span>// inglés</span></div></a>' +
      '<div class="nav-group"><div class="nav">' +
        '<a href="#/inicio"' + marca(vista === 'inicio') + '><span class="n">~</span>Inicio</a>' +
        '<a href="#/recursos"' + marca(vista === 'recursos') + '><span class="n">↓</span>Dosieres PDF</a>' +
        '<a href="#/errores"' + marca(vista === 'errores') + '><span class="n">!</span>Registro de errores</a>' +
      '</div></div>';

    U.niveles.forEach(function (nv, i) {
      var activo = nv.id === nivelId;
      var abierto = activo || (!nivelId && i === 0);
      html += '<div class="nav-group' + (abierto ? '' : ' closed') + '">' +
        '<button class="nav-title" type="button"><span>' + esc(nv.codigo.toLowerCase() + ' · ' + nv.nombre.toLowerCase()) + '</span>' +
        '<small>' + conPdf(nv.temas) + '/' + nv.temas.length + '</small></button>' +
        '<div class="nav">' +
        '<a href="' + ruta('nivel', nv.id) + '"' + marca(vista === 'nivel' && activo) + '><span class="n">#</span>Índice del nivel</a>';
      nv.temas.forEach(function (t) {
        var esEste = t.id === temaId;
        var n = publicados(t);
        var estado = n ? n + '/5' : (t.pdf ? 'pdf' : '');
        html += '<a href="' + ruta('tema', t.id) + '"' + marca(esEste && !apId) + '>' +
          '<span class="n">' + t.num + '</span>' + esc(t.titulo) +
          '<span class="dot' + (estado ? ' ok' : '') + '">' + estado + '</span></a>';
        if (esEste) {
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

  /* ---------------- Piezas ---------------- */
  function tarjetaTema(t) {
    var n = publicados(t);
    return '<a class="card wide" href="' + ruta('tema', t.id) + '">' +
      '<span class="k">' + t.nivel.codigo + ' · T' + t.num + '</span>' +
      '<b>' + esc(t.titulo) + '</b>' +
      '<span class="small">' + esc(t.resumen) + '</span>' +
      '<span class="states"><span class="state' + (n ? ' ok' : '') + '">web ' + n + '/5</span>' +
      '<span class="state' + (t.pdf ? ' ok' : '') + '">pdf ' + (t.pdf ? 'listos' : 'pendientes') + '</span></span></a>';
  }

  function tarjetaNivel(nv) {
    var listos = conPdf(nv.temas);
    return '<a class="card" href="' + ruta('nivel', nv.id) + '">' +
      '<span class="k">nivel</span><b>' + esc(etiqueta(nv)) + '</b>' +
      '<span class="small">' + esc(nv.objetivo) + '</span>' +
      '<span class="states"><span class="state' + (listos ? ' ok' : '') + '">' + listos + '/' + nv.temas.length + ' temas</span></span></a>';
  }

  /* ---------------- Páginas ---------------- */
  function paginaInicio() {
    migas([['unstuck', '#/inicio'], ['inicio']]);
    var enWeb = temas.filter(function (t) { return publicados(t); }).length;
    var siguiente = temas.filter(function (t) { return t.pdf && publicados(t) < 5; })[0] || temas[0];
    return '' +
      '<header class="page-head"><div class="kicker">// plataforma</div><h1>Unstuck</h1>' +
      '<p>Gramática inglesa por niveles: A2 para entrar en calor, B1 extenso y B2 completo. La plataforma se va llenando tema a tema.</p></header>' +
      '<div class="stats">' +
        '<div class="stat"><b>' + temas.length + '</b><span>temas en el temario</span></div>' +
        '<div class="stat"><b>' + conPdf(temas) + '</b><span>con dosieres PDF</span></div>' +
        '<div class="stat"><b>' + enWeb + '</b><span>con contenido en la web</span></div>' +
      '</div>' +
      '<h2 class="blk"><span class="mono">// niveles</span>Elige por dónde seguir</h2>' +
      '<div class="cards niveles">' + U.niveles.map(tarjetaNivel).join('') + '</div>' +
      '<h2 class="blk"><span class="mono">// continuar</span>Siguiente tema</h2>' + tarjetaTema(siguiente) +
      '<h2 class="blk"><span class="mono">// cómo funciona</span>Cada tema tiene cinco apartados</h2>' +
      '<div class="cards">' + U.apartados.map(function (a) {
        return '<div class="card"><span class="k">' + a.id + '</span><b>' + esc(a.nombre) + '</b><span class="small">' + esc(a.desc) + '</span></div>';
      }).join('') + '</div>';
  }

  function paginaNivel(nv) {
    migas([['unstuck', '#/inicio'], ['nivel ' + nv.codigo.toLowerCase()]]);
    return '<header class="page-head"><div class="kicker">// nivel</div>' +
      '<h1><span class="lvl">' + nv.codigo + '</span>' + esc(nv.nombre) + '</h1><p>' + esc(nv.desc) + '</p>' +
      '<div class="meta"><span><span class="k">temas</span>' + nv.temas.length + '</span>' +
      '<span><span class="k">con pdf</span>' + conPdf(nv.temas) + '</span>' +
      '<span><span class="k">objetivo</span>' + esc(nv.objetivo) + '</span></div></header>' +
      (nv.indice ? '<p class="files" style="margin-top:16px">' + enlace(nv.indice, 'Índice ' + nv.codigo + '.pdf') + '</p>' : '') +
      '<h2 class="blk"><span class="mono">// temario</span>Temas del nivel</h2>' +
      '<table class="tbl temas"><thead><tr><th>Tema</th><th>Contenido</th><th>Teoría</th><th>Workbook</th></tr></thead><tbody>' +
      nv.temas.map(function (t) {
        return '<tr><td class="id">' + t.num + '</td>' +
          '<td><a class="tlink" href="' + ruta('tema', t.id) + '">' + esc(t.titulo) + '</a><span class="cont">' + esc(t.resumen) + '</span></td>' +
          '<td>' + (t.pdf ? enlace(t.pdf.teoria, 'T' + t.num) : '<span class="na">—</span>') + '</td>' +
          '<td>' + (t.pdf ? enlace(t.pdf.workbook, 'W' + t.num) : '<span class="na">—</span>') + '</td></tr>';
      }).join('') + '</tbody></table>';
  }

  function paginaTema(t) {
    migas([['unstuck', '#/inicio'], ['nivel ' + t.nivel.codigo.toLowerCase(), ruta('nivel', t.nivel.id)], ['T' + t.num + ' ' + t.titulo.toLowerCase()]]);
    var n = publicados(t);
    return '' +
      '<header class="page-head"><div class="kicker">// nivel ' + esc(etiqueta(t.nivel).toLowerCase()) + '</div>' +
      '<h1><span class="num">' + t.num + '</span>' + esc(t.titulo) + '</h1><p>' + esc(t.resumen) + '</p>' +
      '<div class="meta"><span><span class="k">nivel</span>' + esc(etiqueta(t.nivel)) + '</span>' +
      '<span><span class="k">web</span>' + n + ' / 5 apartados</span>' +
      '<span><span class="k">pdf</span>' + (t.pdf ? 'disponibles' : 'pendientes') + '</span></div></header>' +
      '<h2 class="blk"><span class="mono">// apartados</span>Contenido del tema</h2>' +
      '<div class="cards">' + U.apartados.map(function (a) {
        var ok = !!contenido(t.id, a.id);
        return '<a class="card" href="' + ruta('tema', t.id, a.id) + '"><span class="k">' + a.id + '</span><b>' + esc(a.nombre) + '</b>' +
          '<span class="state' + (ok ? ' ok' : '') + '">' + (ok ? 'publicado' : 'vacío') + '</span></a>';
      }).join('') + '</div>' +
      '<h2 class="blk"><span class="mono">// materiales</span>Dosieres para imprimir</h2>' +
      (t.pdf ? '<p class="files">' + enlace(t.pdf.teoria, 'T' + t.num + '.pdf · teoría') + enlace(t.pdf.workbook, 'W' + t.num + '.pdf · workbook') + '</p>'
             : vacio('Los dosieres de este tema todavía no están hechos.'));
  }

  function paginaApartado(t, a) {
    migas([['unstuck', '#/inicio'], ['nivel ' + t.nivel.codigo.toLowerCase(), ruta('nivel', t.nivel.id)],
           ['T' + t.num + ' ' + t.titulo.toLowerCase(), ruta('tema', t.id)], [a.nombre.toLowerCase()]]);
    var html = contenido(t.id, a.id);
    return '<header class="page-head"><div class="kicker">// ' + t.nivel.codigo.toLowerCase() + ' · T' + t.num + ' · ' + esc(t.titulo.toLowerCase()) + '</div>' +
      '<h1>' + esc(a.nombre) + '</h1><p>' + esc(a.desc) + '</p></header>' +
      (html ? '<article class="contenido">' + html + '</article>'
            : vacio('Este apartado todavía está vacío. Se rellenará cuando subamos el tema a la plataforma.'));
  }

  function paginaRecursos() {
    migas([['unstuck', '#/inicio'], ['dosieres pdf']]);
    return '<header class="page-head"><div class="kicker">// recursos</div><h1>Dosieres PDF</h1>' +
      '<p>Índice de cada nivel, teoría (tríptico horizontal) y workbook (vertical) de cada tema, listos para imprimir.</p></header>' +
      U.niveles.map(function (nv) {
        var hechos = nv.temas.filter(function (t) { return t.pdf; });
        return '<h2 class="blk"><span class="mono">// ' + nv.codigo.toLowerCase() + '</span>' + esc(nv.nombre) + '</h2>' +
          (nv.indice ? '<p class="files">' + enlace(nv.indice, 'Índice ' + nv.codigo + '.pdf') + '</p>' : '') +
          (hechos.length
            ? '<table class="tbl temas"><thead><tr><th>Tema</th><th>Título</th><th>Teoría</th><th>Workbook</th></tr></thead><tbody>' +
              hechos.map(function (t) {
                return '<tr><td class="id">' + t.num + '</td><td>' + esc(t.titulo) + '</td>' +
                  '<td>' + enlace(t.pdf.teoria, 'T' + t.num + '.pdf') + '</td><td>' + enlace(t.pdf.workbook, 'W' + t.num + '.pdf') + '</td></tr>';
              }).join('') + '</tbody></table>'
            : '<p class="small">Los dosieres de este nivel todavía no están hechos.</p>');
      }).join('');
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
    var vista = partes[0] || 'inicio';
    var html, titulo = 'Unstuck · Inglés', nivelId = null, temaId = null, apId = null;

    if (vista === 'tema' && buscar(temas, partes[1])) {
      var t = buscar(temas, partes[1]), a = buscar(U.apartados, partes[2]);
      nivelId = t.nivel.id; temaId = t.id;
      if (a) { apId = a.id; html = paginaApartado(t, a); titulo = a.nombre + ' · ' + t.nivel.codigo + ' T' + t.num + ' · Unstuck'; }
      else { html = paginaTema(t); titulo = t.nivel.codigo + ' T' + t.num + ' ' + t.titulo + ' · Unstuck'; }
    } else if (vista === 'nivel' && buscar(U.niveles, partes[1])) {
      var nv = buscar(U.niveles, partes[1]);
      nivelId = nv.id; html = paginaNivel(nv); titulo = nv.codigo + ' ' + nv.nombre + ' · Unstuck';
    } else if (vista === 'recursos') { html = paginaRecursos(); }
    else if (vista === 'errores') { html = paginaErrores(); }
    else { vista = 'inicio'; html = paginaInicio(); }

    menu(vista, nivelId, temaId, apId);
    $('#page').innerHTML = html;
    document.title = titulo;
    window.scrollTo(0, 0);
  }

  window.addEventListener('hashchange', pintar);
  pintar();
})();
