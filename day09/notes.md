# Day 9 - Notes

## What I tried

Part 1: the grid is a list of lists of characters. Each track shape connects in
exactly two directions, so I stored the connections in a dictionary mapping each
shape to a set of direction letters, and the printing costs in a separate
dictionary consulted only when scoring. For every damaged cell, I looked at its
four neighbours: a neighbour pointing at the cell forces that direction, an
obstruction or a neighbour not pointing at it forbids that direction, and a
damaged neighbour says nothing. A shape is a candidate if it contains every
forced direction and no forbidden one. I repeated passes over the grid until a
full pass placed nothing new, because each deduced shape becomes a known
neighbour for the next cells. Outside the grid counts as an obstruction.

Part 2: every damaged cell must be repaired and all tracks must form one single
giant closed loop. Local deduction stalls on cells with two candidates, so I
worked one cell by hand first: trying one candidate forced a neighbour, and
following the circuit showed it closing into a small 6-cell loop, which killed
that hypothesis. That gave me the mechanism: pick a stuck cell, try a candidate
on a copy, re-run the Part 1 deduction to propagate the consequences, and
backtrack when it breaks.

## What blocked me

Part 2 was well beyond my current level. The two-candidate principle took a
while to settle: both candidates respect the local rules, and only the global
single-loop condition can decide between them. My first complete grid scored
646896 instead of 662985 because it contained three separate loops, and my
solver accepted the first complete grid it found. On the real input, the search
also ran far too long: wrong hypotheses were only rejected once the grid was
complete, after exploring a huge subtree.

## What I learned

- `forced.issubset(directions)` means every forced direction must be present,
  not at least one. `directions.isdisjoint(forbidden)` means no shared element.
- Extracting functions pays off twice: `deduire(grid)` returning the grid let
  Part 1 score immediately while Part 2 kept working on the remaining cells,
  and `candidats(grid, row, col)` let the solver ask how many candidates a cell
  has from outside the deduction loop.
- Recursion with backtracking: try a candidate on a copy, propagate, and let
  `None` mean "this path is dead" so the caller tries its next candidate.
- Degree two everywhere is necessary but not sufficient: separate small loops
  also satisfy it. Walking the circuit and counting visited cells is the real
  test, and detecting a prematurely closed loop early prunes the search hard.
- Choosing the stuck cell with the fewest candidates, and failing fast on a
  cell with zero candidates, keeps the branching factor down.

## AI help used (if any)

AI acted as a mentor: French translation of the statements, explanations of new
notions (subsets, recursion, backtracking, pruning), and guided assembly one
block at a time while I typed the code. Honest credit split: Part 1 was about
60-70% me. Part 2 was about 20-30% me for the reasoning - I derived the
try/propagate/verify mechanism by hand - and the rest was guided assembly.
Copilot's PR review correctly caught that Part 2 was tested against the Part 1
example file instead of `example-part2.txt`, plus a few comment typos.