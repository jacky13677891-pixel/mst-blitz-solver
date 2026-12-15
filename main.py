"""Exact minimum spanning tree solver, Kruskal with union-find.

Input on stdin: first line "n m", then m lines "u v w" with 0-based
endpoints. Output: the MST total weight, or -1 if disconnected.
"""
import sys


def solve():
    numbers = list(map(int, sys.stdin.buffer.read().split()))
    if len(numbers) < 2:
        return
    n, m = numbers[0], numbers[1]
    edges = []
    pos = 2
    for _ in range(m):
        if pos + 2 >= len(numbers):
            break
        u = numbers[pos]
        v = numbers[pos + 1]
        w = numbers[pos + 2]
        edges.append((w, u, v))
        pos += 3
    edges.sort()

    parent = list(range(n))
    size = [1] * n

    def find(x):
        # Path halving keeps the trees almost flat.
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    taken = 0
    for w, u, v in edges:
        ru = find(u)
        rv = find(v)
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == n - 1:
                break
    answer = total if taken == n - 1 or n <= 1 else -1
    # A single vertex needs no edges, so its tree weighs 0.
    sys.stdout.write(str(answer) + "\n")


if __name__ == "__main__":
    solve()
