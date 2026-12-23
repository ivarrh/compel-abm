import numpy as np, itertools, json, sys
NA = NC = 4
def seeds(rng, N, world, a_shared=0.5, sd_idio=1.0, sd_eps=0.3):
    shared = np.array([a_shared, a_shared, -a_shared, -a_shared])
    if world == "action":
        A = np.broadcast_to(shared[:, None], (NA, NC))
        V = A[None] + rng.normal(0, sd_idio, (N, 1, NC)) + rng.normal(0, sd_eps, (N, NA, NC))
    else:
        C = np.broadcast_to(shared[None, :], (NA, NC))
        V = C[None] + rng.normal(0, sd_idio, (N, NA, 1)) + rng.normal(0, sd_eps, (N, NA, NC))
    return (V > 0).astype(float)
def dist_action(M): r = M.sum(1); return np.minimum(r, NC - r).sum()
def dist_context(M): c = M.sum(0); return np.minimum(c, NA - c).sum()
def belief(F, T, learner):
    cell = (F + 1) / (T + 2)
    if learner == "cell": return cell
    ra = (F.sum(2) + 1) / (T.sum(2) + 2); rc = (F.sum(1) + 1) / (T.sum(1) + 2)
    rb = (F.sum((1, 2)) + 1) / (T.sum((1, 2)) + 2)
    add = np.clip(ra[:, :, None] + rc[:, None, :] - rb[:, None, None], 0.01, 0.99)
    w = T / (T + 2)
    return w * cell + (1 - w) * add
def run(N, learner, K, world, gens=15, rounds=48, alpha=0.7, tau=0.1, prior_w=3.0, rng=None):
    out_a, out_c = [], []
    conv = None
    for g in range(gens):
        S = seeds(rng, N, world)
        F = np.zeros((N, NA, NC)); T = np.zeros((N, NA, NC))
        if conv is not None and K > 0:
            cells = rng.choice(16, size=K, replace=False)
            for k in cells:
                a, c = divmod(k, NC)
                F[:, a, c] += prior_w * conv[a, c]; T[:, a, c] += prior_w
        for t in range(rounds):
            a, c = rng.integers(NA), rng.integers(NC)
            q = belief(F, T, learner)[:, a, c]
            p = S[:, a, c]
            U = (1 - alpha) * (2 * p - 1) + alpha * (2 * q - 1)
            ch = (rng.random(N) < 1 / (1 + np.exp(-U / tau))).astype(float)
            others = (ch.sum() - ch) / max(N - 1, 1)
            F[:, a, c] += others; T[:, a, c] += 1
        q = belief(F, T, learner)
        U = (1 - alpha) * (2 * S - 1) + alpha * (2 * q - 1)
        conv = ((U > 0).mean(0) > 0.5).astype(float)
        out_a.append(dist_action(conv)); out_c.append(dist_context(conv))
    return out_a, out_c
if __name__ == "__main__":
    rng = np.random.default_rng(1)
    res = {}
    agg = {}
    for world in ["action", "context"]:
        for N in [1, 2, 3, 5, 10, 20, 50]:
            da = []; dc = []
            for _ in range(2000):
                M = (seeds(rng, N, world).mean(0) > 0.5).astype(float)
                da.append(dist_action(M)); dc.append(dist_context(M))
            agg[f"{world}|{N}"] = [float(np.mean(da)), float(np.mean(dc))]
    conds = [(N, L, K, W) for W in ["action", "context"] for N in [3, 10] for L in ["cell", "additive"] for K in [0, 6, 16]]
    for N, L, K, W in conds:
        A = []; C = []
        for s in range(150):
            a, c = run(N, L, K, W, rng=rng); A.append(a); C.append(c)
        res[f"{W}|{N}|{L}|{K}"] = [np.mean(A, 0).tolist(), np.mean(C, 0).tolist()]
        print(W, N, L, K, round(np.mean(A, 0)[0], 2), round(np.mean(A, 0)[-1], 2), round(np.mean(C, 0)[-1], 2), flush=True)
    json.dump({"agg": agg, "res": res}, open("results/abm_results.json", "w"))
    print(json.dumps(agg))
