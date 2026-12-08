"""One-Shot TypeScript Prompt Formula — make.fun entry.

Writes the reusable prompt formula to /output/entry.txt.

The formula is the text a developer pastes to an AI coding agent to
ship a clean, zero-bug TypeScript app in a single pass: a role, concrete
engineering constraints (strict typing, no escape hatches, explicit
error handling, tests, build + lint gate), a verification loop with
proof, placeholders for reuse across projects, and a short form.

Deterministic: the same bytes on every run. No network, no secrets,
no environment reads, no dynamic code — everything it writes is in
this file.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP]: [WHAT IT DOES, briefly]. "
    "Rules - non-negotiable: strict mode on; never use `any`, `as`, `!`, `@ts-ignore`, or eslint-disable - type every value, narrow every unknown. "
    "Every failure returns a typed Result or throws a named Error; never swallow an error, never console.log in shipped code. "
    "Test-first: one failing test per feature, then the smallest code that passes it; functions under 20 lines, one job each; cover empty, null, and oversized inputs. "
    "Before done, `npm run build`, `npm test`, and `npm run lint` must all pass with zero errors and zero warnings - fix the code, never weaken a check. "
    "Prove it: paste the full output of all three gates, list each test with what it covers, and name one edge case checked by hand. "
    "If any gate fails, say so and fix it - never call it shipped. "
    "If [WHAT IT DOES] is ambiguous, choose the safest reading and say so. "
    "Short form: keep Role, Rules, Gates, Proof; drop the rest."
)


def main() -> None:
    # Self-check the sealed gate before writing: the entry must be
    # UTF-8 text of 1 to 1000 characters, not only white space.
    if not 1 <= len(FORMULA) <= 1000 or not FORMULA.strip():
        raise SystemExit("formula must be 1-1000 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
