"""python3 scrape.py data.json — extrait la table perfumes de alternativeparfum.fr."""
import json, re, subprocess, sys
PAGE = "https://www.alternativeparfum.fr/products/parfums-similaires"
STR = r'"(?:[^"\\]|\\.)*"'
LABEL = {"male": "Homme", "female": "Femme"}

def get(url):
    return subprocess.run(["curl", "-fsSL", "-m", "60", url], check=True, capture_output=True).stdout.decode("utf-8")

def unquote(s):
    return re.sub(r"\s+", " ", json.loads(re.sub(r"\\x([0-9a-fA-F]{2})", r"\\u00\1", s))).strip()

def parse(js):
    start = js.index("perfumes={")
    marks = [(m.start(), m[1]) for m in re.finditer(r"[{,](\w+):\[\{number:", js[start:])]
    marks.append((len(js), None))
    rows, body = [], js[start:]
    for (a, group), (b, _) in zip(marks, marks[1:]):
        for m in re.finditer(r"\{number:(%s),keywords:\[((?:%s,?)*)\]\}" % (STR, STR), body[a:b]):
            ref, note = re.fullmatch(r"(\S+)\s*(.*)", unquote(m[1])).groups()
            names = list(dict.fromkeys(unquote(k) for k in re.findall(STR, m[2])))
            rows.append({"ref": ref, "note": note.strip("()"), "genre": LABEL.get(group, group), "names": names})
    expected = len(re.findall(r"number:\"", body))
    if len(rows) != expected:
        raise SystemExit(f"{len(rows)} entrées lues sur {expected}")
    return rows

if __name__ == "__main__":
    src = re.search(r'src="(//[^"]*tibo_custom\.js[^"]*)"', get(PAGE))[1]
    rows = parse(get("https:" + src))
    json.dump(rows, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(rows), "entrées")
