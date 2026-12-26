import os

LINE = "Per my 2 AM door log, the snacks never opened themselves."

out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out, exist_ok=True)

with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
