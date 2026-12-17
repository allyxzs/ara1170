import argparse, json, sys
from .core import chart_svg, demo_items, evaluate
from .server import serve

TITLES = {"en": "ARA 1170 — Physical Accessibility Companion (demo, 2026-12-17)",
          "pt": "ARA 1170 — Companheiro de Acessibilidade Física (demo, 2026-12-17)",
          "es": "ARA 1170 — Compañero de Accesibilidad Física (demo, 2026-12-17)"}
WORDS = {"en": ("score", "priorities", "breaks every", "min"),
         "pt": ("pontuação", "prioridades", "pausas a cada", "min"),
         "es": ("puntuación", "prioridades", "pausas cada", "min")}


def show(s, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for it in s["items"]:
        print(f"- {it['name']:<38} {it['category']:<10} {it['status']:<10} w{it.get('weight', 1)}")
    w = WORDS.get(lang, WORDS["en"])
    print(f"{w[0]} {s['score']} ({s['grade']}) · {s['ok_count']}/{s['count']} ok · "
          f"{s['pending_count']} {w[1]} · {s['break_count']} {w[2]} {s['break_every_min']} {w[3]}")
    for p in s["priorities"][:3]:
        print(f"  ! {p['name']} [{p['status']}] — {p['action']}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1170 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1170")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "rotina", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(evaluate(demo_items()), a.lang); return 0
    if a.cmd == "rotina":
        if not a.arg:
            print("usage: ara1170 rotina exemplo/rotina.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(evaluate(data["items"],
                      work_minutes=data.get("work_minutes", 360),
                      break_every_min=data.get("break_every_min", 45),
                      break_minutes=data.get("break_minutes", 5)), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_items()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
