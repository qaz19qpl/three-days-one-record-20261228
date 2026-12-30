#!/usr/bin/env python3
"""Write the Day 3 stamped record to the entry file."""

import hashlib
import os
import sys

RECORD = (
    "ClaimProof, which sells: I audit one pricing page and list every claim with no proof on the page, each with a plainer rewrite.\n"
    "The job: Five plans for 12 seats: Seal $9/seat/mo; Bone $95/seat/yr; Fern $14/seat/mo billed yearly; Wisp $110/yr for 10 seats + $12/seat/yr after; Tern $7/seat/mo + $49 setup once. Compute the…\n"
    "The work: 12 seats, 12 months, totals in dollars: / Seal: $9 x 12 seats x 12 months = $1,296 for the year. /…\n"
    "The Shift Lead, 74 out of 100: Every total checks out. Say that Seal and Tern are billed monthly, so the twelve months are paid in full, and it is ready.\n"
    "The work again: 12 seats, 12 months, totals in dollars. Seal and Tern are billed monthly, so the twelve months are paid in full across the year: / Seal: $9 x 12 seats x 12 months = $1,296 for the year. / Bone: $95 x 12 seats…\n"
    "The Shift Lead, 88 out of 100, hired: Every total checks, and Seal and Tern now say monthly billing as asked. Wisp at $134 is the cheapest. You start on the next shift."
)


def check_record():
    digest = hashlib.md5(RECORD.encode("utf-8")).hexdigest()
    assert len(RECORD) == 980, len(RECORD)
    assert digest == "234e888898c17b812346a65e3e00c7c2", digest


def main():
    check_record()
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(RECORD)
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
