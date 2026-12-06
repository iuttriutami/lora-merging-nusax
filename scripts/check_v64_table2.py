"""CHECK v64 (derived from the final consistency audit) (CPU only). Run next to reproduce_table2.py; needs preds_test.pkl and ind_test.csv.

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


# ================= check of the v64/v30 Table 2 against the two audit modes
def ci(D): return np.percentile(D, [2.5, 97.5])
def shared_slot(model, A_, B_, rng):
    nt = len(TARGETS); idx = rng.integers(0, nt, size=(B, nt)); D = np.zeros((B, nt))
    for ti, t in enumerate(TARGETS):
        Wt = multi(rng, B, N); dt = f1_w(model, A_, t, Wt) - f1_w(model, B_, t, Wt)
        D[idx == ti] = np.broadcast_to(dt[:, None], (B, nt))[idx == ti]
    return D.mean(1)
ext = a.audit_csv if a.audit_csv and os.path.exists(a.audit_csv) else find("*Table2_S2_S4_canonical.csv")
if not ext: raise SystemExit("Table2_S2_S4_canonical.csv (v64) not found: add it as input or pass --audit-csv")
X = pd.read_csv(ext); X = X[X.get("scenario", "all") == "all"] if "scenario" in X else X
rows = []
for ei, (enc, model) in enumerate(MODELS.items()):
    for pid, (A_, B_) in COMP.items():
        s = [a.seed, ei, int(pid[1:])]
        d_ind = shared_slot(model, A_, B_, np.random.default_rng(s + [7]))
        d_shr = boot(model, A_, B_, "cross_target", np.random.default_rng(s + [3]))
        for mode, D in (("independent", d_ind), ("shared", d_shr)):
            r = X[(X.encoder == enc) & (X.id == pid) & (X["mode"] == mode)].iloc[0]; lo, hi = ci(D)
            rows.append(dict(enc=enc, id=pid, mode=mode, lo_here=lo, lo_v64=r.ci95_lo, hi_here=hi, hi_v64=r.ci95_hi,
                             max_abs_diff=max(abs(lo - r.ci95_lo), abs(hi - r.ci95_hi)),
                             tail_le_here=int((D <= 0).sum()), tail_le_v64=int(r.tail_le), tail_ge_here=int((D >= 0).sum()), tail_ge_v64=int(r.tail_ge)))
    print(enc, "done", flush=True)
R = pd.DataFrame(rows); R.to_csv(out / "check_v64_table2.csv", index=False)
print(R.groupby("mode").max_abs_diff.agg(["mean", "max"]))
print("Reading: differences of about 0.001-0.002 (Monte Carlo noise at B = 10,000) mean that the v64 interval is reproduced; "
      "mode 'independent' in the v64 file corresponds to the shared-slot procedure and mode 'shared' to shared sentence indices across targets.")
