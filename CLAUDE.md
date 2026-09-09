# CLAUDE.md

## Project

**hummbl-ani** — Artificial narrow intelligence taxonomy, evaluation notes, and bounded-domain system design.

Tech: Documentation-focused, Python 3.11+ where applicable

## Commands

```bash
# Setup (Python repos)
python -m venv .venv && source .venv/bin/activate
pip install -e ".[test]"
python -m pytest tests/ -v

# Setup (Node/TypeScript repos)
npm install
npm test
```

## Primitives

| # | Module |
|---|--------|
| 1 | ANI taxonomy definitions |
| 2 | Evaluation criteria for narrow AI |
| 3 | Bounded-domain system design patterns |

## Key Conventions

- Python 3.11+ required (where applicable)
- Apache 2.0 license
- Conventional Commits
- Branch naming: `type/agent/short-desc`
- No AI attribution in commit messages (no Co-authored-by, Generated-by, etc.)
- Never commit credentials, secrets, or runtime tokens
- Provider-neutral governance
