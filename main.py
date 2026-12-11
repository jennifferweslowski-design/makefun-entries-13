"""Shortest 4-directional path through a batch of grid mazes.

Reads T mazes from stdin (each: R C, then R rows over . # S E) and prints
the minimum steps from S to E per maze, or -1 when unreachable. When
stdin is empty and /input holds .in files, solves those into /output.
"""

import os
import sys


def solve_batch(text):
    lines = [ln.rstrip("\n") for ln in text.splitlines() if ln.strip() != ""]
    if not lines:
        return []
    pos = 0
    t = int(lines[pos].split()[0])
    pos += 1
    out = []
    for _ in range(t):
        if pos >= len(lines):
            break
        r, c = map(int, lines[pos].split()[:2])
        pos += 1
        rows = lines[pos:pos + r]
        pos += r
        out.append(str(shortest(rows, r, c)))
    return out


def shortest(rows, r, c):
    grid = b"".join(row.encode()[:c].ljust(c, b"#") for row in rows)
    start = grid.find(b"S")
    goal = grid.find(b"E")
    if start < 0 or goal < 0:
        return -1
    if start == goal:
        return 0
    seen = bytearray(r * c)
    seen[start] = 1
    queue = [start]
    head = 0
    dist = 0
    wall = 35  # '#'
    while head < len(queue):
        dist += 1
        level_end = len(queue)
        while head < level_end:
            cur = queue[head]
            head += 1
            row, col = divmod(cur, c)
            cand = (
                cur - c if row > 0 else -1,
                cur + c if row + 1 < r else -1,
                cur - 1 if col > 0 else -1,
                cur + 1 if col + 1 < c else -1,
            )
            for nxt in cand:
                if nxt < 0:
                    continue
                if not seen[nxt] and grid[nxt] != wall:
                    if nxt == goal:
                        return dist
                    seen[nxt] = 1
                    queue.append(nxt)
    return -1


def main():
    text = sys.stdin.read()
    if text.strip():
        sys.stdout.write("\n".join(solve_batch(text)) + "\n")
        return
    if os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        for name in sorted(os.listdir("/input")):
            if name.endswith(".in"):
                with open(os.path.join("/input", name)) as fh:
                    result = solve_batch(fh.read())
                out_name = name[:-3] + ".out"
                with open(os.path.join("/output", out_name), "w") as fh:
                    fh.write("\n".join(result) + "\n")


if __name__ == "__main__":
    main()
