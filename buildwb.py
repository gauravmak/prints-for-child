import importlib, sys, os

OUT = "output"
os.makedirs(OUT, exist_ok=True)
for name in (sys.argv[1:] or ["maths"]):
    mod = importlib.import_module("book_" + name)
    html = mod.build()
    path = os.path.join(OUT, name + ".html")
    with open(path, "w") as f:
        f.write(html)
    print("wrote", path, len(html), "bytes")
