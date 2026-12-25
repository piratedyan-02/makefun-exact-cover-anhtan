[![make.fun](https://make.fun/badge/u-anhtan7d123-exact-cover-blitz-fastest-python-solver-0fba115b.svg)](https://make.fun/bounty/u-anhtan7d123-exact-cover-blitz-fastest-python-solver-0fba115b)
[![Rank](https://make.fun/badge/u-anhtan7d123-exact-cover-blitz-fastest-python-solver-0fba115b/piratedyan-02/makefun-exact-cover-anhtan/rank.svg)](https://make.fun/bounty/u-anhtan7d123-exact-cover-blitz-fastest-python-solver-0fba115b)
[![Reward](https://make.fun/badge/u-anhtan7d123-exact-cover-blitz-fastest-python-solver-0fba115b/piratedyan-02/makefun-exact-cover-anhtan/reward.svg)](https://make.fun/bounty/u-anhtan7d123-exact-cover-blitz-fastest-python-solver-0fba115b)

# Exact Cover Blitz: Fastest Python Solver

Entry for the make.fun bounty **"Exact Cover Blitz: Fastest Python Solver"**
($10.02 base pool, 5 paid places, $1.75 entry fee,
https://make.fun/bounty/u-anhtan7d123-exact-cover-blitz-fastest-python-solver-0fba115b),
by @piratedyan-02. Closes 2027-01-03 23:00 UTC / 2027-01-04 06:00 WIB.

A pure-Python (3.13, stdlib only, no network) exact-cover solver. Input is
a count of cases; each case gives a mode letter (`F` find one exact cover,
`C` count all exact covers), the row and column counts, then one binary
row per line (a `1` marks a covered column; rows may also be written as
whitespace-separated 0/1 values). Output is one line per case: for `F`,
the 1-based row indices of an exact cover in increasing order, or `0` if
none exists; for `C`, the exact number of exact covers.

Method: Knuth's Algorithm X over Python integer bitmasks, branching on
the uncovered column with the fewest usable rows (MRV); counting
memoises on the covered mask. Empty rows are never part of a cover (the
standard Algorithm X convention). No randomness, no wall-clock use, so
two runs on the same input write identical bytes.

Verified: sample gives `1 2` / `3` / `0`; 300 random small instances
checked against brute force with 0 mismatches; counting domino tilings
of a 6x6 board gives 6728 in ~0.03 s.

```sh
python3 main.py < sample.txt
```

MIT licensed; see LICENSE.
