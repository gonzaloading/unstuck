"""Nivel A2 · Base. Temas 02–09 (el 01, pronombres personales, está hecho a mano).

Cada tema tiene:
  paneles  → 4 paneles de teoría (la portada y la tabla resumen se generan solas)
  resumen / autoeval → último panel
  ejercicios → workbook
"""
from componentes import (P, SMALL, SUB, TABLA, EJEMPLOS, REGLA, NOTA, ATENCION,
                         ERRORES, CHECK, SEC, SIGUE, EJ)

NIVEL = dict(codigo='A2', nombre='Base', total=9)

TEMAS = []

# =====================================================================
# 01 · PRONOMBRES PERSONALES · la teoría está hecha a mano (teoria/a2-01-…);
#      aquí solo van los datos del workbook.
# =====================================================================
LECTURA_01 = (
    'Every Friday night, my friends and I play online. <span class="refw">We<sup>1</sup></span> are a team of four. Leo is our leader. '
    '<span class="refw">He<sup>2</sup></span> is 25 and works as a programmer, so he always fixes our computer problems. Nerea is our best player. '
    'The other teams are scared of <span class="refw">her<sup>3</sup></span>! My little brother Iker sometimes plays with <span class="refw">us<sup>4</sup></span>, '
    'but he talks too much and Leo gets angry with <span class="refw">him<sup>5</sup></span>. Our favourite game is quite old, but '
    '<span class="refw">it<sup>6</sup></span> is still a lot of fun. We play it for hours. Last week, two new players joined our server. '
    '<span class="refw">They<sup>7</sup></span> were from Mexico and they were really friendly, so we invited <span class="refw">them<sup>8</sup></span> '
    'to our group chat. Now our squad has six players!'
)

TEMAS.append(dict(
    num='01', slug='pronombres-personales', titulo='Pronombres personales',
    sub='formas de sujeto y de objeto',
    contenido='I, you, he, she, it, we, they · me, him, her, us, them',
    tiempo='30–40 min',
    paneles=None,
    autoeval=[],
    ejercicios=[
        EJ('lista', 'Identifica el pronombre sujeto', '§2 · §4', 'Escribe el pronombre sujeto: I, you, he, she, it, we, they.', [
            'Rosalía', 'my laptop', 'Vinícius and Mbappé', 'my sister and I', 'the Wi-Fi', 'you and your friends',
            'Pedro Pascal', 'my parents', 'Netflix', 'my headphones', 'Spain', 'Billie Eilish',
        ], ['she', 'it', 'they', 'we', 'it', 'you', 'he', 'they', 'it', 'they (headphones es plural)', 'it', 'she'], cols=3),
        EJ('lista', 'Sustitución por pronombre', '§2 · §3', 'Escribe el pronombre sujeto que sustituye a las palabras en negrita.', [
            '__Taylor Swift__ is on tour in Europe.', '__My phone__ is dead. I need a charger.',
            '__Real Madrid and Barça__ play on Sunday.', '__My friends and I__ are going to a concert.',
            '__Your brother__ is really funny.', '__The pizza__ is in the oven.',
            '__The new episodes__ are on Netflix now.', '__You and Marta__ are always late!',
        ], ['She', 'It', 'They', 'We', 'He', 'It', 'They', 'You']),
        EJ('elegir', 'Sujeto u objeto', '§6', 'Rodea la forma correcta. Antes del verbo: sujeto. Detrás del verbo o de una preposición: objeto.', [
            'Can you help [I/me]?', '[She/Her] works in a hospital.', "I don't know [they/them].",
            'This present is for [he/him].', '[We/Us] love this song!', 'Do you want to come with [we/us]?',
            'My mum calls [I/me] every day.', '[They/Them] are my best friends.',
            "Where's my wallet? I can't find [it/him].", "Look at [she/her]! She's dancing on the table!",
        ], ['me', 'She', 'them', 'him', 'We', 'us', 'me', 'They', 'it', 'her']),
        EJ('dialogo', 'Diálogo: pronombres objeto', '§6 · §8', 'Completa el diálogo.', [
            ('Dani', 'Hey Laura! Are you going to the Bad Bunny concert?'),
            ('Laura', "Yes! I've got two tickets. I bought ___ last night."),
            ('Dani', "Two? Who's the other one for?"),
            ('Laura', 'For ___, of course!'),
            ('Dani', 'No way! Thank ___ so much!'),
            ('Laura', 'My brother wanted to come, but I said no to ___.'),
            ('Dani', 'Poor guy! And Sara? Is she coming?'),
            ('Laura', 'No idea. Can you call ___? She never answers ___.'),
            ('Dani', 'OK. Can you send me a photo of my ticket?'),
            ('Laura', "Sure, I'll send ___ to you now."),
            ('Dani', 'Great! My cousins are coming with ___ too, so you can meet ___.'),
        ], ['them (the tickets)', 'you', 'you', 'him', 'her', 'me', 'it (the photo)', 'us', 'them'],
            banco='me · you · him · her · it · us · them (alguna se repite)'),
        EJ('reescribir', 'Corrección de errores', '§5 · §9', 'Cada oración contiene **un** error. Escríbela correctamente.', [
            'Is very cold today.', 'My new trainers? He is from Nike.', 'I watched the new Spider-Man film and I loved.',
            'My sister she works in a bank.', 'Come with I to the party!', 'Yesterday i went to the gym.',
            'Her is my girlfriend.', "Is 10 o'clock. We're late!", "I can't find my keys. Have you seen it?",
            'Messi is a legend. Everybody loves he.',
        ], ["It's very cold today.", 'My new trainers? They are from Nike.', '… and I loved it.',
            'My sister works in a bank. (sobra «she»)', 'Come with me to the party!', 'Yesterday I went to the gym.',
            'She is my girlfriend.', "It's 10 o'clock. We're late!", 'Have you seen them? (keys es plural)',
            'Everybody loves him.']),
        EJ('reescribir', 'Traducción ES → EN', '§5 · §7 · §8', 'Atención a los pronombres que el español omite.', [
            'Llueve mucho en Londres.', 'Es muy tarde.', 'Mi hermano vive en Berlín. Trabaja en un hotel.', 'Te quiero.',
            '¿La conoces? (a Marta)', '¿La has visto? (la película)', '¡Me encanta!', 'Llámame mañana.',
            'Son las nueve.', 'Este regalo es para vosotros.',
        ], ['It rains a lot in London.', "It's very late.", 'My brother lives in Berlin. He works in a hotel.', 'I love you.',
            'Do you know her?', 'Have you seen it?', 'I love it!', 'Call me tomorrow.', "It's nine o'clock.",
            'This present is for you.']),
        EJ('lectura', 'Reading: referencia pronominal', 'todo el tema',
           'Lee el texto. Responde true o false e indica a quién o a qué se refiere cada pronombre subrayado.', [],
           ['True', 'False (es Nerea)', 'True',
            'my friends and I (el equipo)', 'Leo', 'Nerea', 'the team (my friends and me)', 'Iker',
            'our favourite game', 'the two new players', 'the two new players'],
           texto=('My Friday night squad', LECTURA_01),
           tf=['Leo is a programmer.', 'Iker is the best player in the team.', 'The new players are from Mexico.'],
           preguntas=['**We** (1) →', '**He** (2) →', '**her** (3) →', '**us** (4) →',
                      '**him** (5) →', '**it** (6) →', '**They** (7) →', '**them** (8) →'],
           titulo_preguntas='¿A quién o a qué se refiere?'),
        EJ('produccion', 'Producción escrita', 'todo el tema',
           'Describe a 4 personas (familia, amigos o personajes públicos): 2 oraciones por persona, una con pronombre sujeto y otra con pronombre objeto.', [], [],
           modelo='My best friend is Álex. **He** is crazy about football. I play FIFA with **him** every weekend.',
           lineas=8, speaking='Grábate presentando a tu familia o a tu grupo de amigos. Comprueba que no omites el sujeto y que usas la forma de objeto detrás de preposición.'),
    ],
))

