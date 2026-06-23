import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def fix_scoring():
    path = os.path.join(BASE, "js", "scoring.js")
    text = open(path, encoding="utf-8").read()
    text = text.replace('level: "A?"', 'level: "A\u2212"')
    text = text.replace("aciertos ? puntaje", "aciertos \u2248 puntaje")
    text = text.replace("normal ?=250, ?=50", "normal (\u03bc=250, \u03c3=50)")
    text = text.replace("Mapa id \u2192 respuesta", "Mapa id \u2192 respuesta")
    text = text.replace("Mapa id ? respuesta", "Mapa id \u2192 respuesta")
    open(path, "w", encoding="utf-8", newline="\n").write(text)


def fix_app():
    path = os.path.join(BASE, "js", "app.js")
    text = open(path, encoding="utf-8").read()
    replacements = [
        ("Finalizar ?", "Finalizar \u2192"),
        ("Siguiente ?", "Siguiente \u2192"),
        ("? Correcta", "\u2713 Correcta"),
        ("? Incorrecta", "\u2717 Incorrecta"),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    open(path, "w", encoding="utf-8", newline="\n").write(text)


def verify():
    for rel in ["index.html", "js/app.js", "js/scoring.js", "js/questions.js"]:
        path = os.path.join(BASE, rel)
        raw = open(path, "rb").read()
        raw.decode("utf-8")
        print("OK:", rel)


if __name__ == "__main__":
    fix_scoring()
    fix_app()
    verify()
    print("Correccion completada")
