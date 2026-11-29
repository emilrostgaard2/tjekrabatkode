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
        if tag == "img":
            blob = " ".join(str(a.get(k) or "") for k in ("src", "class", "id", "alt")).lower()
            src = a.get("src") or a.get("data-src") or ""
            if "logo" in blob and src and not src.startswith("data:") and len(self.found) < 40:
                self.found.append((20, src))   # sidste udvej: butikkens logo i sidehovedet
        if tag == "meta" and (a.get("property") or a.get("name") or "").lower() in ("og:logo",):
            self.found.append((200, a.get("content", "")))

def to_png(data, min_size=32):
    head = data[:500].lstrip()
    if head[:5] == b"<?xml" or b"<svg" in head:
        try:
            import cairosvg
            data = cairosvg.svg2png(bytestring=data, output_width=256, output_height=256)
        except Exception:
            return None
    im = Image.open(io.BytesIO(data))
    if im.format == "ICO" and hasattr(im, "ico"):
        sizes = sorted(im.ico.sizes(), key=lambda s: -s[0])
        if sizes:
            im.size = sizes[0]
    im = im.convert("RGBA")
    if min(im.size) < min_size:
        return None  # for lille/uskarpt – brug hellere bogstaver
    # beskær gennemsigtig kant væk
    bbox = im.getchannel("A").getbbox()
    if bbox:
        im = im.crop(bbox)
    # beskær til kvadrat og skaler
    w, h = im.size; s = max(w, h)
    sq = Image.new("RGBA", (s, s), (255, 255, 255, 0)); sq.alpha_composite(im, ((s - w) // 2, (s - h) // 2))
    im = sq.resize((112, 112), Image.LANCZOS)
    bg = Image.new("RGBA", (128, 128), (255, 255, 255, 255)); bg.alpha_composite(im, (8, 8))
    out = io.BytesIO(); bg.convert("RGB").save(out, "PNG", optimize=True)
    return out.getvalue()

def fetch(store):
    slug, host = store["slug"], store["host"].lower()
    path = os.path.join(DIR, slug + ".png")
    if os.path.exists(path):
        return slug, "cache"
    h0 = host.replace("https://", "").strip("/")
    alt = h0[4:] if h0.startswith("www.") else "www." + h0
    cands = []
    base = "https://" + h0 + "/"
    for b in ("https://" + h0 + "/", "https://" + alt + "/"):
        try:
            html, final = get(b, 800_000)
            p = Icons(); p.feed(html.decode("utf-8", "ignore"))
            cands += [(s, urljoin(final, h)) for s, h in p.found if h]
            base = final
            break
        except Exception:
            continue
    cands += [(180, urljoin(base, "/apple-touch-icon.png")), (180, urljoin(base, "/apple-touch-icon-precomposed.png")), (32, urljoin(base, "/favicon.ico"))]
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
    # Fallback: Googles og DuckDuckGos ikon-tjenester (kun hvis de har et rigtigt ikon i mindst 32 px)
    dom = host.replace("www.", "")
    for url in (f"https://www.google.com/s2/favicons?domain={dom}&sz=128", f"https://icons.duckduckgo.com/ip3/{dom}.ico"):
        try:
            data, _ = get(url)
            png = to_png(data, min_size=32)
            if png:
                open(path, "wb").write(png)
                return slug, "ok-fallback"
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
