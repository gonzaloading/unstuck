"""Genera el índice del temario de cada nivel (A2, B1, B2) en PDF.

Uso:  python3 indices.py      → 7. INGLES/<nivel>/00 - Índice <nivel>.pdf
Formato: una hoja A4 horizontal en tríptico (portada, temario y contenido o segunda mitad del temario).
"""
import re

from componentes import md
from generar import FUENTE, RAIZ, _puntos, medir_paneles, pdf
import a2

NIVELES = {
    'A2': dict(
        nombre='Base',
        desc='Repaso rápido de las estructuras fundamentales para entrar en calor. Temas cortos y directos: '
             'teoría y workbook en tríptico de 2 hojas cada uno (el tema 01, de 4 y 3).',
        objetivo='Consolidar la base sin lagunas',
        temas=[(t['num'], t['titulo'], t['contenido']) for t in a2.TEMAS],
        hechos=True,
        totales={t['num']: sum(_puntos(e) for e in t['ejercicios']) for t in a2.TEMAS},
    ),
    'B1': dict(
        nombre='Intermedio',
        desc='Nivel extenso: todos los tiempos verbales, modales, condicionales, pasiva y estilo indirecto, '
             'con más práctica de lectura, escritura y expresión oral.',
        objetivo='Soltura en situaciones habituales',
        temas=[
            ('01', 'Presente simple y continuo', 'Verbos de estado y de acción · hábitos o situaciones temporales'),
            ('02', 'Pasado simple y continuo', 'when, while, as · narrar en pasado'),
            ('03', 'Used to y would', 'Hábitos y estados del pasado'),
            ('04', 'Present perfect simple', 'ever, never, just, already, yet · for, since'),
            ('05', 'Present perfect o pasado simple', 'Tiempo terminado o no · been / gone'),
            ('06', 'Present perfect continuo', 'Duración hasta ahora · How long…?'),
            ('07', 'Past perfect', 'Lo que pasó antes · by the time, already, before'),
            ('08', 'El futuro', 'will, going to, presente continuo y simple · planes y predicciones'),
            ('09', 'Modales I: habilidad, permiso y posibilidad', 'can, could, be able to, may, might'),
            ('10', 'Modales II: obligación y consejo', "must, have to, should · mustn't o don't have to"),
            ('11', 'Condicionales 0, 1 y 2', 'if, unless, when · situaciones reales e imaginarias'),
            ('12', 'Gerundio e infinitivo', 'enjoy doing, want to do · preposición + -ing'),
            ('13', 'Voz pasiva', 'Presente y pasado · by · cuándo usarla'),
            ('14', 'Oraciones de relativo', 'who, which, that, where, whose (especificativas)'),
            ('15', 'Estilo indirecto', 'say / tell · cambios de tiempo y de referencias'),
            ('16', 'Artículos y cuantificadores', 'the o sin artículo · a few, a little · too, enough'),
            ('17', 'Preposiciones', 'Tiempo, lugar y movimiento · in, on, at'),
            ('18', 'Phrasal verbs y colocaciones', 'Los más frecuentes · make / do, have / take'),
        ],
    ),
    'B2': dict(
        nombre='Intermedio alto',
        desc='Nivel completo: estructuras avanzadas, matices y registro formal. Cubre lo que piden los exámenes '
             'oficiales de nivel B2 (Cambridge First, EOI).',
        objetivo='Precisión y registro formal',
        temas=[
            ('01', 'Tiempos narrativos', 'Past perfect continuous · combinar pasados al narrar'),
            ('02', 'Futuro avanzado', 'Future continuous y future perfect · be about to, be due to'),
            ('03', 'Hábitos', 'used to, would, be used to, get used to'),
            ('04', 'Modales de deducción', "must, might, can't (+ have + participio)"),
            ('05', 'Modales en pasado', "should have, could have, needn't have"),
            ('06', 'Condicionales 3 y mixtos', 'If I had known… · mezclas de tiempos'),
            ('07', 'Deseos y arrepentimientos', "wish, if only, I'd rather, it's time"),
            ('08', 'Pasiva avanzada', 'It is said that… / He is said to… · have / get something done'),
            ('09', 'Estilo indirecto avanzado', 'Reporting verbs (suggest, advise, deny…) · preguntas indirectas'),
            ('10', 'Relativas explicativas', 'Non-defining · which referido a toda la frase · relativas reducidas'),
            ('11', 'Gerundio e infinitivo avanzado', 'remember, stop, try + -ing o to · verbo + objeto + infinitivo'),
            ('12', 'Inversión y énfasis', 'Never have I…, not only… · What I need is…'),
            ('13', 'Conectores', 'although, despite, in spite of, whereas · so that, in order to'),
            ('14', 'Pronombres avanzados', 'Reflexivos, each other, it anticipatorio, one / ones'),
            ('15', 'Determinantes', 'both, either, neither · each, every, all, whole'),
            ('16', 'Colocaciones y phrasal verbs', 'make / do, have / take · phrasal verbs separables'),
            ('17', 'Formación de palabras', 'un-, dis-, mis- · -ness, -ment, -ful, -less'),
            ('18', 'Comparación avanzada', 'far / much + comparativo · the more…, the more… · orden de adjetivos'),
        ],
    ),
}


