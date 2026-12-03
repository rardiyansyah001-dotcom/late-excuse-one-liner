"""Funniest Late Excuse: One Sentence, Judged (make.fun).

Writes one original one-sentence excuse for arriving late to a meeting
to /output/entry.txt. No network, no arguments, no side effects.
"""

import os

# The excuse is a single sentence of 103 characters, inside the
# 1-199 character gate, with the twist payoff at the very end.
ENTRY = (
    "Sorry I'm late \u2014 a goose stole my laptop bag at the bus stop "
    "and I had to buy it back with breadcrumbs."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader collects /output as another user: the file must be
    # readable by everyone. Never chmod /output itself (the grader owns it).
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
