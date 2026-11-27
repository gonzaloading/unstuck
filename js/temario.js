/* =========================================================
   UNSTUCK · Temario de la plataforma
   ---------------------------------------------------------
   Para subir el contenido de un tema a la web:
     1. Crea contenido/tNN.js (ver el ejemplo al final).
     2. Añade su <script> en index.html, antes de js/app.js.
   Para enlazar sus dosieres, rellena «pdf» en el tema.
   ========================================================= */
window.UNSTUCK = window.UNSTUCK || {};

UNSTUCK.apartados = [
  { id: 'teoria',    nombre: 'Teoría',    desc: 'Explicación y ejemplos del tema' },
  { id: 'practica',  nombre: 'Práctica',  desc: 'Ejercicios con corrección' },
  { id: 'reading',   nombre: 'Reading',   desc: 'Texto con actividades de comprensión' },
  { id: 'listening', nombre: 'Listening', desc: 'Audio con actividades' },
  { id: 'speaking',  nombre: 'Speaking',  desc: 'Retos para hablar y grabarte' },
];

UNSTUCK.bloques = [
  {
    id: 'b1', num: 1, titulo: 'Fundamentos', nivel: 'A1–A2',
    temas: [
      { id: 't01', num: '01', titulo: 'Pronombres personales', resumen: 'I, you, he, she, it, we, they · me, him, her, us, them',
        pdf: { teoria: 'pdf/T01-pronombres-personales.pdf', workbook: 'pdf/W01-pronombres-personales.pdf' } },
      { id: 't02', num: '02', titulo: 'El verbo to be', resumen: 'I am, you are, he is… · afirmativa, negativa y preguntas' },
      { id: 't03', num: '03', titulo: 'Posesivos', resumen: 'my / mine, your / yours… y el genitivo ’s' },
      { id: 't04', num: '04', titulo: 'Presente simple', resumen: 'Rutinas y hábitos · la -s de he / she / it' },
      { id: 't05', num: '05', titulo: 'Preguntas y negaciones', resumen: 'do / does · don’t / doesn’t' },
      { id: 't06', num: '06', titulo: 'There is / there are', resumen: 'Decir qué hay en un sitio' },
      { id: 't07', num: '07', titulo: 'Artículos', resumen: 'a, an, the… y cuándo no poner nada' },
      { id: 't08', num: '08', titulo: 'Contables e incontables', resumen: 'some, any, much, many, a lot of' },
    ],
  },
  {
    id: 'b2', num: 2, titulo: 'Tiempos verbales', nivel: 'A2–B1',
    temas: [
      { id: 't09', num: '09', titulo: 'Presente continuo', resumen: 'Acciones en curso · presente simple vs. continuo' },
      { id: 't10', num: '10', titulo: 'Pasado simple', resumen: 'Verbos regulares e irregulares' },
      { id: 't11', num: '11', titulo: 'Pasado continuo', resumen: 'Acciones en curso en el pasado · when / while' },
      { id: 't12', num: '12', titulo: 'Present perfect', resumen: 'Experiencias y resultados · for / since · vs. pasado simple' },
      { id: 't13', num: '13', titulo: 'Futuro', resumen: 'will · going to · presente continuo con valor de futuro' },
    ],
  },
  {
    id: 'b3', num: 3, titulo: 'Nivel B1–B2', nivel: 'B1–B2',
    temas: [
      { id: 't14', num: '14', titulo: 'Verbos modales', resumen: 'can, must, should, might, have to…' },
      { id: 't15', num: '15', titulo: 'Condicionales', resumen: 'Tipos 0, 1, 2 y 3' },
      { id: 't16', num: '16', titulo: 'Voz pasiva', resumen: 'be + participio · cuándo usarla' },
      { id: 't17', num: '17', titulo: 'Estilo indirecto', resumen: 'Contar lo que alguien dijo' },
      { id: 't18', num: '18', titulo: 'Oraciones de relativo', resumen: 'who, which, that, where, whose' },
      { id: 't19', num: '19', titulo: 'Phrasal verbs', resumen: 'Los más frecuentes y cómo aprenderlos' },
    ],
  },
];

/* Contenido publicado en la web. Empieza vacío.
   Ejemplo de contenido/t01.js:
     UNSTUCK.contenido.t01 = {
       teoria:   `<h2>…</h2><p>…</p>`,
       practica: `…`,
     };
*/
UNSTUCK.contenido = UNSTUCK.contenido || {};
