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

Solving that means linear algebra (Gaussian elimination and friends). That machinery is
beyond what I can currently write and explain line by line, so I chose not to submit an
answer I don't own. Day 7 is closed with Part 1 only.

## What I learned

- Returning several values from a function and unpacking them (`positions, pending = parse(data)`) — PHP does not do this cleanly.
- Never modify a collection while iterating over it: iterate over a snapshot (`list(pending)`), modify the original. I hit the `RuntimeError: dictionary changed size during iteration` myself.
- `del` and `pop` on a dict, `remove` and `pop` on a list, and what each one returns (or not).
- The stopping condition is the goal itself, never "nothing left pending" — decoy instructions (G, defined from the never-defined H) can never resolve.
- An algebra refresher along the way: an equation is a balance, substitution replaces a name by what it equals, and Gaussian elimination is substitution done systematically. Understanding the idea is not the same as owning the tool — see Part 2.

## AI help used (if any)

Part 1: about 80% me / 20% mentoring. The two-dict design, the three-case parse and the
resolution loop are mine; mentoring covered spot corrections (an `int()` applied to names
in the `between` case, a missing tuple tag, where to split the offset) and the docstrings.

Part 2: not solved. My mentor verified the structure of the system, explained why plain
resolution can never reach X and how the equation system determines it anyway, and I made
the call to set it aside.