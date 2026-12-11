import os

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = os.listdir(in_dir)
    in_name = names[0]
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        # One vertex is connected; its MST weighs 0 (any edges are loops).
        ans = 0
    elif m == 0:
        # More than one vertex and no edges: disconnected.
        ans = -1
    else:
        # nums layout: [n, m, u0, v0, w0, u1, v1, w1, ...]
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            if u == v:
                continue
            pu = u
            while parent[pu] != pu:
                parent[pu] = parent[parent[pu]]
                pu = parent[pu]
            pv = v
            while parent[pv] != pv:
                parent[pv] = parent[parent[pv]]
                pv = parent[pv]
            if pu != pv:
                if size[pu] < size[pv]:
                    pu, pv = pv, pu
                parent[pv] = pu
                size[pu] += size[pv]
                total += w
                taken += 1
                if taken == need:
                    break
        if taken == need:
            ans = total
        else:
            ans = -1
    if in_name.endswith(".in"):
        out_name = in_name[:-3] + ".out"
    else:
        out_name = in_name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(("%d\n" % ans).encode())

main()
