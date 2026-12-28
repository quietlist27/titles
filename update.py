"""Keeps list.txt (titles, one per line, stored as base64).
  python3 update.py count
  python3 update.py has "some title"          -> yes / no
  python3 update.py add new.txt               -> adds the lines of new.txt that pass the checks
"""
import base64, re, sys, unicodedata
MAX = 1500
F = "list.txt"
COMMON = set("the a an of in on my your our me you love dance party night girl boy song video title theme film movie music new hot full title track official lyrical trailer".split())
def load():
    try: return [l for l in base64.b64decode(open(F).read()).decode("utf-8").split("\n") if l]
    except FileNotFoundError: return []
def clean(s):
    s = unicodedata.normalize("NFKC", s).lower()
    return re.sub(r"[\s_.,\-|]+", " ", s).strip()
def bad(s):
    core = s.lstrip("=").rstrip("*").strip(); words = core.split()
    if len(core) < 8: return "too short"
    if len(words) < 2: return "single word: add the film's name after it"
    if len(words) > 7 or len(core) > 60: return "too long"
    if all(w in COMMON for w in words): return "only common words"
    return None
def save(t):
    t = t[-MAX:]
    b = base64.b64encode("\n".join(t).encode("utf-8")).decode()
    open(F, "w").write("\n".join(b[i:i+76] for i in range(0, len(b), 76)) + "\n")
if __name__ == "__main__":
    t = load(); c = sys.argv[1]
    if c == "count": print(len(t))
    elif c == "has": print("yes" if clean(sys.argv[2]) in t else "no")
    elif c == "add":
        n = 0
        for i, l in enumerate(open(sys.argv[2], encoding="utf-8")):
            l = clean(l)
            if not l or l in t: continue
            why = bad(l)
            if why: print("line", i + 1, "left out:", why); continue
            t.append(l); n += 1
        save(t); print("added", n, "total", len(load()))
