import numpy as np, json, sys
sys.path.insert(0, ".")
from abm import belief, dist_action, NA, NC
A = np.array([0.5, 0.5, -0.5, -0.5])[:, None] * np.ones((NA, NC))
I = np.zeros((NA, NC)); I[0, 2] = -1.0; I[1, 1] = -1.0; I[2, 3] = 1.0; I[3, 0] = 1.0
M = A + I
M_bin = (M > 0).astype(float)
def seeds(rng, N, s):
    V = M[None] + s * (rng.normal(0, 1, (N, 1, NC)) + rng.normal(0, 0.5, (N, NA, NC))) + rng.normal(0, 0.1, (N, NA, NC))
    return (V > 0).astype(float)
def play(S, F, T, rounds, learner, rng, alpha=0.7, tau=0.1):
    N = S.shape[0]
    for t in range(rounds):
        a, c = rng.integers(NA), rng.integers(NC)
        q = belief(F, T, learner)[:, a, c]; p = S[:, a, c]
        U = (1 - alpha) * (2 * p - 1) + alpha * (2 * q - 1)
        ch = (rng.random(N) < 1 / (1 + np.exp(-U / tau))).astype(float)
        F[:, a, c] += (ch.sum() - ch) / max(N - 1, 1); T[:, a, c] += 1
    q = belief(F, T, learner)
    U = (1 - alpha) * (2 * S - 1) + alpha * (2 * q - 1)
    return ((U > 0).mean(0) > 0.5).astype(float)
def single(N, s, gens, rounds, learner, rng):
    S = seeds(rng, N, s); F = np.zeros((N, NA, NC)); T = np.zeros((N, NA, NC)); out = []
    for g in range(gens):
        conv = play(S, F, T, rounds, learner, rng); out.append(conv)
    return out
def chain(N, s, gens, rounds, learner, rng, prior_w=3.0):
    conv = None; out = []
    for g in range(gens):
        S = seeds(rng, N, s); F = np.zeros((N, NA, NC)); T = np.zeros((N, NA, NC))
        if conv is not None:
            F += prior_w * conv[None]; T += prior_w
        conv = play(S, F, T, rounds, learner, rng); out.append(conv)
    return out
if __name__ == "__main__":
    rng = np.random.default_rng(3)
    div = [0.1, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0]
    res = {}
    for learner in ["additive", "cell"]:
        for mode, fn in [("single", single), ("chain", chain)]:
            for s in div:
                dA = []; dM = []
                for _ in range(150):
                    out = fn(3, s, 15, 48, learner, rng)
                    dA.append([dist_action(c) for c in out]); dM.append([np.abs(c - M_bin).sum() for c in out])
                res[f"{learner}|{mode}|{s}"] = [np.mean(dA, 0).tolist(), np.mean(dM, 0).tolist()]
                print(learner, mode, s, round(np.mean(dA, 0)[-1], 2), round(np.mean(dM, 0)[-1], 2), flush=True)
    json.dump({"div": div, "res": res}, open("results/abm2_results.json", "w"))
