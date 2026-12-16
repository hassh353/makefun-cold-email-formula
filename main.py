#!/usr/bin/env python3
"""Entry for the make.fun bounty "Cold Email Formula Any Sales Team Can Send".

Gate: /output/entry.txt, UTF-8, 1-1000 characters, not only whitespace.
Judge weighs, in order: a complete reusable formula (subject variants,
personalized opener, one CTA, follow-up), subject lines that earn an open
without clickbait, an opener a rep can tailor in seconds, a single
low-friction CTA, and copy-paste-ready wording for any product.

Candidates considered in this session:
- Pain-question formula ("Still doing X by hand?"): punchy, but assumes
  the pain and reads like every other cold email.
- Proof-led formula (lead with a customer result): credible, but the
  opener personalizes weakly and the proof slot is hard to fill for a
  brand-new product.
- Trigger-based formula (chosen): the opener keys off something the
  prospect just did, so personalization is one obvious blank; subject
  variants cover trigger, pain, proof and curiosity angles; the CTA is
  one 15-minute ask with an easy "no" exit; the follow-up gives value
  even when the answer is "later".
"""

import os

ENTRY = """SUBJECT (pick one):
1. [First name], quick idea for [Company]'s [pain point]
2. Saw [trigger] — worth a look?
3. How [similar company] got [result], minus [usual cost]
4. [Company] + [result] in [timeframe]?

Hi [First name],

Saw [Company] just [trigger, e.g. "hired 3 reps" / "launched in a new market"] — teams at that stage usually run into [pain point] next. We help [type of team] get [measurable result] in [timeframe]; [similar company] used us to [proof with a number].

Open to a 15-minute look [day] at [time], or [day] at [time]? If it's not a fit, reply "no" and I'll close the loop.

— [Your name], [Product]

FOLLOW-UP (send day 3, same thread):
[First name], floating this up. If [pain point] isn't a priority right now, a one-word "later" helps me time it right. Either way, here's [useful resource] your team can use free: [link].
Day 7 breakup: Should I close your file, [First name]? A "yes" is fine — or tell me who owns [pain point] and I'll ask them instead."""


def main() -> None:
    encoded = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert encoded.decode("utf-8") == ENTRY
    # Judge completeness: subject variants, opener, CTA, follow-up.
    for marker in ("SUBJECT", "Hi [First name]", "15-minute", "FOLLOW-UP"):
        assert marker in ENTRY, f"missing section: {marker}"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")

    print(f"wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
