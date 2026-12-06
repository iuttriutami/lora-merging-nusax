"""Recompute Table 2 and Supplementary Tables S2, S3, S4, S18 and S20 from the stored per-sentence predictions (CPU only).

Usage:
  python reproduce_table2.py --pred predictions/preds_test.pkl --test predictions/ind_test.csv --out checks/
Options:
  --bootstrap 10000   number of bootstrap replicates (canonical: 10000)
  --seed 20261128     canonical seed
  --skip-loto         skip the leave-one-target-out analysis (S18; slowest part)
  --loto-scheme X     per_target (default, S18) or cross_target (shared sentence indices; writes S18_loto_long_shared_indices.csv)
  --no-verify         do not compare with the canonical values of Table 2
  --trusted-pickle    use plain pickle.load (only for files you created yourself)

Outputs (in --out):
  canonical_bootstrap_seed<SEED>_B<B>.csv   all statistics, three resampling schemes
  Table2_S2_canonical.csv                   Table 2 / S2: Delta, 95% and 90% intervals, p-values, Holm, TOST
  TableS3_per_target_deltas.csv             per-target differences in F1 points
  S20_four_decimals.csv                     90% intervals and equivalence at +-0.01, 0.02, 0.03
  S18_loto_long.csv                         leave-one-target-out analysis (unless --skip-loto)
  reproduction_check.csv                    comparison with the canonical values reported in the manuscript

Definitions (Section 4 of the manuscript)
  Delta        mean over the ten targets of [macro-F1(A) - macro-F1(B)], each averaged over seeds (and random draws).
  Resampling   "per_target" (primary): targets are resampled with replacement; inside every drawn target copy the sentences
               are resampled with replacement, with the SAME sentence indices for A and B (paired); indices are independent
               across targets and copies. "cross_target" (shared indices): one set of sentence indices per replicate for all
               targets. "pair_indep": A and B resampled independently (extra sensitivity).
  p_percentile p = min{1, 2*min(P(D* <= 0), P(D* >= 0))}, floored at 1/B (inversion of the percentile interval).
  p_null       p = #{|D* - mean(D*)| >= |Delta|} / B, floored at 1/B (null-centred, no +1 correction);
               p_null_plus1 adds 1 to numerator and denominator.
  Holm         across P1-P8 within each encoder and resampling scheme.
  TOST         passed when the 90% percentile interval lies inside (-m, +m).
"""
import argparse, itertools, pickle, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import wilcoxon

ap = argparse.ArgumentParser()
ap.add_argument("--pred", default=None); ap.add_argument("--test", default=None); ap.add_argument("--out", default=None)
ap.add_argument("--bootstrap", type=int, default=10000); ap.add_argument("--seed", type=int, default=20261128)
ap.add_argument("--skip-loto", action="store_true"); ap.add_argument("--loto-scheme", default="per_target", choices=["per_target", "cross_target"])  # cross_target = shared sentence indices
ap.add_argument("--no-verify", action="store_true")
ap.add_argument("--trusted-pickle", action="store_true")
a, _unknown = ap.parse_known_args()      # tolerant: also works when pasted into a notebook cell without arguments
import glob, os
def _find(name):
    roots = ["/kaggle/working", "/kaggle/input", "."]
    hits = [p for r in roots for p in glob.glob(os.path.join(r, "**", name), recursive=True)]
    if not hits: raise SystemExit(f"{name} not found: add it as an input or pass --pred/--test")
    print("using", hits[0]); return hits[0]
if not a.pred: a.pred = _find("preds_test.pkl")
if not a.test: a.test = _find("ind_test.csv")
if not a.out: a.out = "/kaggle/working/checks_rerun" if os.path.isdir("/kaggle/working") else "checks_rerun"
B, SEED = a.bootstrap, a.seed
OUT = Path(a.out); OUT.mkdir(parents=True, exist_ok=True)

MODELS = {"XLM-R": "xlm-roberta-base", "IndoBERT": "indobenchmark_indobert-base-p1"}
TARGETS = ["ace", "ban", "bbc", "bjn", "bug", "jav", "mad", "min", "nij", "sun"]
COMP = {"P1": ("merge_core_linear", "single_ind"), "P2": ("merge_core_ties", "single_ind"),
        "P3": ("merge_core_linear", "joint_core"), "P4": ("merge_core_ties", "joint_core"),
        "P5": ("merge_ind+nn_sim_linear", "merge_ind+rand_linear"), "P6": ("merge_core_linear_headind", "merge_core_linear"),
        "P7": ("merge_ind+nn_sim_linear", "joint_ind+nn"), "P8": ("select_entropy", "single_ind")}

