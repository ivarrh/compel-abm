import numpy as np, json, sys
sys.path.insert(0, ".")
from abm import belief, dist_action, NA, NC
from abm2 import play
A = np.array([0.5, 0.5, -0.5, -0.5])[:, None] * np.ones((NA, NC))
def make_seeder(rng, d):
    J = rng.normal(0, 1, (NA, NC))
    def seeds(N):
        V = A[None] + np.sqrt(1 - d) * J[None] + np.sqrt(d) * rng.normal(0, 1, (N, NA, NC)) + rng.normal(0, 0.1, (N, NA, NC))
        return (V > 0).astype(float)
    return seeds
def run(mode, N, d, gens, rounds, learner, rng, prior_w=3.0):
    seeds = make_seeder(rng, d); out = []
    if mode == "single":
        S = seeds(N); F = np.zeros((N, NA, NC)); T = np.zeros((N, NA, NC))
        for g in range(gens): out.append(dist_action(play(S, F, T, rounds, learner, rng)))
    else:
        conv = None
        for g in range(gens):
            S = seeds(N); F = np.zeros((N, NA, NC)); T = np.zeros((N, NA, NC))
            if conv is not None: F += prior_w * conv[None]; T += prior_w
            conv = play(S, F, T, rounds, learner, rng); out.append(dist_action(conv))
    return out
if __name__ == "__main__":
    rng = np.random.default_rng(5)
    ds = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    res = {}
    seed_d = {}
    for d in ds:
        sd = make_seeder(rng, d); seed_d[d] = float(np.mean([dist_action(sd(1)[0]) for _ in range(3000)]))
    for learner in ["additive", "cell"]:
        for mode in ["single", "chain"]:
            for d in ds:
                r = [run(mode, 3, d, 15, 48, learner, rng) for _ in range(200)]
                res[f"{learner}|{mode}|{d}"] = np.mean(r, 0).tolist()
                print(learner, mode, d, round(np.mean(r, 0)[0], 2), round(np.mean(r, 0)[-1], 2), flush=True)
    json.dump({"ds": ds, "res": res, "seed_d": seed_d}, open("results/abm3_results.json", "w"))
    print(seed_d)
