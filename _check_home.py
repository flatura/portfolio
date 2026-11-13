import re
import pathlib

paths = [
    "site/projects/botanical/index.html",
    "site/projects/doccompile/index.html",
    "site/projects/enterprise_gis/index.html",
    "site/projects/fmcg_forecaster_planner/index.html",
    "site/ru/projects/botanical/index.html",
    "site/ru/projects/doccompile/index.html",
    "site/ru/projects/enterprise_gis/index.html",
    "site/ru/projects/fmcg_forecaster_planner/index.html",
    "site/assets/botanical/map.png",
]
for rel in paths:
    p = pathlib.Path(rel)
    print(("OK" if p.exists() else "MISSING"), rel)
bot = pathlib.Path("site/projects/botanical/09-roadmap-and-demonstration/index.html")
if not bot.exists():
    hits = list(pathlib.Path("site/projects/botanical").rglob("*.html"))
    print("botanical html count", len(hits))
    bot = hits[0] if hits else None
if bot:
    text = bot.read_text(encoding="utf-8")
    print("botanical map ref", "/portfolio/assets/botanical/map.png" in text, bot)

for p in [pathlib.Path("site/index.html"), pathlib.Path("site/ru/index.html")]:
    html = p.read_text(encoding="utf-8")
    print("===", p, "len", len(html))
    for key in [
        "home-hero",
        "home-focus",
        "home-tags",
        "home-projects",
        "selected-projects",
        "mailto",
        "map.png",
        "off-glb",
        "glightbox",
        "procloom",
        "linnata.com",
        "doccompile.com",
        "fmcg_forecaster",
        "enterprise_gis",
        "tickflow",
        "grid cards",
    ]:
        print(f"  {key}: {html.count(key)}")
    m = re.search(r"<article[^>]*>(.*)</article>", html)
    art = m.group(1) if m else html
    print("  class home-tags", art.count('class="home-tags"'))
    print("  literal brace", art.count("{ .home-tags }"))
    print("  li", art.count("<li>"))
    print("  email-like", "@" in art)
    for tag in re.findall(r"<[^>]*(?:home-|selected-projects|off-glb|class=\"grid)[^>]*>", art):
        print(" ", tag[:400])
    print("--- imgs ---")
    for tag in re.findall(r"<img[^>]*>", art):
        print(" ", tag[:500])
    print("--- hrefs ---")
    for href in re.findall(r'href="([^"]+)"', art):
        print(" ", href)
    print("--- h ---")
    for tag in re.findall(r"<h[1-3][^>]*>.*?</h[1-3]>", art):
        text = re.sub(r"<[^>]+>", "", tag)
        print(" ", text[:120])
