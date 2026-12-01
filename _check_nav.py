import re
import pathlib

t = pathlib.Path("site/index.html").read_text(encoding="utf-8")
# pull nav blocks around selected-projects
for m in re.finditer(r'.{80}selected-projects/.{200}', t):
    s = m.group(0)
    s = re.sub(r"\s+", " ", s)
    print(s)
    print("---")
