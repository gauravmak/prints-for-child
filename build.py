import importlib, sys, os
from engine import build_booklet

OUT = "output"
os.makedirs(OUT, exist_ok=True)
for name in (sys.argv[1:] or ["karate"]):
    mod = importlib.import_module("theme_" + name)
    html = build_booklet(mod.theme)
    path = os.path.join(OUT, name + ".html")
    with open(path, "w") as f:
        f.write(html)
    print("wrote", path, len(html), "bytes")