def _secciones(codigo, num):
    """Secciones de la teoría ya generada: [(n, título)] y número de hojas, o None si aún no existe."""
    f = next((FUENTE / 'teoria').glob(f'{codigo.lower()}-{num}-*.html'), None)
    if f is None:
        return None
    hojas = f.read_text(encoding='utf-8').split('<section class="tri-page')[1:]
    secs = [(n, re.sub(r'<[^>]+>', '', t).strip())
            for h in hojas for n, t in re.findall(r'class="sec-num">([^<]*)</span>(.*?)</h2>', h, re.S)
            if n.strip() != '—' and 'Errores frecuentes' not in t]
    return secs, len(hojas)


def _hojas_pdf(ruta):
    return len(re.findall(rb'/Type\s*/Page[^s]', ruta.read_bytes())) if ruta.exists() else None


def _fila(num, titulo, contenido, n):
    if n.get('hechos'):
        archivos = f'<span class="file">T{num}</span><span class="file">W{num}</span>'
        nota = f'nota <span class="ln c"></span> / {n["totales"][num]}'
    else:
        archivos = '<span class="na">pendiente</span>'
        nota = 'nota <span class="ln c"></span> %'
    return (f'<li><span class="tn">{num}</span><div class="tb">'
            f'<div class="tt"><b>{titulo}</b>{archivos}</div>'
            f'<div class="tc">{md(contenido)}</div>'
            f'<div class="track"><span>fecha <span class="ln"></span></span><span>{nota}</span>'
            f'<span class="hecho"><span class="box"></span>hecho</span></div></div></li>')


def _detalle(codigo, n):
    """Contenido por secciones de cada teoría (solo si todas están generadas)."""
    filas = ''
    for num, titulo, _ in n['temas']:
        s = _secciones(codigo, num)
        if s is None:
            return None
        secs, hojas_t = s
        nombre = titulo.replace(':', ' -')
        hojas_w = _hojas_pdf(RAIZ / codigo / 'Workbook' / f'W{num} - {nombre}.pdf')
        hojas = f'{hojas_t} + {hojas_w} h' if hojas_w else f'{hojas_t} h'
        texto = ' '.join(f'<span class="s">§{k}</span> {t}' for k, t in secs)
        filas += (f'<li><div class="dh"><span class="n">{num}</span><b>{titulo}</b><span class="h">{hojas}</span></div>'
                  f'<p>{texto}</p></li>')
    return filas