# =====================================================================
# 02 · EL VERBO TO BE
# =====================================================================
TEMAS.append(dict(
    num='02', slug='el-verbo-to-be', titulo='El verbo to be',
    sub='am, is, are · was, were: afirmativa, negativa y preguntas',
    contenido='am, is, are · was, were',
    paneles=[
        [SEC(1, 'Formas del presente',
             P('**To be** equivale a __ser__ y a __estar__: en inglés es un solo verbo. Su forma depende de la persona (Tema 01).'),
             TABLA(['Sujeto', 'Forma', 'Contracción'], [
                 ['I', '**am**', "I'm"],
                 ['he / she / it', '**is**', "he's · she's · it's"],
                 ['you / we / they', '**are**', "you're · we're · they're"],
             ]),
             REGLA("Ser y estar = **to be**. I'm Spanish (soy) · I'm tired (estoy)."),
             SUB('Ejemplos'),
             EJEMPLOS([
                 ["**I'm** from Madrid.", 'Soy de Madrid.'],
                 ["**She's** a nurse.", 'Es enfermera.'],
                 ["**We're** at the gym.", 'Estamos en el gimnasio.'],
                 ["**They're** really good.", 'Son muy buenos.'],
                 ["**It's** cold today.", 'Hoy hace frío.'],
             ]))],
        [SEC(2, 'To be donde el español usa tener o hacer',
             P('Varias expresiones que en español van con __tener__ o __hacer__ se dicen en inglés con **to be**:'),
             TABLA(['Español', 'Inglés'], [
                 ['Tengo 25 años.', "**I'm** 25 (years old)."],
                 ['Tengo hambre / sed.', "**I'm** hungry / thirsty."],
                 ['Tengo frío / calor.', "**I'm** cold / hot."],
                 ['Tengo miedo.', "**I'm** scared."],
                 ['Tengo razón.', "**I'm** right."],
                 ['Hace sol.', "**It's** sunny."],
             ], rowh=False, es=(0,)),
             ATENCION('~~I have 25 years.~~ → **I\'m 25.** La edad nunca va con __have__.')),
         SEC(3, 'Negativa y preguntas',
             TABLA(['Afirmativa', 'Negativa', 'Pregunta'], [
                 ['I am', "I'm **not**", '**Am** I…?'],
                 ['he is', 'he **isn\'t**', '**Is** he…?'],
                 ['you are', 'you **aren\'t**', '**Are** you…?'],
             ], rowh=False),
             REGLA('Negativa: __not__ detrás de to be. Pregunta: to be __delante__ del sujeto. Con to be __no__ se usa do.'))],
        [SIGUE(
             SUB('Respuestas cortas'),
             TABLA(['Pregunta', 'Sí', 'No'], [
                 ['Are you ready?', 'Yes, I **am**.', "No, I'm **not**."],
                 ['Is she Spanish?', 'Yes, she **is**.', "No, she **isn't**."],
                 ['Are they here?', 'Yes, they **are**.', "No, they **aren't**."],
             ], rowh=False),
             SMALL('En la respuesta corta afirmativa no se contrae: ~~Yes, I\'m.~~ → **Yes, I am.**')),
         SEC(4, 'Pasado: was / were',
             TABLA(['Sujeto', 'Afirm.', 'Negativa', 'Pregunta'], [
                 ['I / he / she / it', '**was**', "wasn't", 'Was…?'],
                 ['you / we / they', '**were**', "weren't", 'Were…?'],
             ]),
             EJEMPLOS([
                 ['I **was** at home yesterday.', 'Ayer estuve en casa.'],
                 ['The match **was** amazing!', '¡El partido fue increíble!'],
                 ['**Were** you at the concert?', '¿Estuviste en el concierto?'],
                 ["We **weren't** tired.", 'No estábamos cansados.'],
             ]),
             NOTA('**was / were** equivale a __fui, era, estuve, estaba__: el inglés no distingue.'))],
        [SEC(5, 'Preguntas con wh-',
             P('Palabra interrogativa + **to be** + sujeto:'),
             EJEMPLOS([
                 ['Where **are** you from?', '¿De dónde eres?'],
                 ['How old **is** your brother?', '¿Cuántos años tiene tu hermano?'],
                 ["What**'s** your name?", '¿Cómo te llamas?'],
                 ['How **was** the trip?', '¿Qué tal el viaje?'],
             ])),
         SEC(6, 'Errores frecuentes',
             ERRORES([
                 ['I have 20 years.', "I'm 20.", 'La edad va con to be (§2).'],
                 ['Do you are ready?', 'Are you ready?', 'Las preguntas con to be no usan do (§3).'],
                 ['Is very expensive.', "It's very expensive.", 'Falta el sujeto (Tema 01).'],
                 ['People is nice.', 'People are nice.', '__People__ es plural.'],
                 ['Yesterday I am tired.', 'Yesterday I was tired.', 'Pasado: was / were (§4).'],
             ]),
             CHECK('Completa con am, is, are, was o were: a) They ___ late yesterday. b) My phone ___ dead. c) I ___ hungry now. d) ___ you at home last night?',
                   'a) were · b) is|c) am · d) Were'))],
    ],
    resumen=dict(cab=['Sujeto', 'Presente', 'Negativa', 'Pasado'], filas=[
        ['I', '**am** · \'m', "'m not", '**was** · wasn\'t'],
        ['he / she / it', '**is** · \'s', "isn't", '**was** · wasn\'t'],
        ['you / we / they', '**are** · \'re', "aren't", '**were** · weren\'t'],
    ]),
    autoeval=[
        'Uso **to be** para ser y para estar.',
        "Digo la edad, el hambre o el frío con to be: __I'm 25__, __I'm hungry__.",
        'Hago preguntas sin do: __Are you…?__, __Is it…?__',
        "Doy respuestas cortas: __Yes, I am.__ / __No, she isn't.__",
        'Uso **was / were** para el pasado.',
    ],
    ejercicios=[
        EJ('rellenar', 'Presente de to be', '§1', 'Completa con **am**, **is** o **are**.', [
            'I ___ from Valencia.', 'My sister ___ a nurse.', 'We ___ at the gym.',
            'The new episodes ___ on Netflix.', 'It ___ really cold today.', 'You ___ my best friend.',
            'Messi and Neymar ___ in the photo.', 'My laptop ___ very slow.', 'I ___ tired.', 'Spain ___ a great country.',
        ], ['am', 'is', 'are', 'are', 'is', 'are', 'are', 'is', 'am', 'is']),
        EJ('reescribir', 'Negativa y pregunta', '§3 · §4', 'Escribe la frase en negativa (−) o en pregunta (?).', [
            '(−) I am ready.', '(?) You are Spanish.', '(−) The pizza is good.', '(?) They are at the concert.',
            '(−) We are late.', '(?) Your brother is 20.', '(−) It was expensive.', '(?) You were at home.',
        ], ["I'm not ready.", 'Are you Spanish?', "The pizza isn't good.", 'Are they at the concert?',
            "We aren't late.", 'Is your brother 20?', "It wasn't expensive.", 'Were you at home?']),
        EJ('reescribir', '¿Tener o to be?', '§2', 'Traduce al inglés. Atención: todas llevan **to be**.', [
            'Tengo 30 años.', '¿Tienes hambre?', 'Hace mucho frío.', 'Tienes razón.',
            'Mi hermana tiene miedo.', 'No tenemos sed.', '¿Cuántos años tiene tu madre?', 'Tenía calor.',
        ], ["I'm 30 (years old).", 'Are you hungry?', "It's very cold.", "You're right.",
            'My sister is scared.', "We aren't thirsty.", 'How old is your mother?', 'I was hot.']),
        EJ('elegir', 'Pasado: was o were', '§4', 'Rodea la forma correcta.', [
            'I [was/were] at the cinema last night.', 'The tickets [was/were] very expensive.',
            '[Was/Were] you at the party?', "It [wasn't/weren't] my fault.", 'My parents [was/were] in Italy.',
            'The match [was/were] amazing!', "We [wasn't/weren't] tired.", 'Where [was/were] your phone?',
        ], ['was', 'were', 'Were', "wasn't", 'were', 'was', "weren't", 'was']),
        EJ('dialogo', 'Diálogo: respuestas cortas', '§3 · §4', 'Completa el diálogo.', [
            ('Alex', 'Hi! Are you new here?'),
            ('Sara', "Yes, I ___. I'm from Seville."),
            ('Alex', 'Cool! Is your friend from Seville too?'),
            ('Sara', "No, she ___. She's from Bilbao."),
            ('Alex', 'Were you at the party on Saturday?'),
            ('Sara', 'Yes, we ___. It ___ great!'),
            ('Alex', '___ the music good?'),
            ('Sara', 'Yes, it ___. But the drinks ___ very expensive.'),
            ('Alex', 'Are you free tonight?'),
            ('Sara', 'Sorry, I ___ free. I have an exam tomorrow.'),
        ], ['am', "isn't", 'were', 'was', 'Was', 'was', 'were', "'m not / am not"],
            banco="am · 'm not · is · isn't · was · were (alguna se repite)"),
        EJ('reescribir', 'Corrección de errores', '§6', 'Cada frase tiene **un** error. Escríbela bien.', [
            'I have 25 years.', 'Do you are tired?', 'Is a great film.',
            'People is very friendly here.', 'Yesterday we are at the beach.', "Are you ready? —Yes, I'm.",
        ], ["I'm 25.", 'Are you tired?', "It's a great film.", 'People are very friendly here.',
            'Yesterday we were at the beach.', 'Yes, I am.']),
        EJ('produccion', 'Producción escrita', 'todo el tema',
           'Preséntate en 6 frases: nombre, edad, de dónde eres, cómo estás hoy y dónde estuviste el fin de semana.', [], [],
           modelo="Hi! I'm Álex. I'm 27 and I'm from Málaga. I'm a bit tired today. Last weekend I was in Granada with my friends. It was great!",
           lineas=6, speaking='Grábate presentándote. Comprueba que dices la edad con **to be** y no con have.'),
    ],
))

