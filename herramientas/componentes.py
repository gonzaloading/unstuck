"""Bloques de HTML reutilizables para los dosieres (estilo «editor de código»).

Marcado ligero dentro de los textos:
  **x**  → x en color de acento (pronombre o forma destacada)
  __x__  → x en negrita
  ~~x~~  → x tachado (forma incorrecta)
"""
import re


def md(t):
    # Los huecos de los ejercicios (___ o ____) no son marcado: se apartan y se reponen al final.
    huecos = []
    t = re.sub(r'_{3,}', lambda m: huecos.append(m.group(0)) or f'\x00{len(huecos) - 1}\x00', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b class="pr">\1</b>', t)
    t = re.sub(r'__(.+?)__', r'<b>\1</b>', t)
    t = re.sub(r'~~(.+?)~~', r'<s>\1</s>', t)
    return re.sub(r'\x00(\d+)\x00', lambda m: huecos[int(m.group(1))], t)


# ---------------- Teoría ----------------
def P(t):
    return f'<p>{md(t)}</p>'


def SMALL(t):
    return f'<p class="small">{md(t)}</p>'


def SUB(t):
    return f'<h3 class="sub-title">{md(t)}</h3>'


def TABLA(cab, filas, rowh=True, es=()):
    """Tabla a rayas. rowh: primera columna en monoespaciada; es: índices de columnas en cursiva gris."""
    th = ''.join(f'<th>{c}</th>' for c in cab)
    cuerpo = ''
    for fila in filas:
        celdas = ''
        for i, c in enumerate(fila):
            cls = (['rowh'] if rowh and i == 0 else []) + (['es'] if i in es else [])
            attr = f' class="{" ".join(cls)}"' if cls else ''
            celdas += f'<td{attr}>{md(c)}</td>'
        cuerpo += f'<tr>{celdas}</tr>'
    return f'<table class="tbl"><thead><tr>{th}</tr></thead><tbody>{cuerpo}</tbody></table>'


def EJEMPLOS(filas, cab=('Inglés', 'Español')):
    # Solo la columna de traducción va en cursiva gris
    return TABLA(list(cab), filas, rowh=False, es=(1,) if cab[1] == 'Español' else ())


def _cuadro(clase, etiqueta, texto):
    return f'<div class="callout{(" " + clase) if clase else ""}"><span class="label">{etiqueta}</span>{md(texto)}</div>'


def REGLA(t, etiqueta='Regla'):
    return _cuadro('regla', etiqueta, t)


def NOTA(t, etiqueta='Nota'):
    return _cuadro('', etiqueta, t)


def ATENCION(t, etiqueta='Error frecuente'):
    return _cuadro('atencion', etiqueta, t)


def ERRORES(lista):
    li = ''.join(f'<li><div class="bad">{md(m)}</div><div class="good">{md(b)}</div><div class="why">{md(w)}</div></li>'
                 for m, b, w in lista)
    return f'<ul class="errs">{li}</ul>'


def CHECK(pregunta, solucion):
    """Comprobación rápida; la solución sale del revés. Usa | para partir la solución en dos líneas."""
    sol = solucion.replace('|', '<br>')
    return f'<div class="check"><span class="label">Comprobación rápida</span>{md(pregunta)}<div class="upside">{sol}</div></div>'


def SEC(n, titulo, *bloques):
    return dict(n=n, titulo=titulo, html=''.join(bloques))


def SIGUE(*bloques):
    """Continuación de una sección en otro panel (sin título)."""
    return dict(n=None, titulo=None, html=''.join(bloques))


# ---------------- Workbook ----------------
def EJ(tipo, titulo, ref, instr, items, sols, **extra):
    return dict(tipo=tipo, titulo=titulo, ref=ref, instr=instr, items=items, sols=sols, **extra)