# canonical values of the manuscript (per_target scheme, B = 10,000, seed 20261128): delta, lo95, hi95
CANON = {
 ("XLM-R", "P1"): (0.06318685, 0.02715087, 0.10453303), ("XLM-R", "P2"): (0.0704086, 0.0282046, 0.11924672),
 ("XLM-R", "P3"): (-0.023560598, -0.04652575, -0.00336081), ("XLM-R", "P4"): (-0.01633885, -0.03311301, -0.00033973),
 ("XLM-R", "P5"): (0.089220636, 0.06937641, 0.11067752), ("XLM-R", "P6"): (-0.03516347, -0.05886017, -0.01535906),
 ("XLM-R", "P7"): (-0.014526838, -0.03225649, 0.00141253), ("XLM-R", "P8"): (0.032303512, 0.0095749, 0.05834751),
 ("IndoBERT", "P1"): (0.033106327, -0.02701382, 0.0963513), ("IndoBERT", "P2"): (0.06386362, 0.01230043, 0.11687662),
 ("IndoBERT", "P3"): (-0.055609245, -0.10156167, -0.02279611), ("IndoBERT", "P4"): (-0.024851954, -0.06106195, 0.00287095),
 ("IndoBERT", "P5"): (0.014841124, -0.01091645, 0.03964222), ("IndoBERT", "P6"): (-0.009977246, -0.02554952, 0.00506874),
 ("IndoBERT", "P7"): (-0.061748415, -0.08826733, -0.03609839), ("IndoBERT", "P8"): (0.021387225, -0.01308902, 0.05111903)}
SIGNIFICANT = {("XLM-R", p) for p in ("P1", "P2", "P5", "P6")} | {("IndoBERT", p) for p in ("P3", "P7")}

# ---------- predictions: key = (model, seed, target, scenario, draw) -> 400 predicted labels
class Safe(pickle.Unpickler):
    OK = {("numpy.core.multiarray", "_reconstruct"), ("numpy._core.multiarray", "_reconstruct"), ("numpy", "ndarray"), ("numpy", "dtype"),
          ("numpy.core.multiarray", "scalar"), ("numpy._core.multiarray", "scalar"), ("builtins", "tuple"), ("_codecs", "encode"),
          ("numpy.core.numeric", "_frombuffer"), ("numpy._core.numeric", "_frombuffer")}
    def find_class(self, m, n):
        if (m, n) in self.OK: return super().find_class(m, n)
        raise pickle.UnpicklingError(f"blocked {m}.{n}; use --trusted-pickle only if you created the file")
with open(a.pred, "rb") as fh:
    PRED = pickle.load(fh) if a.trusted_pickle else Safe(fh).load()
PRED = {k: np.asarray(v).astype(int) for k, v in PRED.items()}
print(len(PRED), "prediction arrays")
SCEN = {k[3] for k in PRED}
for pid, (x, y) in COMP.items():
    assert x in SCEN and y in SCEN, f"{pid}: scenario missing in the pickle ({x} / {y})"

# ---------- gold labels: the ten NusaX test sets are parallel translations with identical labels; sorted by id
T = pd.read_csv(a.test).sort_values("id")
raw = T["label"].astype(str).str.lower().str.strip().values
names = sorted(set(raw)); assert len(names) == 3, names
N = len(raw); assert N == 400, N
def f1m(y, p):
    s = 0.0
    for c in range(3):
        tp = ((y == c) & (p == c)).sum(); fp = ((y != c) & (p == c)).sum(); fn = ((y == c) & (p != c)).sum()
        s += 0 if tp == 0 else 2 * tp / (2 * tp + fp + fn)
    return s / 3
def runs(model, scen, t): return np.stack([PRED[k] for k in PRED if k[0] == model and k[3] == scen and k[2] == t])
def observed(model, A_, B_, Y):
    return np.array([np.mean([f1m(Y, r) for r in runs(model, A_, t)]) - np.mean([f1m(Y, r) for r in runs(model, B_, t)]) for t in TARGETS])

# label coding: choose the mapping of the three label names to the model's class indices that reproduces the canonical deltas
cands = []
for perm in itertools.permutations(range(3)):
    Yc = np.array([dict(zip(names, perm))[v] for v in raw])
    err = max(abs(observed(MODELS[e], *COMP[p], Yc).mean() - CANON[(e, p)][0]) for e, p in (("XLM-R", "P1"), ("IndoBERT", "P3")))
    cands.append((err, perm, Yc))
cands.sort(key=lambda z: z[0]); err, perm, Y = cands[0]
print("label coding", dict(zip(names, perm)), "max abs error on P1 (XLM-R) and P3 (IndoBERT):", round(err, 8))
if not a.no_verify:
    assert err < 5e-5, "No label coding reproduces the canonical deltas: check preds_test.pkl and ind_test.csv"
    assert len(cands) < 2 or cands[1][0] > 10 * max(err, 1e-6), "label coding is not unique"
YT = {t: Y for t in TARGETS}

