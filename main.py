#!/usr/bin/env python3
"""Generate the make.fun one-liner entry: FIRST-TIME-RIGHT TypeScript prompt formula (v2).

Writes $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: same bytes on every run.
Refuses to emit an entry longer than 1000 characters.
"""

import os
import sys

MAX_CHARS = 1000

ENTRY = """You are a senior TypeScript engineer shipping first-time-right code. Build [APP: habit tracker] for [USER: busy parents] using [STACK: React + Vite], strict mode on.

Hard rules: never use `any`, `as`, `@ts-ignore`, or `!`. Treat external input as `unknown`; narrow it with a type guard. Errors are values: Result<T, E> everywhere, switch on the result, no bare throw in business logic.

Test-first: write the failing test, then the code that passes it.

Mini example -- feature 'reset password': `resetPassword(email: Email): Promise<Result<void, AuthError>>`.

Done gate: run all three, paste every output as proof, zero warnings:
`npm run typecheck`
`npm test`
`npm run lint`

Verify before claiming done: (1) grep finds zero `any`; (2) every error path has a test; (3) gate logs are pasted above."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    if len(text.rstrip("\n")) > MAX_CHARS:
        print(f"entry too long: {len(text.rstrip(chr(10)))} > {MAX_CHARS} chars",
              file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text.rstrip(chr(10)))} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
