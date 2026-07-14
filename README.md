# ZlamboV Antigravity Skills

A comprehensive Agent Governance Framework designed for Google Antigravity and autonomous AI agents. This repository contains specialized AI agent skills, strict architectural invariants, context saving strategies, mathematical limits, and universal validation scripts to optimize autonomous agent behaviors.

## Features

- **Agent Governance Framework**: Standardized rule sets and protocols for AI agents (SOLID, DRY, KISS, TDD/MVP workflows).
- **Automated Validation Scripts**: Embedded Python scripts (e.g., `task_sizer.py`, `commit_validator.py`, `skill_validator.py`) to enforce rules programmatically.
- **Context Management**: Token-optimized instructions and 3-level progressive disclosure architecture to prevent context inflation.

---

## Installation & Usage

You can use this framework via **Node.js (npx)** for a zero-installation setup, or via **Python (pip)** if you prefer a global CLI installation.

### Option A: Zero-Install via npm (Recommended)
You do not need to install anything globally. Run the command directly using `npx`:

#### 1. Install Global Skills
To copy all global skills and validation scripts to your `~/.gemini/config/skills/` directory:
```bash
npx zlambov-antigravity-skills --global
```

#### 2. Install Project-Specific Templates
To copy project-specific skill templates to your project's `.agents/skills/` directory:
```bash
npx zlambov-antigravity-skills --local /path/to/your/project
```

---

### Option B: Python Installation (Alternative)
If you prefer Python and pip, you can install the package directly from GitHub:

```bash
pip install git+https://github.com/ZlamboV/zlambov-antigravity-skills.git
```

After installation, use the `zlambov-skills` command:
```bash
# Install global skills
zlambov-skills install --global

# Install local project templates
zlambov-skills install --local /path/to/your/project
```

## Contributing / Local Development
To test changes locally without publishing to npm or PyPI:
```bash
# Clone the repository
git clone https://github.com/ZlamboV/zlambov-antigravity-skills.git
cd zlambov-antigravity-skills

# Run the installer locally
node bin/cli.js --global
```
