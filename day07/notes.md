# Day 7 - Notes

## What I tried

Part 1: locations are defined three ways — direct coordinates (`is at`), an offset from
another location (`is ... from`), and a midpoint (`is between ... and ...`). My design:
two dictionaries, `positions` for known locations and `pending` for waiting instructions
stored as tagged tuples, `("from", ref, dx, dy)` or `("between", a, b)`. `parse()` returns
both dicts at once. The resolver loops `while "SHOVEL" not in positions`, scanning a
snapshot (`list(pending)`) so entries can be deleted safely during iteration.

For Part 2, I first generalized the resolver into `resolve(positions, pending, target)`,
with `part1` and `part2` as one-line wrappers passing `"SHOVEL"` and `"X"` — no duplicated
loop, the lesson Copilot taught me on Days 4 and 6. Then I ran it on X… and it looped
forever.

## What blocked me

Part 2 is a different animal. In the real input (802 instructions, 898 names), X depends
on Q and PB, which are never individually determined: Q comes only from H, PB only from
PVPN, and neither H nor PVPN is defined anywhere — and that is by design, not a broken
input. Together with my mentor, we verified structurally (names and equations only, no
coordinates): forward resolution reaches 243 names, forward + reverse reaches 299, and X
is never among them. Yet X *is* uniquely determined by all 802 instructions taken as one
simultaneous system of equations — the unknowns cancel out in exactly the combination X
needs. That is the "quantum uncertainty" joke in the statement.

I first closed Day 7 with Part 1 only, on December 7. The plan, stated on December 16
after Day 11: finish Day 12 first, then come back for Day 7 Part 2 — it was never an
abandonment, I just did not want the points before the other leaderboards. On
December 17, after Day 12 Part 1, the statement itself sent me back: "You don't have
enough stars to deliver the supplies. You need 1 more." Day 7 Part 2 was the key to
the last star, so we finished it that same evening.

## How Part 2 was solved

Every instruction is an equation:

- `A is at 123,456` → `A = (123, 456)`
- `B is -2,+8 from A` → `B - A = (-2, +8)`
- `C is between A and B` → `2C - A - B = (0, 0)`

The system is solved by Gaussian elimination, written out explicitly with sparse
dictionaries of coefficients and exact `Fraction` arithmetic — no floats, because the
midpoints divide by 2 over and over and rounding would accumulate. Each equation is
used to express one unknown in terms of the others (a "pivot"); later equations
substitute those expressions in. Unknowns with no pivot are free variables, fixed at
zero at read-back time: X is determined by the system, so its value does not depend
on them. The x and y coordinates travel together through the same elimination.

The trap that cost us a round: my Part 1 `parse()` stores instructions in dictionaries
keyed by name, so repeated definitions of the same name overwrite each other. The real
input has 802 instructions but only 643 unique defined names — 159 equations were
being silently dropped, and with them, everything that determines X. The first run
returned `0,0`: X had no pivot and fell into the free variables fixed at zero. The fix
was a separate `parse_instructions()` that keeps every line, duplicates included, as a
list. With all 802 equations in, X gets its pivot and the answer falls out.

Verification before the real input: the same machinery, asked for `SHOVEL` on the
example, returns `10185,13797`, the known Part 1 answer. The example has no X, so the
example step for Part 2 is commented out in `main()`.

## What I learned

- Returning several values from a function and unpacking them (`positions, pending = parse(data)`) — PHP does not do this cleanly.
- Never modify a collection while iterating over it: iterate over a snapshot (`list(pending)`), modify the original. I hit the `RuntimeError: dictionary changed size during iteration` myself.
- `del` and `pop` on a dict, `remove` and `pop` on a list, and what each one returns (or not).
- The stopping condition is the goal itself, never "nothing left pending" — decoy instructions (G, defined from the never-defined H) can never resolve.
- An algebra refresher along the way: an equation is a balance, substitution replaces a name by what it equals, and Gaussian elimination is substitution done systematically.
- A dictionary keyed by name silently drops repeated definitions. When every line counts — here, every equation — keep a list. 802 instructions, 643 unique names: the 159 "duplicates" were the whole point.
- Free variables fixed at zero are only safe for quantities the system actually determines. `0,0` was the tell that X was not among them yet.
- Exact arithmetic with `Fraction` when divisions repeat: same instinct as the Day 11 intervals, never let rounding or explosion eat the answer.

## AI help used (if any)

Part 1: about 80% me / 20% mentoring. The two-dict design, the three-case parse and the
resolution loop are mine; mentoring covered spot corrections (an `int()` applied to names
in the `between` case, a missing tuple tag, where to split the offset) and the docstrings.

Part 2: guided assembly on the evening of December 17, after Day 12. My mentor verified
the structure of the system back on December 7, explained why plain resolution can never
reach X, and provided the elimination code with inline comments, which I integrated into
my own file structure — including catching that `part2` had to receive the instruction
list, not the parsed dicts. The `0,0` result and the pivot diagnostic were worked through
together; the duplicate-definition trap was found from the counts (802 lines in, 643
definitions kept).