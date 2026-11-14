import re
from pathlib import Path

p = Path("site/projects/procloom/adr/index.html").read_text(encoding="utf-8")
print("EN", re.findall(r'href="[^"]*TickFlow[^"]*"', p)[:3])
print("exists en", Path("site/projects/procloom/discovery/TickFlow_Architecture_Baseline_v0.1/index.html").exists())
print("exists ru discovery", Path("site/ru/projects/procloom/discovery").exists())
