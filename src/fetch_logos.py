# -*- coding: utf-8 -*-
"""Henter butikkernes ikoner (apple-touch-icon / favicon) og gemmer dem som 128x128 PNG.
Køres i GitHub Actions før build.py. Fejl ignoreres – butikker uden ikon beholder bogstav-logo.
Eksisterende logoer genbruges (cache), slet src/assets/logos/<slug>.png for at hente igen.
"""
import os, io, re, sys, ssl, concurrent.futures as cf
from urllib.request import Request, urlopen
from urllib.parse import urljoin
from html.parser import HTMLParser
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from model import load

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "src", "assets", "logos")
os.makedirs(DIR, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"}
CTX = ssl.create_default_context()

def get(url, limit=3_000_000):
    with urlopen(Request(url, headers=UA), timeout=12, context=CTX) as r:
        return r.read(limit), r.geturl()

class Icons(HTMLParser):
    def __init__(self):
        super().__init__(); self.found = []
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "link" and a.get("href"):
            rel = (a.get("rel") or "").lower()
            if "icon" in rel:
                m = re.search(r"(\d+)x\d+", a.get("sizes") or "")
                size = int(m.group(1)) if m else (180 if "apple" in rel else 32)
                self.found.append((size, a["href"]))
        if tag == "meta" and (a.get("property") or a.get("name") or "").lower() in ("og:logo",):
            self.found.append((200, a.get("content", "")))

def to_png(data):
    if data[:5] == b"<?xml" or b"<svg" in data[:300]:
        return None  # SVG springes over (kræver ekstra afhængighed)
    im = Image.open(io.BytesIO(data))
    if getattr(im, "n_frames", 1) > 1 and im.format == "ICO":
        im.size  # noqa
    im = im.convert("RGBA")
    if min(im.size) < 48:
        return None  # for lille/uskarpt – brug hellere bogstaver
    # beskær til kvadrat og skaler
    w, h = im.size; s = min(w, h)
    im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s)).resize((128, 128), Image.LANCZOS)
    bg = Image.new("RGBA", (128, 128), (255, 255, 255, 255)); bg.alpha_composite(im)
    out = io.BytesIO(); bg.convert("RGB").save(out, "PNG", optimize=True)
    return out.getvalue()

def fetch(store):
    slug, host = store["slug"], store["host"].lower()
    path = os.path.join(DIR, slug + ".png")
    if os.path.exists(path):
        return slug, "cache"
    base = "https://" + host.replace("https://", "").strip("/") + "/"
    cands = []
    try:
        html, final = get(base, 800_000)
        p = Icons(); p.feed(html.decode("utf-8", "ignore"))
        cands += [(s, urljoin(final, h)) for s, h in p.found if h]
        base = final
    except Exception:
        pass
    cands += [(180, urljoin(base, "/apple-touch-icon.png")), (180, urljoin(base, "/apple-touch-icon-precomposed.png"))]
    cands.sort(key=lambda x: -x[0])
    seen = set()
    for _, url in cands:
        if url in seen: continue
        seen.add(url)
        try:
            data, _ = get(url)
            png = to_png(data)
            if png:
                open(path, "wb").write(png)
                return slug, "ok"
        except Exception:
            continue
    return slug, "none"

if __name__ == "__main__":
    stores = load()
    res = {}
    with cf.ThreadPoolExecutor(16) as ex:
        for slug, st in ex.map(fetch, stores):
            res[st] = res.get(st, 0) + 1
    print("Logoer:", res)
