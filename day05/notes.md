# Day 5 — Rhythmic Factory

## Part 1

This one went much better than Day 4. The model was mine from the start: this is
not a search problem, it is an EXPLORATION. Starting from 0, you build a tree
level by level — one level per button press, "at most three" meaning levels 0
to 3 are all kept — and at each level, every button is applied to every number
of the previous level.

The parse is mine too: `data.split()` to separate the buttons, then
`token[1:-1]` (slicing) to strip the brackets, giving
`['9', '*9', '/2', '1->9', 'oct', 'bksp']`.

My first idea for avoiding double-counting was a dictionary (key = number,
check if it already exists). The idea was right; what I was missing was the
name of the lighter structure built exactly for that: a **set**. `reached = {0}`
swallows duplicates automatically, and the final answer is just `sum(reached)`.

`apply_button` follows my own written logic for the 6 buttons. Muse's help was
Python vocabulary, not reasoning: `isdigit()` to recognize a plain number,
`oct(value)[2:]` for the octal button, `str(value).replace(a, b)` for the
permutation, `value // 10` for backspace (the "single digit becomes 0" special
case comes free), and the difference between `button[1:]` (end included, used
in apply_button once the brackets are gone) and `token[1:-1]` (end excluded,
used in the parse to skip the `]`).

I also caught a missing piece in Muse's skeleton: the outer loop over the
3 levels was only a comment — the real `for _ in range(3)` had to be added
(the `_` is the convention for a loop variable you intentionally do not use).

My honest estimate of the credit this time: ~70% me, ~30% mentoring —
the mirror image of Day 4 (30/70).

## Part 2

Unlimited presses, but the screen shows at most four digits: a button that
would push the value past 9999 does nothing instead. My first reaction was
the right one: "unknown number of rounds → a `while`?" The loop runs while
a level still produces NEW numbers; the filter `candidate not in reached`
is what guarantees it stops (without it, old numbers would rebuild each
other forever). The 4-digit guard sits right after `apply_button`: a
candidate above 9999 becomes the starting value itself, which the filter
then discards as not new. Solved the same night Part 1 fell.

## Python notions of the day

- **dict vs set**: a dictionary attaches a value to each key (`{9: "[9]"}`);
  a set keeps only the keys (`{0, 9, 81}`) — no duplicates possible, fast `in`
  test. Trap: `{}` is an empty dict; an empty set is `set()`.
- **Slicing**: `s[1:-1]` (end excluded), `s[1:]` (to the end, included),
  `s[2:]` — same "end excluded" rule as `range`.
- `str.isdigit()`, `oct()` and its `'0o'` prefix, `int()` to read digit
  strings back as numbers.
- `while` loops for an unknown number of rounds: loop until a condition,
  not a count. A non-empty list is truthy, an empty list is falsy
  (`while current:`).
- `_` as a deliberately unused loop variable.

## Result

Part 1: ⭐ (night of Dec. 5–6) — Part 2: ⭐ (same night, 00:33)
Day 5 complete: ⭐⭐ — 10 stars total.