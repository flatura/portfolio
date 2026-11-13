import pathlib

needles = [
    "Рендеринг на стороне клиента",
    "Чувствительные данные остаются в браузере",
    "Трансформация недостаточно отличается от хорошего промпта",
]
pages = [
    "site/ru/projects/doccompile/08-decisions-trade-offs-and-risks/index.html",
    "site/ru/projects/doccompile/all-in-one/index.html",
    "site/ru/projects/doccompile/architecture-review/index.html",
    "site/ru/projects/doccompile/demo-pack/index.html",
]
for p in pages:
    text = pathlib.Path(p).read_text(encoding="utf-8")
    print(p)
    for n in needles:
        print(" ", "OK" if n in text else "MISSING", n)

