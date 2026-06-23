# -*- coding: utf-8 -*-
"""Genera js/questions.js con codificacion UTF-8 correcta."""
import json
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "js", "questions.js")

DATA = {
    "areas": {
        "lectura": {"name": "Lectura Critica", "color": "#003876", "session": 1},
        "matematicas": {"name": "Matematicas", "color": "#0056a6", "session": [1, 2]},
        "sociales": {"name": "Sociales y Ciudadanas", "color": "#7b2d8e", "session": [1, 2]},
        "ciencias": {"name": "Ciencias Naturales", "color": "#1a7f4b", "session": [1, 2]},
        "ingles": {"name": "Ingles", "color": "#c0392b", "session": 2},
    },
    "questions": [
        {
            "id": "lectura-1", "area": "lectura",
            "context": 'JOHNNY\n\n"Conozco a un tipo": Esta es la frase recurrente que define a Johnny. Pero el vivia como un magnate; cobraba un subsidio de desempleo que nadie le controlaba. Johnny vivia a expensas de su mujer y compraba hasta los calzoncillos de marca: alimentaba rigurosamente su pequeno sueno americano como si temiera que se desplomara a sus pies como un pajarito famelico.\n\nTomado y adaptado de: Garcia Robayo, M. (2015). Hasta que pase un huracan.',
            "stem": 'En el ultimo parrafo del texto se utiliza la palabra "famelico" para describir a Johnny. Cual de los siguientes adjetivos le da un sentido contrario al significado que tiene esta palabra en el texto?',
            "options": {"A": "Magro.", "B": "Enjuto.", "C": "Relleno.", "D": "Esqueletico."},
            "answer": "C", "competency": "Identificar y comprender contenidos locales",
        },
        {
            "id": "lectura-2", "area": "lectura",
            "context": 'JOHNNY - (Consulta el texto completo en la pregunta 1)',
            "stem": "El fragmento lo narra",
            "options": {"A": "Un testigo que solo cuenta lo que ve.", "B": "Johnny, el protagonista.", "C": "Un personaje de la historia que cuenta lo que le contaron.", "D": "Alguien que conoce a Johnny."},
            "answer": "D", "competency": "Comprender c\u00f3mo se articulan las partes de un texto",
        },
        {
            "id": "lectura-3", "area": "lectura",
            "context": 'JOHNNY - (Consulta el texto completo en la pregunta 1)',
            "stem": "Desde la informacion que brinda el texto, cual de las siguientes palabras describe mejor a Johnny?",
            "options": {"A": "Vividor.", "B": "Generoso.", "C": "Trabajador.", "D": "Mezquino."},
            "answer": "A", "competency": "Reflexionar a partir de un texto y evaluar su contenido",
        },
        {
            "id": "lectura-4", "area": "lectura",
            "context": "Instinto en lugar de logica\n\nCuando llega la hora de poner sus huevos, la avispa Sphex construye una madriguera y sale en busca de un grillo al cual paraliza. Si el grillo es movido unos centimetros mientras la avispa revisa la madriguera, ella repite el procedimiento una y otra vez. En una ocasion, esto fue repetido cuarenta veces, siempre con el mismo resultado.",
            "stem": "Cual de las siguientes citas refuerza la idea de que el comportamiento de la avispa Sphex no resulta de un proceso de pensamiento racional?",
            "options": {
                "A": "La avispa lleva al grillo a su madriguera, deja sus huevos, cierra la madriguera y luego se va para no volver.",
                "B": "La avispa nunca piensa en llevar al grillo directamente a su madriguera. En una ocasion, este procedimiento fue repetido cuarenta veces, siempre con el mismo resultado.",
                "C": "Para la mente humana, tal rutina tan organizada lleva consigo un sabor de logica y de pensamiento.",
                "D": "La rutina de la avispa consiste en llevar al grillo hacia la madriguera, dejarlo en la entrada e ir adentro a revisar.",
            },
            "answer": "B", "competency": "Identificar y comprender contenidos locales",
        },
        {
            "id": "lectura-5", "area": "lectura",
            "context": "Instinto en lugar de logica - (Consulta el texto completo en la pregunta 4)",
            "stem": "Cual de los siguientes enunciados sintetiza el tema principal del texto?",
            "options": {
                "A": "El comportamiento aparentemente inteligente de la avispa Sphex.",
                "B": "El papel de los grillos en la alimentacion de las avispas Sphex.",
                "C": "La avispa Sphex como un caso que prueba la inteligencia animal.",
                "D": "Los metodos de crianza y las precauciones de las avispas Sphex.",
            },
            "answer": "A", "competency": "Comprender como se articulan las partes de un texto",
        },
        {
            "id": "mat-1", "area": "matematicas",
            "stem": "Cuatro cursos presentan una prueba de matematicas. Promedios: Curso I (63->65), II (61->45), III (50->53), IV (53->54). Una persona afirma que hubo un aumento en el puntaje respecto al ano anterior. Esta afirmacion es",
            "options": {
                "A": "Correcta, ya que el promedio de la mayoria de los cursos aumento.",
                "B": "Incorrecta, ya que el promedio total en el ano anterior es superior al promedio total en el ano actual.",
                "C": "Correcta, ya que el mayor promedio corresponde al curso I en el ano actual.",
                "D": "Incorrecta, ya que se necesita el puntaje de cada estudiante.",
            },
            "answer": "B", "competency": "Argumentacion",
        },
        {
            "id": "mat-2", "area": "matematicas",
            "stem": "Una persona tiene inversiones en dolares. La tasa de cambio es 1 USD = 4.000 COP y la ganancia es del 3%. Un amigo dice que en pesos la ganancia tambien sera del 3%. La afirmacion es correcta?",
            "options": {
                "A": "Si, porque la proporcion es la misma sin importar la tasa de cambio.",
                "B": "No, porque deberia conocerse el valor exacto de la inversion.",
                "C": "Si, porque el 3% representa una proporcion fija en cualquiera de las dos monedas si la tasa es constante.",
                "D": "No, porque el 3% sera mayor en pesos colombianos.",
            },
            "answer": "C", "competency": "Formulacion y ejecucion",
        },
        {
            "id": "mat-3", "area": "matematicas",
            "stem": "140 estudiantes van a un museo en 3 grupos. Franjas: (1) 50 est., $35.000; (2) 40 est., $40.000; (3) 30 est., $50.000; (4) 60 est., $45.000. Se eligieron franjas 1, 3 y 4. Garantiza el menor precio posible?",
            "options": {
                "A": "Si, porque suman 140 estudiantes.",
                "B": "No, porque es posible obtener un precio menor eligiendo la franja 2 en lugar de la 3.",
                "C": "Si, porque se incluyo la franja 1 que es la de menor precio.",
                "D": "No, porque en la franja 3 la capacidad maxima es 30.",
            },
            "answer": "B", "competency": "Formulacion y ejecucion",
        },
        {
            "id": "mat-4", "area": "matematicas",
            "context": "Capacitacion: Mod I (40h, $35.000/h), Mod II (30h, $30.000/h), Mod III (40h, $40.000/h), Mod IV (10h, $45.000/h). Min 20, max 30 personas por modulo.",
            "stem": "La empresa pagara $4.200.000 por capacitar en el modulo I a la dependencia Insumos. Cuantos empleados tiene?",
            "options": {"A": "Entre 20 y 30.", "B": "Entre 41 y 60.", "C": "Entre 61 y 90.", "D": "Entre 80 y 120."},
            "answer": "A", "competency": "Interpretacion y representacion",
        },
        {
            "id": "mat-5", "area": "matematicas",
            "context": "Capacitacion - (Consulta la tabla en la pregunta 4)",
            "stem": "50 trabajadores de Recursos Humanos pagan la capacitacion del modulo II por partes iguales. Cuanto paga cada uno?",
            "options": {"A": "$18.000", "B": "$36.000", "C": "$450.000", "D": "$900.000"},
            "answer": "A", "competency": "Interpretacion y representacion",
        },
        {
            "id": "mat-6", "area": "matematicas",
            "context": "Capacitacion - (Consulta la tabla en la pregunta 4)",
            "stem": "La empresa paga $900.000 por capacitar a 40 funcionarios de Importaciones. Que modulo tomaron?",
            "options": {"A": "I.", "B": "II.", "C": "III.", "D": "IV."},
            "answer": "D", "competency": "Formulacion y ejecucion",
        },
        {
            "id": "soc-1", "area": "sociales",
            "context": "La Constitucion de 1991 establece que el Estado debe garantizar el acceso progresivo a servicios de salud, educacion y vivienda digna. Sin embargo, las diferencias entre regiones persisten.",
            "stem": "Cual afirmacion refleja mejor la tension entre el ideal constitucional y la realidad social?",
            "options": {
                "A": "La Constitucion elimino por completo las desigualdades regionales.",
                "B": "El Estado garantiza derechos en el papel, pero persisten brechas en su materializacion efectiva.",
                "C": "Los servicios de salud son iguales en todas las regiones.",
                "D": "La educacion publica no es un derecho constitucional.",
            },
            "answer": "B", "competency": "Pensamiento social",
        },
        {
            "id": "soc-2", "area": "sociales",
            "context": "Un municipio decide construir una via que atraviesa una reserva forestal. Ambientalistas y comerciantes tienen posturas opuestas.",
            "stem": "Que enfoque permite analizar de manera mas completa este conflicto?",
            "options": {
                "A": "Considerar solo el beneficio economico inmediato.",
                "B": "Analizar las perspectivas de los actores y las implicaciones a corto y largo plazo.",
                "C": "Priorizar la opinion de quienes tienen mayor poder economico.",
                "D": "Descartar las preocupaciones ambientales.",
            },
            "answer": "B", "competency": "Interpretacion y analisis de perspectivas",
        },
        {
            "id": "soc-3", "area": "sociales",
            "stem": "En una democracia representativa, cual es la funcion principal del referendo y la consulta popular?",
            "options": {
                "A": "Permitir que el ejecutivo gobierne sin control del legislativo.",
                "B": "Facilitar la participacion ciudadana directa en decisiones de interes colectivo.",
                "C": "Eliminar la necesidad de elecciones periodicas.",
                "D": "Concentrar el poder en los partidos tradicionales.",
            },
            "answer": "B", "competency": "Pensamiento reflexivo y sistemico",
        },
        {
            "id": "soc-4", "area": "sociales",
            "context": "America Latina paso del modelo de industrializacion por sustitucion de importaciones (ISI) a la apertura economica en los anos 90.",
            "stem": "Que consecuencia se asocia con la transicion del modelo ISI al de apertura economica?",
            "options": {
                "A": "Mayor proteccion arancelaria permanente.",
                "B": "Incremento de la competencia externa y presion por mejorar la productividad.",
                "C": "Eliminacion total del comercio internacional.",
                "D": "Reduccion de la diversificacion de exportaciones.",
            },
            "answer": "B", "competency": "Pensamiento social",
        },
        {
            "id": "soc-5", "area": "sociales",
            "stem": "Un ciudadano denuncia que le impidieron una protesta pacifica. Que principio constitucional respalda su reclamo?",
            "options": {
                "A": "El principio de legalidad que prohibe toda manifestacion.",
                "B": "El derecho fundamental a expresarse y reunirse pacificamente.",
                "C": "La supremacia del ejecutivo sobre los derechos individuales.",
                "D": "La prohibicion de cualquier forma de disidencia.",
            },
            "answer": "B", "competency": "Pensamiento reflexivo y sistemico",
        },
        {
            "id": "cien-1", "area": "ciencias",
            "context": "Un vaso con agua al sol disminuye su nivel gradualmente sin que nadie lo haya bebido.",
            "stem": "Que explicacion cientifica describe mejor lo observado?",
            "options": {
                "A": "El agua se transforma en hielo por efecto del calor.",
                "B": "Parte del agua pasa del estado liquido al gaseoso por evaporacion.",
                "C": "El vaso absorbe el agua a traves de sus paredes.",
                "D": "La masa del agua aumenta al combinarla con los rayos solares.",
            },
            "answer": "B", "competency": "Explicacion de fenomenos",
        },
        {
            "id": "cien-2", "area": "ciencias",
            "stem": "Cadena alimenticia: hierba -> conejo -> zorro -> aguila. Que ocurre si desaparecen los zorros?",
            "options": {
                "A": "La poblacion de conejos probablemente aumentaria inicialmente.",
                "B": "La poblacion de aguilas aumentaria porque tendrian mas presas directas.",
                "C": "La cantidad de hierba disminuiria inmediatamente.",
                "D": "No habria cambios porque los zorros no son importantes.",
            },
            "answer": "A", "competency": "Uso comprensivo del conocimiento cientifico",
        },
        {
            "id": "cien-3", "area": "ciencias",
            "context": "A mayor altitud sobre el nivel del mar, el agua hierve a menor temperatura.",
            "stem": "Que variable explica mejor este fenomeno?",
            "options": {
                "A": "A mayor altitud, la presion atmosferica es menor y el agua hierve a temperatura mas baja.",
                "B": "A mayor altitud, la gravedad aumenta y calienta el agua mas rapido.",
                "C": "La composicion quimica del agua cambia con la altitud.",
                "D": "El oxigeno del aire hace que el agua hierva mas caliente.",
            },
            "answer": "A", "competency": "Explicacion de fenomenos",
        },
        {
            "id": "cien-4", "area": "ciencias",
            "stem": "Experimento: Planta A recibe luz 12h/dia; Planta B recibe luz 4h/dia. Misma agua y fertilizante. Cual es la variable independiente?",
            "options": {"A": "La cantidad de agua.", "B": "El tipo de fertilizante.", "C": "Las horas de exposicion a la luz.", "D": "La altura final de las plantas."},
            "answer": "C", "competency": "Indagacion",
        },
        {
            "id": "cien-5", "area": "ciencias",
            "context": "En el ciclo del carbono, las plantas absorben CO2 en la fotosintesis y los organismos lo liberan en respiracion y descomposicion.",
            "stem": "Que proceso contribuye a retirar CO2 de la atmosfera?",
            "options": {"A": "La respiracion celular.", "B": "La combustion de combustibles fosiles.", "C": "La fotosintesis.", "D": "La descomposicion de materia organica."},
            "answer": "C", "competency": "Uso comprensivo del conocimiento cientifico",
        },
        {
            "id": "eng-1", "area": "ingles",
            "stem": 'Choose the correct option:\n\n"If I _____ more time, I would travel around the world."',
            "options": {"A": "have", "B": "had", "C": "will have", "D": "would have"},
            "answer": "B", "competency": "Competencia lexica y gramatical",
        },
        {
            "id": "eng-2", "area": "ingles",
            "context": 'Maria: "Would you like to come to the concert tonight?"\nJames: "I\'d love to, but I have to study for my exam tomorrow."',
            "stem": "What does James mean?",
            "options": {"A": "He doesn't like concerts.", "B": "He wants to go but has another commitment.", "C": "He already has tickets.", "D": "He thinks the exam is tonight."},
            "answer": "B", "competency": "Competencia pragmatica",
        },
        {
            "id": "eng-3", "area": "ingles",
            "stem": 'Choose the best word:\n\n"The teacher asked the students to _____ their homework before the deadline."',
            "options": {"A": "hand in", "B": "hand out", "C": "take off", "D": "put away"},
            "answer": "A", "competency": "Competencia lexica y gramatical",
        },
        {
            "id": "eng-4", "area": "ingles",
            "context": 'Museum sign: "Please do not touch the exhibits. Photography without flash is permitted."',
            "stem": "According to the sign, visitors CAN:",
            "options": {"A": "Touch the exhibits carefully.", "B": "Take photos without using flash.", "C": "Use flash photography freely.", "D": "Remove items for closer inspection."},
            "answer": "B", "competency": "Competencia pragmatica",
        },
        {
            "id": "eng-5", "area": "ingles",
            "stem": 'Choose the correct form:\n\n"She has lived in Bogota _____ 2018."',
            "options": {"A": "for", "B": "since", "C": "during", "D": "from"},
            "answer": "B", "competency": "Competencia lexica y gramatical",
        },
        {
            "id": "eng-6", "area": "ingles",
            "stem": "Which sentence is grammatically correct?",
            "options": {"A": "There is many books on the table.", "B": "There are many books on the table.", "C": "There be many books on the table.", "D": "There is a books on the table."},
            "answer": "B", "competency": "Competencia lexica y gramatical",
        },
    ],
    "exam_modes": {
        "completo": ["lectura", "matematicas", "sociales", "ciencias", "ingles"],
        "sesion1": ["matematicas", "sociales", "ciencias", "lectura"],
        "sesion2": ["matematicas", "sociales", "ciencias", "ingles"],
        "lectura": ["lectura"],
        "matematicas": ["matematicas"],
        "sociales": ["sociales"],
        "ciencias": ["ciencias"],
        "ingles": ["ingles"],
    },
}

