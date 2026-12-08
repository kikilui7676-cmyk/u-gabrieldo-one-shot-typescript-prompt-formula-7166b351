"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula — the text a developer pastes to an
AI coding agent to ship a clean, zero-bug TypeScript app in a single pass —
to $MAKEFUN_OUTPUT_DIR/entry.txt (gate: 1-1000 UTF-8 characters).
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer. One-shot build, clean and zero-bug: "
    "[APP] \u2014 [FEATURES] \u2014 TypeScript, [STACK]. Work in this order: "
    "1) Types first \u2014 define every domain type; `strict: true`; no `any`, "
    "`as any`, `@ts-ignore`, `@ts-expect-error`; every value has a named type. "
    "2) Boundaries \u2014 validate all external input with a schema; reject bad "
    "input with a typed error, never a crash. "
    "3) Logic \u2014 every error path handled explicitly; every promise awaited; "
    "no silent catch, no floating promise. "
    "4) Tests \u2014 unit test every public function and error branch; one "
    "end-to-end happy path. "
    "5) Gates \u2014 `tsc --noEmit`, `eslint --max-warnings 0`, "
    "`prettier --check`, `npm test` must all pass; fix and re-run until green. "
    "6) Proof \u2014 paste the four green outputs; only then say shipped. "
    "Never claim shipped with a red gate. "
    "No stubs, TODOs, or dead code anywhere. "
    "Ambiguous spec? Safest interpretation, flagged. "
    "Reusable: change only [APP], [FEATURES], [STACK]."
)


def _check_gate(text: str) -> None:
    """The bounty gate: entry.txt must be UTF-8 text of 1-1000 characters,
    not only white space. Fail loudly here instead of shipping an entry
    the sealed scorer would refuse."""
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"formula is {len(text)} chars, gate is 1-1000")
    if not text.strip():
        raise ValueError("formula is only white space")


def main() -> None:
    _check_gate(FORMULA)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exact UTF-8 bytes, no trailing newline, no newline translation,
    # so the output is byte-identical on every run and platform.
    with open(path, "wb") as f:
        f.write(FORMULA.encode("utf-8"))
    # Read back and confirm the file holds exactly the formula, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != FORMULA.encode("utf-8"):
        raise ValueError("entry.txt does not match the formula byte for byte")


if __name__ == "__main__":
    main()
