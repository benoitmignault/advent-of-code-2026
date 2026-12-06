# Day 6 - Darkened Airfield

## Part 1

The input is a manual of wire connections between lights. Each line
gives one light and some of its neighbours, but the manual only tells
one side of each wire, so my parse() first had to symmetrize
everything: every mention A-B is stored in both directions, in a dict
of sets. That symmetrization was my own idea - I had sketched it in
my notebook as reverse entries to create before Muse even named it.

From there, the lights form a square grid, and the degree of each
light tells where it sits: 2 neighbours = a corner, 3 = an edge,
4 = the interior. The center is found by exploring the grid level by
level (a while loop, like Day 5 Part 2) from two neighbouring
corners: the center is the only light at distance side - 1 from both
corners. My first attempt picked the OPPOSITE corner as the second
reference, which let the whole diagonal pass the test - my own debug
prints exposed it.

Honest split for Part 1: about 50% me, 50% mentoring. The parse, the
degree signature and the two-exploration model are mine; the
level-by-level machinery and the corner-picking fix were guided.

Answer: 596

## Part 2

This is where the day became genuinely brutal. The rebuilt grid can
be flipped and rotated, so its orientation is unknown. Three anchor
lights have imposed coordinates; find the coordinates of light 2026.

New machinery, all of it advanced for me: rebuilding every light's
relative position from two distance maps (triangulation formulas),
the 8 orientations of a square grid (4 rotations x a flip - a fact I
simply did not know), and the translation step: aligning light 1 on
its target gives a shift (dx, dy) that must then place lights 2 and
3 exactly on theirs. The sentence that finally unlocked it for me:
my grid plus the right rotation, then I move the whole grid into the
puzzle author's coordinates and compute the difference from light 1.

Traps of the day: a VS Code suggestion that looked perfectly sensible
but tested the anchors from inside the loop that was still filling
the dict (KeyError: 1) and forgot the translation entirely. We ended
up assembling part2 block by block, testing each block on the
example before adding the next.

Honest split for Part 2: 30% me at most. These are very advanced
notions, far beyond what I could have found on my own. Before AI
mentoring, I would simply have abandoned this day - not for lack of
effort, but because I had no way to even find the concepts involved.
I still typed every line, tested every block, and I can now explain
the orientation-and-translation model in my own words - but the
design was heavily guided, and I am writing that down honestly.

## Python notions of the day

- dict[int, set[int]]: a graph as a dict of neighbour sets
- exploring level by level to get true shortest distances (while)
- math.isqrt for the side of a square grid
- tuple unpacking (r, c = positions[node]) and tuple comparison
- the 8 symmetries of a square, with n = side - 1 as mirror pivot
- a for loop over a KNOWN number of tries (8 senses) vs a while loop
  for an unknown number of levels

## Result

Day 6 complete, both stars. 12 stars total - halfway through the
calendar. The hardest day so far, by far.