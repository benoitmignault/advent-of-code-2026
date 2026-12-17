# Day 11 — Sprawling Warehouse

## What I tried

Part 1 was a mini-assembler: one register (`acc`), two instruction forms
(`acc = acc + X` and `acc = X - acc`), each optionally guarded by
`if acc < Y` or `if acc > Y`. I recognized it immediately — I took an
assembler course in winter 2017 with Pep/8, accumulator and all.

My design: `parse()` decodes each line into a fixed 5-position list
`[nb1, operation, nb2, signe, nb3]`, keeping the line faithful as written
(`acc` can sit left or right of the operator) and using `None, None` when
there is no condition. Fixed length means unpacking
`nb1, operation, nb2, signe, nb3 = instruction` always works.

Execution: `acc` starts at 2026, check the condition, apply the operation.
I extracted `appliquer_operation(acc, nb1, operation, nb2)` myself. It
handles the trap of this puzzle: addition does not care about operand
order, subtraction does — `acc = nb1 - acc` is not `acc -= nb1`.

Part 2 reversed the problem: the software actually takes a location ID
and returns an item number, so I had to count how many starting values
produce 2026. My approach: walk the program backwards from the set
`{2026}`, trying two paths per instruction — skipped (condition was
false, value unchanged) and executed (invert the operation, then check
the condition was true on the value *before*). I wrote the inverse
function myself by isolating `acc` in the equation, the same algebra as
`2026 = acc - 359` giving `acc = 2385`.

## What blocked me

- Parsing bugs: numbers left as strings, `isdigit()` refusing negatives
  like `-8`, the condition loop appending everything twice. Fixed by
  testing membership in the known strings (`"acc"`, `"+"`, `"-"`, `"<"`,
  `">"`) and converting everything else with `int()`.
- A name collision: my variable `operation` (the string `"+"`/`"-"`)
  overwrote my function of the same name, giving
  `TypeError: 'str' object is not callable`. Renamed the function
  `appliquer_operation` — variables are nouns, functions are verbs.
- I forgot to apply the operation in the condition-true path. Found it
  myself by tracing `acc` line by line. The duplicate call in two
  branches is what trapped me; I kept my two-call version anyway — it
  works and I understand it.
- Part 2 explosion: my backwards set was correct on the example (40),
  but the real program has 185 instructions and the set of possible
  values exploded to about 1.5 GB of RAM. The real answer is
  128,266,980,259,392 starting values — no set can hold that.

## What I learned

- Unpacking has a name, and fixed-length tuples with `None` for absent
  parts are what make it safe.
- `'str' object is not callable` almost always means a name collision:
  a variable overwrote a function.
- Counting preimages by walking backwards with a set of possible values,
  the mirror of Day 5's forward exploration and Day 8's backward tracing.
- Intervals: when a set of consecutive values explodes, store blocks
  `[debut, fin]` instead of individual numbers. Three gestures —
  merge overlapping blocks, cut blocks at a threshold, shift or flip
  blocks when inverting an operation. The answer is the sum of block
  lengths, exact as long as blocks are merged so nothing is counted
  twice. The `nb1 - acc` case swaps the bounds because subtraction
  reverses order.
- Same lesson as Day 10: check the scale before running a search on the
  real input. Correct algorithm, wrong representation, dead computer.

## AI help

Part 1 was mostly mine: the 5-position design, the parser, the execution,
finding my own missing-call bug, extracting `appliquer_operation`.
Mentoring covered structure validation, `splitlines`/`split` reminders,
tuple syntax, the unpacking name, the name-collision diagnosis, and
docstrings.

Part 2 was about 50% mine up to the explosion: the backwards walk, the
two paths, the inverse function and its algebra were mine, with guided
assembly for the condition block. The interval representation that fixed
the explosion was guided assembly, block by block — merge, cut, shift —
verified on the example (40) before running the real input.