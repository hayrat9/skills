---
name: ask
description: >-
  Use when the user asks which skill, hashtag or sequence of skills fits their
  situation, or says #ask: a router over every skill you currently have,
  including ones learned later.
---
# Ask: which skill fits?

Inspired by mattpocock/skills (engineering/ask-matt), but routes over ALL of your skills, not one author's set.

## Steps
1. **Collect the current list, every time** (never rely on a remembered list):
   - your skill catalog (the agent_skills list), plus user-created skills in your skills folder (each subfolder has a SKILL.md; read the frontmatter name and description);
   - the hashtags the user assigned to skills and contexts (search memory with RecallMemory for "hashtag" and read your behavior memory).
2. **Understand the situation.** If the user's goal is unclear, ask one short question; otherwise go on.
3. **Shortlist 1–3 skills** whose descriptions fit. Before stating what a skill does or recommending to skip one, load or read that skill in full: descriptions are only for orientation.
4. **Answer** in the user's language: the recommended skill (as a pill link for user skills, or its name), its hashtag, one sentence on why it fits, and, if several steps are needed, the order to run them in. If nothing fits, say so and offer to learn one (#learn) or write a new skill.
5. Offer to start the first step right away.

## Typical flows (adapt to what actually exists)
- **Idea to built thing:** sharpen by interview (grilling / grill-with-docs, the latter when there is a project folder to keep a glossary and decision records in) → design the interfaces (codebase-design) → build → review → look back on what to improve.
- **Existing codebase upkeep:** survey for weak spots and deepening candidates (codebase-design) → grill the chosen candidate → build.
- **Context switches:** a context hashtag (a service or project tag) means the request is about that integration or project; combine it with a skill tag, e.g. a design tag on a project tag.
- Umbrella tags (e.g. a design tag) group related skills: list every skill under the umbrella with its own tag and suggest which to use.

Keep the answer short: the pick, the tag, why, and the next step.
