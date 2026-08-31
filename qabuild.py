# QA helper: build a booklet WITH the answer key appended, so puzzle solutions
# (maze path, word-search, dot-to-dot, color-by-number) can be eyeballed.
#   python3 qabuild.py <key>   ->   output/<key>_ans.html   (render with: bash render.sh <key>_ans)
import importlib, sys, os
from engine import build_booklet
os.makedirs("output", exist_ok=True)
for name in sys.argv[1:]:
    mod = importlib.import_module("theme_" + name)
    html = (mod.build_html(answers=True) if hasattr(mod, "build_html")
            else build_booklet(mod.theme, answers=True))
    with open(f"output/{name}_ans.html", "w") as f:
        f.write(html)
    print("wrote", f"output/{name}_ans.html")
