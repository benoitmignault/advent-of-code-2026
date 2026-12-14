# Day 10 — Icy Expanse — Notes

## What I tried

Part 1: parse the input into regions (lists of lines, split on blank lines), find each
robot's starting position, compute its shortest distance to a shelter, sum per region,
multiply between regions. My data structure was a list of dictionaries, one per region,
keyed by robot position `(row, col)` with the distance as value.

For the distance itself, I chose my own idea over the suggested BFS: a recursive DFS,
one candidate at a time, closing the path behind me — mark each cell on entry, unmark
it on exit so other candidates can pass, keep the minimum over all paths that reach a
shelter, return `None` for a dead end. It validated on the example (48384) and answered
the real input quickly. First robot: 8, as expected.

Part 2 (broadcast mode): one instruction moves every robot at once, each one only if it
can. I had no idea how to attack it and said so. Guided assembly: a state is the tuple
of all robot positions, one instruction transforms a state into a new state, and the
search looks for the fewest instructions to a state where every robot is in a shelter.

## What blocked me

Part 1: the construction of the recursive function. The mechanism was mine — close the
path, backtrack at a dead end, try the next candidate, keep the best — but writing it
(base case returning 0, the `+1` while unwinding, `None` propagating up, unmarking
before returning) was guided assembly. It was only my second recursive function.

Part 2: everything, at first. Then the joint-state BFS exploded on the real input:
region 2 has 12 robots, and the level-by-level exploration ate about 23 GB of RAM.
Deduplicating identical compartments did not help — 12 robots, 12 representatives, no
two compartments alike. The fix was A*: score each state by instructions done plus an
estimate of what remains (the largest individual robot-to-shelter distance, precomputed
by a BFS from the shelters), explore the lowest score first with a priority heap
(`heapq`). The example went from impossible to instant, and the real input answered
fast the next morning.

## What I learned

- `zip` pairs parallel lists index by index and silently truncates to the shortest.
  `enumerate` is its cousin: indices zipped with values.
- `region` is a `list[str]` (a list of lines); `regions` is a `list[list[str]]`.
  `(row, col)` is (Y, X), row increasing downward.
- Variable names must say what the structure contains: I rejected `distances` for the
  robot dictionary; `robots` tells the truth.
- DFS, BFS, A*: three search tools, three different wins. DFS retraces one path at a
  time and won Part 1. BFS explores level by level and proves a minimum, but explodes
  when the state space is huge. A* explores by estimated total score and stays exact as
  long as the estimate never overestimates.
- A heap (`heapq`) is a priority queue: `heappop` always returns the smallest score.
  The score in the tuple is used for ordering, then discarded (`_score`).
- `tuple[tuple[int, int], ...]`: the `...` means a variable number of elements.
- A function defined inside another captures its local variables (a closure); I moved
  `estimation` out to module level and passed `distances` explicitly.
- Precomputing a distance map once makes thousands of later questions nearly free.
- Check the scale of the real input before launching a search on it.

## AI help used (if any)

Part 1: mostly mine — parsing, data structure, the DFS choice against the suggested
BFS, wiring `part1` with `zip`. The recursive function's construction was guided
assembly; I would have struggled to write it alone. The rest felt fine.

Part 2: guided assembly, honestly. I understood the pieces afterwards — state,
instruction, heap, estimate — but I would not have found A* on my own, and I will need
to revisit this one. We will come back to it.