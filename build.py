import importlib, sys, os
from engine import build_booklet

OUT = "output"
os.makedirs(OUT, exist_ok=True)
for name in (sys.argv[1:] or ["karate"]):
    mod = importlib.import_module("theme_" + name)
    # Worksheet modules (e.g. grammar) supply their own build_html(); the puzzle
    # activity books supply a `theme` dict rendered by the shared engine.
    html = mod.build_html() if hasattr(mod, "build_html") else build_booklet(mod.theme)
    path = os.path.join(OUT, name + ".html")
    with open(path, "w") as f:
        f.write(html)
    print("wrote", path, len(html), "bytes")