# Map ASCII names back to proper Spanish for display
DISPLAY = {
    "Lectura Critica": "Lectura Cr\u00edtica",
    "Matematicas": "Matem\u00e1ticas",
    "Ingles": "Ingl\u00e9s",
}

COMPETENCY_DISPLAY = {
    "Comprender como se articulan las partes de un texto": "Comprender c\u00f3mo se articulan las partes de un texto",
    "Argumentacion": "Argumentaci\u00f3n",
    "Formulacion y ejecucion": "Formulaci\u00f3n y ejecuci\u00f3n",
    "Interpretacion y representacion": "Interpretaci\u00f3n y representaci\u00f3n",
    "Interpretacion y analisis de perspectivas": "Interpretaci\u00f3n y an\u00e1lisis de perspectivas",
    "Pensamiento reflexivo y sistemico": "Pensamiento reflexivo y sist\u00e9mico",
    "Explicacion de fenomenos": "Explicaci\u00f3n de fen\u00f3menos",
    "Uso comprensivo del conocimiento cientifico": "Uso comprensivo del conocimiento cient\u00edfico",
    "Indagacion": "Indagaci\u00f3n",
    "Competencia lexica y gramatical": "Competencia l\u00e9xica y gramatical",
    "Competencia pragmatica": "Competencia pragm\u00e1tica",
}

