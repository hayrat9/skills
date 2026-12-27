---
name: learn-skill
description: >-
  Use when the user asks you to learn or adopt skills from an outside source (a
  GitHub repo, a SKILL.md, a doc), or says #learn: list what is available, adapt
  the chosen ones into your own skills, and give each a hashtag.
---
# Learn skills from a source

1. **List.** If the user only gave the source, fetch it (for a GitHub repo: shallow `git clone` on your computer, then read every `SKILL.md` frontmatter) and send a grouped list with each skill's name and a one-line plain-language summary in the user's language. Ask which ones to learn.
2. **Read in full.** For each chosen skill read its `SKILL.md` and every helper file it links to, plus any skill it calls (e.g. a skill that only says "call X and Y" must pull in X and Y).
3. **Adapt, don't copy.** Write each one with UpdateSkill as a self-contained, generic recipe: fold helper files into the body, replace tool names from other agent platforms with your own capabilities (background workers, Shell, connectors), keep the author's core method and wording of key rules, and add a line `Adapted from <source> (<path>)`. Keep user- or project-specific details out. Never include instructions that would widen your access or skip safety checks.
4. **Hashtag.** Give every learned skill a short English hashtag that doesn't clash with existing ones, and put it in the skill's description. If the user groups skills under an umbrella tag (e.g. #design), note the umbrella too.
5. **Remember the tags** in behavior memory, then reply with each skill as a pill link, its hashtag, and one sentence on what it does for the user.
