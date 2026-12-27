"""python3 build.py data.json public/index.html — regroupe homme/femme et injecte les données dans template.html."""
import json, pathlib, re, sys, unicodedata
from marques import ALIAS, MARQUES

def norm(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def merge(rows):
    out = []
    for r in rows:
        keys = {norm(n) for n in r["names"]}
        hit = next((o for o in out if o["ref"] == r["ref"] and o["note"] == r["note"] and keys & o["k"]), None)
        if hit is None:
            hit = {"ref": r["ref"], "note": r["note"], "genres": [], "names": [], "k": set()}
            out.append(hit)
        for n in r["names"]:
            if norm(n) not in hit["k"]:
                hit["k"].add(norm(n)); hit["names"].append(unicodedata.normalize("NFC", n))
        if r["genre"] not in hit["genres"]:
            hit["genres"].append(r["genre"])
    for o in out:
        del o["k"]
        brand, unsure = MARQUES.get(o["ref"], ("", False))
        o.update(brand=brand, unsure=unsure, alias=ALIAS.get(brand, ""))
    return sorted(out, key=lambda o: int(o["ref"]))

if __name__ == "__main__":
    data = merge(json.loads(pathlib.Path(sys.argv[1]).read_text("utf-8")))
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    tpl = pathlib.Path(__file__).with_name("template.html").read_text("utf-8")
    out = pathlib.Path(sys.argv[2])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(tpl.replace("__DATA__", blob), "utf-8")
    print(len(data), "parfums,", len({d["ref"] for d in data}), "références,", sum(not d["brand"] for d in data), "sans marque,", sum(d["unsure"] for d in data), "probables")
