# -*- coding: utf-8 -*-
"""Разбор Wordstat-файла: белый список (плюс) и чёрный (помечено 'я' + минус-слова)."""
import json, openpyxl, re, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "wordstat.xlsx"   # выгрузка Wordstat
OUT = sys.argv[2] if len(sys.argv) > 2 else "keywords.json"
wb = openpyxl.load_workbook(SRC, data_only=True)

white = {}   # фраза -> частотность
black = set()
black_words = set()

for name in wb.sheetnames:
    ws = wb[name]
    low = name.lower()
    if "плюс фразы" in low:
        for r in ws.iter_rows(min_row=3, values_only=True):
            if r[0] and isinstance(r[0], str):
                f = r[0].strip().lower()
                white[f] = max(white.get(f, 0), int(r[1] or 0))
    elif "минус фразы" in low:
        for r in ws.iter_rows(min_row=3, values_only=True):
            if r[0] and isinstance(r[0], str):
                black.add(r[0].strip().lower())
    elif "минус слова" in low or name == "Слова":
        for r in ws.iter_rows(min_row=2, values_only=True):
            if r[0] and isinstance(r[0], str):
                black_words.add(r[0].strip().lower())
    elif name in ("Фразы", "плюс слова"):
        continue
    else:
        # листы вида "998 печать каталогов": колонка B == 'я' => запрещено
        for r in ws.iter_rows(min_row=3, values_only=True):
            if not r or not r[0] or not isinstance(r[0], str):
                continue
            phrase = r[0].strip().lower()
            mark = str(r[1]).strip().lower() if len(r) > 1 and r[1] is not None else ""
            freq = 0
            for cell in r[1:]:
                if isinstance(cell, (int, float)):
                    freq = max(freq, int(cell))
            if mark == "я":
                black.add(phrase)
            elif r[0] and "Запросы" not in r[0]:
                white[phrase] = max(white.get(phrase, 0), freq)

# фразы из "Фразы" (лист минус-фраз без частот)
ws = wb["Фразы"]
for r in ws.iter_rows(min_row=2, values_only=True):
    for c in r:
        if isinstance(c, str) and c.strip():
            black.add(c.strip().lower())

# всё, что помечено чёрным, вычищаем из белого
white = {k: v for k, v in white.items() if k not in black}

json.dump({"white": white, "black": sorted(black), "black_words": sorted(black_words)},
          open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print("белых фраз:", len(white))
print("чёрных фраз:", len(black))
print("чёрных слов:", len(black_words))
print("\nТОП-40 белых:")
for k, v in sorted(white.items(), key=lambda x: -x[1])[:40]:
    print(f"  {v:>6}  {k}")
