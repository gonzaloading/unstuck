"""Genera los dosieres de un nivel (teoría en tríptico + workbook) y sus PDF.

Uso:  python3 generar.py a2            → HTML + PDF + comprobación de paneles
      python3 generar.py a2 --sin-pdf  → solo HTML y comprobación
Los datos de cada nivel están en <nivel>.py (p. ej. a2.py).
"""
import importlib
import pathlib
import re
import subprocess
import sys

from componentes import md, TABLA

FUENTE = pathlib.Path(__file__).resolve().parent.parent          # _fuente/
RAIZ = FUENTE.parent                                             # 7. INGLES/
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
PERFIL = pathlib.Path.home() / 'Library' / 'Caches' / 'unstuck-chrome'   # perfil temporal de Chrome


# =========================================================
# Teoría (tríptico de 2 hojas)
# =========================================================
def _seccion(s):
    if s['n'] is None:
        return f'<section class="sec">{s["html"]}</section>'
    return (f'<section class="sec"><h2 class="sec-title"><span class="sec-num">{s["n"]}</span>'
            f'{md(s["titulo"])}</h2>{s["html"]}</section>')


def _panel(secciones):
    return '<div class="tri-panel">' + ''.join(_seccion(s) for s in secciones) + '</div>'


def _portada(t, nivel):
    toc = ''
    for i, panel in enumerate(t['paneles']):
        hoja = 1 if i < 2 else 2
        for s in panel:
            if s['n'] is not None:
                toc += f'<li><span class="n">{s["n"]}</span>{md(s["titulo"])}<span class="dots"></span><span class="pg">{hoja}</span></li>'
    toc += '<li><span class="n">—</span>Tabla resumen y autoevaluación<span class="dots"></span><span class="pg">2</span></li>'
    return f'''
  <div class="tri-panel cover-panel">
    <div class="cover-kicker label"><span>Unstuck · Inglés · {nivel["codigo"]}</span><span>Dosier de teoría</span></div>
    <div class="cover-num">{t["num"]}</div>
    <h1>{t["titulo"]}</h1>
    <p class="cover-sub">{md(t["sub"])}</p>
    <table class="tbl"><tbody>
      <tr><td class="rowh">Nivel</td><td>{nivel["codigo"]} · {nivel["nombre"]} · tema {t["num"]} de {nivel["total"]:02d}</td></tr>
      <tr><td class="rowh">Contenido</td><td><b>{t["contenido"]}</b></td></tr>
      <tr><td class="rowh">Práctica</td><td>Workbook {t["num"]}</td></tr>
    </tbody></table>
    <div class="toc"><div class="label">Índice</div><ol>{toc}</ol></div>
    <div class="objetivos"><div class="label">Al terminar este tema</div><ul>{''.join(f'<li>{md(x)}</li>' for x in t['autoeval'])}</ul></div>
    <div class="legend">
      <span class="label">Convenciones</span><br>
      <b class="pr">color</b> forma clave &nbsp;·&nbsp; <span class="es">cursiva</span> traducción &nbsp;·&nbsp; <b style="color:var(--bad)">✗</b> incorrecto &nbsp;·&nbsp; <b class="pr">✓</b> correcto &nbsp;·&nbsp; § sección
    </div>
  </div>'''


def _resumen(t):
    r = t['resumen']
    checks = ''.join(f'<li>{md(x)}</li>' for x in t['autoeval'])
    return f'''
  <div class="tri-panel con-notas"><section class="sec">
    <h2 class="sec-title"><span class="sec-num">—</span>Tabla resumen</h2>
    <div class="cut">{TABLA(r["cab"], r["filas"], rowh=r.get("rowh", True), es=r.get("es", ()))}</div>
    <h3 class="sub-title" style="margin-top:14px">Autoevaluación</h3>
    <ul class="checklist">{checks}</ul>
    <p class="small" style="margin-top:10px">Siguiente paso: Workbook {t["num"]}.</p>
    <div class="notas"><span class="label">Notas</span></div>
  </section></div>'''


def html_teoria(t, nivel):
    pie = f'Unstuck · Inglés · {nivel["codigo"]} · Teoría {t["num"]} · {t["titulo"]}'
    p = t['paneles']
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Teoría {nivel["codigo"]}·{t["num"]} · {t["titulo"]}</title>
  <link rel="stylesheet" href="../css/dossier.css">
  <link rel="stylesheet" href="../css/triptico.css">
