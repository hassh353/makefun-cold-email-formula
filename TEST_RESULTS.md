# Test Results — cold-email-formula

Competition: `u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde`
Gate: `/output/entry.txt`, UTF-8, 1–1000 characters, not only whitespace.
Judge criteria (RULES.txt): complete reusable formula first, then subject
variants, opener personalization, CTA clarity, follow-up usefulness.

## Runs (2026-12-16)

- First run: `wrote 802 chars to /output/entry.txt`, exit 0, gate asserts
  passed (length, non-whitespace, SUBJECT / opener / 15-minute CTA /
  FOLLOW-UP markers all present).
- Revision 1 (subject 4 sharpened to "[Company] + [result] in
  [timeframe]?", CTA given two concrete day/time options): 827 chars,
  exit 0.
- Revision 2 (trigger placeholder given fill-in examples, day-7 breakup
  line added to the follow-up): `wrote 981 chars`, exit 0. Verified
  `/output/entry.txt` matches the entry below (981 characters, 990 bytes
  with em dashes and trailing newline).

## Final entry (981 / 1000 characters)

> SUBJECT (pick one):
> 1. [First name], quick idea for [Company]'s [pain point]
> 2. Saw [trigger] — worth a look?
> 3. How [similar company] got [result], minus [usual cost]
> 4. [Company] + [result] in [timeframe]?
>
> Hi [First name],
>
> Saw [Company] just [trigger, e.g. "hired 3 reps" / "launched in a new market"] — teams at that stage usually run into [pain point] next. We help [type of team] get [measurable result] in [timeframe]; [similar company] used us to [proof with a number].
>
> Open to a 15-minute look [day] at [time], or [day] at [time]? If it's not a fit, reply "no" and I'll close the loop.
>
> — [Your name], [Product]
>
> FOLLOW-UP (send day 3, same thread):
> [First name], floating this up. If [pain point] isn't a priority right now, a one-word "later" helps me time it right. Either way, here's [useful resource] your team can use free: [link].
> Day 7 breakup: Should I close your file, [First name]? A "yes" is fine — or tell me who owns [pain point] and I'll ask them instead.
