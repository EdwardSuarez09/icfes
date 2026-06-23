# -*- coding: utf-8 -*-
"""Extrae preguntas de los cuadernillos ICFES y genera data/questions_extracted.json"""
import json
import os
import re
from pypdf import PdfReader

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PDFS = {
    "lectura": "16-feb-cuadernillo-de-preguntas-lectura-critica-saber-11-2026.pdf",
    "matematicas": "09-Marzo_Cuadernillo-de-Preguntas-Matematicas-Saber-11-2026.pdf",
    "ciencias": "24-feb-cuadernillo-preguntas-ciencias-naturales-saber-11-2026.pdf",
    "ingles": "16-octubre-cuadernillo-ingles-saber-11-2024.pdf",
}

ANSWERS = {
    "lectura": {1: "C", 2: "D", 3: "A", 4: "B", 5: "A"},
    "matematicas": {1: "B", 2: "C", 3: "B", 4: "A", 5: "A", 6: "D"},
}


def extract_text(pdf_name):
    path = os.path.join(BASE, pdf_name)
    reader = PdfReader(path)
    return "\n".join((p.extract_text() or "") for p in reader.pages)


def parse_questions(text, area, max_q=12):
    questions = []
    blocks = re.split(r"(?=Pregunta\s+\d+)", text)
    context = ""

    for block in blocks:
        m = re.match(r"Pregunta\s+(\d+)\s*\n(.+)", block, re.DOTALL)
        if not m:
            if "RESPONDE" in block.upper():
                lines = [ln.strip() for ln in block.split("\n") if ln.strip()]
                context = "\n".join(lines[1:15])[:2000]
            continue

        num = int(m.group(1))
        if num > max_q:
            continue

        body = m.group(2).strip()
        opts = {}
        opt_pattern = re.compile(r"([A-D])\.\s*(.+?)(?=\n[A-D]\.\s|\Z)", re.DOTALL)
        opt_matches = list(opt_pattern.finditer(body))

        if len(opt_matches) < 4:
            continue

        first_opt = opt_matches[0].start()
        stem = body[:first_opt].strip()
        for om in opt_matches:
            opts[om.group(1)] = " ".join(om.group(2).split())

        answer = ANSWERS.get(area, {}).get(num)
        if not answer:
            continue

        questions.append({
            "id": f"{area}-{num}",
            "number": num,
            "area": area,
            "context": context if context else None,
            "stem": stem,
            "options": opts,
            "answer": answer,
            "competency": competency_for(area, num),
        })

    return questions


def competency_for(area, num):
    competencies = {
        "lectura": [
            "Identificar y comprender contenidos locales",
            "Comprender articulacion global del texto",
            "Reflexionar y evaluar el contenido",
        ],
        "matematicas": [
            "Interpretacion y representacion",
            "Formulacion y ejecucion",
            "Argumentacion",
        ],
        "ciencias": [
            "Explicacion de fenomenos",
            "Uso comprensivo del conocimiento cientifico",
            "Indagacion",
        ],
        "sociales": [
            "Pensamiento social",
            "Interpretacion y analisis de perspectivas",
            "Pensamiento reflexivo y sistemico",
        ],
        "ingles": [
            "Competencia lexica y gramatical",
            "Competencia pragmatica",
            "Competencia sociolinguistica",
        ],
    }
    comps = competencies.get(area, ["General"])
    return comps[(num - 1) % len(comps)]


def main():
    all_questions = []
    for area, pdf in PDFS.items():
        text = extract_text(pdf)
        qs = parse_questions(text, area)
        all_questions.extend(qs)
        print(f"{area}: {len(qs)} preguntas extraidas")

    out = os.path.join(BASE, "data", "questions_extracted.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
    print(f"Guardado: {out} ({len(all_questions)} total)")


if __name__ == "__main__":
    main()