# =====================================================================
# 03 · POSESIVOS
# =====================================================================
TEMAS.append(dict(
    num='03', slug='posesivos', titulo='Posesivos',
    sub='my, your, his… · mine, yours… · el genitivo ’s · whose',
    contenido="my, your, his, her, its, our, their · mine, yours… · ’s",
    paneles=[
        [SEC(1, 'Adjetivos posesivos',
             P('Van __delante del nombre__ y no cambian en plural.'),
             TABLA(['Sujeto', 'Posesivo', 'Español'], [
                 ['I', '**my**', 'mi, mis'],
                 ['you', '**your**', 'tu, su (usted), vuestro'],
                 ['he', '**his**', 'su (de él)'],
                 ['she', '**her**', 'su (de ella)'],
                 ['it', '**its**', 'su (de una cosa o animal)'],
                 ['we', '**our**', 'nuestro/a'],
                 ['they', '**their**', 'su (de ellos/as)'],
             ], es=(2,)),
             REGLA('Sin plural: **my** friend / **my** friends (mi amigo / mis amigos).'),
             EJEMPLOS([
                 ['This is **my** phone.', 'Este es mi móvil.'],
                 ['**Her** brother plays football.', 'Su hermano (de ella) juega al fútbol.'],
                 ['The dog loves **its** toy.', 'Al perro le encanta su juguete.'],
             ]))],
        [SEC(2, 'His o her: depende del poseedor',
             P('En español __su__ no dice de quién es. En inglés el posesivo concuerda con el __poseedor__, no con la cosa.'),
             TABLA(['Español', 'Inglés'], [
                 ['Juan y su madre', 'Juan and **his** mother'],
                 ['Ana y su padre', 'Ana and **her** father'],
                 ['El equipo y su estadio', 'The team and **its** stadium'],
                 ['Mis padres y su coche', 'My parents and **their** car'],
             ], rowh=False, es=(0,)),
             ATENCION('~~Ana loves his dog.~~ → **Ana loves her dog.** El perro es de Ana.'),
             NOTA("**its** (posesivo) ≠ **it's** (it is). __The app updates its icons.__ · __It's free.__")),
         SEC(3, 'Pronombres posesivos',
             P('Sustituyen a posesivo + nombre: __no llevan nombre detrás__.'),
             TABLA(['Posesivo', 'Pronombre', 'Ejemplo'], [
                 ['my', '**mine**', "It's mine."],
                 ['your', '**yours**', 'Is this yours?'],
                 ['his / her', '**his / hers**', 'The idea was hers.'],
                 ['our / their', '**ours / theirs**', 'The house is ours.'],
             ]))],
        [SEC(4, 'El genitivo ’s',
             P('Para decir de quién es algo: __poseedor + ’s + cosa__. El orden es el inverso del español.'),
             TABLA(['Español', 'Inglés'], [
                 ['el coche de Pedro', "Pedro**'s** car"],
                 ['la novia de mi hermano', "my brother**'s** girlfriend"],
                 ['la casa de mis padres', "my parents**'** house"],
                 ['la ropa de los niños', "the children**'s** clothes"],
             ], rowh=False, es=(0,)),
             REGLA("Plural acabado en -s: solo apóstrofo (**parents'**). Plural irregular: ’s (**children's**, **people's**)."),
             NOTA('Con cosas se suele usar __of__: the end **of** the film, the top **of** the page.')),
         SEC(5, 'Whose: ¿de quién?',
             EJEMPLOS([
                 ['**Whose** phone is this?', '¿De quién es este móvil?'],
                 ["—It's Laura**'s**.", 'Es de Laura.'],
             ]),
             SMALL("No confundas **whose** (de quién) con **who's** (who is)."))],
        [SEC(6, 'Errores frecuentes',
             ERRORES([
                 ['Ana and his dog.', 'Ana and her dog.', 'Concuerda con el poseedor (§2).'],
                 ['The car of my father.', "My father's car.", 'Con personas, genitivo ’s (§4).'],
                 ['Mys friends.', 'My friends.', 'El posesivo no tiene plural (§1).'],
                 ['Is this your?', 'Is this yours?', 'Sin nombre detrás, pronombre (§3).'],
                 ["The dog wants it's ball.", 'The dog wants its ball.', "its = posesivo · it's = it is."],
                 ['A friend of me.', 'A friend of mine.', 'Detrás de __of__: mine, yours…'],
             ]),
             CHECK("a) Laura y ___ hermano (her/his) · b) Es mío: It's ___ · c) ¿De quién es? ___ is it? · d) el perro de mis padres: my ___ dog",
                   'a) her · b) mine|c) Whose · d) parents\''))],
    ],
    resumen=dict(cab=['Sujeto', 'Posesivo', 'Pronombre'], filas=[
        ['I', '**my**', '**mine**'], ['you', '**your**', '**yours**'], ['he', '**his**', '**his**'],
        ['she', '**her**', '**hers**'], ['it', '**its**', '—'], ['we', '**our**', '**ours**'], ['they', '**their**', '**theirs**'],
    ]),
    autoeval=[
        'Elijo **his** o **her** según el poseedor.',
        'Uso **mine, yours…** cuando no hay nombre detrás.',
        "Construyo el genitivo: __my brother's car__, __my parents' house__.",
        "Distingo **its / it's** y **whose / who's**.",
        'No pongo plural a los posesivos.',
    ],
    ejercicios=[
        EJ('rellenar', 'Adjetivos posesivos', '§1', 'Completa con el posesivo del sujeto entre paréntesis.', [
            'I love ___ new trainers. (I)', 'Is this ___ jacket, Marta? (you)', 'Leo is with ___ girlfriend. (he)',
            'Rosalía and ___ band are on tour. (she)', "We can't find ___ keys. (we)", 'The cat is in ___ bed. (it)',
            'My parents sold ___ car. (they)', 'Real Madrid won ___ last match. (it)', 'Do you know ___ address? (they)',
            'Ana lives with ___ brother. (she)',
        ], ['my', 'your', 'his', 'her', 'our', 'its', 'their', 'its', 'their', 'her']),
        EJ('elegir', 'His, her, its o their', '§2', 'Rodea la opción correcta.', [
            'Pedro called [his/her] mum.', 'Lucía forgot [his/her] phone.', 'The company changed [its/their] logo.',
            'The players celebrated with [his/their] fans.', 'My grandmother and [her/his] cat.', 'Mike and [his/her] sister.',
            'The app updated [its/it\'s] design.', "[Its/It's] a great idea.",
        ], ['his', 'her', 'its', 'their', 'her', 'his', 'its', "It's"]),
        EJ('reescribir', 'Genitivo ’s', '§4', "Escríbelo en inglés con **’s** o **'**.", [
            'el móvil de Laura', 'la casa de mis abuelos', 'el coche de mi padre', 'el cumpleaños de Iker',
            'la habitación de los niños', 'el perro de mis vecinos', 'la novia de mi hermano', 'el equipo de Leo',
        ], ["Laura's phone", "my grandparents' house", "my father's car", "Iker's birthday",
            "the children's room", "my neighbours' dog", "my brother's girlfriend", "Leo's team"]),
        EJ('rellenar', 'Pronombres posesivos', '§3 · §5', 'Sustituye lo que está entre paréntesis por un pronombre posesivo.', [
            'This seat is ___ . (my seat)', 'Is this bag ___ ? (your bag)', 'The idea was ___ . (her idea)',
            "That car isn't ___ . (our car)", 'These books are ___ . (their books)', 'The black jacket is ___ . (his jacket)',
            'A friend of ___ lives in London. (my friend)', "Whose phone is this? —It's ___ . (Laura)",
        ], ['mine', 'yours', 'hers', 'ours', 'theirs', 'his', 'mine', "Laura's"]),
        EJ('reescribir', 'Corrección de errores', '§6', 'Cada frase tiene **un** error. Escríbela bien.', [
            'The car of my brother is red.', 'Ana and his boyfriend are here.', 'Is this pen your?',
            'Mys parents are on holiday.', "Who's bag is this?", "The dog is eating it's food.",
        ], ["My brother's car is red.", 'Ana and her boyfriend are here.', 'Is this pen yours?',
            'My parents are on holiday.', 'Whose bag is this?', 'The dog is eating its food.']),
        EJ('produccion', 'Producción escrita', 'todo el tema',
           'Describe a tu familia o a tu grupo de amigos en 6 frases. Usa posesivos y ’s.', [], [],
           modelo="My best friend is Nerea. Her brother plays basketball. Nerea's dog is crazy and its name is Thor.",
           lineas=6, speaking='Enseña una foto de tu móvil y explica de quién es cada cosa o persona: __This is my cousin. That\'s his car.__'),
    ],
))

