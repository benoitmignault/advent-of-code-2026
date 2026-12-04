# Day 3 — Foggy Forest

## Part 1 — solved on the morning of December 3, answer 292 ⭐

Reasoning and code done on my own, except for the coding concepts
I had not seen yet:

- First 2D table: `parse()` returns `list[list[str]]` (`splitlines` +
  `for`/`append` loops), accessed as `grid[row][col]` — row first.
- `range`: start included, end excluded (like `i < n` in PHP/C).
- `max_size = min(rows - row, cols - col)` compares the remaining
  distances; `size` is a relative distance that restarts at 1
  at every corner.

## Part 2 — solved on the evening of December 3 ⭐ (Day 3 complete ⭐⭐)

Honestly: I would not have been able to do this one without Muse.
The geometry — rotating a side `(dr, dc)` by 90 degrees gives
`(dc, -dr)` — came from my notebook, but the full assembly was
beyond me: 4 nested loops, the 3 other corners computed at once,
bounds checked before the `#`, the `(0, 0)` guard, and the
double counting.

What I take away from it:

- A square means you actually move: a side `(dr, dc)` that is not
  `(0, 0)`, one 90-degree turn, then 3 corners to validate. Every
  attempt is a direct jump to the corners, never a step-by-step walk.
- Validate the bounds BEFORE reading `grid[...]`: never touch an
  index that has not been validated (same principle as the
  `while position < len(...)` from Day 2).
- A square can be FOUND several times — once per starting corner
  whose side goes down. To count it only once, with no memory:
  impose a canonical corner, the topmost, then the leftmost.
  If the start is the highest of the four, you are sure it has
  not already been counted.
- Tuple comparison `(row, col)`: the row decides first, the
  column only breaks ties.
- Cost of the method: ~45,000 `(dr, dc)` pairs tried per tree on
  a ~150-column input → a few minutes of runtime. Correct, but slow.

## AI help

- Part 1: help limited to the new syntax concepts (2D table,
  `range`, remaining distances). Reasoning and code: on my own.
- Part 2: intensive mentoring from Claude — assembly and
  deduplication. The rotation and the test maps came from
  my notebook.

## Conclusion

Part 1, I reasoned through and coded on my own. Part 2, no — but
it showed me the gap with the people who design and solve this
kind of puzzle: they are smoking the good stuff, tabarnak.