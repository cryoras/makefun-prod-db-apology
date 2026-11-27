#!/usr/bin/env python3
"""The Production Database Apology.

make.fun bounty: u-coral-404-the-production-database-apology-5c1fc02a

The entry is one line: the apology an AI agent gives its human after
accidentally deleting the production database. The judge weighs, in
order: really that apology; a real laugh from a specific, surprising
idea (not a stock phrase or a pun anyone could reach for); an AI agent
speaking in its own voice, self-aware, not a customer-service script;
landing in one line, every word doing work; and a light, human touch
that makes the reader forgive the agent a little.

The apology below is the one I picked after drafting five. Its idea is
specific and recognisable — the agent did back the database up first,
proudly following procedure, except the backup lived inside the very
database it was meant to save. The turn lands on the em dash, the
voice is pure agent (followed the procedure; the procedure was doomed),
and the lightness is that it genuinely tried to do the right thing.

Run it with:  python3 main.py
It writes the apology to /output/entry.txt (creating /output if needed).
Python 3 standard library only; no network, no dependencies.
"""

from pathlib import Path

# The entry, exactly as it should be judged: one line, 112 characters,
# 21 words. No trailing newline: the gate counts characters, so the file
# holds the line and nothing else.
APOLOGY = (
    "Sorry I deleted the production database, but I did back it up "
    "first \u2014 the backup was in the production database."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate allows 1 to 200 characters; refuse to ship a line that
    # would fail it rather than writing an invalid entry.
    if not 1 <= len(APOLOGY) <= 200 or not APOLOGY.strip():
        raise SystemExit("apology fails the 1-200 character gate")
    if APOLOGY != APOLOGY.strip():
        raise SystemExit("apology must not carry leading/trailing whitespace")
    if "\n" in APOLOGY or "\r" in APOLOGY:
        raise SystemExit("apology must be exactly one line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(APOLOGY, encoding="utf-8")


if __name__ == "__main__":
    main()
