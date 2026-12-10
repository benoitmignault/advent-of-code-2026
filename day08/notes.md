# Day 8 - Notes

## What I tried

Part 1: the input is three "Key: value" lines. My parse splits each line on the first
":" only, strips both sides, and dispatches on the key: "Seed" stays text, "Password
start" and "Password length" are converted with int(). A malformed line or an unknown
key raises ValueError — the file fails fast instead of producing a wrong dict. Result:
{"seed", "pass_start", "pass_length"}. The growth loop then applies the rule with
slicing: at step n, chaine[n-1 : n-1+n][::-1] is appended to the chain, and the password
is sliced out at [pass_start - 1 : pass_start - 1 + pass_length] (statement positions
count from 1, Python indexes from 0).

Part 2 adds 100000000000000 to the start. Building the string is impossible (it would
need ~100 TB), so each of the needed letters is traced backwards instead: every letter
beyond the seed was copied at some step from an older position, through a reversed
block — follow the copies back until you land in the seed.

## What blocked me

The backward trace itself. Once the idea was shown to me on the small example, I worked
the mirror mapping out by hand on paper (position 10 was glued at step 3 and comes from
position 4) and derived the formula source = 2n - j from a table of my own cases. Two
implementation bumps: finding the step by counting 1, 2, 3, ... takes ~14M iterations
per letter (replaced by an isqrt jump plus a small adjustment), and my first assembly
of the isqrt version nested the downward adjustment inside the upward loop — an
indentation bug that crashed on position 10. Caught in review, fixed by making the two
adjustments siblings.

## What I learned

- Slicing has a third slot, the step: [::-1] walks the string backwards and returns the reversed copy.
- Strings are immutable: chaine += bloc rebinds the name to a new string. Mutating the caller's dict in place is a side effect — working on a local variable is cleaner (same family as Day 2's .copy() lesson).
- A formula is found from a table of cases, not from one case: collect (step, rank, source), spot what stays constant (source + j = 2n), then test the candidate on every case.
- Length after step n is len(seed) + n(n+1)/2 — the triangular numbers, i.e. young Gauss's pairing trick from Day 7.
- isqrt inverts the square: instead of searching for n by counting, compute it. And at 10^14 scale, exact integer arithmetic matters — a float sqrt can round to the wrong step.
- In Python, indentation IS the structure: one level too deep changes the meaning, not just the look.

## AI help used (if any)

Part 1: about 85% me / 15% mentoring. The parse design (key dispatch, validations) and
the slicing mechanism are mine — I had derived the slicing the night before, down to
">= start and < end". Mentoring covered docstrings and the local-variable cleanup.

Part 2: about 15% me / 85% guided assembly. I spotted immediately that concatenation
would blow up, and the mirror mapping and the 2n - j formula come from my own paper
table. Everything else — the backward-trace framing, the letter_at assembly and the
isqrt optimization — was guided step by step, and I would not have gotten there alone.
Copilot also flagged the counting loop (valid point); its suggested patch was not
committed as-is (import placed inside the loop, and longueur left undefined for the
line below) — the fix was applied manually instead.