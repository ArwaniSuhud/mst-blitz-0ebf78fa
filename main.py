"""Minimum spanning tree solver (Kruskal + union-find).

Reads one graph from the single file in /input (<id>.in) and writes the
exact total weight of a minimum spanning tree, or -1 when the graph is
not connected, to /output/<id>.out.

Input format: first line n m; then m lines "u v w" (0-based vertices,
0 <= w < 2**62). Loops and repeated edges may occur. The answer can
exceed 2**63, so all arithmetic is exact Python integer arithmetic.
"""

import os

# The grader mounts the case at /input and collects /output; the same paths
# arrive as MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR, which on the process
# driver (grade-local) point at the host staging directories instead.
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def solve():
    names = os.listdir(INPUT_DIR)
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = names[0]
    stem = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(os.path.join(INPUT_DIR, in_name), "rb") as fh:
        data = fh.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0

    if n == 1:
        answer = 0
    elif m < n - 1:
        # Fewer edges than a spanning tree needs: cannot be connected.
        answer = -1
    else:
        # Edges packed into one int each: (w << 32) | (u << 16) | v.
        # Vertices are < 2**16 (n <= 50000) and weights < 2**62, so the
        # packed value orders exactly by weight, then u, then v -- and
        # sorting plain ints is far faster than sorting (w, u, v) tuples.
        edges = [
            (w << 32) | (u << 16) | v
            for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3])
        ]
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for k in edges:
            w = k >> 32
            u = (k >> 16) & 0xFFFF
            v = k & 0xFFFF
            # Find root of u, with path halving.
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            # Find root of v, with path halving.
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                # Union by size; attach the smaller tree under the larger.
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, stem + ".out")
    with open(out_path, "wb") as fh:
        fh.write(str(answer).encode("ascii"))
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    solve()
