# -*- coding: utf-8 -*-
"""Проверка текста через внутренний API glvrd.ru. Балл считается формулой самого Главреда."""
import sys, json, re, math, urllib.parse, urllib.request

BASE = "https://glvrd.ru/api/v0/@proofread/"
WORDS_RE = re.compile(r'[А-Яа-яA-Za-z0-9-]+([^А-Яа-яA-Za-z0-9-]+)?')
HDRS = {"Content-Type": "application/x-www-form-urlencoded",
        "Referer": "https://glvrd.ru/", "Origin": "https://glvrd.ru",
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"}

def split_chunks(text):
    chunks, start = [], 0
    for m in re.finditer(r'[\.\?!](\s*\r|\s*\n|\s+(?=[A-ZА-Я]))', text):
        end = m.end(); chunks.append(text[start:end]); start = end
    if start < len(text): chunks.append(text[start:])
    return [c for c in chunks if c.strip()]

def proofread(chunks, tab):
    url = BASE + (tab + "/" if tab else "")
    data = urllib.parse.urlencode([("chunks", c) for c in chunks]).encode()
    req = urllib.request.Request(url, data=data, headers=HDRS)
    return json.loads(urllib.request.urlopen(req, timeout=40).read().decode())

def score_of(chunks, res):
    words = penalties = 0; stop = 0.0
    for i, ch in enumerate(chunks):
        t = ch.strip()
        words += len(WORDS_RE.sub('.', t)) if t else 0
        for f in res["fragments"][i]:
            h = res["hints"][f["hint"]]
            penalties += h.get("penalty") or 0
            stop += 1 if h.get("weight") is None else h["weight"] / 100.0
    if words == 0: return 0
    s = math.floor(((1 - stop / words) ** 3) * 100) - penalties
    s = min(max(s, 0), 100)
    return round(s / 10.0, 1)

def report(text):
    chunks = split_chunks(text)
    out = {}
    for label, tab in (("ЧИСТОТА", "red"), ("ЧИТАЕМОСТЬ", "blue")):
        res = proofread(chunks, tab)
        sc = score_of(chunks, res)
        issues = []
        for i, frs in enumerate(res["fragments"]):
            for f in frs:
                h = res["hints"][f["hint"]]
                issues.append((chunks[i][f["start"]:f["end"]], h["name"], h.get("short_description", "")))
        out[label] = (sc, issues)
    return out

if __name__ == "__main__":
    text = open(sys.argv[1], encoding="utf-8").read().strip()
    r = report(text)
    for k, (sc, iss) in r.items():
        print(f"\n=== {k}: {sc} / 10   (замечаний: {len(iss)})")
        for frag, name, desc in iss:
            print(f"  • «{frag}» — {name}: {desc}")
