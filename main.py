# Blue Hour: original kitchen perfumery entry, 30 g batch
import os

ENTRY = open(os.path.join(os.path.dirname(__file__), "entry.txt"), encoding="utf-8").read()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
