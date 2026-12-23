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
| `meta-prompt` | [`skills/meta-prompt/SKILL.md`](skills/meta-prompt/SKILL.md) | Write or improve a prompt, system instruction, or agent role with minimal questions, expert-role decomposition, and anti-hallucination checks. / Написать или улучшить промпт с минимумом уточнений, декомпозицией ролей и защитой от галлюцинаций. |
| `dataset-to-expert` | [`skills/dataset-to-expert/SKILL.md`](skills/dataset-to-expert/SKILL.md) | Turn a video, article, course, or book into a working AI expert: extract a complete step-by-step dataset, then assemble a master prompt. / Превратить источник в AI-эксперта: полная инструкция из материала, затем мастер-промпт. |
| `creative-partner-critic` | [`skills/creative-partner-critic/SKILL.md`](skills/creative-partner-critic/SKILL.md) | Develop a raw idea: extract the unique concept (partner), then stress-test it (critic), and record clarity, confidence, and a decision. / Проработать сырую идею: сначала концепция (партнёр), затем жёсткая критика и решение. |
| `content-machine` | [`skills/content-machine/SKILL.md`](skills/content-machine/SKILL.md) | Turn a note, transcript, or article into Telegram/Threads/Instagram posts or a YouTube script via Ogilvy-style analysis, brief, and format. / Из сырой идеи — посты или YouTube-сценарий: анализ, Большая Идея, бриф, выбранный формат. |
| `glavred` | [`skills/glavred/SKILL.md`](skills/glavred/SKILL.md) | Bring Russian copy to 10/10 on Glavred (purity + readability) via the glvrd.ru API, remove AI-style traces, and weave in Wordstat SEO keywords without hitting minus-phrases. / Довести русский текст до 10/10 по Главреду, убрать следы ИИ-стиля и вписать SEO-ключи Wordstat, не задевая минус-фразы. |

## Usage / Использование

Point an agent at a skill file, or copy the skill into the agent's skills directory. The agent should follow the methodology in `SKILL.md` when the skill's `description` matches the user's request.

Укажите агенту файл навыка или скопируйте навык в каталог навыков агента. Агент следует методологии из `SKILL.md`, когда `description` навыка соответствует запросу пользователя.
