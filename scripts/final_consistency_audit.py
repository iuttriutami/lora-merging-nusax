"""Final consistency audit (CPU only). Run next to reproduce_table2.py; needs preds_test.pkl and ind_test.csv.

  A. Environment record (python, numpy, scipy, pandas) and the exact Wilcoxon test checked against full sign-flip
     enumeration on the stored per-target differences (zero differences, tied ranks) for all 16 comparisons.
  B. Bootstrap reconciliation. Resampling variants are compared with (i) the manuscript values (Table 2) and
     (ii) an external audit file (Table2_S2_S4_canonical.csv, mode 'independent'), if one is found, and with the Monte
     Carlo noise obtained by repeating the canonical procedure with a second seed.
Outputs (folder --out): audit_environment.json, audit_wilcoxon_enumeration.csv, audit_bootstrap_variants.csv, audit_bootstrap_summary.csv
Works as a script or pasted into a notebook cell (no arguments needed on Kaggle).
"""
import argparse, glob, itertools, json, os, platform, sys
from pathlib import Path
import numpy as np, pandas as pd, scipy
from scipy.stats import rankdata, wilcoxon

ap = argparse.ArgumentParser()
ap.add_argument("--pred"); ap.add_argument("--test"); ap.add_argument("--audit-csv"); ap.add_argument("--out")
ap.add_argument("--B", type=int, default=10000); ap.add_argument("--seed", type=int, default=20261128)
ap.add_argument("--no-verify", action="store_true"); ap.add_argument("--trusted-pickle", action="store_true")
a, _ = ap.parse_known_args()
here = Path(__file__).resolve().parent if "__file__" in globals() else Path(".")
def find_all(pattern, roots=(".", "/kaggle/working", "/kaggle/input")):
    seen = []
    for r in [str(here), str(here.parent)] + list(roots):
        for h in glob.glob(os.path.join(r, "**", pattern), recursive=True):
            h = os.path.abspath(h)
            if h not in seen: seen.append(h)
    return seen
def find(pattern): 
    h = find_all(pattern); return h[0] if h else None
# reproduce_table2.py: take the NEW version (it contains parse_known_args); older copies in /kaggle/input are skipped
cands = find_all("reproduce_table2.py"); src = next((c for c in cands if "parse_known_args" in open(c).read()), None)
if not src:
    raise SystemExit("No up-to-date reproduce_table2.py found (candidates: %s). Upload the new version next to this script." % cands)
print("using", src, "| old versions skipped:", [c for c in cands if "parse_known_args" not in open(c).read()])
if not a.pred: a.pred = find("preds_test.pkl")
if not a.test: a.test = find("ind_test.csv")
if not (a.pred and a.test): raise SystemExit("preds_test.pkl / ind_test.csv not found: add them as inputs or pass --pred / --test")
print("pred:", a.pred, "| test:", a.test)
out = Path(a.out or ("/kaggle/working/audit_out" if os.path.isdir("/kaggle/working") else "audit_out")); out.mkdir(parents=True, exist_ok=True)

# --- reuse data loading, label coding, f1_w, multi, boot of reproduce_table2.py (everything before the main loop)
code = open(src).read().split("# ---------- all comparisons")[0]
argv = ["x"] + sum([[f, v] for f, v in (("--pred", a.pred), ("--test", a.test)) if v], []) + ["--bootstrap", str(a.B), "--seed", str(a.seed), "--out", str(out / "_tmp")]
argv += (["--no-verify"] if a.no_verify else []) + (["--trusted-pickle"] if a.trusted_pickle else [])
old = sys.argv; sys.argv = argv; ns = {"__name__": "repro"}
try: exec(compile(code, src, "exec"), ns)
finally: sys.argv = old
MODELS, COMP, TARGETS, CANON, N, Y = (ns[k] for k in ("MODELS", "COMP", "TARGETS", "CANON", "N", "Y"))
observed, f1_w, multi, boot = ns["observed"], ns["f1_w"], ns["multi"], ns["boot"]; B = a.B

# ================= A. environment and Wilcoxon
env = dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__, pandas=pd.__version__,
           wilcoxon_call='scipy.stats.wilcoxon(d, method="exact")  # two-sided, zero_method="wilcox" (zeros dropped), n = 10 per-target differences')
json.dump(env, open(out / "audit_environment.json", "w"), indent=1); print(env)
rows = []
for enc, model in MODELS.items():
    for pid, (A_, B_) in COMP.items():
        d = observed(model, A_, B_, Y); nz = d[d != 0]; n = len(nz); r = rankdata(np.abs(nz)); mu = r.sum() / 2
        tot = np.array([r[np.array(s, bool)].sum() for s in itertools.product([0, 1], repeat=n)])
        pe = float((np.abs(tot - mu) >= abs(r[nz > 0].sum() - mu) - 1e-9).mean()); ps = float(wilcoxon(d, method="exact").pvalue)
        rows.append(dict(enc=enc, id=pid, n_target=len(d), zeros=len(d) - n, tied_abs_ranks=int(len(r) - len(set(r))),
                         p_scipy=ps, p_enumeration=pe, abs_diff=abs(ps - pe)))
