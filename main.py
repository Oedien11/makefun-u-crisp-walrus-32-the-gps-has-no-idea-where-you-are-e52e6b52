import os

LINE = "In 200 metres, turn left. Or right. Honestly, at this point, surprise me."

os.umask(0o022)
d = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(d, exist_ok=True)
except OSError:
    d = "output"
    os.makedirs(d, exist_ok=True)
try:
    os.chmod(d, 0o755)
except OSError:
    pass
p = os.path.join(d, "entry.txt")
with open(p, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(p, 0o644)
