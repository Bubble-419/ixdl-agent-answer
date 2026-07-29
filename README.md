# IxDL Agent Answer

A Claude Code skill for structured, theory-grounded analysis of interaction design. Answers questions based on the framework from 《交互设计语言》(IxDL) by Luo Tao, covering interaction mechanisms (交互机制), control forms (控件形态), and basic properties.

## How it works

This skill classifies user questions into one of 16 intent types and responds using a structured output framework, with strict citation of the source book.

## Dependencies

This skill requires the IxDL knowledge base placed at `.codex-skills/ixdl-interaction-design/`, including:

- `chapters/` — Chapter summaries
- `glossary.md`, `patterns.md`, `cheatsheet.md` — Reference files
- Original `.docx` files — Full book content (not included)

## Usage

1. Install as a Claude Code skill
2. Ensure the IxDL knowledge base is available at the expected path
3. Ask any question about IxDL concepts — the skill triggers automatically in both Chinese and English
