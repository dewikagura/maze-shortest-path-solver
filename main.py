# Fast maze shortest-path solver: bidirectional level BFS on a padded
# flat byte grid, expanding the smaller frontier. Reads the single file in
# /input and writes one answer line per maze to the matching /output file.
import os


def solve(block):
    lines = block.split(b"\n")
    if not lines[-1]:
        lines.pop()
    rows = len(lines)
    cols = len(lines[0])
    width = cols + 2
    grid = bytearray(b"#" * (width * (rows + 2)))
    pos = width + 1
    for line in lines:
        grid[pos:pos + cols] = line
        pos += width
    stride = cols + 1
    s = block.find(b"S")
    e = block.find(b"E")
    start = (s // stride + 1) * width + s % stride + 1
    goal = (e // stride + 1) * width + e % stride + 1
    # Signed distances: positive = from S (distance + 1),
    # negative = from E (-(distance + 1)), zero = unvisited.
    dist = [0] * len(grid)
    dist[start] = 1
    dist[goal] = -1
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0
    wall = 35
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            nxt = []
            append = nxt.append
            nd = depth_a + 2
            best = 0
            for p in front_a:
                n = p - 1
                d = dist[n]
                if d == 0:
                    if grid[n] != wall:
                        dist[n] = nd
                        append(n)
                elif d < 0:
                    cand = depth_a + 1 - d - 1
                    if not best or cand < best:
                        best = cand
                n = p + 1
                d = dist[n]
                if d == 0:
                    if grid[n] != wall:
                        dist[n] = nd
                        append(n)
                elif d < 0:
                    cand = depth_a + 1 - d - 1
                    if not best or cand < best:
                        best = cand
                n = p - width
                d = dist[n]
                if d == 0:
                    if grid[n] != wall:
                        dist[n] = nd
                        append(n)
                elif d < 0:
                    cand = depth_a + 1 - d - 1
                    if not best or cand < best:
                        best = cand
                n = p + width
                d = dist[n]
                if d == 0:
                    if grid[n] != wall:
                        dist[n] = nd
                        append(n)
                elif d < 0:
                    cand = depth_a + 1 - d - 1
                    if not best or cand < best:
                        best = cand
            if best:
                return best
            front_a = nxt
            depth_a += 1
        else:
            nxt = []
            append = nxt.append
            nd = -depth_b - 2
            best = 0
            for p in front_b:
                n = p - 1
                d = dist[n]
                if d == 0:
                    if grid[n] != wall:
                        dist[n] = nd
                        append(n)
                elif d > 0:
                    cand = depth_b + d
                    if not best or cand < best:
                        best = cand
                n = p + 1
                d = dist[n]
                if d == 0:
                    if grid[n] != wall:
                        dist[n] = nd
                        append(n)
                elif d > 0:
                    cand = depth_b + d
                    if not best or cand < best:
                        best = cand
                n = p - width
                d = dist[n]
                if d == 0:
                    if grid[n] != wall:
                        dist[n] = nd
                        append(n)
                elif d > 0:
                    cand = depth_b + d
                    if not best or cand < best:
                        best = cand
                n = p + width
                d = dist[n]
                if d == 0:
                    if grid[n] != wall:
                        dist[n] = nd
                        append(n)
                elif d > 0:
                    cand = depth_b + d
                    if not best or cand < best:
                        best = cand
            if best:
                return best
            front_b = nxt
            depth_b += 1
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answers = [str(solve(block)) for block in data.split(b"\n\n") if block.strip()]
    out = "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(out, "w") as f:
        f.write("\n".join(answers) + "\n")


main()
