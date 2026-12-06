# LoRA adapter merging for zero-shot sentiment transfer to Indonesian local languages

Code, per-sentence predictions, result tables and verification scripts for the manuscript
*LoRA Adapter Merging for Zero-Shot Sentiment Transfer to Indonesian Local Languages* (anonymous submission).

Models: XLM-R base and IndoBERT base (LoRA adapters). Data: NusaX-senti (ten local languages) and NusaTranslation (eleven targets, replication).

## What is here

| Folder | Content |
|---|---|
| `scripts/check_v64_table2.py` | **Reference check for the submitted Tables 2, S2 and S4.** Recomputes the bootstrap intervals with both resampling procedures and compares them with `checks/v64/Table2_S2_S4_canonical.csv`. |
| `scripts/reproduce_table2.py` | Earlier (v63) procedure: recomputes Table 2 and the leave-one-target-out tables from stored predictions without a GPU. Its bootstrap intervals are about 5% narrower than the submitted ones (see below); use it for the point estimates, exact Wilcoxon tests and the earlier values. |
| `scripts/make_table4_figure.py` | Renders Table 4 (merging operators vs. linear merging) to `figures/Table4.png` and `.pdf`. |
| `scripts/final_consistency_audit.py` | Records library versions, checks the exact Wilcoxon test against full sign-flip enumeration, and compares bootstrap variants with the manuscript values (Monte Carlo noise included). |
| `scripts/check_drive_timestamps.py` | Cross-checks repository files against the storage-server record (`checks/drive_server_timestamps.csv`; Table S8 of the Supplementary). |
| `DISCREPANCIES.md` | Superseded earlier values and why they were replaced. |
| `checks/v64/` | Canonical outputs of the submitted manuscript and Supplementary: `Table2_S2_S4_canonical.csv`, `S18_NusaX_LOTO.csv`, `S19_replication_LOTO.csv`, `S20_equivalence.csv`, `S17_canonical.csv`, `Table6_canonical.csv`, `Table7_recomputed.csv`, `S7_per_target_recomputed.csv`, `random_baselines_asymptotic.csv`, `scheduled_steps.csv`, `audit_status.csv`, `provenance.json`, and `check_v64_table2_result.csv` (result of `check_v64_table2.py`). |
| `checks/legacy_v63/` | Outputs of `reproduce_table2.py` (earlier procedure), kept for comparison. |
| `checks/drive_server_timestamps.csv` | Storage-server record used by `check_drive_timestamps.py`. |
| `predictions/` | Per-sentence predictions of the main run (`preds_test.pkl`, `ind_test.csv`). |
| `results_*` | Result files of the experiments (`results_v2` includes `merge_long_v2.csv`; `results_E16` the operator comparison behind Table 4). |
| `confirmatory/` | Pre-specification (`prereg/preregistration_v4.json`), amendment A1 (`prereg/amendment_A1.json`), the first A1 run (Colab), the Kaggle A1 run and the two E20 executions (`E20_run1`, `E20_run2`, including the void-metric files). |
| `SHA256SUMS.txt` | SHA-256 of every file in `predictions/`, `confirmatory/` and `results_*`. |

`predictions/`, `results_*` and `confirmatory/` hold the artefacts produced by the authors' build step. Trained adapter weights are not included because of their size; every reported number can be recomputed from the stored predictions and result files.

## Reproduce Table 2 as submitted (CPU, about 5 minutes at B = 10,000)

```bash
pip install numpy pandas scipy
python scripts/check_v64_table2.py --pred predictions/preds_test.pkl --test predictions/ind_test.csv \
       --audit-csv checks/v64/Table2_S2_S4_canonical.csv --out checks_rerun
```

Settings: hierarchical paired bootstrap, B = 10,000 (canonical archive: audit-notebook seeds 2026/99/7; `scripts/check_v64_table2.py` re-implements it with seed 20261128 and agrees within 0.002); exact Wilcoxon on the ten per-target differences; Holm across P1-P8 within each encoder.
Two resampling procedures are compared with the submitted file. Mode `independent` of that file is the *shared-slot* procedure: targets are drawn with replacement, each drawn target gets its own sentence resample, and repeated copies of one target in a replicate share that resample. Mode `shared` uses one set of sentence indices for all targets.
Recomputation with different seeds agrees with the submitted intervals to within 0.0018 on every endpoint (`checks/v64/check_v64_table2_result.csv`; Monte Carlo noise of the procedure: up to 0.002) and changes no decision.
Tail counts (`tail_le`, `tail_ge`) differ by up to about 130 of 10,000 between runs and are not exact.

## Earlier procedure

`scripts/reproduce_table2.py` (arguments as before: `--pred`, `--test`, `--out`; `--skip-loto`, `--loto-scheme cross_target`) draws an independent sentence resample for every drawn target copy. Its intervals are about 5% narrower than the submitted ones. It is retained because it reproduces the earlier values in `checks/legacy_v63/` and the exact tests; the submitted intervals, equivalence results and leave-one-target-out counts are those in `checks/v64/`.

## Pre-specification and chronology

`confirmatory/prereg/preregistration_v4.json` (SHA-256 e384f835...) and `amendment_A1.json` (SHA-256 0edd7fc5...) were deposited by the authors, not in an external registry. The storage-server record of upload times is in `checks/drive_server_timestamps.csv`; run

```bash
python scripts/check_drive_timestamps.py --csv checks/drive_server_timestamps.csv --root .
```

to compare file hashes with it. Archives extracted on upload (for example `hasil_E14.zip`, MD5 6db128fc7ef4272692369e47bd3f7ba3) must be present as the original zip to match.

## Licence and data

Code: MIT (see `LICENSE`). NusaX and NusaTranslation/NusaWrites are distributed by their authors under their own licences; check them before reuse. Adapter weights are not distributed in this repository.
