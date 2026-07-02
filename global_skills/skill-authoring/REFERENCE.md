# Skill Authoring (Reference)

## The Concept (Progressive Disclosure)
Agent context windows are finite and precious. Not every token has an immediate cost—metadata is pre-loaded, but `SKILL.md` is only read when triggered. 
Progressive Disclosure ensures agents only load what they need, exactly when they need it.

## Degrees of Freedom
Match the strictness to the task:
* **High Freedom:** Text-based guidance (e.g., code review criteria).
* **Medium Freedom:** Pseudocode or templates.
* **Low Freedom:** Specific execution scripts (`python scripts/migrate.py`). Do not let the agent invent code if an exact sequence is required.

## Workflows and Feedback Loops
For complex tasks, write explicit checklists that the agent can copy into its internal thought process. Implement feedback loops (e.g., "Write Code -> Run Validator -> If Error, Fix & Repeat").

## Naming Conventions
* Use lowercase letters and hyphens.
* Prefer gerund form (`processing-pdfs`) or noun phrases (`pdf-processing`).
* Do not use reserved words like `claude` or `anthropic`.

## Example Structure
```text
skill-name/
├── SKILL.md              # Main instructions (loaded when triggered)
├── REFERENCE.md          # Explanations and code examples (loaded as needed)
└── scripts/
    └── utility.py        # Executable script (executed, not loaded into context)
```
