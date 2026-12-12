"""Build ms2-map-tracker from a checkout of ArrowVulcan/MS2-Skill-Calculator.
Usage: python3 -I build.py <repo_dir> <out_dir>
The repo's JS is parsed as text (regex -> JSON), never executed."""
import json, re, shutil, sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
src = (repo / "scripts/map.min.js").read_text()
html = (repo / "index.html").read_text()

# --- map data: `Name=[{star:1,x:2,y:3,image:"abc"},...],Name2=[...]` ---
parts = re.split(r"(?:\[|,)([A-Za-z0-9_]+)=\[", src)  # [pre, name, body, name, body...]
raw = {parts[i]: parts[i + 1] for i in range(1, len(parts), 2)}

def parse(body):
    items = []
    for m in re.finditer(r"\{([^{}]*)\}", body):
        d = {}
        for k, v in re.findall(r'(\w+):("[^"]*"|[-\d.]+)', m.group(1)):
            d[k] = v.strip('"') if v.startswith('"') else float(v) if "." in v else int(v)
        items.append(d)
    return items

# --- display names + order from the sidebar list ---
rows = re.findall(r"map\('([^']+)', \d+\)\" href=\"[^\"]*\">(.*?) \(\d+/(\d+)\)", html)
maps, bad = [], []
for key, label, total in rows:
    items = parse(raw.get(key, ""))
    stars = [{"n": i["star"], "x": i["x"], "y": i["y"], "img": i.get("image"), "vid": i.get("video")}
             for i in items if "star" in i]
    objs = [{"x": i["x"], "y": i["y"], "img": i["image"], "w": int(i["width"]), "h": int(i["height"])}
            for i in items if "object" in i]
    if len(stars) != int(total):
        bad.append((key, total, len(stars)))
    maps.append({"k": key, "n": label, "s": stars, "o": objs})

out.mkdir(parents=True, exist_ok=True)
(out / "data.js").write_text("const MAPS=" + json.dumps(maps, separators=(",", ":")) + ";\n")
(out / "maps").mkdir(exist_ok=True)
missing = []
for m in maps:
    p = repo / "images/maps" / f'{m["k"]}.png'
    shutil.copy(p, out / "maps") if p.exists() else missing.append(m["k"])
(out / "img").mkdir(exist_ok=True)
for f in {"gold_chest.png", "gold_chest_gray.png", *(o["img"] for m in maps for o in m["o"])}:
    shutil.copy(repo / "images" / f, out / "img")

print(f"{len(maps)} maps, {sum(len(m['s']) for m in maps)} chests")
print("count mismatches vs original list:", bad)
print("missing map images:", missing)
