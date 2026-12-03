"""Route every hotlinked <img> through wsrv.nl so phones get small WebP files.

The previews hotlink photos from the businesses' own sites and 1-2 MB PNGs,
which is why pages loaded slowly. wsrv.nl is a free image CDN that resizes,
converts to WebP and caches at the edge, so nothing has to be copied into
this repo. Run it after editing a page; it skips images already rewritten.

    python3 _tools/optimize_images.py */index.html */pro/index.html

Per-image hints:
    data-w="240"   largest width this image is ever shown at (logos, icons)
    sizes="..."    kept if present, otherwise "100vw"
"""
import re
import sys
from urllib.parse import quote

CDN = "https://wsrv.nl/?url="
WIDTHS = [480, 800, 1200, 1800]
# Hosts that refuse wsrv.nl but resize on their own with ?w= (WordPress/Jetpack style).
NATIVE_RESIZE = ("sunburstplumbing.co",)


def native(url, w):
    return f"{url.split('?')[0]}?w={w}"


def wsrv(url, w):
    return f"{CDN}{quote(url, safe='')}&amp;w={w}&amp;we&amp;output=webp&amp;q=78"


def rewrite_img(tag):
    m = re.search(r'\ssrc="(https?://[^"]+)"', tag)
    if not m or m.group(1).startswith(CDN) or "srcset=" in tag:
        return tag
    url = m.group(1).replace("&amp;", "&")
    make = native if any(h in url for h in NATIVE_RESIZE) else wsrv
    hint = re.search(r'\sdata-w="(\d+)"', tag)
    if hint:
        w = int(hint.group(1))
        widths = [w, w * 2]
        default = w * 2
    else:
        widths = WIDTHS
        default = 1200
    srcset = ", ".join(f"{make(url, x)} {x}w" for x in widths)
    new = tag.replace(m.group(0), f' src="{make(url, default)}" srcset="{srcset}"', 1)
    if "sizes=" not in new:
        new = new.replace("<img", '<img sizes="100vw"', 1)
    if "decoding=" not in new:
        new = new.replace("<img", '<img decoding="async"', 1)
    if "loading=" not in new and "fetchpriority=" not in new:
        new = new.replace("<img", '<img loading="lazy"', 1)
    return new


def run(path):
    html = open(path, encoding="utf-8").read()
    out = re.sub(r"<img\b[^>]*>", lambda m: rewrite_img(m.group(0)), html)
    if CDN in out and 'href="https://wsrv.nl"' not in out:
        out = out.replace("<meta charset=\"utf-8\">",
                          '<meta charset="utf-8">\n<link rel="preconnect" href="https://wsrv.nl" crossorigin>', 1)
    if out != html:
        open(path, "w", encoding="utf-8").write(out)
        print("optimized", path)


if __name__ == "__main__":
    for p in sys.argv[1:]:
        run(p)
