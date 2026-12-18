# Advent of Code 2026 🎄

![Advent of Code 2026 — December 1 to 12, at midnight, in Python](images/banner.webp)

My solutions for [Advent of Code 2026](https://adventofcode.com/2026), written in **Python**.

> Puzzles unlock every night at **00:00 EST** — from **December 1 to December 12**.
> That's my start time, every night.

## Why this year?

I've wanted to do Advent of Code properly for a while, but school always got in the way.

I completed my bachelor's degree in Computer Science and Software Engineering at UQAM in spring 2026, part-time since fall 2015, while working full-time. This is the first December where I finally have no school — so this year, I can actually do it.

This project is not about racing a leaderboard. It's a personal learning project, done for fun, one puzzle at a time.

## Learning Python — with AI as a mentor

Python is not the language I use every day at work. I use it for personal projects — like my EverQuest loot analyzer — and Advent of Code is a perfect excuse to get better at it: parsing, data structures, algorithms, and writing cleaner, more Pythonic code.

I learn with AI tools (Muse, ChatGPT and GitHub Copilot), the same way I've described on my GitHub profile: as learning companions, not as a shortcut.

---

**Before AI — the pre-ChatGPT reality**

Learning like this is not new for me. Long before ChatGPT, I was
already doing exactly this, for fun, on my own time.

Back then, I built web projects in PHP just because I loved it.
When I got stuck, my tools were Google and Stack Overflow —
rest in peace — reading other people's questions, answers and
examples until it finally clicked. It worked, but it could take
hours to find the one explanation that actually made sense to me.

---

**What AI changes for me**

AI doesn't replace that curiosity. It speeds it up.

Instead of searching through ten pages hoping to find the right
thread, I can now ask *why*, get an explanation adapted to my
exact problem, and understand things faster — so I can get back
to building.

---

My rules for myself:

1. **Try first.** Read the puzzle, work on the example by hand, and make a real attempt on my own.
2. **Ask for explanations, not just answers.** If I'm stuck, I ask *why* an approach works — a data structure, an algorithm, a Python trick — so I actually learn it.
3. **Write / rewrite the solution myself.** I don't keep code I can't explain line by line.
4. **Take notes.** Every day gets a short note: what I tried, what blocked me, and what I learned.
5. **No leaderboard pressure.** Since 2025, Advent of Code has no global leaderboard and runs for 12 days. That fits my goal perfectly: finish, learn, and enjoy it.

If AI helped me understand a concept on a given day, I'll say so in that day's notes. Transparency is part of the learning.

## Goals

- [x] Solve all 12 days, Part 1 and Part 2 — 24 stars ⭐
- [x] Start each puzzle at midnight, like a real advent calendar
- [x] Get more comfortable with Python: `collections`, sets, dicts, recursion, BFS/DFS, grids, parsing
- [x] Keep every solution readable, with the least magic possible — named variables over clever one-liners
- [x] Write a short recap of what I learned after December 12

## Repository structure

```
advent-of-code-2026/
├── README.md
├── images/
│   └── banner.webp      # banner used at the top of this README
├── create_day.py        # scaffolds a new dayXX/ folder
├── template/
│   └── solution.py      # my daily starting template
└── day01/
    ├── solution.py
    ├── example.txt      # the example from the puzzle text
    ├── input.txt        # my personal input — not committed (see .gitignore)
    └── notes.md         # what I tried / learned that day
```

## How to run a solution

```bash
# Create today's folder (e.g. Day 1)
python create_day.py 1

# Add your example and your personal input, then run:
python day01/solution.py
```

Each `solution.py` runs Part 1 and Part 2 against the example first, then against the real input.

## Progress

**Finished December 17, 2026 — 24/24 stars.** Day 12's final star required
going back to finish Day 7 Part 2 first.

| Day | Part 1 | Part 2 | What I learned |
|-----|:------:|:------:|----------------|
|  1  |   ⭐   |   ⭐   | Guard legitimate absences, let abnormal ones fail fast |
|  2  |   ⭐   |   ⭐   | Mutation vs rebinding, `remove(value)` vs `pop(index)`, `.copy()` |
|  3  |   ⭐   |   ⭐   | Grid geometry, rotating a vector `(dr, dc) -> (dc, -dr)` |
|  4  |   ⭐   |   ⭐   | Periodicity with `i % k`, remembering the first known letter per slot |
|  5  |   ⭐   |   ⭐   | Level-by-level exploration with set deduplication — my first BFS |
|  6  |   ⭐   |   ⭐   | Graph degrees, symmetrizing neighbors, trying all 8 symmetries |
|  7  |   ⭐   |   ⭐   | Propagation, then simultaneous equations: Gaussian elimination with `Fraction`. A dict keyed by name silently drops repeated definitions — 159 of 802 equations |
|  8  |   ⭐   |   ⭐   | Tracing backwards instead of building forwards, `isqrt` jumps |
|  9  |   ⭐   |   ⭐   | Constraint deduction + backtracking; degree 2 everywhere is necessary, not sufficient |
| 10  |   ⭐   |   ⭐   | Recursive DFS, joint-state BFS (23 GB!), then A* |
| 11  |   ⭐   |   ⭐   | A mini-assembler run forwards, then backwards with interval arithmetic — 128 trillion starting values |
| 12  |   ⭐   |   ⭐   | Fractal rooms: never build the map, compute door-to-door costs level by level (BFS, then Dijkstra) |

The full story, day by day, is in each `dayXX/notes.md` — what I tried,
what blocked me, and what I learned, including where AI mentoring helped.

## Private leaderboards

There is no global leaderboard anymore — and that's fine with me.

I'm playing on two private leaderboards, just for fun and motivation:

- One with friends from my UQAM days
- One of my own, shared privately with friends

The join code for my leaderboard is shared privately only — it is **not** published in this repository. If we're friends and you want in, just ask me.

## About me

I'm Benoît Mignault, from Montréal, Québec. I work at Vidéotron since September 2006, and I build personal projects in my free time — web tools in PHP / React, golf and poker statistics, investment tracking, and Python tools.

My personal projects are how I stay curious and keep learning.

- Website: https://benoitmignault.ca
- GitHub: https://github.com/benoitmignault

**My web projects — the 2.0 versions:**

- [Golf League Montérégie](https://golf.benoitmignault.ca/league-monteregie/) — my golf league site
- [Poker Tournament Timer (2.0)](https://poker.benoitmignault.ca/timer-poker/) — timer for our Friday poker tournaments
- [Poker Night Stats (2.0)](https://poker.benoitmignault.ca/stats-poker/) — statistics from our Friday poker nights, tracked since 2011

---

*Puzzle texts and inputs belong to Advent of Code (Eric Wastl). This repository only contains my own solutions and notes — puzzle inputs are not committed.*