# =====================================================================
# 04 · PRESENTE SIMPLE
# =====================================================================
TEMAS.append(dict(
    num='04', slug='presente-simple', titulo='Presente simple',
    sub='Hábitos y rutinas · la -s de he / she / it · do / does · frecuencia',
    contenido='play / plays · do / does · always, usually, never',
    paneles=[
        [SEC(1, 'Cuándo se usa',
             P('Expresa hábitos, rutinas, gustos, verdades generales y horarios.'),
             TABLA(['Uso', 'Ejemplo'], [
                 ['Hábito', 'I go to the gym three times a week.'],
                 ['Rutina', 'She starts work at 9.'],
                 ['Gustos', 'We love Italian food.'],
                 ['Verdad general', 'Water boils at 100 °C.'],
                 ['Horarios', 'The train leaves at 7:15.'],
             ])),
         SEC(2, 'Afirmativa: la -s de 3ª persona',
             TABLA(['Sujeto', 'Forma'], [
                 ['I / you / we / they', 'play'],
                 ['he / she / it', 'play**s**'],
             ]),
             REGLA('Con **he, she, it** el verbo añade **-s**. Es el error más frecuente en todos los niveles.'),
             EJEMPLOS([
                 ['My brother **works** in a hotel.', 'Mi hermano trabaja en un hotel.'],
                 ['She **watches** a lot of series.', 'Ve muchas series.'],
                 ['It **costs** 20 euros.', 'Cuesta 20 euros.'],
             ]))],
        [SIGUE(
             SUB('Ortografía de la -s'),
             TABLA(['Terminación', 'Regla', 'Ejemplo'], [
                 ['general', '+ s', 'work**s**, play**s**'],
                 ['-s, -sh, -ch, -x, -o', '+ es', 'watch**es**, go**es**, do**es**'],
                 ['consonante + y', 'y → ies', 'study → stud**ies**'],
                 ['have', 'irregular', '**has**'],
             ])),
         SEC(3, 'Negativa y preguntas: do / does',
             TABLA(['Sujeto', 'Negativa', 'Pregunta'], [
                 ['I / you / we / they', "**don't** play", '**Do** you play…?'],
                 ['he / she / it', "**doesn't** play", '**Does** she play…?'],
             ]),
             REGLA("Con **does / doesn't** el verbo vuelve a la forma base: ~~She doesn't plays~~ → She doesn't **play**."),
             SUB('Respuestas cortas'),
             EJEMPLOS([
                 ['Do you like sushi?', "Yes, I **do**. / No, I **don't**."],
                 ['Does he work here?', "Yes, he **does**. / No, he **doesn't**."],
             ], cab=('Pregunta', 'Respuesta')))],
        [SIGUE(
             SUB('Preguntas con wh-'),
             EJEMPLOS([
                 ['Where **do** you live?', '¿Dónde vives?'],
                 ['What time **does** the match start?', '¿A qué hora empieza el partido?'],
                 ['How often **do** you train?', '¿Cada cuánto entrenas?'],
             ])),
         SEC(4, 'Adverbios de frecuencia',
             TABLA(['Adverbio', '%', 'Ejemplo'], [
                 ['always', '100', 'I **always** have coffee.'],
                 ['usually', '80', 'She **usually** walks to work.'],
                 ['often', '60', 'We **often** play online.'],
                 ['sometimes', '40', 'They **sometimes** cook.'],
                 ['hardly ever', '10', 'He **hardly ever** calls.'],
                 ['never', '0', 'I **never** eat meat.'],
             ]),
             REGLA("Delante del verbo principal (I **always** have…), pero detrás de **to be** (I'm **always** late)."),
             SMALL('Al final de la frase: every day · once a week · twice a month · three times a year.'))],
        [SEC(5, 'Errores frecuentes',
             ERRORES([
                 ['She play tennis.', 'She plays tennis.', '3ª persona: -s (§2).'],
                 ["He don't like it.", "He doesn't like it.", "he / she / it → doesn't (§3)."],
                 ['Does she plays?', 'Does she play?', 'Tras does, forma base (§3).'],
                 ['Where you live?', 'Where do you live?', 'La pregunta necesita do (§3).'],
                 ['I always am late.', "I'm always late.", 'Con to be, el adverbio va detrás (§4).'],
                 ['My brother haves a car.', 'My brother has a car.', 'have → has (§2).'],
             ]),
             CHECK('a) She (watch) ___ series. · b) He (not like) ___ coffee. · c) ___ your sister (study) ___ ? · d) My dad (have) ___ a dog.',
                   "a) watches · b) doesn't like|c) Does… study · d) has"))],
    ],
    resumen=dict(cab=['Sujeto', 'Afirmativa', 'Negativa', 'Pregunta'], filas=[
        ['I / you / we / they', 'play', "**don't** play", '**Do** … play?'],
        ['he / she / it', 'play**s**', "**doesn't** play", '**Does** … play?'],
    ]),
    autoeval=[
        'Añado **-s / -es / -ies** con he, she, it.',
        "Uso **don't / doesn't** en negativa.",
        'Pregunto con **do / does** + sujeto + verbo base.',
        'Coloco always, usually, never antes del verbo y después de to be.',
        'Uso el presente simple para hábitos y rutinas.',
    ],
    ejercicios=[
        EJ('lista', 'Forma de 3ª persona', '§2', 'Escribe la forma para **he / she / it**.', [
            'work', 'watch', 'study', 'go', 'play', 'have', 'fix', 'do', 'fly', 'finish',
        ], ['works', 'watches', 'studies', 'goes', 'plays', 'has', 'fixes', 'does', 'flies', 'finishes'], cols=3),
        EJ('rellenar', 'Afirmativa y negativa', '§2 · §3', 'Completa con el verbo en presente simple.', [
            'My brother (work) ____ in a hotel.', 'I (not eat) ____ meat.', 'Laura (play) ____ padel on Sundays.',
            'We (not watch) ____ TV.', 'The shop (open) ____ at 10.', 'My dad (not drink) ____ coffee.',
            'They (live) ____ in Barcelona.', 'It (not work) ____ !', 'She (study) ____ Engineering.', 'You (speak) ____ very fast.',
        ], ['works', "don't eat", 'plays', "don't watch", 'opens', "doesn't drink", 'live', "doesn't work", 'studies', 'speak']),
        EJ('reescribir', 'Preguntas', '§3', 'Escribe la pregunta.', [
            'You like Bad Bunny.', 'She lives near here.', 'They train every day.',
            '(Where) you work?', '(What time) the film starts?', '(How often) he plays FIFA?',
        ], ['Do you like Bad Bunny?', 'Does she live near here?', 'Do they train every day?',
            'Where do you work?', 'What time does the film start?', 'How often does he play FIFA?']),
        EJ('reescribir', 'Adverbios de frecuencia', '§4', 'Ordena las palabras.', [
            'late / always / I / am', 'coffee / never / she / drinks', 'usually / we / online / play',
            'is / he / tired / often', 'sometimes / cook / they / at home', 'the gym / I / go to / hardly ever',
        ], ['I am always late.', 'She never drinks coffee.', 'We usually play online.', 'He is often tired.',
            'They sometimes cook at home.', 'I hardly ever go to the gym.']),
        EJ('reescribir', 'Corrección de errores', '§5', 'Cada frase tiene **un** error. Escríbela bien.', [
            'My sister work in a bank.', "He don't like football.", 'Does she speaks English?',
            'Where you live?', 'I go usually to bed late.', 'My friend haves two cats.',
        ], ['My sister works in a bank.', "He doesn't like football.", 'Does she speak English?',
            'Where do you live?', 'I usually go to bed late.', 'My friend has two cats.']),
        EJ('produccion', 'Producción escrita', 'todo el tema',
           'Describe tu rutina de un día normal y la de alguien de tu familia (8 frases). Usa al menos 3 adverbios de frecuencia.', [], [],
           modelo='I usually get up at 7 and I always have coffee. My sister never gets up before 10!',
           lineas=8, speaking='Cuenta tu rutina en voz alta. Fíjate en la **-s** cada vez que hablas de otra persona.'),
    ],
))

