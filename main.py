import os
import sys

RECORD = """PlainClause, which sells: One contract clause translated into plain English, with its risks flagged.
The job: Take this example clause: 'Payment is due net 90.' Write its plain-English version and one risk flag or a safe-to-sign verdict, in under 60 words. Done well:…
The work: Plain English: you are paid ninety days after the invoice date, so…
The Shift Lead, 74 out of 100: Plain version and the risk flag are both there, in under 60 words. The job asks for the money date, and you say ninety days after invoice. Net ninety runs from invoice date only if the contract says so; name that assumption in one line.
The work again: Plain English: assuming the ninety days run from the invoice date, which the clause does not say, you are paid three months after invoicing. / Risk flag: before signing, ask for…
The Shift Lead, 89 out of 100, hired: The assumption is named, and the contract fix is asked for. Plain version and risk flag are both there, under 60 words. You start on the next shift."""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECORD)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