W = pd.DataFrame(rows); W.to_csv(out / "audit_wilcoxon_enumeration.csv", index=False)
print(W.to_string(index=False)); print("max |scipy - enumeration| =", W.abs_diff.max())

# ================= B. bootstrap variants
def variant(model, A_, B_, kind, rng):
    """kind: slot (canonical per_target), shared_slot (one sentence draw per target and replicate, shared by repeated target slots),
    fixed_targets (no target resampling), targets_only (no sentence resampling)"""
    nt = len(TARGETS)
    if kind == "targets_only":
        d = observed(model, A_, B_, Y); idx = rng.integers(0, nt, size=(B, nt)); return d[idx].mean(1)
    if kind == "fixed_targets":
        return np.mean([f1_w(model, A_, t, (Wt := multi(rng, B, N))) - f1_w(model, B_, t, Wt) for t in TARGETS], axis=0)
    idx = rng.integers(0, nt, size=(B, nt)); D = np.zeros((B, nt))
    if kind == "shared_slot":
        for ti, t in enumerate(TARGETS):
            Wt = multi(rng, B, N); dt = f1_w(model, A_, t, Wt) - f1_w(model, B_, t, Wt)
            D[idx == ti] = np.broadcast_to(dt[:, None], (B, nt))[idx == ti]
        return D.mean(1)
    raise ValueError(kind)
def ci(D): return np.percentile(D, [2.5, 97.5])
res = []
for ei, (enc, model) in enumerate(MODELS.items()):
    for pid, (A_, B_) in COMP.items():
        base = [a.seed, ei, int(pid[1:])]
        for name, fn in (("canonical_slot_seed1", lambda: boot(model, A_, B_, "per_target", np.random.default_rng(base + [0]))),
                         ("canonical_slot_seed2", lambda: boot(model, A_, B_, "per_target", np.random.default_rng([a.seed + 1, ei, int(pid[1:]), 0]))),
                         ("shared_slot", lambda: variant(model, A_, B_, "shared_slot", np.random.default_rng(base + [7]))),
                         ("fixed_targets", lambda: variant(model, A_, B_, "fixed_targets", np.random.default_rng(base + [8]))),
                         ("targets_only", lambda: variant(model, A_, B_, "targets_only", np.random.default_rng(base + [9])))):
            lo, hi = ci(fn()); res.append(dict(enc=enc, id=pid, variant=name, lo95=lo, hi95=hi, width=hi - lo))
        print(enc, pid, "done", flush=True)
R = pd.DataFrame(res); R.to_csv(out / "audit_bootstrap_variants.csv", index=False)
P = R.pivot(index=["enc", "id"], columns="variant", values=["lo95", "hi95"])
ref = pd.DataFrame([dict(enc=e, id=p, ms_lo=v[1], ms_hi=v[2]) for (e, p), v in CANON.items()]).set_index(["enc", "id"])
ext = a.audit_csv if a.audit_csv and os.path.exists(a.audit_csv) else find("*Table2_S2_S4_canonical.csv")
if ext:
    X = pd.read_csv(ext); X = X[X["mode"] == "independent"].rename(columns={"encoder": "enc", "ci95_lo": "ext_lo", "ci95_hi": "ext_hi"}).set_index(["enc", "id"])[["ext_lo", "ext_hi"]]
    ref = ref.join(X); print("external audit file:", ext)
S = []
variants = [v for v in R.variant.unique()]
for v in variants:
    lo, hi = P["lo95"][v], P["hi95"][v]
    row = dict(variant=v, mean_width=float((hi - lo).mean()))
    row["max_abs_diff_vs_manuscript_Table2"] = float(max((lo - ref.ms_lo).abs().max(), (hi - ref.ms_hi).abs().max()))
    if ext: row["max_abs_diff_vs_external_audit"] = float(max((lo - ref.ext_lo).abs().max(), (hi - ref.ext_hi).abs().max()))
    S.append(row)
S = pd.DataFrame(S); S.to_csv(out / "audit_bootstrap_summary.csv", index=False)
mc = float(max((P["lo95"]["canonical_slot_seed1"] - P["lo95"]["canonical_slot_seed2"]).abs().max(), (P["hi95"]["canonical_slot_seed1"] - P["hi95"]["canonical_slot_seed2"]).abs().max()))
print(S.to_string(index=False)); print(f"Monte Carlo noise of the canonical procedure (two seeds, max endpoint difference): {mc:.4f}")
print("Reading: a variant 'matches' a source when its max endpoint difference is of the order of the Monte Carlo noise above.")
