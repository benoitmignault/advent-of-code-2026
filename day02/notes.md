# Day 2 - Notes

## What I tried

Part 1: build the path by repeating the pattern (`PATTERN * (len(lines) + 1)`),
then simulate the robot: for each letter of the program, walk the path
one step at a time until reaching that color, and add up the steps.

Part 2: my own idea — since the priority order is the pattern read
backwards (`rvbgyo`), the greedy rearrangement is just grouping the
letters by color in that order: all the `r`, then all the `v`, and so
on. Then `part2` simply calls `part1` on the rearranged program.

## What blocked me

Part 1 was fairly simple to understand once I untangled the path and
the program — at first I had them backwards (the input is the program;
the repeating `roygbv` is the path). My first version also reset the
robot's position for every letter and gave 18 instead of 16 on the
example; my paper notebook had it right (1 + 3 + 6 + 1 + 5 = 16).

Part 2 was more complicated: index management was not obvious.
My cursor kept running past the end of the list (IndexError), and
removing letters while scanning shifted everything under the cursor.

## What I learned

- Two different variables: `position` (absolute, never resets) and
  `steps` (per letter, resets to 0).
- The priority order is the pattern read backwards from the robot's
  current color — and the per-step greedy choice ends up being a
  simple grouping by color.
- `remove(value)` deletes the first occurrence of a value and returns
  nothing; `pop(index)` deletes the element at that exact index and
  returns it.
- Removing while scanning: after a removal, everything shifts left,
  so the cursor must NOT advance, or it skips an element.
- `while position < len(list)` protects the index you are about to
  read; `while len(list) > 0` only says the list is not empty.
- Functions receive a reference to the same list: mutating it inside
  (pop/remove/append) changes the caller's list, so I work on a
  `.copy()`. Reassigning the parameter stays local.

## AI help used (if any)

Muse as a mentor: French translations of both statements, and
explanations of the concepts I asked about (absolute vs per-letter
position, remove vs pop, list mutation and copies, loop conditions).
The grouping-by-priority idea for Part 2 was mine; I typed all the
code myself and validated every example by hand in my notebook first.