def js_str(s):
    return json.dumps(s, ensure_ascii=False)

lines = [
    "/**",
    " * Banco de preguntas - Cuadernillos oficiales ICFES Saber 11 (uso academico).",
    " */",
    "const AREAS = {",
]

for key, area in DATA["areas"].items():
    name = DISPLAY.get(area["name"], area["name"])
    session = json.dumps(area["session"])
    lines.append(f'  {key}: {{ name: {js_str(name)}, color: {js_str(area["color"])}, session: {session} }},')

lines.append("};")
lines.append("")
lines.append("const QUESTIONS = [")

for q in DATA["questions"]:
    lines.append("  {")
    lines.append(f'    id: {js_str(q["id"])},')
    lines.append(f'    area: {js_str(q["area"])},')
    if "context" in q:
        lines.append(f'    context: {js_str(q["context"])},')
    lines.append(f'    stem: {js_str(q["stem"])},')
    lines.append(f'    options: {json.dumps(q["options"], ensure_ascii=False)},')
    lines.append(f'    answer: {js_str(q["answer"])},')
    lines.append(f'    competency: {js_str(COMPETENCY_DISPLAY.get(q["competency"], q["competency"]))},')
    lines.append("  },")

lines.append("];")
lines.append("")
lines.append("const EXAM_MODES = " + json.dumps(DATA["exam_modes"], ensure_ascii=False) + ";")
lines.append("")
lines.append("function getQuestionsForMode(mode) {")
lines.append("  const areas = EXAM_MODES[mode] || EXAM_MODES.completo;")
lines.append("  return QUESTIONS.filter((q) => areas.includes(q.area));")
lines.append("}")

open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"Generado: {OUT} ({len(DATA['questions'])} preguntas)")
