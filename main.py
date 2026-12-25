#!/usr/bin/env python3
"""Fast deterministic exact-cover solver.

Entry for the make.fun bounty "Exact Cover Blitz: Fastest Python Solver"
(https://make.fun/bounty/u-anhtan7d123-exact-cover-blitz-fastest-python-solver-0fba115b),
by @piratedyan-02.

Input (stdin): a count of cases, then for each case a line with a mode
letter (F to find one exact cover, C to count all exact covers), the row
and column counts, followed by one binary row per line where a 1 marks a
covered column. Binary rows may be written as a string of 0/1 characters
or as whitespace-separated 0/1 values.

Output: one line per case. For F, the 1-based row indices of one exact
cover in increasing order, space-separated, or 0 if none exists. For C,
the exact number of exact covers.

Method: Knuth's Algorithm X over Python integer bitmasks. The search
always branches on the uncovered column with the fewest usable rows
(MRV), which prunes dead ends early; counting memoises on the covered
mask, since the set of still-usable rows is determined by it. Pure
Python 3.13 stdlib, no network, no randomness, no wall-clock use, so
two runs on the same input write identical bytes.
"""
import sys
sys.setrecursionlimit(1000000)


def solve_case(mode, nrows, ncols, row_masks):
    full = (1 << ncols) - 1
    if ncols == 0:
        return "0" if mode == "F" else "1"
    rows_by_col = [[] for _ in range(ncols)]
    for idx, mask in enumerate(row_masks):
        m = mask
        while m:
            bit = m & -m
            rows_by_col[bit.bit_length() - 1].append(idx)
            m ^= bit
    if any(not rows for rows in rows_by_col):
        return "0"

    def pick_column(covered):
        """Uncovered column with fewest usable rows; (col, usable rows)."""
        best_col = -1
        best_rows = None
        uncovered = full & ~covered
        m = uncovered
        while m:
            bit = m & -m
            col = bit.bit_length() - 1
            usable = [i for i in rows_by_col[col]
                      if row_masks[i] & covered == 0]
            if not usable:
                return col, usable
            if best_rows is None or len(usable) < len(best_rows):
                best_col, best_rows = col, usable
                if len(usable) == 1:
                    break
            m ^= bit
        return best_col, best_rows

    if mode == "C":
        memo = {full: 1}

        def count(covered):
            got = memo.get(covered)
            if got is not None:
                return got
            _, usable = pick_column(covered)
            total = 0
            for i in usable:
                total += count(covered | row_masks[i])
            memo[covered] = total
            return total

        return str(count(0))

    chosen = []

    def find(covered):
        if covered == full:
            return True
        _, usable = pick_column(covered)
        for i in usable:
            chosen.append(i)
            if find(covered | row_masks[i]):
                return True
            chosen.pop()
        return False

    if find(0):
        return " ".join(str(i + 1) for i in sorted(chosen))
    return "0"


def parse_and_solve(text):
    tokens = text.split()
    if not tokens:
        return []
    pos = 0
    # A leading count is present per the brief; tolerate its absence when
    # the first token is a mode letter.
    if tokens[0] in ("F", "C", "f", "c"):
        cases = None
    else:
        cases = int(tokens[0])
        pos = 1
    out = []
    while pos < len(tokens) and (cases is None or len(out) < cases):
        mode = tokens[pos].upper()
        pos += 1
        nrows = int(tokens[pos])
        ncols = int(tokens[pos + 1])
        pos += 2
        row_masks = []
        for _ in range(nrows):
            mask = 0
            first = tokens[pos]
            if len(first) == ncols and set(first) <= {"0", "1"} and ncols > 1:
                for col, ch in enumerate(first):
                    if ch == "1":
                        mask |= 1 << col
                pos += 1
            else:
                for col in range(ncols):
                    if tokens[pos] == "1":
                        mask |= 1 << col
                    pos += 1
            row_masks.append(mask)
        out.append(solve_case(mode, nrows, ncols, row_masks))
    return out


def main():
    out = parse_and_solve(sys.stdin.read())
    if out:
        sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