# =====================================================================
# 05 · PRESENTE CONTINUO
# =====================================================================
TEMAS.append(dict(
    num='05', slug='presente-continuo', titulo='Presente continuo',
    sub='am / is / are + -ing · acciones en curso · ¿simple o continuo?',
    contenido="I'm working · she isn't working · are you working?",
    paneles=[
        [SEC(1, 'Forma',
             TABLA(['Sujeto', 'Afirmativa', 'Negativa', 'Pregunta'], [
                 ['I', "'m work**ing**", "'m not working", 'Am I…?'],
                 ['he / she / it', "'s work**ing**", "isn't working", 'Is she…?'],
                 ['you / we / they', "'re work**ing**", "aren't working", 'Are you…?'],
             ]),
             REGLA('**to be** + verbo en **-ing**. Sin to be no hay presente continuo: ~~I working.~~'),
             SUB('Ortografía de -ing'),
             TABLA(['Caso', 'Regla', 'Ejemplo'], [
                 ['general', '+ ing', 'play → play**ing**'],
                 ['-e final', 'se quita la e', 'write → writ**ing**'],
                 ['vocal + consonante (tónica)', 'se dobla', 'run → run**ning**'],
                 ['-ie', 'ie → y', 'lie → l**ying**'],
             ]))],
        [SEC(2, 'Usos',
             TABLA(['Uso', 'Ejemplo'], [
                 ['Ahora mismo', "I'm **watching** the match right now."],
                 ['Situación temporal', "She's **studying** a lot this week."],
                 ['Cambios en curso', 'Prices are **going up**.'],
                 ['Planes cercanos', "We're **meeting** at 8 tonight. (Tema 08)"],
             ]),
             SUB('Expresiones típicas'),
             P('now · right now · at the moment · today · this week · __Look!__ · __Listen!__'),
             EJEMPLOS([
                 ["Look! It's **snowing**.", '¡Mira! Está nevando.'],
                 ['Shh! The baby is **sleeping**.', '¡Chis! El bebé está durmiendo.'],
                 ['What are you **doing**?', '¿Qué estás haciendo?'],
             ]),
             NOTA("El español usa a veces el presente simple para algo que está pasando: __¿Qué haces?__ En inglés, si es ahora, va en continuo: **What are you doing?**"))],
        [SEC(3, '¿Simple o continuo?',
             TABLA(['Presente simple', 'Presente continuo'], [
                 ['Hábitos y rutinas', 'Acción en este momento'],
                 ['I **play** padel on Sundays.', "I'm **playing** padel now."],
                 ['She **works** in a bank.', "She's **working** from home this week."],
                 ['always, usually, every day', 'now, at the moment, this week'],
             ], rowh=False),
             REGLA('Los __verbos de estado__ casi nunca van en continuo: **like, love, want, need, know, understand, believe**. ~~I\'m knowing~~ → **I know**.'),
             EJEMPLOS([
                 ['I **want** a coffee.', 'Quiero un café. (no ~~I\'m wanting~~)'],
                 ['Do you **understand**?', '¿Lo entiendes? (no ~~Are you understanding~~)'],
             ]),
             SUB('Verbos de estado frecuentes'),
             TABLA(['Tipo', 'Verbos'], [
                 ['gustos', 'like, love, hate, want, need, prefer'],
                 ['mente', 'know, understand, believe, remember, mean'],
                 ['otros', 'be, own, cost, belong, seem'],
             ]))],
        [SEC(4, 'Errores frecuentes',
             ERRORES([
                 ['I working now.', "I'm working now.", 'Falta to be (§1).'],
                 ["She's studing.", "She's studying.", 'study + ing: se mantiene la y.'],
                 ["I'm knowing the answer.", 'I know the answer.', 'know es un verbo de estado (§3).'],
                 ['What do you do now?', 'What are you doing now?', 'Acción en curso: continuo (§2).'],
                 ["I'm going to the gym every day.", 'I go to the gym every day.', 'Hábito: presente simple (§3).'],
                 ['Are you liking the film?', 'Do you like the film?', 'like es un verbo de estado (§3).'],
             ]),
             CHECK("a) Look! It (rain) ___ . · b) I (not like) ___ horror films. · c) She (work) ___ from home today. · d) We usually (have) ___ lunch at 2.",
                   "a) 's raining · b) don't like|c) 's working · d) have"))],
    ],
    resumen=dict(cab=['Situación', 'Tiempo', 'Ejemplo'], filas=[
        ['Hábito, rutina', 'simple', 'I play padel on Sundays.'],
        ['Acción ahora', 'continuo', "I'm playing now."],
        ['Algo temporal', 'continuo', "She's living with friends."],
        ['Verbos de estado', 'simple', 'I know · I want · I like'],
    ]),
    autoeval=[
        'Formo el continuo con **am / is / are + -ing**.',
        'Escribo bien el -ing: __writing, running, studying__.',
        'Uso el continuo para lo que está pasando ahora.',
        'Uso el simple para hábitos y rutinas.',
        'No pongo en continuo **know, want, like, need**.',
    ],
    ejercicios=[
        EJ('lista', 'Forma -ing', '§1', 'Escribe la forma en **-ing**.', [
            'play', 'write', 'run', 'study', 'make', 'swim', 'watch', 'lie', 'get', 'dance',
        ], ['playing', 'writing', 'running', 'studying', 'making', 'swimming', 'watching', 'lying', 'getting', 'dancing'], cols=3),
        EJ('rellenar', 'Presente continuo', '§1', 'Completa con el verbo en presente continuo.', [
            'I (watch) ____ the match.', 'She (not work) ____ today.', 'They (play) ____ online.',
            '___ you (listen) ____ to me?', 'It (rain) ____ .', 'We (not sleep) ____ .',
            'My phone (die) ____ !', 'What ___ he (do) ____ ?', 'Prices (go up) ____ .', 'I (not use) ____ my laptop now.',
        ], ["'m watching", "isn't working", 'are playing', 'Are … listening', "'s raining", "aren't sleeping",
            'is dying', 'is … doing', 'are going up', "'m not using"]),
        EJ('elegir', '¿Simple o continuo?', '§3', 'Rodea la forma correcta.', [
            "I [play/'m playing] tennis every Saturday.", 'Shh! The baby [sleeps/is sleeping].',
            'She [works/is working] in a bank.', 'Look! Your bus [comes/is coming].',
            "I [don't understand/'m not understanding] this.", 'We [have/are having] dinner right now.',
            'He usually [walks/is walking] to work.', "This week I [study/'m studying] a lot.",
            'Do you [want/wanting] a coffee?', 'Water [boils/is boiling] at 100 °C.',
        ], ['play', 'is sleeping', 'works', 'is coming', "don't understand", 'are having', 'walks', "'m studying", 'want', 'boils']),
        EJ('dialogo', 'Diálogo: una llamada', '§2 · §3', 'Completa con el verbo entre paréntesis en simple o continuo.', [
            ('Leo', 'Hi! What ___ you doing?'),
            ('Iker', 'I ___ (watch) the Champions final.'),
            ('Leo', 'Really? Who ___ (win)?'),
            ('Iker', 'Real Madrid. They ___ (play) really well tonight.'),
            ('Leo', "I ___ (not watch) it, I'm at work."),
            ('Iker', 'You always ___ (work) on Wednesday nights!'),
        ], ['are', "'m watching", "'s winning / is winning", 'are playing', "'m not watching", 'work']),
        EJ('reescribir', 'Corrección de errores', '§4', 'Cada frase tiene **un** error. Escríbela bien.', [
            'I working from home today.', 'She is studing for an exam.', "I'm needing help.",
            'What do you do right now?', 'He plaies football every day.', 'They are knowing the answer.',
        ], ["I'm working from home today.", 'She is studying for an exam.', 'I need help.',
            'What are you doing right now?', 'He plays football every day.', 'They know the answer.']),
        EJ('produccion', 'Producción escrita', 'todo el tema',
           'Escribe qué están haciendo ahora 4 personas que conoces y qué hacen normalmente (8 frases).', [], [],
           modelo='Right now my brother is playing FIFA. He usually plays every evening after work.',
           lineas=8, speaking='Describe en voz alta lo que ves desde tu ventana o en una foto: __A man is walking his dog…__'),
    ],
))

# =====================================================================
# 06 · THERE IS / THERE ARE, ARTÍCULOS Y CANTIDADES
# =====================================================================
TEMAS.append(dict(
    num='06', slug='there-is-articulos-y-cantidades', titulo='There is, artículos y cantidades',
    sub='there is / there are · a, an, the · some, any, much, many',
    contenido='there is / are · a, an, the · some, any · much, many, a lot of',
    paneles=[
        [SEC(1, 'There is / there are: hay',
             TABLA(['', 'Singular', 'Plural'], [
                 ['+', "There's a problem.", 'There are two problems.'],
                 ['−', "There isn't a bus.", "There aren't any buses."],
                 ['?', 'Is there a bank?', 'Are there any shops?'],
             ]),
             REGLA("__Hay__ = **there is / there are**. ~~It has a bank here.~~ → **There's** a bank here."),
             SMALL('Pasado: **There was** a party. · **There were** 100 people.')),
         SEC(2, 'A, an y the',
             TABLA(['Artículo', 'Cuándo', 'Ejemplo'], [
                 ['a', 'delante de sonido consonante', 'a car, a university'],
                 ['an', 'delante de sonido vocal', 'an apple, an hour'],
                 ['the', 'algo concreto o ya mencionado', 'the car I bought'],
             ]),
             ATENCION("Con profesiones se usa **a / an**: She's **a** doctor. ~~She's doctor.~~"))],
        [SEC(3, 'Sin artículo',
             TABLA(['Uso', 'Ejemplo'], [
                 ['Generalizar en plural', 'I love dogs. (no ~~the dogs~~)'],
                 ['Incontables en general', 'Music is important.'],
                 ['Comidas y deportes', 'We have lunch at 2. · I play football.'],
                 ['Lugares habituales', 'go to work / to bed / home'],
             ]),
             NOTA('El español usa artículo para generalizar (__me encantan los perros__). El inglés no.')),
         SEC(4, 'Contables e incontables',
             TABLA(['Contables', 'Incontables'], [
                 ['a phone, two phones', 'water, money, music'],
                 ['llevan a / an y plural', 'sin a / an, sin plural'],
                 ['How **many**?', 'How **much**?'],
             ], rowh=False),
             SMALL('Incontables que sorprenden: __advice, information, news, furniture, homework, bread__.'))],
        [SEC(5, 'Some / any',
             TABLA(['', 'Contable plural', 'Incontable'], [
                 ['+', '**some** eggs', '**some** milk'],
                 ['−', 'not **any** eggs', 'not **any** milk'],
                 ['?', '**any** eggs?', '**any** milk?'],
             ]),
             REGLA('En ofrecimientos y peticiones se usa **some** en pregunta: __Would you like some coffee?__ · __Can I have some water?__'),
             SUB('Compuestos'),
             TABLA(['', 'cosa', 'persona', 'lugar'], [
                 ['some-', 'something', 'somebody', 'somewhere'],
                 ['any-', 'anything', 'anybody', 'anywhere'],
                 ['no-', 'nothing', 'nobody', 'nowhere'],
             ]),
             SMALL("Siguen la regla de some / any: __Is there **anything** to eat?__ · __I didn't see **anybody**.__")),
         SEC(6, 'Much, many, a lot of',
             TABLA(['Palabra', 'Con', 'Ejemplo'], [
                 ['many', 'contables', 'How **many** followers?'],
                 ['much', 'incontables', "I don't have **much** time."],
                 ['a lot of', 'ambos', '**a lot of** friends · **a lot of** work'],
             ]),
             NOTA('En afirmativa suena más natural __a lot of__: I have **a lot of** work (mejor que ~~much work~~).'))],
        [SEC(7, 'Errores frecuentes',
             ERRORES([
                 ['It has a supermarket near here.', "There's a supermarket near here.", 'Hay = there is (§1).'],
                 ['There is two cars.', 'There are two cars.', 'Plural: there are (§1).'],
                 ["She's engineer.", "She's an engineer.", 'Profesiones con a / an (§2).'],
                 ['I love the music.', 'I love music.', 'Para generalizar, sin artículo (§3).'],
                 ['an university', 'a university', 'Se pronuncia /ju/: sonido consonante (§2).'],
                 ['How much people?', 'How many people?', 'people es contable (§6).'],
             ]),
             CHECK("a) ___ a lot of traffic today. (There's / It has) · b) She's ___ architect. · c) I don't have ___ money. (some/any) · d) How ___ apps do you have?",
                   "a) There's · b) an|c) any · d) many"))],
    ],
    resumen=dict(cab=['', 'Contable', 'Incontable'], filas=[
        ['hay', 'there is a · there are', 'there is (some)'],
        ['artículo', 'a / an · the', '— · the'],
        ['afirmativa', 'some · a lot of', 'some · a lot of'],
        ['neg. / preg.', 'any · many', 'any · much'],
        ['cantidad', 'How many?', 'How much?'],
    ]),
    autoeval=[
        'Digo __hay__ con **there is / there are**.',
        'Elijo **a** o **an** por el sonido.',
        'No pongo **the** al generalizar: __I love dogs__.',
        'Uso **some** en afirmativa y **any** en negativa y preguntas.',
        'Uso **many** con contables y **much** con incontables.',
    ],
    ejercicios=[
        EJ('rellenar', 'There is / there are', '§1', 'Completa con la forma correcta de **there is / there are** (o there was).', [
            '____ a new café in my street.', '____ two bathrooms in the flat.', '____ any milk in the fridge?',
            '____ many people here?', '____ a problem with the Wi-Fi.', '____ any good restaurants near here?',
            '____ (not) any tickets left.', '____ a lot of traffic yesterday.',
        ], ["There's / There is", 'There are', 'Is there', 'Are there', "There's / There is", 'Are there', "There aren't", 'There was']),
        EJ('elegir', 'A, an, the o sin artículo (–)', '§2 · §3', 'Rodea la opción correcta.', [
            "She's [a/an] engineer.", 'I need [a/an] umbrella.', "It's [a/an] university in Madrid.",
            'Can you close [a/the] door, please?', 'I love [the/–] dogs.', 'We have [the/–] dinner at 9.',
            '[The/–] music is my life.', '[The/–] film we saw yesterday was great.', "He's [a/–] doctor.", 'Wait [a/an] hour.',
        ], ['an', 'an', 'a', 'the', '–', '–', '–', 'The', 'a', 'an']),
        EJ('rellenar', 'Some / any', '§5', 'Completa con **some** o **any**.', [
            'I have ___ friends in London.', 'Are there ___ eggs?', "We don't have ___ bread.",
            'Would you like ___ coffee?', "There aren't ___ seats.", 'I need ___ help.',
            'Do you have ___ questions?', 'Can I have ___ water, please?',
        ], ['some', 'any', 'any', 'some', 'any', 'some', 'any', 'some']),
        EJ('elegir', 'Much, many, a lot of', '§6', 'Rodea la opción correcta.', [
            'How [much/many] money do you have?', 'How [much/many] followers does she have?',
            "There aren't [much/many] people here.", "I don't have [much/many] time.",
            'She has [a lot of/much] friends.', 'How [much/many] is it?', "We didn't eat [much/many].", 'Are there [much/many] apps?',
        ], ['much', 'many', 'many', 'much', 'a lot of', 'much', 'much', 'many']),
        EJ('reescribir', 'Corrección de errores', '§7', 'Cada frase tiene **un** error. Escríbela bien.', [
            'It has a gym in my building.', 'There is three bedrooms.', 'My sister is nurse.',
            "I don't have some money.", 'How much people were there?', 'Can you give me an information?',
        ], ["There's a gym in my building.", 'There are three bedrooms.', 'My sister is a nurse.',
            "I don't have any money.", 'How many people were there?', 'Can you give me some information?']),
        EJ('produccion', 'Producción escrita', 'todo el tema',
           'Describe tu barrio o tu casa (6–8 frases) con there is / are, some / any y a lot of.', [], [],
           modelo="There's a big park near my flat, but there aren't any cinemas. There are a lot of bars!",
           lineas=7, speaking='Describe tu habitación en voz alta sin mirar: __There\'s a desk, there are some books…__'),
    ],
))

