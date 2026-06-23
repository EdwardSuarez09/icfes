import os

BASE = os.path.join(os.path.dirname(__file__), "..")

FIXES = [
    ("\u00c3\u00a1", "\u00e1"),
    ("\u00c3\u00a9", "\u00e9"),
    ("\u00c3\u00ad", "\u00ed"),
    ("\u00c3\u00b3", "\u00f3"),
    ("\u00c3\u00ba", "\u00fa"),
    ("\u00c3\u00b1", "\u00f1"),
    ("\u00e2\u20ac\u201d", "\u2014"),
    ("\u00e2\u20ac\u201c", "\u2013"),
    ("\u00c2\u00b7", "\u00b7"),
    ("\u00c2\u00bf", "\u00bf"),
    ("\u00c2\u00b0", "\u00b0"),
    ("\u00e2\u2020\u2019", "\u2192"),
    ("A?", "A\u2212"),
]


def fix_file(rel):
    path = os.path.join(BASE, rel)
    try:
        text = open(path, encoding="utf-8").read()
    except UnicodeDecodeError:
        text = open(path, encoding="cp1252").read()
    for bad, good in FIXES:
        text = text.replace(bad, good)
    open(path, "w", encoding="utf-8", newline="\n").write(text)
    open(path, "rb").read().decode("utf-8")
    print("OK:", rel)


if __name__ == "__main__":
    fix_file("index.html")
