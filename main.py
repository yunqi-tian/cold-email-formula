#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable cold email formula (at most 1000 characters)
to entry.txt in the output directory. Standard library only,
deterministic output.

Design, against the judge's brief: three subject variants that are
distinct in angle (personal, trigger-based, number-led), short
enough for a phone, each carrying a fill-in blank so it reads as
written for one prospect, not blasted. The opener is two sentences:
one proving homework (a specific trigger), one carrying proof with
a number. The single call to action asks for one digit -- reply 1
for the breakdown, reply 2 to close the loop -- so answering costs
the reader less effort than deleting, and the polite exit earns the
replies a hard sell never gets. The follow-up repeats the same
one-digit choice, so the whole formula runs on one mechanism.
"""

import os

FORMULA = """SUBJECT (pick one):
1. [Name], one idea for [company]'s [pain point]
2. Saw [trigger: new hire / launch / expansion] -- quick thought
3. [number]% less [cost] at [company]?

Hi [Name] -- saw [company] [specific trigger: opened a second site / is hiring 3 reps]. Teams at that stage usually hit [pain point] right when [moment it bites]. We helped [similar company] cut [pain point] by [number]% in [timeframe] with [product, 5 words max].

Worth a look? Reply 1 and I'll send the 1-page breakdown. Reply 2 and I'll close the loop -- no follow-ups, promise.

[Your name]
P.S. [Similar company] asked for the same 1-pager last month -- happy to share what they changed first.

FOLLOW-UP (day 3, same thread):
[Name], floating this up once. If [pain point] isn't a priority this quarter, reply 2 and I'm gone. If it is, the breakdown takes 90 seconds to read -- want it?"""


def main() -> None:
    # Gate: entry.txt must be 1 to 1000 characters of UTF-8 text.
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    # Every required piece must survive any edit: subject variants,
    # opener placeholders, the one-digit CTA, and the follow-up.
    for marker in ("SUBJECT", "[Name]", "[company]", "Reply 1",
                   "Reply 2", "FOLLOW-UP"):
        assert marker in FORMULA, marker
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(FORMULA + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