# ---------- weighted macro-F1 for resampling with multinomial counts
CACHE = {}
def ind(model, scen, t):
    key = (model, scen, t)
    if key not in CACHE:
        P = runs(model, scen, t)
        tp = np.stack([(P == c) & (Y == c) for c in range(3)], -1).astype(np.float32)
        pc = np.stack([(P == c) for c in range(3)], -1).astype(np.float32)
        tc = np.stack([(Y == c) for c in range(3)], -1).astype(np.float32)
        CACHE[key] = (tp, pc, np.broadcast_to(tc[None], (tp.shape[0],) + tc.shape))
    return CACHE[key]
def f1_w(model, scen, t, W):
    tp, pc, tc = ind(model, scen, t)
    TP = np.einsum("mn,rnc->mrc", W, tp); PC = np.einsum("mn,rnc->mrc", W, pc); TC = np.einsum("mn,rnc->mrc", W, tc)
    den = PC + TC
    return np.where(den > 0, 2 * TP / np.maximum(den, 1e-9), 0).mean(-1).mean(-1)
def multi(rng, m, n): return rng.multinomial(n, np.full(n, 1 / n), size=m).astype(np.float32)
def boot(model, A_, B_, scheme, rng, tg=TARGETS):
    idx = rng.integers(0, len(tg), size=(B, len(tg))); D = np.zeros((B, len(tg)))
    WX = multi(rng, B, N) if scheme == "cross_target" else None
    for ti, t in enumerate(tg):
        rows = np.argwhere(idx == ti); m = len(rows)
        Wa = WX[rows[:, 0]] if scheme == "cross_target" else multi(rng, m, N)
        Wb = multi(rng, m, N) if scheme == "pair_indep" else Wa
        D[rows[:, 0], rows[:, 1]] = f1_w(model, A_, t, Wa) - f1_w(model, B_, t, Wb)
    return D.mean(1)
def holm(p):
    p = np.asarray(p, float); o = np.argsort(p); adj = np.empty_like(p); run = 0
    for i, j in enumerate(o): run = max(run, (len(p) - i) * p[j]); adj[j] = min(1, run)
    return adj

# ---------- all comparisons, three schemes, one RNG stream per (encoder, comparison, scheme)
rows = []
for ei, (enc, model) in enumerate(MODELS.items()):
    for pid, (A_, B_) in COMP.items():
        d = observed(model, A_, B_, Y); est = d.mean()
        try: pw = wilcoxon(d, method="exact").pvalue
        except Exception: pw = np.nan
        for si, scheme in enumerate(("per_target", "cross_target", "pair_indep")):
            D = boot(model, A_, B_, scheme, np.random.default_rng([SEED, ei, int(pid[1:]), si]))
            lo95, hi95 = np.percentile(D, [2.5, 97.5]); lo90, hi90 = np.percentile(D, [5, 95])
            pp = max(min(1, 2 * min((D <= 0).mean(), (D >= 0).mean())), 1 / B)
            ex = (np.abs(D - D.mean()) >= abs(est))
            pn = max(ex.mean(), 1 / B); pn1 = (1 + ex.sum()) / (B + 1)
            rows.append(dict(enc=enc, id=pid, scheme=scheme, delta=est, lo95=lo95, hi95=hi95, lo90=lo90, hi90=hi90,
                             p_wilcoxon=pw, p_percentile=pp, p_null=pn, p_null_plus1=pn1,
                             mc_se_p_null=float(np.sqrt(pn * (1 - pn) / B)), seed=SEED, B=B))
        print(enc, pid, "done", flush=True)
R = pd.DataFrame(rows)
for c in ("p_wilcoxon", "p_percentile", "p_null", "p_null_plus1"):
    R[c + "_holm"] = np.nan
    for (e, s), g in R.groupby(["enc", "scheme"]): R.loc[g.index, c + "_holm"] = holm(g[c].fillna(1).values)
R.to_csv(OUT / f"canonical_bootstrap_seed{SEED}_B{B}.csv", index=False)

# ---------- Table 2 / S2, S3, S20
t2, per = [], []
for enc, model in MODELS.items():
    for pid, (A_, B_) in COMP.items():
        d = observed(model, A_, B_, Y); per += [dict(enc=enc, id=pid, target=t, delta_points=100 * x) for t, x in zip(TARGETS, d)]
        p = R[(R.enc == enc) & (R.id == pid) & (R.scheme == "per_target")].iloc[0]
        s = R[(R.enc == enc) & (R.id == pid) & (R.scheme == "cross_target")].iloc[0]
        t2.append(dict(enc=enc, id=pid, delta=p.delta, ci95_lo=p.lo95, ci95_hi=p.hi95, ci90_lo=p.lo90, ci90_hi=p.hi90,
                       W_L=f"{int((d > 1e-12).sum())}-{int((d < -1e-12).sum())}", p_W=p.p_wilcoxon, holm_W=p.p_wilcoxon_holm,
                       p_B=p.p_percentile, holm_B=p.p_percentile_holm, p_null=p.p_null, holm_null=p.p_null_holm,
                       sig_W_and_B=bool(p.p_wilcoxon_holm < .05 and p.p_percentile_holm < .05),
                       sig_all_three=bool(p.p_wilcoxon_holm < .05 and p.p_percentile_holm < .05 and p.p_null_holm < .05),
                       shared_ci95_lo=s.lo95, shared_ci95_hi=s.hi95, shared_p_B=s.p_percentile, shared_holm_B=s.p_percentile_holm,
                       tost_pass_0p02=bool(p.lo90 > -.02 and p.hi90 < .02)))
