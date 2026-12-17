
import json
import sys
from .core import DEMO, analyze, grafico_svg, to_text
from .web import serve

def main(argv=None):
    args = [a for a in (argv if argv is not None else sys.argv[1:]) if not a.startswith("--lang")]
    cmd = args[0] if args else ""
    try:
        if cmd in ("--version", "version"):
            print("ara1258 1.0.0")
        elif cmd == "demo":
            print(to_text(analyze(DEMO)), end="")
        elif cmd == "grafico":
            path = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(grafico_svg(analyze(DEMO)))
            print("wrote", path)
        elif cmd == "serve":
            serve()
        elif cmd == "automate":
            if len(args) < 2:
                print("usage: ara1258 automate <file.json>", file=sys.stderr); return 1
            with open(args[1], encoding="utf-8") as fh:
                print(to_text(analyze(json.load(fh))), end="")
        else:
            print("ARA 1258 - Cash Flow Assistant\nusage: ara1258 demo|automate <file.json>|grafico [path]|serve|--version")
    except Exception as exc:
        print("error:", exc, file=sys.stderr); return 1
    return 0
