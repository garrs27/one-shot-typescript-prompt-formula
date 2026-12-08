# One-Shot TypeScript Prompt Formula

A reusable prompt formula a developer pastes to an AI coding agent to
ship a clean, zero-bug TypeScript app in a single pass.

It sets the agent's role, spells out concrete engineering constraints
(strict typing with no escape hatches, explicit error handling, tests,
and a clean build + lint gate), tells the agent how to verify its own
work and what proof to show before calling the app shipped, and stays
adaptable across projects through placeholders and a short form.

## Run

```sh
python3 main.py
```

This writes the formula to `/output/entry.txt`.
