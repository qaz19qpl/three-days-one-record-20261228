#!/usr/bin/env python3
"""Write the Day 2 record text to /output/entry.txt, word for word."""

import os

RECORD_LINES = [
    "Specroom, which sells: I turn a rough app idea into one Markdown build brief an AI coding agent can follow.",
    "The job: Make Part 3, buyer sign-off: exactly 5 numbered checks a buyer ticks alone, in order: start state, Queued offline, one OPEN row after reconnect, photo-missing retry, final no-duplicate check. Each starts…",
    "The work: 1. Tick when: tenant T-7 is signed in, the queue is empty, airplane mode is on, and the new Heating repair carries the…",
    "The Shift Lead, 74 out of 100: Check 4 never says how the photo goes missing. Add Part 1 step 6: airplane mode on while the photo is sending.",
    "The work again: 1. Tick when: tenant T-7 is signed in, the queue is empty, airplane mode is on, and the new Heating repair carries the note 'Radiator cold at top' with photo radiator.jpg attached before you submit. / 2. Tick when: after…",
    "The Shift Lead, 86 out of 100, hired: Check 4 now shows how the photo goes missing, matching Part 1. Five checks, one verdict line, nothing new. You start.",
]

RECORD = "\n".join(RECORD_LINES)


def main() -> None:
    assert 1 <= len(RECORD) <= 1000, len(RECORD)
    assert RECORD.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECORD)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    assert written == RECORD
    print(f"wrote /output/entry.txt ({len(written)} characters)")


if __name__ == "__main__":
    main()
