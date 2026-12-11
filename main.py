import os
from bisect import bisect_right

INF = 1 << 62


def dp_cap(items, W):
    dp = [0] * (W + 1)
    lim = W + 1
    for wt, val in items:
        seg = [t + val for t in dp[:lim - wt]]
        dp[wt:] = [a if a >= b else b for a, b in zip(dp[wt:], seg)]
    return dp[W]


def dp_val(items, tot, W):
    dp = [INF] * (tot + 1)
    dp[0] = 0
    cur = 0
    for wt, val in items:
        cur += val
        seg = [t + wt for t in dp[:cur - val + 1]]
        dp[val:cur + 1] = [a if a <= b else b for a, b in zip(dp[val:cur + 1], seg)]
    v = tot
    while dp[v] > W:
        v -= 1
    return v


def _subsets(part, W):
    res = [(0, 0)]
    for wt, val in part:
        res += [(w + wt, v + val) for w, v in res if w + wt <= W]
        if len(res) > 4096:
            # Pareto-prune mid-generation: a dominated partial subset
            # can never beat the subset dominating it once the same
            # remaining items are added, so dropping it is exact.
            res.sort()
            nf = []
            best = -1
            for w, v in res:
                if v > best:
                    best = v
                    nf.append((w, v))
            res = nf
    return res


def _pareto(pairs):
    # keep only non-dominated (weight, value) pairs, sorted by weight
    pairs.sort()
    ws = []
    vs = []
    best = -1
    for w, v in pairs:
        if v > best:
            best = v
            ws.append(w)
            vs.append(v)
    return ws, vs


def mitm(items, W):
    h = len(items) // 2
    lw, lv = _pareto(_subsets(items[:h], W))
    rw, rv = _pareto(_subsets(items[h:], W))
    ans = 0
    for w, v in zip(lw, lv):
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            s = v + rv[i]
            if s > ans:
                ans = s
    return ans


def pareto(items, W):
    front = [(0, 0)]
    for wt, val in items:
        cand = [(w + wt, v + val) for w, v in front if w + wt <= W]
        if not cand:
            continue
        merged = sorted(front + cand)
        nf = []
        best = -1
        for w, v in merged:
            if v > best:
                best = v
                nf.append((w, v))
        front = nf
    return front[-1][1]


def solve_one(items, W):
    # items: usable only (weight <= W, value > 0)
    n = len(items)
    if n == 0 or W == 0:
        return 0
    tot_w = 0
    tot_v = 0
    for wt, val in items:
        tot_w += wt
        tot_v += val
    if tot_w <= W:
        return tot_v
    cap_ok = n * W <= 2000000
    val_ok = n * tot_v <= 2000000
    if n <= 30:
        # cheapest of the applicable methods (MITM cost scaled: its
        # subset loop is plain Python, DP work is list comprehensions)
        mitm_cost = (1 << (n // 2)) + (1 << (n - n // 2))
        mitm_cost *= 6
        best = mitm_cost
        meth = 2
        if cap_ok and n * (W + 1) < best:
            best = n * (W + 1)
            meth = 0
        if val_ok and n * (tot_v + 1) < best:
            meth = 1
        if meth == 0:
            return dp_cap(items, W)
        if meth == 1:
            return dp_val(items, tot_v, W)
        return mitm(items, W)
    if cap_ok and (not val_ok or n * (W + 1) <= n * (tot_v + 1)):
        return dp_cap(items, W)
    if val_ok:
        return dp_val(items, tot_v, W)
    if cap_ok:
        return dp_cap(items, W)
    return pareto(items, W)


def main():
    inp = os.environ.get("INPUT_FILE")
    outp = os.environ.get("OUTPUT_FILE")
    if inp is None:
        d = "/input"
        names = os.listdir(d)
        names.sort()
        inp = d + "/" + names[0]
    if outp is None:
        base = inp.rsplit("/", 1)[-1]
        if base.endswith(".in"):
            base = base[:-3]
        outp = "/output/" + base + ".out"
    with open(inp, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    if not nums:
        ans = []
    else:
        t = nums[0]
        i = 1
        ans = []
        for _ in range(t):
            n = nums[i]
            W = nums[i + 1]
            i += 2
            if n == 0 or W == 0:
                i += 2 * n
                ans.append(0)
                continue
            items = []
            ap = items.append
            for _ in range(n):
                wt = nums[i]
                val = nums[i + 1]
                i += 2
                if wt <= W and val > 0:
                    ap((wt, val))
            ans.append(solve_one(items, W))
    od = outp.rsplit("/", 1)[0]
    if od:
        os.makedirs(od, exist_ok=True)
    with open(outp, "wb") as f:
        f.write("\n".join(map(str, ans)).encode())
        if ans:
            f.write(b"\n")


main()
