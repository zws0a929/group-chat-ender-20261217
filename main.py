"""Entry for The One Reply That Ends Any Group-Chat Argument.

One message, 25 words or fewer, that ends a heated group chat cold.
The strongest mechanism is a trap: replying itself becomes the losing
move, so silence is suddenly everyone's favourite option.  Candidates
are scored on that trap, mock-official tone, and brevity; the winner
is written to /output/entry.txt.
"""

import os
import re

MAX_WORDS = 25
MAX_CHARS = 280

CANDIDATES = [
    "Official ruling: whoever sends the next message has volunteered "
    "to host, cook, drive, and explain this chat to Grandma.",
    "Motion passed: the next person to reply is bringing snacks, "
    "booking the venue, and apologising to everyone individually.",
    "Court is adjourned. Anyone still typing is now the group "
    "treasurer, effective immediately, no refunds on dignity.",
    "New rule: whoever argues next has to summarise both sides "
    "fairly, in a voice note, while everyone else reacts silently.",
    "Screenshot taken. This thread is now evidence, and the next "
    "message will be read aloud at the next family dinner.",
    "The group has voted: continuing this argument costs one favour, "
    "redeemable by anyone, at the worst possible moment.",
    "Final offer: we settle this like adults, or I add Grandma and "
    "let her read the whole thread from the top.",
    "Thread locked by popular demand: replies now count as "
    "volunteering for airport pickups, forever, including holidays.",
]

TRAP_MARKERS = ("whoever", "next", "volunteer", "effective",
                "now the", "count as", "costs")
OFFICIAL_MARKERS = ("official", "ruling", "motion", "court",
                    "adjourned", "voted", "rule", "evidence")


def word_count(line):
    return len(re.findall(r"[A-Za-z0-9']+", line))


def score(line):
    words = word_count(line)
    if words > MAX_WORDS or len(line) > MAX_CHARS:
        return -1000
    low = line.lower()
    points = 0
    points += sum(7 for w in TRAP_MARKERS if w in low)
    points += sum(5 for w in OFFICIAL_MARKERS if w in low)
    points += 6 if "grandma" in low else 0   # the ultimate escalation
    points += 4 if "explain this chat" in low else 0
    points -= max(0, words - 19)
    return points


def pick():
    best = sorted(CANDIDATES, key=score, reverse=True)[0]
    assert word_count(best) <= MAX_WORDS, best
    assert len(best) <= MAX_CHARS, best
    assert "\n" not in best
    return best


def main():
    line = pick()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    print("%d words, %d chars: %s" % (word_count(line), len(line), line))


if __name__ == "__main__":
    main()
