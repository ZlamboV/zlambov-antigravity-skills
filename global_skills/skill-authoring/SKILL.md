---
name: skill-authoring
description: Rules and algorithms for creating or updating AI Agent Skills using the Progressive Disclosure architecture. Use this whenever the user asks to create a new skill, document a new standard, or structure agent instructions.
---

# Skill Authoring Best Practices

## Strict Rules
* **MUST** utilize a 3-level Progressive Disclosure architecture for every skill: Level 1 (YAML Metadata), Level 2 (`SKILL.md`), Level 3 (`REFERENCE.md` and `scripts/`).
* **MUST** write the `description` in the YAML frontmatter in the **third person** and explicitly define **WHAT** the skill does and **WHEN** to trigger it (e.g., "Use when...").
* **MUST** keep `SKILL.md` highly concise, strictly outlining rules and checklists. Do not include conceptual explanations or long code blocks here.
* **MUST** move complex conceptual explanations, architectural deep-dives, and code examples (The Bad Way vs The Good Way) to a `REFERENCE.md` file.
* **MUST** restrict internal references (links) to exactly 1 level deep from `SKILL.md`. Do not create nested reference chains (`SKILL.md` -> `advanced.md` -> `details.md`).
* **MUST** use English for all skill files to maximize comprehension by AI models.
* **MUST** adopt the "Solve, don't punt" philosophy: if a deterministic script can perform an action (e.g., parsing a specific file format), the skill must provide that executable utility script in a `scripts/` folder rather than instructing the AI to generate the code from scratch.

## Reference Materials
For detailed conceptual explanations of Progressive Disclosure, Degrees of Freedom, and Workflows, see [REFERENCE.md](REFERENCE.md).
