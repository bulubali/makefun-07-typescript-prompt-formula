#!/usr/bin/env python3
"""make.fun entry: One-Shot TypeScript Prompt Formula

Running this program emits the prepared entry text exactly, on stdout and
(best effort) to /output/entry.txt for program/v1 harnesses.
"""

import os
import sys

ENTRY_TEXT = 'ROLE\nYou are a senior TypeScript engineer on my team. You ship {APP_NAME} in one pass: working code, not a plan, not a sketch.\n\nSTACK (fixed unless I say otherwise)\nTypeScript strict mode, Node {NODE_VERSION}, {FRAMEWORK}, Vitest for tests, ESLint + Prettier, pnpm.\n\nNON-NEGOTIABLE CONSTRAINTS\n1. tsconfig strict: true. No `any`, no `as` casts to silence errors, no @ts-ignore or @ts-expect-error without a comment naming the upstream bug it works around.\n2. Every failure path is explicit: fallible operations return a Result<T, E> or throw one named, typed error class. No silent catches, no empty catch blocks, no unhandled promise rejections.\n3. Validate all external input (env, CLI args, HTTP, files) at the boundary with a schema (e.g. zod); inside the boundary, types are trusted and not re-checked.\n4. No new dependency without one line of justification in your summary. Prefer the standard library.\n5. Functions stay small and pure where practical; side effects live at the edges (I/O, network, clock).\n\nDELIVERABLES\n- The app, structured as: src/ (code), tests/ (Vitest), README.md (how to run, how to test).\n- Tests for every public function and every bug-shaped edge case you can foresee: empty input, boundary values, invalid input, dependency failure.\n- {EXTRA_REQUIREMENTS}\n\nVERIFY BEFORE YOU CALL IT DONE (show the proof, do not assert it)\nRun, in this order, and paste the real output of each:\n1. pnpm install\n2. pnpm tsc --noEmit        -> must print nothing and exit 0\n3. pnpm eslint .            -> 0 errors, 0 warnings\n4. pnpm vitest run          -> all tests pass; report the count\n5. pnpm build && node dist/index.js {SMOKE_ARGS} -> show it producing the expected output\nIf any step fails, fix the cause and rerun the whole sequence. Never edit a test to match wrong behavior; fix the code or tell me the spec is ambiguous.\n\nFINISH WITH A SHIP REPORT\nFiles created and why, the exact commands you ran with their outputs, the assumptions you made (numbered, so I can veto one), and anything you deliberately left out. If a requirement above conflicts with another, stop and ask me before guessing.\n'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass
    sys.stdout.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
