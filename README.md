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

## Design skills / Дизайн-навыки

`auditdesign` and `design-director` also name three skills that are not published here because they retell third-party material without a redistribution license: `nng-ux` (articles of Nielsen Norman Group, https://www.nngroup.com/articles/), `bureau-layout` (Bureau Gorbunov course and Edward Tufte's book) and `web-balash-ui-site-design` (public posts of @web_balash). Where they are mentioned, they are marked as external with a link to the source.

`auditdesign` и `design-director` также называют три навыка, которые здесь не опубликованы, потому что пересказывают чужие материалы без лицензии на распространение: `nng-ux` (статьи Nielsen Norman Group, https://www.nngroup.com/articles/), `bureau-layout` (курс Бюро Горбунова и книга Эдварда Тафти) и `web-balash-ui-site-design` (публичные материалы @web_balash). В тексте они помечены как внешние, со ссылкой на первоисточник.

Third-party skills keep their upstream license and attribution in `LICENSE` and `NOTICE.md` inside the skill folder.

Сторонние навыки сохраняют лицензию и атрибуцию первоисточника в `LICENSE` и `NOTICE.md` внутри папки навыка.

## Usage / Использование

Point an agent at a skill file, or copy the skill into the agent's skills directory. The agent should follow the methodology in `SKILL.md` when the skill's `description` matches the user's request.

Укажите агенту файл навыка или скопируйте навык в каталог навыков агента. Агент следует методологии из `SKILL.md`, когда `description` навыка соответствует запросу пользователя.