# =====================================================================
# 07 · PASADO SIMPLE
# =====================================================================
TEMAS.append(dict(
    num='07', slug='pasado-simple', titulo='Pasado simple',
    sub='Verbos regulares (-ed) e irregulares · did / didn\'t',
    contenido="played · went · didn't go · did you go?",
    paneles=[
        [SEC(1, 'Afirmativa: verbos regulares',
             TABLA(['Caso', 'Regla', 'Ejemplo'], [
                 ['general', '+ ed', 'play → play**ed**'],
                 ['-e final', '+ d', 'live → live**d**'],
                 ['consonante + y', 'y → ied', 'study → stud**ied**'],
                 ['vocal + consonante', 'se dobla', 'stop → stop**ped**'],
             ]),
             REGLA('La forma es igual para todas las personas: I play**ed**, she play**ed**, they play**ed**.'),
             SUB('Pronunciación de -ed'),
             TABLA(['Sonido', 'Ejemplos'], [
                 ['/t/', 'worked, watched, stopped'],
                 ['/d/', 'played, lived, called'],
                 ['/ɪd/', 'wanted, needed (tras t o d)'],
             ]),
             SMALL('Expresiones: yesterday · last night / week / year · two days **ago** · in 2019.'),
             EJEMPLOS([
                 ["We **watched** the final at Leo's.", 'Vimos la final en casa de Leo.'],
                 ['She **studied** in Dublin last year.', 'Estudió en Dublín el año pasado.'],
                 ['The match **started** two hours **ago**.', 'El partido empezó hace dos horas.'],
             ]))],
        [SEC(2, 'Verbos irregulares frecuentes',
             P('No siguen la regla del -ed: hay que memorizarlos. Aprende cinco al día.'),
             TABLA(['Verbo', 'Pasado', 'Español'], [
                 ['be', '**was / were**', 'ser, estar'], ['go', '**went**', 'ir'], ['have', '**had**', 'tener'],
                 ['do', '**did**', 'hacer'], ['make', '**made**', 'hacer, fabricar'], ['get', '**got**', 'conseguir, llegar'],
                 ['see', '**saw**', 'ver'], ['come', '**came**', 'venir'], ['buy', '**bought**', 'comprar'],
                 ['take', '**took**', 'coger, llevar'], ['eat', '**ate**', 'comer'], ['say', '**said**', 'decir'],
                 ['think', '**thought**', 'pensar'], ['leave', '**left**', 'irse, dejar'], ['give', '**gave**', 'dar'],
                 ['find', '**found**', 'encontrar'], ['know', '**knew**', 'saber, conocer'], ['meet', '**met**', 'quedar, conocer'],
                 ['write', '**wrote**', 'escribir'], ['drink', '**drank**', 'beber'], ['sleep', '**slept**', 'dormir'],
             ], es=(2,)))],
        [SEC(3, 'Negativa y preguntas con did',
             TABLA(['', 'Forma', 'Ejemplo'], [
                 ['−', "didn't + base", "I **didn't go**."],
                 ['?', 'Did + sujeto + base', '**Did** you **see** it?'],
                 ['corta', 'Yes, I did.', "No, I **didn't**."],
                 ['wh-', 'Wh- + did + sujeto + base', 'Where **did** you **go**?'],
             ]),
             REGLA("Después de **did / didn't**, el verbo vuelve a la forma base: ~~I didn't went~~ → I didn't **go**."),
             ATENCION('**to be** no usa did: __Were you tired?__ (no ~~Did you be~~).', 'Atención'),
             EJEMPLOS([
                 ['What **did** you **do** last weekend?', '¿Qué hiciste el finde?'],
                 ["We **didn't win** the match.", 'No ganamos el partido.'],
                 ['**Did** she **call** you?', '¿Te llamó?'],
             ]))],
        [SEC(4, 'Errores frecuentes',
             ERRORES([
                 ["I didn't went.", "I didn't go.", 'Tras didn\'t, forma base (§3).'],
                 ['Did you saw the match?', 'Did you see the match?', 'Tras did, forma base (§3).'],
                 ['Yesterday I go to the cinema.', 'Yesterday I went to the cinema.', 'Pasado de go: went (§2).'],
                 ['She studyed a lot.', 'She studied a lot.', 'y → ied (§1).'],
                 ['I buyed a phone.', 'I bought a phone.', 'buy es irregular (§2).'],
                 ['two years before', 'two years ago', '__hace__ dos años = two years **ago**.'],
             ]),
             CHECK("a) I (see) ___ the film. · b) She (not come) ___ . · c) ___ you (buy) ___ it? · d) We (stop) ___ at 10.",
                   "a) saw · b) didn't come|c) Did… buy · d) stopped"))],
    ],
    resumen=dict(cab=['', 'Afirmativa', 'Negativa', 'Pregunta'], filas=[
        ['regular', 'play**ed**', "didn't play", 'Did you play?'],
        ['irregular', '**went**', "didn't go", 'Did you go?'],
        ['to be', '**was / were**', "wasn't / weren't", 'Were you…?'],
    ]),
    autoeval=[
        'Escribo bien el -ed: __lived, studied, stopped__.',
        'Me sé los 15 irregulares de la tabla.',
        "Uso **didn't** + forma base en negativa.",
        'Pregunto con **did** + sujeto + forma base.',
        'Digo __hace__ con **ago**: __two years ago__.',
    ],
    ejercicios=[
        EJ('lista', 'Pasado de verbos regulares', '§1', 'Escribe el pasado.', [
            'work', 'study', 'stop', 'live', 'play', 'watch', 'try', 'plan', 'love', 'need',
        ], ['worked', 'studied', 'stopped', 'lived', 'played', 'watched', 'tried', 'planned', 'loved', 'needed'], cols=3),
        EJ('lista', 'Pasado de verbos irregulares', '§2', 'Escribe el pasado.', [
            'go', 'have', 'buy', 'see', 'eat', 'take', 'make', 'get', 'come', 'think', 'leave', 'give',
        ], ['went', 'had', 'bought', 'saw', 'ate', 'took', 'made', 'got', 'came', 'thought', 'left', 'gave'], cols=3),
        EJ('rellenar', 'Afirmativa, negativa y pregunta', '§1–§3', 'Completa con el verbo en pasado simple.', [
            'Yesterday I (watch) ____ the new Marvel film.', 'We (go) ____ to Lisbon last summer.',
            'She (not like) ____ the ending.', '___ you (see) ____ the match?', 'They (win) ____ 3–0.',
            'I (not have) ____ time.', 'My phone (stop) ____ working.', 'Where ___ you (buy) ____ that jacket?',
            'He (study) ____ in Dublin.', 'We (not go) ____ out last night.',
        ], ['watched', 'went', "didn't like", 'Did … see', 'won', "didn't have", 'stopped', 'did … buy', 'studied', "didn't go"]),
        EJ('reescribir', 'Preguntas con did', '§3', 'Escribe la pregunta.', [
            'you / go out / last night', 'she / call / you', 'what / you / do / yesterday',
            'where / they / go / on holiday', 'who / you / see / at the party', 'what time / the film / finish',
        ], ['Did you go out last night?', 'Did she call you?', 'What did you do yesterday?',
            'Where did they go on holiday?', 'Who did you see at the party?', 'What time did the film finish?']),
        EJ('lectura', 'Reading: un fin de semana en Lisboa', 'todo el tema', 'Lee el texto y responde.', [], [
            'False: they took a flight.', 'True', 'False: it rained.', "False: they didn't buy many.",
            'Pastéis de nata.', 'They visited a museum.'],
           texto=('My weekend in Lisbon',
                  'Last weekend I **went** to Lisbon with my friend Carla. We **took** a cheap flight on Friday night and **arrived** at midnight. '
                  'On Saturday we **walked** around the old town and **ate** pastéis de nata. In the evening we **watched** the sunset from a viewpoint. '
                  'It **was** beautiful! On Sunday it **rained**, so we **visited** a museum. We **didn\'t buy** many souvenirs because we **didn\'t have** much money. '
                  'I **loved** the trip and I want to go back.'),
           tf=['They travelled by train.', 'They arrived on Friday night.', 'The weather was good on Sunday.', 'They bought a lot of souvenirs.'],
           preguntas=['What did they eat on Saturday?', 'What did they do on Sunday?']),
        EJ('reescribir', 'Corrección de errores', '§4', 'Cada frase tiene **un** error. Escríbela bien.', [
            "I didn't saw him.", 'Did you went out?', 'She buyed a car.',
            'We studyed all night.', 'Where you were yesterday?', 'I met her two years before.',
        ], ["I didn't see him.", 'Did you go out?', 'She bought a car.', 'We studied all night.',
            'Where were you yesterday?', 'I met her two years ago.']),
        EJ('produccion', 'Producción escrita', 'todo el tema',
           'Cuenta tu último fin de semana o tu último viaje (8 frases) con al menos 5 verbos irregulares.', [], [],
           modelo='Last Saturday I went to a concert with my cousins. We got there early and had dinner near the stadium.',
           lineas=8, speaking='Cuenta en voz alta qué hiciste ayer, de la mañana a la noche, sin parar.'),
    ],
))

