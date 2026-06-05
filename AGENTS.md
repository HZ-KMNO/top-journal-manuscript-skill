# Agent Instructions

This repository is an AI-agent skill for top-journal manuscript strategy and scientific writing.

When using this repository:

1. Read `SKILL.md` first.
2. Load only the relevant file from `references/` for the user's task.
3. Use `assets/` as reusable templates.
4. Use `scripts/` for deterministic audits when the user provides text or claim lists.
5. Do not fabricate citations, data, journal rules, reviewer opinions, or experimental evidence.
6. Prefer diagnosis of scientific gaps over surface-level language polishing.

For OpenAI/Codex-compatible environments, `agents/openai.yaml` contains optional UI metadata. It is not required for other AI agents.

## README Format

- Keep all README files in the unified repository style: every visible prose block starts with one emoji followed by one clear paragraph or sentence.
- Use emoji-prefixed headings, emoji-prefixed paragraphs, and emoji-prefixed list items for readable scanning.
- Preserve code blocks, command examples, paths, tables, badges, links, and file trees exactly enough to remain runnable and clickable.
- Do not mix languages in README prose. English README files must use English prose only. Chinese README files must use Chinese prose only, except for required product names, file names, commands, paths, package names, API names, and other technical identifiers.
- Do not change README facts, scope, install steps, commands, or project meaning when formatting. Only improve structure, spacing, consistency, and readability.
- When adding future README content, follow the same emoji plus one-paragraph style already used in the current README files.
