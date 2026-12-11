import os

def main():
    inp_dir = "/input"
    out_dir = "/output"
    name = os.listdir(inp_dir)[0]
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(inp_dir, name), "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    total = 0
    if n == 1:
        total = 0
    elif m == 0:
        total = -1
    else:
        # nums = [n, m, u0, v0, w0, u1, v1, w1, ...]: u at 2::3, v at 3::3, w at 4::3.
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        taken = 0
        need = n - 1
        for w, u, v in edges:
            if u == v:
                continue  # loop: never in a tree, skip both finds
            # find(u) with path halving, inlined
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            # find(v) with path halving, inlined
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            if u != v:
                # union by size
                if sz[u] < sz[v]:
                    u, v = v, u
                par[v] = u
                sz[u] += sz[v]
                total += w
                taken += 1
                if taken == need:
                    break
        if taken != need:
            total = -1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(str(total) + "\n")

if __name__ == "__main__":
    main()