</head>
<body class="teoria">
<main class="tri">
<section class="tri-page">{_portada(t, nivel)}
  {_panel(p[0])}
  {_panel(p[1])}
  <footer class="tri-foot" data-total="2"><span>{pie}</span></footer>
</section>
<section class="tri-page">
  {_panel(p[2])}
  {_panel(p[3])}{_resumen(t)}
  <footer class="tri-foot" data-total="2"><span>{pie}</span></footer>
</section>
</main>
</body>
</html>
'''


# =========================================================
# Workbook (A4 vertical)
# =========================================================
def _huecos(texto):
    texto = texto.replace('____', '<span class="fill w2"></span>')
    return texto.replace('___', '<span class="fill"></span>')


def _opciones(texto):
    return re.sub(r'\[([^\]]+)\]',
                  lambda m: ' / '.join(f'<span class="opt">{o}</span>' for o in m.group(1).split('/')),
                  texto)


def _puntos(e):
    if e['tipo'] == 'produccion':
        return 0
    if e['tipo'] == 'dialogo':
        return sum(linea[1].count('___') for linea in e['items'])
    if e['tipo'] == 'lectura':
        return len(e['tf']) + len(e['preguntas'])
    return len(e['items'])


def _cuerpo(e):
    cols = {1: '', 2: ' cols-2', 3: ' cols-3'}[e.get('cols', 2)]
    tipo = e['tipo']
    if tipo == 'lista':
        li = ''.join(f'<li><span class="rf"><span>{md(x)}</span><span class="fill"></span></span></li>' for x in e['items'])
        return f'<ol class="list{cols}">{li}</ol>'
    if tipo in ('rellenar', 'elegir'):
        li = ''.join(f'<li>{_opciones(_huecos(md(x)))}</li>' for x in e['items'])
        return f'<ol class="list{cols}">{li}</ol>'
    if tipo == 'reescribir':
        lineas = '<div class="wline"></div>' * e.get('lineas', 1)
        li = ''.join(f'<li>{md(x)}{lineas}</li>' for x in e['items'])
        return f'<ol class="list{cols}">{li}</ol>'
    if tipo == 'dialogo':
        n = 0
        filas = ''
        for quien, texto in e['items']:
            def hueco(_):
                nonlocal n
                n += 1
                return f'<span class="blank"><sup>{n}</sup></span>'
            filas += f'<div class="line"><span class="who">{quien}</span><span>{re.sub("___", hueco, md(texto))}</span></div>'
        banco = f'<div class="wordbank"><span class="label">Opciones</span>{e["banco"]}</div>' if e.get('banco') else ''
        return f'{banco}<div class="dialogue">{filas}</div>'
    if tipo == 'lectura':
        tf = ''.join(f'<li>{md(x)} &nbsp;<span class="opt">T</span> <span class="opt">F</span></li>' for x in e['tf'])
        preg = ''.join(f'<li>{md(x)}<div class="wline"></div></li>' for x in e['preguntas'])
        return (f'<div class="reading"><h3>{e["texto"][0]}</h3>{md(e["texto"][1])}</div>'
                f'<p style="margin:8px 0 4px"><b>True or false?</b></p><ol class="list" type="a">{tf}</ol>'
                f'<p style="margin:8px 0 4px"><b>{e.get("titulo_preguntas", "Answer the questions.")}</b></p>'
                f'<ol class="list" type="a" start="{len(e["tf"]) + 1}">{preg}</ol>')
    if tipo == 'produccion':
        lineas = '<div class="wline"></div>' * e.get('lineas', 8)
        return (f'<p class="small" style="margin-bottom:6px">Modelo: <span class="en" style="color:var(--ink)">{md(e["modelo"])}</span></p>'
                f'{lineas}<div class="callout"><span class="label">Speaking · 1 minuto</span>{md(e["speaking"])}</div>')
    raise ValueError(tipo)


def _ejercicio(i, e):
    pts = _puntos(e)
    score = f'___ / {pts}' if pts else 'sin nota'
    return f'''
  <section class="ex">
    <div class="ex-head"><span class="ex-num">Ej. {i}</span><span class="ex-title">{e["titulo"]}</span><span class="score">{score}</span></div>
    <p class="instr"><span class="ref">teoría {e["ref"]}</span>{md(e["instr"])}</p>
    {_cuerpo(e)}
  </section>'''


def _soluciones(t, total):
    """Soluciones compactas: respuestas numeradas en línea (el baremo está en la portada)."""
    bloques = ''
    for i, e in enumerate(t['ejercicios'], 1):
        if e['tipo'] == 'produccion':
            continue
        letras = e['tipo'] == 'lectura'
        items = [f'<span class="sn">{"abcdefghijklmnopqrstuvwxyz"[k] if letras else k + 1}</span>{md(x)}'
                 for k, x in enumerate(e['sols'])]
        bloques += f'<div class="sol"><h3>Ej. {i} · {e["titulo"]}</h3><p>{" &nbsp;·&nbsp; ".join(items)}</p></div>'
    return bloques


def html_workbook(t, nivel):
    """Workbook en tríptico: portada en el panel 1, ejercicios que fluyen y soluciones en un panel aparte."""
    total = sum(_puntos(e) for e in t['ejercicios'])
    pie = f'Unstuck · Inglés · {nivel["codigo"]} · Workbook {t["num"]} · {t["titulo"]}'
    ejercicios = ''.join(_ejercicio(i, e) for i, e in enumerate(t['ejercicios'], 1))
    lista = ''.join(
        f'<li><span class="n">{i}</span>{e["titulo"]}<span class="dots"></span><span class="pg">{_puntos(e) or "—"}</span></li>'
        for i, e in enumerate(t['ejercicios'], 1))
    a, b = round(total * 0.9), round(total * 0.7)
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Workbook {nivel["codigo"]}·{t["num"]} · {t["titulo"]}</title>
  <link rel="stylesheet" href="../css/dossier.css">
  <link rel="stylesheet" href="../css/workbook-triptico.css">
  <style>@page {{ @bottom-left {{ content: "{pie}"; }} }}</style>
</head>
<body class="workbook wb-tri">
<main class="wbt">
  <section class="cover-panel">
    <div class="cover-kicker label"><span>Unstuck · Inglés · {nivel["codigo"]}</span><span>Workbook</span></div>
    <div class="cover-num">{t["num"]}</div>
    <h1>{t["titulo"]}</h1>
    <p class="cover-sub">Ejercicios: {md(t["sub"])}</p>
    <table class="tbl"><tbody>
      <tr><td class="rowh">Nivel</td><td>{nivel["codigo"]} · {nivel["nombre"]} · tema {t["num"]} de {nivel["total"]:02d}</td></tr>
      <tr><td class="rowh">Teoría</td><td>Tema {t["num"]}</td></tr>
      <tr><td class="rowh">Tiempo</td><td>{t.get("tiempo", "20–30 min")}</td></tr>
      <tr><td class="rowh">Total</td><td>{total} puntos</td></tr>
    </tbody></table>
    <div class="student"><span>Fecha <span class="fill w3"></span></span><span>Puntuación <span class="fill"></span> / {total}</span></div>
    <div class="toc"><div class="label">Ejercicios · puntos</div><ol>{lista}
      <li><span class="n">—</span>Registro de errores y soluciones<span class="dots"></span><span class="pg">—</span></li></ol></div>
    <div class="objetivos"><div class="label">Cómo trabajar</div><ul>
      <li>Haz los ejercicios sin mirar la teoría.</li>
      <li>Las soluciones están en un panel aparte: dóblalo hacia atrás mientras trabajas.</li>
      <li>Copia tus fallos en el registro de errores y repásalos a los dos días.</li>
    </ul></div>
    <div class="legend"><span class="label">Baremo</span><br>{a}–{total}: tema dominado · {b}–{a - 1}: repasa tus fallos · &lt; {b}: relee la teoría</div>
  </section>
  {ejercicios}
  <section class="ex">
    <div class="myerrors">
      <h3>Registro de errores</h3>
      <p class="small" style="margin:0 0 2px">Escribe la versión correcta, no la incorrecta.</p>
      <div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>
    </div>
  </section>
  <section class="wb-sol">
    <div class="ex-head"><span class="ex-num">Anexo</span><span class="ex-title">Soluciones</span><span class="score">Total ___ / {total}</span></div>
    <p class="small" style="margin:0 0 8px">Dobla este panel hacia atrás mientras haces los ejercicios.</p>
    <div class="solutions">{_soluciones(t, total)}</div>
  </section>
</main>
</body>
</html>
''', total


