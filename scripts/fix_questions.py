import re
import os

path = os.path.join(os.path.dirname(__file__), "..", "js", "questions.js")
text = open(path, encoding="utf-8").read()

text = re.sub(
    r"context: `[^`]*mismo texto anterior[^`]*`",
    "context: `JOHNNY\\n\\n(Consulta el texto completo en la pregunta 1)`",
    text,
)
text = re.sub(
    r"context: `[^`]*misma tabla anterior[^`]*`",
    "context: `Capacitacion en informatica basica\\n\\n(Consulta la tabla en la pregunta 4)`",
    text,
)

open(path, "w", encoding="utf-8").write(text)
print("Listo")
