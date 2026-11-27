"""Genera el índice del temario de cada nivel (A2, B1, B2) en PDF.

Uso:  python3 indices.py      → 7. INGLES/<nivel>/00 - Índice <nivel>.pdf
"""
from componentes import md
from generar import FUENTE, RAIZ, pdf
import a2

NIVELES = {
    'A2': dict(
        nombre='Base',
        desc='Repaso rápido de las estructuras fundamentales para entrar en calor. Temas cortos y directos: '
             'teoría en tríptico de 2 hojas (el tema 01, de 4) y workbook de 3 a 5 páginas.',
        objetivo='Consolidar la base sin lagunas',
        temas=[('01', 'Pronombres personales', 'I, you, he, she, it, we, they · me, him, her, us, them')] +
              [(t['num'], t['titulo'], t['contenido']) for t in a2.TEMAS],
        hechos=True,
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


def html_indice(codigo, n):
    filas = ''
    for num, titulo, contenido in n['temas']:
        if n.get('hechos'):
            teo, wb = f'<span class="file">T{num}</span>', f'<span class="file">W{num}</span>'
        else:
            teo = wb = '<span class="na">pendiente</span>'
        filas += (f'<tr><td class="rowh">{num}</td><td><b>{titulo}</b><span class="cont">{md(contenido)}</span></td>'
                  f'<td>{teo}</td><td>{wb}</td><td><span class="box"></span></td></tr>')
    pie = f'Unstuck · Inglés · {codigo} · Índice del temario'
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Índice {codigo} · {n["nombre"]}</title>
  <link rel="stylesheet" href="../css/dossier.css">
  <style>
    @page {{ @bottom-left {{ content: "{pie}"; }} }}
    .doc-title .num::before {{ content: none; }}
    .temas td {{ vertical-align: middle; padding: 3px 6px; line-height: 1.3; }}
    .temas b {{ font-size: 9.4pt; }}
    .temas td.rowh {{ font-size: 9pt; color: var(--accent); width: 34px; }}
    .temas .cont {{ display: block; font-size: 8.2pt; color: var(--muted); }}
    .file {{ font-family: var(--mono); font-size: 8.4pt; padding: 1px 6px; border: 1px solid var(--accent); color: var(--accent); }}
    .na {{ font-family: var(--mono); font-size: 7.8pt; color: var(--faint); }}
    .box {{ display: inline-block; width: 12px; height: 12px; border: 1px solid var(--ink); vertical-align: middle; }}
    .uso {{ margin: 6px 0 0; padding: 0 0 0 2.2em; font-size: 9pt; }}
    .uso li {{ margin-bottom: 3px; }}
    .uso li::marker {{ font-family: var(--mono); color: var(--accent); }}
  </style>
</head>
<body class="workbook">
<main class="sheet">
  <header class="doc-head">
    <div class="doc-kicker label"><span>Unstuck · Inglés · {codigo}</span><span>Índice del temario</span></div>
    <div class="doc-title"><span class="num">{codigo}</span><h1>{n["nombre"]}</h1></div>
    <p class="doc-sub">{n["desc"]}</p>
    <div class="doc-meta">
      <span><span class="label">Nivel</span>{codigo} · {n["nombre"]}</span>
      <span><span class="label">Temas</span>{len(n["temas"])}</span>
      <span><span class="label">Formato</span>teoría (tríptico) + workbook</span>
      <span><span class="label">Objetivo</span>{n["objetivo"]}</span>
    </div>
  </header>
  <table class="tbl temas">
    <thead><tr><th>Tema</th><th>Contenido</th><th>Teoría</th><th>Workbook</th><th>Hecho</th></tr></thead>
    <tbody>{filas}</tbody>
  </table>
  <h3 class="sub-title" style="margin-top:12px">Cómo usar este dosier</h3>
  <ol class="uso">
    <li>Lee la teoría del tema y haz las comprobaciones rápidas.</li>
    <li>Haz el workbook sin mirar la teoría; después corrige con las soluciones.</li>
    <li>Copia tus fallos en el registro de errores y repásalos a los dos días.</li>
    <li>Marca el tema como hecho cuando saques al menos un 90 % en el workbook.</li>
  </ol>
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
        paginas = pdf(h, RAIZ / codigo / f'00 - Índice {codigo}.pdf')
        print(f'{codigo}: {len(n["temas"])} temas · {paginas} página(s)')


if __name__ == '__main__':
    main()
