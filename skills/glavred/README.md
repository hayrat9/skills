# Скилл «Главред» + SEO-обогащение

```
SKILL.md        методика: как устроен API, формула балла, порядок работы, содержательный проход 2.5, анти-ИИ проход после 10/10
playbook.md     готовые замены «было → стало», проверенные на живом лендинге
rules.md        справочник правил, выкачанный из API (370 правил, 57 типов)
stopwords.md    что Главред реально подчёркивает — живые примеры по каждому правилу
scripts/
  check.py        балл + список замечаний:  python3 check.py text.txt
  lines.py        построчная проверка вариантов: python3 lines.py blocks.txt
  extract_html.py видимый текст из HTML:   python3 extract_html.py index.html > text.txt
  harvest.py      пополнение базы правил:  python3 harvest.py <url|txt> ...
  build_docs.py   пересборка rules.md и stopwords.md
seo/
  keywords.py     разбор Wordstat: python3 keywords.py wordstat.xlsx keywords.json
  audit.py        аудит страницы:  python3 audit.py index.html keywords.json
data/           сырые правила и словарь стоп-слов; keywords.json собирается из выгрузки Wordstat
```

Быстрый цикл работы над страницей:

```
python3 scripts/extract_html.py index.html > text.txt
python3 scripts/check.py text.txt          # правим, пока не 10.0 / 10.0
python3 seo/audit.py index.html data/keywords.json   # запрещённых фраз должно быть 0
```
