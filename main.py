import os


def solve():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as f:
        data = f.read()
    it = map(int, data.split())
    n = next(it)
    m = next(it)
    answer = -1
    if n == 1:
        answer = 0
    elif m >= n - 1:
        # Pack each non-loop edge into one integer (w << 32) | (u << 16) | v.
        # Vertices are below 50000 < 2**16, so sorting these integers sorts
        # by weight first, exactly, however large w is.
        edges = [w << 32 | u << 16 | v for u, v, w in zip(it, it, it) if u != v]
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        if m > 24 * n:
            # Dense graph: heapify is linear and popping the lightest edges
            # beats sorting all of them.
            from heapq import heapify, heappop

            heapify(edges)
            while edges:
                e = heappop(edges)
                u = e >> 16 & 65535
                v = e & 65535
                ru = u
                while parent[ru] != ru:
                    parent[ru] = parent[parent[ru]]
                    ru = parent[ru]
                rv = v
                while parent[rv] != rv:
                    parent[rv] = parent[parent[rv]]
                    rv = parent[rv]
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
                    total += e >> 32
                    taken += 1
                    if taken == need:
                        answer = total
                        break
        else:
            edges.sort()
            for e in edges:
                u = e >> 16 & 65535
                v = e & 65535
                ru = u
                while parent[ru] != ru:
                    parent[ru] = parent[parent[ru]]
                    ru = parent[ru]
                rv = v
                while parent[rv] != rv:
                    parent[rv] = parent[parent[rv]]
                    rv = parent[rv]
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
                    total += e >> 32
                    taken += 1
                    if taken == need:
                        answer = total
                        break
    out_name = (name[:-3] if name.endswith(".in") else name) + ".out"
    with open(out_dir + "/" + out_name, "wb") as f:
        f.write((str(answer) + "\n").encode())


if __name__ == "__main__":
    solve()