# =========================================================
# PDF y comprobaciones
# =========================================================
def pdf(html_path, pdf_path):
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        f'--user-data-dir={PERFIL}', f'--print-to-pdf={pdf_path}', html_path.resolve().as_uri()],
                       capture_output=True, text=True)
    if 'bytes written' not in r.stderr:
        raise RuntimeError(f'No se pudo generar {pdf_path.name}')
    datos = pdf_path.read_bytes()
    return len(re.findall(rb'/Type\s*/Page[^s]', datos))


MEDIR = '''<script>window.addEventListener('load',()=>{const r=[...document.querySelectorAll('.tri-page')].map(pg=>
[...pg.querySelectorAll(':scope > .tri-panel')].map(p=>{const pr=p.getBoundingClientRect();const fin=[...p.querySelectorAll('*')]
.reduce((m,e)=>Math.max(m,e.getBoundingClientRect().bottom),0);return Math.round(fin-pr.top)+'/'+Math.round(pr.height)}).join(' '));
const o=document.createElement('pre');o.id='OUT';o.textContent=r.join('|');document.body.appendChild(o);});</script></body>'''


def medir_paneles(html_path):
    """Devuelve la ocupación de cada panel (alto del contenido / alto del panel)."""
    tmp = html_path.with_name('_medir.html')
    tmp.write_text(html_path.read_text(encoding='utf-8').replace('</body>', MEDIR), encoding='utf-8')
    try:
        r = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--window-size=1400,1000',
                            f'--user-data-dir={PERFIL}', '--virtual-time-budget=3000', '--dump-dom', tmp.resolve().as_uri()],
                           capture_output=True, text=True)
    finally:
        tmp.unlink()
    m = re.search(r'<pre id="OUT">(.*?)</pre>', r.stdout, re.S)
    hojas = [h.split() for h in m.group(1).split('|')]
    avisos = []
    for i, hoja in enumerate(hojas, 1):
        for j, v in enumerate(hoja, 1):
            usado, alto = map(int, v.split('/'))
            lleno_a_proposito = (i == 1 and j == 1) or (i == len(hojas) and j == len(hoja))   # portada y panel con notas
            if usado > (alto if lleno_a_proposito else alto - 2):
                avisos.append(f'hoja {i} panel {j}: {usado}/{alto}')
    return hojas, avisos