def html_indice(codigo, n):
    temas = n['temas']
    detalle = _detalle(codigo, n) if n.get('hechos') else None
    corte = len(temas) if detalle else (len(temas) + 1) // 2
    bloque1 = ''.join(_fila(*t, n) for t in temas[:corte])
    rango1 = f'temas {temas[0][0]}–{temas[corte - 1][0]}'
    if detalle:
        panel3 = f'''
  <div class="tri-panel con-notas">
    <div class="cover-kicker label"><span>Contenido por secciones</span><span>hojas T + W</span></div>
    <ol class="detalle">{detalle}</ol>
    <p class="fin">Todas las teorías acaban con errores frecuentes, tabla resumen y autoevaluación.</p>
    <div class="notas"><span class="label">Notas</span></div>
  </div>'''
    else:
        bloque2 = ''.join(_fila(*t, n) for t in temas[corte:])
        panel3 = f'''
  <div class="tri-panel flujo">
    <div class="cover-kicker label"><span>Temario</span><span>temas {temas[corte][0]}–{temas[-1][0]}</span></div>
    <ol class="temas">{bloque2}</ol>
  </div>'''
    ruta = '<span class="flecha">→</span>'.join(
        f'<div class="paso{" actual" if c == codigo else ""}"><b>{c}</b>{v["nombre"]}<br>{len(v["temas"])} temas</div>'
        for c, v in NIVELES.items())
    if n.get('hechos'):
        estado = f'{len(temas)} teorías + {len(temas)} workbooks'
    else:
        estado = 'en preparación'
    unidad = 'en puntos' if n.get('hechos') else 'en %'
    pie = f'Unstuck · Inglés · {codigo} · Índice del temario'
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Índice {codigo} · {n["nombre"]}</title>
  <link rel="stylesheet" href="../css/dossier.css">
  <link rel="stylesheet" href="../css/triptico.css">
  <link rel="stylesheet" href="../css/indice.css">
</head>
<body class="teoria">
<main class="tri idx">
<section class="tri-page">
  <div class="tri-panel cover-panel">
    <div class="cover-kicker label"><span>Unstuck · Inglés · {codigo}</span><span>Índice del temario</span></div>
    <div class="cover-num">{codigo}</div>
    <h1>{n["nombre"]}</h1>
    <p class="cover-sub">{n["desc"]}</p>
    <table class="tbl"><tbody>
      <tr><td class="rowh">Nivel</td><td>{codigo} · {n["nombre"]}</td></tr>
      <tr><td class="rowh">Temas</td><td>{len(temas)}</td></tr>
      <tr><td class="rowh">Formato</td><td>teoría + workbook en tríptico</td></tr>
      <tr><td class="rowh">Dosieres</td><td>{estado}</td></tr>
      <tr><td class="rowh">Objetivo</td><td><b>{n["objetivo"]}</b></td></tr>
    </tbody></table>
    <div class="ruta">{ruta}</div>
    <div class="objetivos"><div class="label">Cómo usar este dosier</div><ul>
      <li>Lee la teoría del tema y haz las comprobaciones rápidas.</li>
      <li>Haz el workbook sin mirar la teoría; después corrige con las soluciones.</li>
      <li>Copia tus fallos en el registro de errores y repásalos a los dos días.</li>
      <li>Marca el tema como hecho cuando saques al menos un 90 % en el workbook.</li>
    </ul></div>
    <div class="legend">
      <span class="label">Convenciones</span><br>
      <span class="file">T</span> teoría &nbsp;·&nbsp; <span class="file">W</span> workbook &nbsp;·&nbsp; nota {unidad} del workbook &nbsp;·&nbsp; <span class="nw"><span class="box"></span>hecho con 90 % o más</span>
    </div>
  </div>
  <div class="tri-panel flujo">
    <div class="cover-kicker label"><span>Temario</span><span>{rango1}</span></div>
    <ol class="temas">{bloque1}</ol>
  </div>{panel3}
  <footer class="tri-foot" data-total="1"><span>{pie}</span></footer>
</section>
</main>
</body>
</html>
'''


def main():
    carpeta = FUENTE / 'indices'
    carpeta.mkdir(exist_ok=True)
    for codigo, n in NIVELES.items():
        h = carpeta / f'indice-{codigo.lower()}.html'
        h.write_text(html_indice(codigo, n), encoding='utf-8')
        hojas, _ = medir_paneles(h)
        desbordes = [f'panel {j}: {v}' for j, v in enumerate(hojas[0], 1) if int(v.split('/')[0]) > int(v.split('/')[1])]
        paginas = pdf(h, RAIZ / codigo / f'00 - Índice {codigo}.pdf')
        print(f'{codigo}: {len(n["temas"])} temas · {paginas} página(s) · paneles {" ".join(hojas[0])}'
              + (f' · DESBORDA {desbordes}' if desbordes else ''))


if __name__ == '__main__':
    main()