T2 = pd.DataFrame(t2); T2.to_csv(OUT / "Table2_S2_canonical.csv", index=False)
pd.DataFrame(per).to_csv(OUT / "TableS3_per_target_deltas.csv", index=False)
S20 = R[R.id.isin(["P3", "P4", "P7"]) & (R.scheme != "pair_indep")].copy()
for m in (0.01, 0.02, 0.03): S20[f"equiv_{m}"] = (S20.lo90 > -m) & (S20.hi90 < m)
S20[["enc", "id", "scheme", "lo90", "hi90", "equiv_0.01", "equiv_0.02", "equiv_0.03"]].round(4).to_csv(OUT / "S20_four_decimals.csv", index=False)
pd.set_option("display.width", 250); print(T2.round(4).to_string(index=False))

# ---------- leave-one-target-out (S18)
if not a.skip_loto:
    L = []
    for ei, (enc, model) in enumerate(MODELS.items()):
        ids = list(COMP); obs = {k: observed(model, *COMP[k], Y) for k in ids}
        for drop in TARGETS:
            keep = [t for t in TARGETS if t != drop]; ix = [TARGETS.index(t) for t in keep]; pw, pp, pn = [], [], []
            for k in ids:
                D = boot(model, *COMP[k], a.loto_scheme, np.random.default_rng([SEED, 99, ei, int(k[1:]), TARGETS.index(drop)]), tg=keep)
                est = obs[k][ix].mean()
                pw.append(wilcoxon(obs[k][ix], method="exact").pvalue)
                pp.append(max(min(1, 2 * min((D <= 0).mean(), (D >= 0).mean())), 1 / B)); pn.append(max((np.abs(D - D.mean()) >= abs(est)).mean(), 1 / B))
            hw, hp, hn = holm(pw), holm(pp), holm(pn)
            for i, k in enumerate(ids):
                L.append(dict(enc=enc, id=k, dropped=drop, holm_wilcoxon=hw[i], holm_percentile=hp[i], holm_null=hn[i],
                              sig_W_and_B=bool(hw[i] < .05 and hp[i] < .05), sig_all_three=bool(hw[i] < .05 and hp[i] < .05 and hn[i] < .05)))
        print(enc, "leave-one-out done", flush=True)
    LD = pd.DataFrame(L); LD.to_csv(OUT / ("S18_loto_long.csv" if a.loto_scheme == "per_target" else "S18_loto_long_shared_indices.csv"), index=False)
    print(LD.groupby(["enc", "id"])[["sig_W_and_B", "sig_all_three"]].sum())

# ---------- check against the canonical values
if not a.no_verify:
    chk = []
    for r in T2.itertuples():
        d0, lo0, hi0 = CANON[(r.enc, r.id)]
        chk.append(dict(enc=r.enc, id=r.id, delta_diff=abs(r.delta - d0), lo95_diff=abs(r.ci95_lo - lo0), hi95_diff=abs(r.ci95_hi - hi0),
                        sig_matches=(r.sig_W_and_B == ((r.enc, r.id) in SIGNIFICANT))))
    C = pd.DataFrame(chk)
    C["delta_ok"] = C.delta_diff < 5e-5                       # deterministic: must match
    C["interval_ok"] = (C.lo95_diff < 2e-3) & (C.hi95_diff < 2e-3)   # Monte Carlo + numpy-version tolerance
    C["interval_exact"] = (C.lo95_diff < 1e-6) & (C.hi95_diff < 1e-6) if B == 10000 and SEED == 20261128 else np.nan
    C.to_csv(OUT / "reproduction_check.csv", index=False)
    print(C.round(6).to_string(index=False))
    print("Delta:", int(C.delta_ok.sum()), "/16 | intervals within 0.002:", int(C.interval_ok.sum()), "/16 | significance set:", int(C.sig_matches.sum()), "/16")
    if not (C.delta_ok.all() and C.sig_matches.all()):
        print("Reproduction check FAILED (delta or significance set differs).")
        if "ipykernel" not in sys.modules: sys.exit(1)
    else: print("Reproduction check passed.")
