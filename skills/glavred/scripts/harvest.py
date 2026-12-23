# -*- coding: utf-8 -*-
"""Пополняет справочник правил Главреда: гоняет корпус через API,
копит правила (rules_raw.json) и реальные примеры стоп-слов (stopwords.json)."""
import json, re, html, time, os, sys, urllib.request, urllib.parse

HDRS = {"Content-Type": "application/x-www-form-urlencoded", "Referer": "https://glvrd.ru/",
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"}
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
os.makedirs(DATA, exist_ok=True)

def proofread(chunks, tab):
    url = "https://glvrd.ru/api/v0/@proofread/" + tab + "/"
    data = urllib.parse.urlencode([("chunks", c) for c in chunks]).encode()
    req = urllib.request.Request(url, data=data, headers=HDRS)
    return json.loads(urllib.request.urlopen(req, timeout=60).read().decode())

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 GlavredStudy/1.0"})
    t = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "ignore")
    t = re.sub(r'<(script|style|table)[^>]*>.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t))

def chunks_of(text, n=380):
    parts = re.split(r'(?<=[\.\?!])\s+', text); out = []; cur = ""
    for p in parts:
        if len(cur) + len(p) < n: cur += " " + p
        else: out.append(cur.strip()); cur = p
    if cur.strip(): out.append(cur.strip())
    return [c for c in out if len(c) > 25]

def load(name, default):
    p = os.path.join(DATA, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default

def save(name, obj):
    json.dump(obj, open(os.path.join(DATA, name), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def run(corpus):
    rules = load("rules_raw.json", {}); stop = load("stopwords.json", {})
    for tab in ("red", "blue"):
        for i in range(0, len(corpus), 20):
            batch = corpus[i:i + 20]
            try: r = proofread(batch, tab)
            except Exception as e: print("skip:", e); continue
            for hid, h in r.get("hints", {}).items():
                if hid not in rules:
                    h["tab"] = tab; rules[hid] = h
            for j, frs in enumerate(r["fragments"]):
                for f in frs:
                    h = r["hints"][f["hint"]]
                    frag = batch[j][f["start"]:f["end"]].strip().lower()
                    key = h["name"]
                    stop.setdefault(key, {"tab": tab, "weight": h.get("weight"),
                                          "penalty": h.get("penalty"), "hint": h.get("short_description", ""),
                                          "samples": []})
                    if frag and frag not in stop[key]["samples"] and len(stop[key]["samples"]) < 60:
                        stop[key]["samples"].append(frag)
            time.sleep(0.15)
    save("rules_raw.json", rules); save("stopwords.json", stop)
    print("правил:", len(rules), "| правил с примерами:", len(stop))

if __name__ == "__main__":
    if len(sys.argv) > 1:                      # свои URL или txt-файлы
        corpus = []
        for a in sys.argv[1:]:
            corpus += chunks_of(fetch(a) if a.startswith("http") else open(a, encoding="utf-8").read())
        run(corpus)
    else:
        print("укажи URL или txt-файлы корпуса")
