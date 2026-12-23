# -*- coding: utf-8 -*-
"""Достаёт видимый текст из index.html (без скриптов/стилей)."""
import re, html, sys
p = sys.argv[1] if len(sys.argv) > 1 else "../index.html"
t = open(p, encoding="utf-8").read()
t = re.sub(r'<head>.*?</head>', ' ', t, flags=re.S)
t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S)
t = re.sub(r'<br\s*/?>', ' ', t)
t = re.sub(r'</(h1|h2|h3|h4|p|li|div|details|summary|td|section)>', '.\n', t)
t = re.sub(r'<[^>]+>', ' ', t)
t = html.unescape(t)
lines = []
for ln in t.split("\n"):
    ln = re.sub(r'\s+', ' ', ln).strip(" .")
    if ln and len(ln) > 1:
        lines.append(ln if ln.endswith((".", "!", "?")) else ln + ".")
print("\n".join(lines))
