"""Prepara la plataforma web a partir de los dosieres.

  1. Copia a _fuente/pdf/<nivel>/ los PDF que existan en 7. INGLES/<NIVEL>/ (índice, teoría y workbook),
     con nombres sin espacios ni acentos para las URL.
  2. Genera js/temario.js con los niveles y temas (de indices.py), enlazando los PDF que haya.

Uso:  python3 web.py
"""
import json
import re
import shutil
import unicodedata

from generar import FUENTE, RAIZ
import indices

APARTADOS = [
    dict(id='teoria', nombre='Teoría', desc='Explicación y ejemplos del tema'),
    dict(id='practica', nombre='Práctica', desc='Ejercicios con corrección'),
    dict(id='reading', nombre='Reading', desc='Texto con actividades de comprensión'),
    dict(id='listening', nombre='Listening', desc='Audio con actividades'),
    dict(id='speaking', nombre='Speaking', desc='Retos para hablar y grabarte'),
]


def slug(texto):
    texto = unicodedata.normalize('NFKD', texto).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', texto.lower()).strip('-')


def main():
    niveles = []
    for codigo, n in indices.NIVELES.items():
        nid = codigo.lower()
        destino = FUENTE / 'pdf' / nid
        destino.mkdir(parents=True, exist_ok=True)

        indice = None
        origen = RAIZ / codigo / f'00 - Índice {codigo}.pdf'
        if origen.exists():
            shutil.copy2(origen, destino / f'indice-{nid}.pdf')
            indice = f'pdf/{nid}/indice-{nid}.pdf'

        temas = []
        for num, titulo, contenido in n['temas']:
            tema = dict(id=f'{nid}-{num}', num=num, titulo=titulo, resumen=contenido)
            nombre = titulo.replace(':', ' -')
            teo = RAIZ / codigo / 'Teoría' / f'T{num} - {nombre}.pdf'
            wb = RAIZ / codigo / 'Workbook' / f'W{num} - {nombre}.pdf'
            if teo.exists() and wb.exists():
                s = slug(titulo)
                shutil.copy2(teo, destino / f'T{num}-{s}.pdf')
                shutil.copy2(wb, destino / f'W{num}-{s}.pdf')
                tema['pdf'] = dict(teoria=f'pdf/{nid}/T{num}-{s}.pdf', workbook=f'pdf/{nid}/W{num}-{s}.pdf')
            temas.append(tema)

        niveles.append(dict(id=nid, codigo=codigo, nombre=n['nombre'], desc=n['desc'],
                            objetivo=n['objetivo'], indice=indice, temas=temas))
        con_pdf = sum(1 for t in temas if 'pdf' in t)
        print(f'{codigo}: {len(temas)} temas · {con_pdf} con PDF · índice {"sí" if indice else "no"}')

    js = (
        '/* =========================================================\n'
        '   UNSTUCK · Temario de la plataforma\n'
        '   GENERADO por herramientas/web.py a partir de indices.py y de\n'
        '   los PDF de 7. INGLES/<nivel>/. No lo edites a mano: cambia\n'
        '   los datos y vuelve a ejecutar  python3 web.py\n'
        '   ---------------------------------------------------------\n'
        '   Para subir contenido web de un tema: crea contenido/<id>.js\n'
        '   (p. ej. contenido/a2-01.js) con\n'
        "     UNSTUCK.contenido['a2-01'] = { teoria: `…`, practica: `…` };\n"
        '   y añade su <script> en index.html antes de js/app.js.\n'
        '   ========================================================= */\n'
        'window.UNSTUCK = window.UNSTUCK || {};\n\n'
        f'UNSTUCK.apartados = {json.dumps(APARTADOS, ensure_ascii=False, indent=2)};\n\n'
        f'UNSTUCK.niveles = {json.dumps(niveles, ensure_ascii=False, indent=2)};\n\n'
        'UNSTUCK.contenido = UNSTUCK.contenido || {};\n'
    )
    (FUENTE / 'js' / 'temario.js').write_text(js, encoding='utf-8')
    print('js/temario.js generado')


if __name__ == '__main__':
    main()
