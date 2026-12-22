import os

LINE = ("I spent weeks holding up this crooked star, forty ornaments and the cat "
        "that used my branches as a ladder, and at 6 a.m. on Christmas morning "
        "they shook my presents and called me the decoration.")

assert 1 <= len(LINE) <= 200, len(LINE)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE)
os.chmod(path, 0o644)
print("wrote %d bytes to %s" % (len(LINE), path))
