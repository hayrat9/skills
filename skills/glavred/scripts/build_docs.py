# -*- coding: utf-8 -*-
"""Собирает rules.md (справочник правил) и stopwords.md (живые примеры) из data/."""
import json, re, html, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data"); OUT = os.path.join(HERE, "..")
R = json.load(open(os.path.join(DATA, "rules_raw.json"), encoding="utf-8"))
S = json.load(open(os.path.join(DATA, "stopwords.json"), encoding="utf-8"))
TABS = {"red": "ЧИСТОТА", "blue": "ЧИТАЕМОСТЬ"}

def ex(desc):
    rows = re.findall(r'<tr>\s*<td>(.*?)</td>\s*<td>(.*?)</td>\s*</tr>', desc or "", flags=re.S)
    cl = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\xa0', ' ').strip()
    return [(cl(a), cl(b)) for a, b in rows if cl(a) or cl(b)]

# группируем правила по имени
g = collections.OrderedDict()
for h in R.values():
    k = (h.get("tab"), h["name"])
    d = g.setdefault(k, {"weight": set(), "penalty": set(), "sd": set(), "ex": []})
    d["weight"].add(h.get("weight")); d["penalty"].add(h.get("penalty") or 0)
    if h.get("short_description"): d["sd"].add(h["short_description"].strip())
    for pair in ex(h.get("description")):
        if pair not in d["ex"]: d["ex"].append(pair)

L = ["# Справочник правил «Главреда»", "",
     f"Выгружено из API glvrd.ru. Уникальных правил: **{len(R)}**, типов: **{len(g)}**.",
     "", "Вес (`weight`) — доля стоп-слова: 100% = целое стоп-слово, 150% = полтора.",
     "`penalty` — прямой вычет из 100-балльной шкалы.", ""]
for tab in ("red", "blue"):
    items = [(k[1], v) for k, v in g.items() if k[0] == tab]
    items.sort(key=lambda x: (-max(x[1]["penalty"]), -(max(w for w in x[1]["weight"] if w is not None) if any(w is not None for w in x[1]["weight"]) else 100), x[0]))
    L.append(f"\n## {TABS[tab]} — {len(items)} типов правил\n")
    for name, d in items:
        ws = sorted(w for w in d["weight"] if w is not None)
        meta = []
        if ws: meta.append("вес " + ("%d%%" % ws[0] if len(ws) == 1 else "%d–%d%%" % (ws[0], ws[-1])))
        pen = max(d["penalty"])
        if pen: meta.append("штраф %d" % pen)
        L.append("### %s" % name)
        if meta: L.append("_%s_" % ", ".join(meta))
        for s in list(d["sd"])[:3]: L.append(s)
        for a, b in d["ex"][:4]:
            if a and b: L.append("- ❌ %s → ✅ %s" % (a, b))
            elif b: L.append("- ✅ %s" % b)
            elif a: L.append("- ❌ %s" % a)
        L.append("")
open(os.path.join(OUT, "rules.md"), "w", encoding="utf-8").write("\n".join(L))

# живые примеры
L2 = ["# Что Главред ловит на практике", "",
      "Собрано прогоном реальных текстов через API. Слева — правило, ниже — фрагменты, которые он подчеркнул.", ""]
for name, d in sorted(S.items(), key=lambda x: -len(x[1]["samples"])):
    L2.append("### %s  _(%s, вес %s)_" % (name, TABS.get(d["tab"], d["tab"]), d.get("weight")))
    if d.get("hint"): L2.append(d["hint"])
    L2.append("`" + "`, `".join(d["samples"][:40]) + "`")
    L2.append("")
open(os.path.join(OUT, "stopwords.md"), "w", encoding="utf-8").write("\n".join(L2))
print("rules.md и stopwords.md собраны:", len(g), "типов,", len(S), "с примерами")
