"""Keeps list.txt (titles, one per line, stored as base64).
  python3 update.py count
  python3 update.py has "some title"          -> yes / no
  python3 update.py add new.txt               -> adds the lines of new.txt that pass the checks
  python3 update.py films new.txt             -> the same for films.txt; a one-word name matches only as the whole title
  python3 update.py films                     -> how many are in films.txt
"""
import base64, re, sys, unicodedata
MAX = 1500
F = "list.txt"
COMMON = set("the a an of in on my your our me you love dance party night girl boy song video title theme film movie music new hot full title track official lyrical trailer".split())
def load(F=F):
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
def film(s):
    s = unicodedata.normalize("NFKC", s).lower().replace("'", " ").replace("\u2019", " ")
    return re.sub(r"[\W_]+", " ", s).strip()
def badfilm(s):
    if not re.search("[a-z]", s): return "needs English letters"
    if len(s) < 4: return "too short"
    if len(s) > 60 or len(s.split()) > 8: return "too long"
    if len(s.split()) > 1 and all(w in COMMON for w in s.split()): return "only common words"
    if s in COMMON: return "a common word"
    return None
def save(t, F=F):
    t = t[-MAX:]
    b = base64.b64encode("\n".join(t).encode("utf-8")).decode()
    open(F, "w").write("\n".join(b[i:i+76] for i in range(0, len(b), 76)) + "\n")
if __name__ == "__main__":
    t = load(); c = sys.argv[1]
    if c == "count": print(len(t))
    elif c == "has": print("yes" if clean(sys.argv[2]) in t else "no")
    elif c == "films":
        G = "films.txt"; t = load(G); n = 0
        if len(sys.argv) < 3: print(len(t)); sys.exit()
        for i, l in enumerate(open(sys.argv[2], encoding="utf-8")):
            l = film(l)
            if not l or l in t: continue
            why = badfilm(l)
            if why: print("line", i + 1, "left out:", why); continue
            if len(t) >= 500: print("full"); break
            t.append(l); n += 1
        if n: save(t, G)
        print("added", n, "total", len(load(G)))
    elif c == "add":
        n = 0
        for i, l in enumerate(open(sys.argv[2], encoding="utf-8")):
            l = clean(l)
            if not l or l in t: continue
            why = bad(l)
            if why: print("line", i + 1, "left out:", why); continue
            t.append(l); n += 1
        save(t); print("added", n, "total", len(load()))
