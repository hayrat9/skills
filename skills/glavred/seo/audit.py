# -*- coding: utf-8 -*-
"""Проверяет HTML на запрещённые (минус) фразы и слова из Wordstat-файла."""
import json, re, sys, html
KJ = sys.argv[2] if len(sys.argv) > 2 else "keywords.json"
d = json.load(open(KJ, encoding="utf-8"))
black = set(d["black"]); bwords = set(d["black_words"]); white = d["white"]

raw = open(sys.argv[1], encoding="utf-8").read()
txt = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', raw, flags=re.S)
txt = re.sub(r'<[^>]+>', ' ', txt)
txt = html.unescape(txt).lower()
txt = re.sub(r'\s+', ' ', txt)

hits_phr = sorted(p for p in black if p in txt)
words = set(re.findall(r'[а-яёa-z0-9-]+', txt))
hits_w = sorted(bwords & words)

print("Запрещённых ФРАЗ найдено:", len(hits_phr))
for p in hits_phr[:40]: print("   ⛔", p)
print("\nМинус-СЛОВ найдено:", len(hits_w))
print("  ", ", ".join(hits_w))

used = sorted(((v, k) for k, v in white.items() if k in txt), reverse=True)
print("\nБелых ключей вошло точным вхождением:", len(used))
for v, k in used[:40]: print(f"   ✅ {v:>6}  {k}")
