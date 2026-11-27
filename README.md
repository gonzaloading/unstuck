# Unstuck · Inglés

Plataforma personal para estudiar gramática inglesa por niveles: **A2** (base, para entrar en calor), **B1** (extenso) y **B2** (completo). Cada tema tiene teoría, práctica, reading, listening y speaking, y unos dosieres en PDF para imprimir.

**Web:** https://gonzaloading.github.io/unstuck/

## Estructura

| Ruta | Qué contiene |
|---|---|
| `index.html` | La plataforma: menú lateral y zona de contenido |
| `js/app.js` | Menú y páginas (rutas `#/nivel/a2`, `#/tema/a2-01/teoria`) |
| `js/temario.js` | Niveles, temas y enlaces a los PDF · **generado** por `herramientas/web.py` |
| `contenido/<id>.js` | Contenido web de cada tema (se añade al subirlo) |
| `pdf/<nivel>/` | Índice del nivel, teoría (T) y workbook (W) de cada tema |
| `teoria/`, `workbook/`, `indices/` | Fuentes HTML de los dosieres |
| `herramientas/` | Generador de dosieres (`generar.py`, `indices.py`) y de la web (`web.py`) |
| `css/` | Estilos («editor de código») |

## Flujo de trabajo

```bash
cd herramientas
python3 generar.py a2   # dosieres del nivel → 7. INGLES/A2/Teoría y Workbook (PDF)
python3 indices.py      # índices de A2, B1 y B2
python3 web.py          # copia los PDF a pdf/ y regenera js/temario.js
```
