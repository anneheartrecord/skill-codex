[中文](./README.md)

# de-ai-flavor

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Language](https://img.shields.io/badge/language-Markdown-lightgrey.svg)
![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-orange.svg)

A Claude Code skill that strips AI tone from drafts, tweets, and Markdown — and rewrites them in your own voice.

## What this skill fixes

AI-written prose has a few telltale fingerprints:

- Symmetric paragraphs, parallel triples, perfectly balanced lists
- Glue words everywhere: however, therefore, in conclusion, moreover
- Every paragraph ends on a polished aphorism
- The whole piece floats at concept level — no concrete detail
- Numbered lists + summary tables doing the thinking for the reader

Put them together and any reader smells the machine. This skill scans for all six classes of issues, then rewrites against five forced actions.

## Flow

```
Draft ──► Step 0  Load the style profile
       │
       ▼
       Step 1  Diagnose 6 AI-tone problems
       │
       ▼
       Step 2  Apply the 5 forced rewrite actions (A–E)
       │
       ▼
       Step 3  Check abstract↔concrete alternation
       │
       ▼
       Step 4  Output a before/after diff
       │
       ▼
       Step 5  Wait for user confirmation before overwriting
```

## The 5 forced actions

- **A. Open with a concrete scene** — a date, a number, a feeling, a thing that happened. Not an abstract topic sentence.
- **B. Break symmetry** — anywhere three or more items line up in parallel, kill at least one. Let the structure be uneven.
- **C. Insert "I"-breaks in every paragraph** — hesitation, self-deprecation, contradiction, revision. A paragraph that reads clean reads fake.
- **D. Don't end on a punchline** — let the last line settle, not peak.
- **E. Delete transition words** — however, therefore, moreover, in conclusion, what's more, worth noting.

## Abstract-concrete alternation

The deepest tell of AI prose is a **flat abstraction level**. Real writers oscillate: idea → detail → idea → detail.

Tag every paragraph after rewriting: abstract or concrete? Two abstract paragraphs in a row means you need to drop in a number, a quote, or an action.

## Install

1. Clone into your Claude Code skills directory:

```bash
git clone https://github.com/anneheartrecord/de-ai-flavor.git ~/.claude/skills/de-ai-flavor
```

2. Create your **personal style profile** (see `examples/style-profile-example.md`), and place it at:

```
~/.claude/projects/<your-project-slug>/memory/writing_style.md
```

3. Edit Step 0 in `SKILL.md` so it points to your style profile path.

## Usage

In Claude Code, just say:

- "Run de-ai-flavor on this"
- "Strip the AI tone"
- "Polish this to sound more like me"

Claude follows the 5-step process, hands you a before/after diff, and waits for explicit confirmation before overwriting the source file.

## What does a style profile look like

Don't copy someone else's. Your profile has to come from 3–5 of your own published pieces.

`examples/style-profile-example.md` is a template — copy the structure, fill in your own.

## Why not just prompt a one-shot rewrite

A single prompt rewrite still leaves AI tone — it just swaps one flavor for another.

This skill forces the model through "diagnose → stepwise edit → alternation check → diff → confirm" because that's how it sees its own AI tics and edits against concrete actions, instead of vibing through a rewrite.

## License

MIT
