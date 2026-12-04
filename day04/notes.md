# Day 4 — Perilous Pier

## Part 1

I understood the problem model on my own at midnight: you never replace the `?`,
for each barcode you look for the smallest length k whose repetition is compatible
with the known letters, trying the lengths in increasing order, and you add up the
minimums. The architecture of `part1` (loop over the barcodes, add up the
`min_instructions`) is mine.

Where I was completely stuck: how to VERIFY a candidate length. The mechanism came
from intensive mentoring by Muse: the positions split into k groups (position i,
i + k, i + 2k, ... = the same instruction — like reading down a column of a grid
folded into rows of length k), and each group can contain only one known letter:
you remember the first one you meet and judge the following ones against it.

Honest episode: the first version of `is_valid` (compare each letter to its neighbor
at distance k) was WRONG — a `?` between two letters acted as a bridge that hid the
conflict (`o??v???y` returned 1 instead of 5). My test is what exposed it; the fix
(the remembered letter per group) came from Claude. My line-by-line questions (why k
starts at 1, why `len + 1`, the missing `return`, the neighbor bound) and my debug
prints to watch the groups work — that part is mine.

My honest estimate of the credit: ~30% me, ~70% mentoring on Part 1.

## Part 2

The whole document was a single giant barcode: remove the newlines and look for the
minimum just once. Solved in a few minutes, the same morning, reusing `is_valid` and
`min_instructions` as-is — the reward for a Part 1 built in clean pieces. Only new
notion: `"".join(lines)`.

## Python notions of the day

- `range` in all its forms: 1, 2 or 3 arguments; the end is always excluded;
  a negative step counts backwards; `list(range(...))` to see the values.
- `range(slot, len(barcode), k)`: start, excluded end, step — enumerates the
  positions of one group.
- `"".join(lines)`: glue a list of strings back into a single one.
- Putting temporary `print` statements INSIDE functions to watch the mechanism
  work (and removing them before the commit).

## Result

Part 1: ⭐ (morning of Dec. 4) — Part 2: ⭐ (morning of Dec. 4, before work)
Day 4 complete: ⭐⭐ — 8 stars total.