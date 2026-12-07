# Replace the 800px wiki previews in img/ with the same wiki image at full size.
# For each exhibit in img/manifest.json: download the original (same file, no
# /scale-to-width-down/), and if it is at least 25% wider than the current
# img/NNN.webp, save it as WebP (longest side <= 1600, q88) over the old one.
# Usage: python3 tools/fetch_originals.py [img] [/tmp/orig]
import json, os, re, sys, subprocess, urllib.request

IMG = sys.argv[1] if len(sys.argv) > 1 else "img"
TMP = sys.argv[2] if len(sys.argv) > 2 else "/tmp/orig"
SKIP = {"1", "12", "16", "41"}  # hidden wrong matches
os.makedirs(TMP, exist_ok=True)
man_p = os.path.join(IMG, "manifest.json")
man = json.load(open(man_p))

def width(p):
    out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", p],
                         capture_output=True, text=True).stdout
    w = re.search(r"pixelWidth: (\d+)", out); h = re.search(r"pixelHeight: (\d+)", out)
    return (int(w.group(1)), int(h.group(1))) if w and h else (0, 0)

up, kept, failed = [], 0, []
for k, e in sorted(man.items(), key=lambda x: int(x[0])):
    if k in SKIP or not e.get("ok") or not e.get("img") or not e.get("file"):
        continue
    cur = os.path.join(IMG, e["file"])
    if not os.path.exists(cur):
        continue
    url = re.sub(r"/scale-to-width-down/\d+", "", e["img"])
    url = url.split("?")[0]
    if "/revision/latest" not in url:
        url += "/revision/latest"
    ext = os.path.splitext(url.split("/revision")[0])[1].lower() or ".jpg"
    raw = os.path.join(TMP, f"{int(k):03d}{ext}")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r, open(raw, "wb") as f:
            f.write(r.read())
    except Exception as ex:
        failed.append((k, str(ex)[:60])); continue
    ow, _ = width(cur); nw, nh = width(raw)
    if not nw or nw < ow * 1.25:
        kept += 1; continue
    scale = min(1.0, 1600 / max(nw, nh))
    tw = max(1, round(nw * scale))
    # Pillow is used when available (keeps transparency); else sips via PNG -> cwebp.
    try:
        from PIL import Image
        im = Image.open(raw)
        im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
        if scale < 1:
            im = im.resize((tw, max(1, round(nh * scale))), Image.LANCZOS)
        im.save(cur, "WEBP", quality=88, method=6)
    except ImportError:
        sys.exit("needs Pillow: run with a python that has it")
    fw, fh = width(cur)
    e["orig"] = url; e["w"] = fw; e["h"] = fh
    up.append((k, ow, fw))

json.dump(man, open(man_p, "w"), indent=1, ensure_ascii=False)
print(f"upgraded {len(up)}, kept {kept}, failed {len(failed)}")
for k, a, b in up:
    print(f"  {int(k):03d}: {a} -> {b}")
for k, m in failed:
    print(f"  fail {k}: {m}")