def main():
    nivel_id = sys.argv[1]
    con_pdf = '--sin-pdf' not in sys.argv
    datos = importlib.import_module(nivel_id)
    nivel = datos.NIVEL
    for t in datos.TEMAS:
        base = f'{nivel_id}-{t["num"]}-{t["slug"]}.html'
        h_teo = FUENTE / 'teoria' / base
        h_wb = FUENTE / 'workbook' / base
        con_teoria = bool(t.get('paneles'))          # el tema 01 tiene la teoría hecha a mano
        if con_teoria:
            h_teo.write_text(html_teoria(t, nivel), encoding='utf-8')
        html_wb, total = html_workbook(t, nivel)
        h_wb.write_text(html_wb, encoding='utf-8')
        hojas, avisos = medir_paneles(h_teo) if con_teoria else ([], [])
        linea = f'{nivel["codigo"]}·{t["num"]} {t["titulo"]:<34} paneles {" | ".join(" ".join(h) for h in hojas) or "(teoría a mano)"}'
        if con_pdf:
            carpeta = RAIZ / nivel['codigo']
            nombre = t['titulo'].replace(':', ' -')   # «:» no es válido en nombres de archivo de macOS
            pt = pdf(h_teo, carpeta / 'Teoría' / f'T{t["num"]} - {nombre}.pdf') if con_teoria else '—'
            pw = pdf(h_wb, carpeta / 'Workbook' / f'W{t["num"]} - {nombre}.pdf')
            linea += f'  · PDF teoría {pt} h · workbook {pw} h · {total} pts'
        print(linea)
        for a in avisos:
            print('   ⚠ DESBORDA', a)


if __name__ == '__main__':
    main()