# =====================================================================
# 08 · EL FUTURO: GOING TO Y WILL
# =====================================================================
TEMAS.append(dict(
    num='08', slug='futuro-going-to-y-will', titulo='Futuro: going to y will',
    sub='Planes con going to · decisiones y predicciones con will · citas con presente continuo',
    contenido="I'm going to… · I'll… · I'm meeting…",
    paneles=[
        [SEC(1, 'Going to: planes e intenciones',
             TABLA(['Sujeto', 'Afirmativa', 'Negativa'], [
                 ['I', "'m **going to** study", "'m not going to study"],
                 ['he / she / it', "'s **going to** study", "isn't going to study"],
                 ['you / we / they', "'re **going to** study", "aren't going to study"],
             ]),
             SMALL('Pregunta: **Are** you **going to** study? · **Is** she **going to** come?'),
             REGLA('**be going to** + verbo base = plan __decidido antes__ de hablar.'),
             EJEMPLOS([
                 ["I'm **going to** start the gym in January.", 'Voy a empezar el gimnasio en enero.'],
                 ["We're **going to** watch the final at Leo's.", 'Vamos a ver la final en casa de Leo.'],
             ]),
             SUB('Predicción con pruebas'),
             EJEMPLOS([["Look at those clouds! It's **going to** rain.", '¡Mira esas nubes! Va a llover.']]))],
        [SEC(2, 'Will: decisiones, promesas y predicciones',
             TABLA(['Uso', 'Ejemplo'], [
                 ['Decisión en el momento', "I**'ll** have the pizza, please."],
                 ['Ofrecimiento', "I**'ll** help you with that."],
                 ['Promesa', "I**'ll** call you tonight."],
                 ['Predicción (opinión)', 'I think Spain **will** win.'],
             ]),
             TABLA(['Afirmativa', 'Negativa', 'Pregunta'], [
                 ["I**'ll** go", "I **won't** go", '**Will** you go?'],
             ], rowh=False),
             EJEMPLOS([
                 ["I**'ll** text you when I arrive.", 'Te escribo cuando llegue.'],
                 ["It **won't** take long.", 'No tardará mucho.'],
                 ['**Will** you be at home tonight?', '¿Estarás en casa esta noche?'],
                 ["Don't worry, I**'ll** pay.", 'Tranquilo, pago yo.'],
             ]),
             NOTA("**won't** = will not: __I won't tell anyone__. Con think, probably, maybe se suele usar will: __I'll probably stay at home__."))],
        [SEC(3, '¿Going to, will o presente continuo?',
             TABLA(['Situación', 'Forma', 'Ejemplo'], [
                 ['Plan decidido', 'going to', "I'm going to buy a laptop."],
                 ['Decisión ahora', 'will', "—It's broken. —I'll fix it."],
                 ['Cita con hora y lugar', 'pres. continuo', "I'm meeting Ana at 6."],
                 ['Predicción con pruebas', 'going to', "You're going to fall!"],
                 ['Predicción, opinión', 'will', "I think it'll be great."],
             ]),
             SMALL('Expresiones: tomorrow · tonight · next week · in 2030 · soon.'),
             SUB('Preguntas y respuestas cortas'),
             EJEMPLOS([
                 ['**Are** you **going to** come?', "Yes, I **am**. / No, I'm **not**."],
                 ['**Will** you help me?', "Yes, I **will**. / No, I **won't**."],
                 ['What **are** you **going to** do?', '¿Qué vas a hacer?'],
             ], cab=('Pregunta', 'Respuesta')))],
        [SEC(4, 'Errores frecuentes',
             ERRORES([
                 ['I will to go.', "I'll go.", 'will + base, sin to (§2).'],
                 ["I'm going study.", "I'm going to study.", 'Falta to (§1).'],
                 ['Will you to come?', 'Will you come?', 'will + base (§2).'],
                 ['She will goes.', 'She will go.', 'Tras will, forma base.'],
                 ["—I'm cold. —I close the window.", "I'll close the window.", 'Decisión del momento: will (§2).'],
                 ["I'm going to going.", "I'm going to go.", 'going to + forma base (§1).'],
                 ['It will rain?', 'Will it rain?', 'Pregunta: will delante del sujeto (§2).'],
             ]),
             CHECK("a) Look at the sky! It ___ rain. · b) —I'm thirsty. —I ___ get you some water. · c) We ___ (meet) Ana at 7. · d) I think Barça ___ win.",
                   "a) 's going to · b) 'll|c) 're meeting · d) will"))],
    ],
    resumen=dict(cab=['Forma', 'Uso', 'Ejemplo'], filas=[
        ['going to', 'plan · predicción con pruebas', "I'm going to study."],
        ['will', 'decisión ahora · promesa · opinión', "I'll help you."],
        ['pres. continuo', 'cita organizada', "I'm meeting Ana at 6."],
    ]),
    autoeval=[
        'Uso **going to** para planes ya decididos.',
        'Uso **will** para decisiones del momento, ofrecimientos y promesas.',
        'Uso el presente continuo para citas con hora y lugar.',
        "Pongo la forma base después de **will / won't**, sin to.",
        "Sé decir __no lo haré__: **I won't do it**.",
    ],
    ejercicios=[
        EJ('rellenar', 'Going to', '§1', 'Completa con la forma de **going to**.', [
            'I (start) ____ a new job in May.', 'She (not buy) ____ that phone.', "We (watch) ____ the final at Leo's.",
            '___ you (study) ____ tonight?', 'They (move) ____ to London.', 'It (rain) ____ . Look at the clouds!',
            "I (not eat) ____ junk food this week.", 'What ___ you (do) ____ this weekend?',
        ], ["'m going to start", "isn't going to buy", "'re going to watch", 'Are … going to study',
            "'re going to move", "'s going to rain", "'m not going to eat", 'are … going to do']),
        EJ('rellenar', "Will / won't", '§2', "Completa con **'ll**, **will** o **won't**.", [
            "—It's hot in here. —I ___ open the window.", "Don't worry, I ___ tell anyone.",
            'I think Spain ___ win the World Cup.', '___ you help me with this?',
            "She ___ be late. She's always on time.", "—The phone's ringing. —I ___ get it!",
            'I promise I ___ call you tonight.', 'Maybe it ___ be sunny tomorrow.',
        ], ["'ll", "won't", 'will', 'Will', "won't", "'ll", "'ll", 'will']),
        EJ('elegir', '¿Going to, will o presente continuo?', '§3', 'Rodea la opción correcta.', [
            "—There's no milk. —OK, I ['ll buy/'m going to buy] some now.", "I ['m meeting/will meet] the dentist at 5 tomorrow.",
            "We ['re going to/will] travel to Japan next summer. We booked it!", "Careful! You ['re going to/will] drop it!",
            'I think AI [will/is going] change everything.', "—Pizza or pasta? —I ['ll have/'m having] pasta.",
            'My sister [is getting/will get] married in June.', "I promise I [won't/am not going] forget.",
        ], ["'ll buy", "'m meeting", "'re going to", "'re going to", 'will', "'ll have", 'is getting', "won't"]),
        EJ('dialogo', 'Diálogo: planes del fin de semana', '§1–§3', 'Completa con la forma de futuro adecuada.', [
            ('Nerea', 'What ___ you going to do this weekend?'),
            ('Dani', "I'm ___ (visit) my grandparents on Saturday."),
            ('Nerea', 'Nice! And on Sunday?'),
            ('Dani', "I don't know. Maybe I ___ (stay) at home."),
            ('Nerea', 'We ___ (play) padel at 11. Do you want to come?'),
            ('Dani', 'Sounds good! I ___ (bring) the balls.'),
            ('Nerea', 'Great. I ___ (send) you the location.'),
        ], ['are', 'going to visit', "'ll stay / will stay", "'re playing / are playing", "'ll bring", "'ll send"]),
        EJ('reescribir', 'Corrección de errores', '§4', 'Cada frase tiene **un** error. Escríbela bien.', [
            'I will to call you.', "We're going travel to Rome.", 'Will you to come to the party?',
            'She will goes to the gym.', "—I'm cold. —I close the window.", 'Tomorrow I go to meet Ana at 6.',
        ], ["I'll call you.", "We're going to travel to Rome.", 'Will you come to the party?',
            'She will go to the gym.', "I'll close the window.", "Tomorrow I'm meeting Ana at 6."]),
        EJ('produccion', 'Producción escrita', 'todo el tema',
           'Escribe tus planes para el próximo mes (going to), dos promesas (will) y una predicción sobre el futuro.', [], [],
           modelo="Next month I'm going to start a new course. I'll call my grandma more often. I think English will be easier soon!",
           lineas=7, speaking='Cuenta tus planes para el próximo verano en un minuto.'),
    ],
))

