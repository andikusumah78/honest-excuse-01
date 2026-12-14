"""The Honest Excuse: one too-honest excuse for a missed deadline.

Writes the single line to /output/entry.txt, exactly as the grader runs it.
"""

import os

ENTRY = (
    "Sorry it's late: on Tuesday I said 'almost done' when I meant "
    "'almost started', so I spent three days and one all-nighter making "
    "that lie retroactively true — it's done now, and briefly, so am I."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    # Deterministic: same bytes every run, no network, stdlib only.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
