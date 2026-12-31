# skills

Reusable AI agent skills library. Each skill is a self-contained methodology an agent can load and follow.

Библиотека переиспользуемых навыков для AI-агентов. Каждый навык — самостоятельная методология, которую агент может загрузить и выполнить.

## Layout / Структура

```
skills/
  <slug>/
    SKILL.md
```

Every skill lives at `skills/<slug>/SKILL.md`. The file starts with YAML frontmatter (`name`, `description`) and then the full methodology.

Каждый навык лежит в `skills/<slug>/SKILL.md`. Файл начинается с YAML-frontmatter (`name`, `description`), дальше — полная методология.

## Skills / Навыки

| Name | Path | Description |
|------|------|-------------|
| `agent-map-diagnostics` | [`skills/agent-map-diagnostics/SKILL.md`](skills/agent-map-diagnostics/SKILL.md) | Interview-driven map of 3–5 AI agents from real process pains, plus a 3-wave plan and a 1–2 hour first step. / Карта 3–5 агентов по болям из интервью, план из 3 волн и первый шаг на 1–2 часа. |
| `auditdesign` | [`skills/auditdesign/SKILL.md`](skills/auditdesign/SKILL.md) | Audit a UI, spreadsheet, website, or document against the criteria of several design skills, build a findings matrix, apply compatible fixes on a copy, and surface only genuine conflicts to the user. / Аудит интерфейса, таблицы, сайта или документа по критериям нескольких дизайн-навыков: матрица находок, применение совместимых правок на копии, пользователю — только настоящие противоречия. |
| `meta-prompt` | [`skills/meta-prompt/SKILL.md`](skills/meta-prompt/SKILL.md) | Write or improve a prompt, system instruction, or agent role with minimal questions, expert-role decomposition, and anti-hallucination checks. / Написать или улучшить промпт с минимумом уточнений, декомпозицией ролей и защитой от галлюцинаций. |
| `dataset-to-expert` | [`skills/dataset-to-expert/SKILL.md`](skills/dataset-to-expert/SKILL.md) | Turn a video, article, course, or book into a working AI expert: extract a complete step-by-step dataset, then assemble a master prompt. / Превратить источник в AI-эксперта: полная инструкция из материала, затем мастер-промпт. |
| `creative-partner-critic` | [`skills/creative-partner-critic/SKILL.md`](skills/creative-partner-critic/SKILL.md) | Develop a raw idea: extract the unique concept (partner), then stress-test it (critic), and record clarity, confidence, and a decision. / Проработать сырую идею: сначала концепция (партнёр), затем жёсткая критика и решение. |
| `content-machine` | [`skills/content-machine/SKILL.md`](skills/content-machine/SKILL.md) | Turn a note, transcript, or article into Telegram/Threads/Instagram posts or a YouTube script via Ogilvy-style analysis, brief, and format. / Из сырой идеи — посты или YouTube-сценарий: анализ, Большая Идея, бриф, выбранный формат. |
| `glavred` | [`skills/glavred/SKILL.md`](skills/glavred/SKILL.md) | Bring Russian copy to 10/10 on Glavred (purity + readability) via the glvrd.ru API, remove AI-style traces, and weave in Wordstat SEO keywords without hitting minus-phrases. / Довести русский текст до 10/10 по Главреду, убрать следы ИИ-стиля и вписать SEO-ключи Wordstat, не задевая минус-фразы. |
| `ask` | [`skills/ask/SKILL.md`](skills/ask/SKILL.md) | Router that picks the skill, hashtag, or sequence of skills that fits the situation, over every skill currently available. / Роутер: подбирает подходящий навык, хештег или последовательность навыков из всех доступных. |
| `dev-discipline` | [`skills/dev-discipline/SKILL.md`](skills/dev-discipline/SKILL.md) | Iterative development and acceptance standard: one feature per iteration, script before AI, architecture fitness tests, numbered SQL migrations, tech-debt log, golden datasets for LLM features, autotests, live run, and Chrome E2E at three viewports with screenshots. / Стандарт итерационной разработки и приёмки: одна фича за итерацию, «скрипт раньше ИИ», архитектурные тесты, миграции, техдолг, эталонные наборы для LLM, автотесты, живой прогон и E2E в трёх разрешениях. |
| `learn-skill` | [`skills/learn-skill/SKILL.md`](skills/learn-skill/SKILL.md) | Adopt skills from an outside source: list what is available, adapt the chosen ones into self-contained skills, and give each a hashtag. / Импорт навыков из внешнего источника: список, адаптация выбранных и хештег каждому. |
| `notebooklm` | [`skills/notebooklm/SKILL.md`](skills/notebooklm/SKILL.md) | Offload large source corpora and artifact generation (summaries with citations, audio/video overviews, slides, mind maps, flashcards, Deep Research) to NotebookLM / Gemini Notebook via the browser. / Отдать большие корпуса источников и генерацию артефактов NotebookLM через браузер. |
| `safe-install` | [`skills/safe-install/SKILL.md`](skills/safe-install/SKILL.md) | Install or upgrade alongside in a copy, never touch the working setup, smoke-test and compare, prepare backup and rollback, switch only after the user's yes. / Ставить и обновлять рядом в копии, проверять и сравнивать, готовить откат, переключаться только после «да». |
| `sheets-apps-script` | [`skills/sheets-apps-script/SKILL.md`](skills/sheets-apps-script/SKILL.md) | Small serverless systems on Google Sheets + Apps Script, optionally with a Telegram bot and an LLM: trackers, budgets, registries, CRMs, quick MVPs. / Небольшие системы без сервера на Google Таблицах и Apps Script, при необходимости с Telegram-ботом и LLM. |
| `voiceover-script` | [`skills/voiceover-script/SKILL.md`](skills/voiceover-script/SKILL.md) | Write or edit a voiceover script for a presentation, video, reel, or demo before TTS or recording: sync with the screen, timing, and ease of pronunciation. / Дикторский текст для презентации, ролика или демо перед синтезом речи: синхрон с экраном, хронометраж, произношение. |
| `youtube-takeaways` | [`skills/youtube-takeaways/SKILL.md`](skills/youtube-takeaways/SKILL.md) | Watch a public YouTube video for the user: metadata and transcript, breakdown by chapters with timestamp links, arguments, counterarguments, and evidence rating. / Разбор публичного YouTube-видео: расшифровка, выводы по главам с таймкодами, аргументы и оценка доказательств. |
| `apple-design` | [`skills/apple-design/SKILL.md`](skills/apple-design/SKILL.md) | Apple Design from Emil Kowalski's skill set (#apple-ui): gestures, inertia, springs, interruptible transitions, responsiveness. MIT, upstream included. / Apple Design из набора Emil Kowalski (#apple-ui): жесты, инерция, springs, прерываемые переходы, отзывчивость. MIT, оригинал включён. |
| `design-director` | [`skills/design-director/SKILL.md`](skills/design-director/SKILL.md) | Design director (#design): picks and coordinates design skills for a site, UI, visual, or document; full audit from every applicable side without edits. / Дизайн-директор (#design): выбирает и координирует дизайн-навыки для сайта, интерфейса, визуала или документа; полный аудит без правок. |
| `emil-design-eng` | [`skills/emil-design-eng/SKILL.md`](skills/emil-design-eng/SKILL.md) | Design engineering by Emil Kowalski (#kowalski): component behavior, press/hover, tooltips, purposeful animation, timing, details. MIT, upstream included. / Инженерная полировка UI по Emil Kowalski (#kowalski): поведение компонентов, отклик, анимации, тайминги, детали. MIT, оригинал включён. |
| `hallmark` | [`skills/hallmark/SKILL.md`](skills/hallmark/SKILL.md) | Hallmark (#hallmark): distinctive design for new sites and pages, 50 visual themes, composition from real material, tokens and sloplint; audit without changes. MIT, upstream included. / Hallmark (#hallmark): выразительный дизайн новых сайтов, 50 тем, композиция от реальных материалов, sloplint; аудит без изменений. MIT, оригинал включён. |
| `impeccable` | [`skills/impeccable/SKILL.md`](skills/impeccable/SKILL.md) | Impeccable (#impeccable): design and improve UI with shape, critique, audit, polish, harden; typography, responsiveness, states, design system. Apache-2.0, upstream included. / Impeccable (#impeccable): проектирование и улучшение UI: иерархия, типографика, адаптивность, состояния, дизайн-система. Apache-2.0, оригинал включён. |
| `bureau-layout` | [`skills/bureau-layout/SKILL.md`](skills/bureau-layout/SKILL.md) | Audit or fix layout of web pages, slides, PDF, tables, charts and dashboards using layout principles associated with Bureau Gorbunov and Edward Tufte. / Аудит и правка вёрстки страниц, слайдов, PDF, таблиц, графиков и дашбордов по принципам вёрстки Бюро Горбунова и Эдварда Тафти. |
| `nng-ux` | [`skills/nng-ux/SKILL.md`](skills/nng-ux/SKILL.md) | User scenarios and UX acceptance (#nng) based on Nielsen Norman Group articles: navigation, catalogs, forms, errors, accessibility, heuristic evaluation. / Пользовательские сценарии и UX-приёмка (#nng) по статьям Nielsen Norman Group: навигация, каталоги, формы, ошибки, доступность, эвристическая оценка. |
| `web-balash-ui-site-design` | [`skills/web-balash-ui-site-design/SKILL.md`](skills/web-balash-ui-site-design/SKILL.md) | Design, audit or change commercial websites and UI (#web_balash), drawing on @web_balash, Bureau Gorbunov, Norman and Raskin. / Проектирование, аудит и доработка коммерческих сайтов и интерфейсов (#web_balash) с опорой на @web_balash, Бюро Горбунова, Нормана и Раскина. |

## Design skills / Дизайн-навыки

The design skills used by `auditdesign` are published here: `design-director`, `nng-ux`, `bureau-layout`, `impeccable`, `web-balash-ui-site-design`, `apple-design`, `emil-design-eng`, `hallmark`, plus `glavred` for interface copy. `nng-ux`, `bureau-layout` and `web-balash-ui-site-design` are the repository author's own texts based on the ideas of the sources listed in each skill's «Основано на идеях / Sources» section; they do not replace those sources.

Дизайн-навыки, которые использует `auditdesign`, опубликованы здесь: `design-director`, `nng-ux`, `bureau-layout`, `impeccable`, `web-balash-ui-site-design`, `apple-design`, `emil-design-eng`, `hallmark`, а для текстов интерфейса — `glavred`. `nng-ux`, `bureau-layout` и `web-balash-ui-site-design` — самостоятельные тексты автора репозитория, основанные на идеях источников, которые перечислены в разделе «Основано на идеях / Sources» каждого навыка; первоисточники они не заменяют.

`design-director` also names optional skills that are not in this repository (`prezi`, `slides`, `reels`, `narrated-video`, `procedural-film`, `scrollfilm`, `buttons`, `imagegen`, `craft`, `consilium` and others). They are marked there as optional external skills.

`design-director` также называет необязательные навыки, которых в этом репозитории нет (`prezi`, `slides`, `reels`, `narrated-video`, `procedural-film`, `scrollfilm`, `buttons`, `imagegen`, `craft`, `consilium` и другие). Там они помечены как необязательные внешние.

Third-party skills keep their upstream license and attribution in `LICENSE` and `NOTICE.md` inside the skill folder.

Сторонние навыки сохраняют лицензию и атрибуцию первоисточника в `LICENSE` и `NOTICE.md` внутри папки навыка.

## Usage / Использование

Point an agent at a skill file, or copy the skill into the agent's skills directory. The agent should follow the methodology in `SKILL.md` when the skill's `description` matches the user's request.

Укажите агенту файл навыка или скопируйте навык в каталог навыков агента. Агент следует методологии из `SKILL.md`, когда `description` навыка соответствует запросу пользователя.