# =====================================================================
# 09 · COMPARATIVOS Y SUPERLATIVOS
# =====================================================================
TEMAS.append(dict(
    num='09', slug='comparativos-y-superlativos', titulo='Comparativos y superlativos',
    sub='-er / more · the -est / the most · irregulares · as … as',
    contenido='bigger than · the biggest · more / the most · as … as',
    paneles=[
        [SEC(1, 'Comparativo',
             TABLA(['Adjetivo', 'Regla', 'Ejemplo'], [
                 ['corto (1 sílaba)', '+ er', 'cheap → cheap**er**'],
                 ['acaba en -e', '+ r', 'nice → nice**r**'],
                 ['vocal + consonante', 'se dobla', 'big → big**ger**'],
                 ['acaba en -y', 'y → ier', 'easy → eas**ier**'],
                 ['largo (2+ sílabas)', 'more + adj.', '**more** expensive'],
             ]),
             REGLA('Comparativo + **than**: Madrid is bigg**er than** Seville. ~~more big~~ · ~~bigger that~~'),
             SMALL('Adjetivos de dos sílabas: los acabados en -y siguen la regla corta (happy → happ**ier**, busy → bus**ier**); el resto usa **more** (more modern, more boring).'),
             EJEMPLOS([
                 ['Messi is short**er than** Ronaldo.', 'Messi es más bajo que Ronaldo.'],
                 ['This phone is **more expensive than** mine.', 'Este móvil es más caro que el mío.'],
                 ['Living here is **cheaper than** in London.', 'Vivir aquí es más barato que en Londres.'],
             ]))],
        [SEC(2, 'Superlativo',
             TABLA(['Adjetivo', 'Regla', 'Ejemplo'], [
                 ['corto', 'the + -est', '**the** cheap**est**'],
                 ['acaba en -y', 'the + -iest', '**the** eas**iest**'],
                 ['largo', 'the most + adj.', '**the most** expensive'],
             ]),
             REGLA('Superlativo con **the**, y __in__ + lugar o grupo: __the best player **in** the world__.'),
             EJEMPLOS([
                 ["It's **the biggest** city in Spain.", 'Es la ciudad más grande de España.'],
                 ["She's **the most famous** singer in the country.", 'Es la cantante más famosa del país.'],
                 ['It was **the worst** day of my life.', 'Fue el peor día de mi vida.'],
             ]),
             SMALL('Con periodos de tiempo se usa __of__: the best day **of** the year.'),
             NOTA("Muy frecuente: superlativo + __I've ever__ … — It's **the best** film **I've ever seen**. (Lo verás en B1.)"))],
        [SEC(3, 'Irregulares',
             TABLA(['Adjetivo', 'Comparativo', 'Superlativo'], [
                 ['good', '**better**', '**the best**'],
                 ['bad', '**worse**', '**the worst**'],
                 ['far', '**further**', '**the furthest**'],
                 ['much / many', '**more**', '**the most**'],
                 ['little', '**less**', '**the least**'],
             ])),
         SEC(4, 'Igualdad: as … as',
             EJEMPLOS([
                 ['Ana is **as** tall **as** her brother.', 'Ana es tan alta como su hermano.'],
                 ["It isn't **as** cheap **as** I thought.", 'No es tan barato como pensaba.'],
             ]),
             SUB('Menos que, igual y distinto'),
             EJEMPLOS([
                 ['This phone is **less** expensive **than** that one.', 'Este móvil es menos caro que ese.'],
                 ['My phone is **the same as** yours.', 'Mi móvil es igual que el tuyo.'],
                 ['London is very **different from** Madrid.', 'Londres es muy distinto de Madrid.'],
             ]),
             NOTA('Para intensificar: **much / a lot** + comparativo. __It\'s much better.__ ~~very better~~'))],
        [SEC(5, 'Errores frecuentes',
             ERRORES([
                 ['more big', 'bigger', 'Adjetivo corto: -er (§1).'],
                 ['more good / gooder', 'better', 'Irregular (§3).'],
                 ["She's taller that me.", "She's taller than me.", 'Comparativo + than (§1).'],
                 ['the most cheap', 'the cheapest', 'Adjetivo corto: the -est (§2).'],
                 ['the best player of the world', 'the best player in the world', 'Lugar o grupo: in (§2).'],
                 ['very better', 'much better', 'Intensificador: much (§4).'],
             ]),
             CHECK('a) My flat is (small) ___ than yours. · b) It\'s (expensive) ___ restaurant in town. · c) Today is (bad) ___ than yesterday. · d) She\'s as (tall) ___ as me.',
                   'a) smaller · b) the most expensive|c) worse · d) tall'))],
    ],
    resumen=dict(cab=['Tipo', 'Comparativo', 'Superlativo'], filas=[
        ['corto', 'cheaper than', 'the cheapest'],
        ['-y', 'easier than', 'the easiest'],
        ['largo', 'more expensive than', 'the most expensive'],
        ['good / bad', 'better / worse', 'the best / the worst'],
        ['igualdad', 'as … as', '—'],
    ]),
    autoeval=[
        'Formo comparativos con **-er** o **more**, según el adjetivo.',
        'Uso **than** después del comparativo.',
        'Formo superlativos con **the -est** o **the most**.',
        'Me sé **better, worse, the best, the worst**.',
        'Comparo igualdad con **as … as**.',
    ],
    ejercicios=[
        EJ('lista', 'Comparativos', '§1 · §3', 'Escribe el comparativo.', [
            'cheap', 'big', 'easy', 'expensive', 'good', 'bad', 'hot', 'interesting', 'happy', 'far',
        ], ['cheaper', 'bigger', 'easier', 'more expensive', 'better', 'worse', 'hotter', 'more interesting', 'happier', 'further'], cols=3),
        EJ('rellenar', 'Comparativo + than', '§1', 'Completa con el comparativo y **than**.', [
            'My phone is (old) ____ yours.', 'Football is (popular) ____ rugby in Spain.', 'Today is (hot) ____ yesterday.',
            'This exercise is (easy) ____ the last one.', 'The book is (good) ____ the film.',
            'Madrid is (expensive) ____ Toledo.', 'My cold is (bad) ____ yesterday.', 'Netflix is (cheap) ____ the cinema.',
        ], ['older than', 'more popular than', 'hotter than', 'easier than', 'better than', 'more expensive than', 'worse than', 'cheaper than']),
        EJ('rellenar', 'Superlativos', '§2 · §3', 'Completa con el superlativo.', [
            "It's (big) ____ city in the country.", 'Messi is (good) ____ player in the world.',
            'That was (bad) ____ film of the year.', "She's (famous) ____ singer in Spain.",
            'This is (easy) ____ exercise.', "It's (expensive) ____ restaurant in town.",
            'Who is (tall) ____ person in your family?', 'Today is (happy) ____ day of my life!',
        ], ['the biggest', 'the best', 'the worst', 'the most famous', 'the easiest', 'the most expensive', 'the tallest', 'the happiest']),
        EJ('reescribir', 'As … as', '§4', 'Reescribe con **as … as** o **not as … as**.', [
            'Ana is 1.70. Her brother is 1.70.', 'The film is less interesting than the book.',
            'My car is slower than yours.', 'Madrid is hotter than Bilbao. (Bilbao…)',
            'The exam was easier than I expected. (difficult)', 'Both phones cost 500 €. (expensive)',
        ], ['Ana is as tall as her brother.', "The film isn't as interesting as the book.", "My car isn't as fast as yours.",
            "Bilbao isn't as hot as Madrid.", "The exam wasn't as difficult as I expected.", 'This phone is as expensive as that one.']),
        EJ('reescribir', 'Corrección de errores', '§5', 'Cada frase tiene **un** error. Escríbela bien.', [
            'My city is more big than yours.', "She's taller that me.", "It's the most cheap option.",
            "He's the best player of the world.", 'This version is very better.', "It's more good than the first one.",
        ], ['My city is bigger than yours.', "She's taller than me.", "It's the cheapest option.",
            "He's the best player in the world.", 'This version is much better.', "It's better than the first one."]),
        EJ('produccion', 'Producción escrita', 'todo el tema',
           'Compara dos ciudades, dos series o dos equipos (6–8 frases) con comparativos, superlativos y as … as.', [], [],
           modelo="Barcelona is bigger than Valencia, but Valencia isn't as expensive. For me, it's the best city in Spain.",
           lineas=7, speaking='Compara a tres personas de tu familia en voz alta: quién es el más alto, el más divertido…'),
    ],
))
