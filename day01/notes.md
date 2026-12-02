# Day 1 - Notes

## What I tried

I already knew what I wanted to do before writing any code: count the
occurrences of each ID with a dictionary (key = the ID, value = how
many times it appears), sort by frequency, and multiply the top 3.
Part 2 turned out to be the same code with `reverse=False` for the
3 least frequent. The logic was never the problem — I found the
puzzle easy.

## What blocked me

Python syntax, mostly from memory loss. I didn't remember exactly
how to iterate a list, test if a key exists in a dictionary, or sort
a dictionary by value instead of by key.

## What I learned

- `in` tests if a key exists in a dictionary; the increment pattern
  `if key in dict: +1, else: = 1` (or `.get(key, 0) + 1`).
- `sorted()` with a small named helper function (`par_frequence`)
  that returns `paire[1]` to sort pairs by frequency, `reverse=True`
  or `False` for descending / ascending.
- Type annotations in Python are documentation, not enforcement.
- From Copilot's review of my PR: a file that is gitignored
  (`input.txt`) must be loaded defensively — on a clean clone it
  doesn't exist, and an eager read crashes before the example runs.

## AI help used (if any)

Muse as a mentor: French translations of the puzzle statements,
and syntax reminders with explanations (dictionary counting,
`sorted()` key functions, type annotations) — no solution code
copied; I typed and assembled everything myself. GitHub Copilot
reviewed my pull request; two of its comments led to real fixes
(input file guard, parser docstring).