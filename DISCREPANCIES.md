# Superseded values and discrepancies

Values that appeared in earlier versions of the analysis and were replaced. The submitted manuscript and Supplementary use the values in `checks/v64/`
(shared-slot bootstrap, B = 10,000; canonical archive seeds 2026/99/7; independently re-implemented in `scripts/check_v64_table2.py` with seed 20261128, agreement within 0.002).

**Bootstrap procedure.** The earlier script `scripts/reproduce_table2.py` resamples sentences independently for every drawn target copy. The submitted procedure lets repeated copies of one target within a replicate share one sentence resample; its intervals are about 4.8% wider (for example IndoBERT P3 null-centred p 0.0784/0.0973 in the submitted tables against 0.070 in the earlier run). The rows below that quote 'canonical value' refer to the earlier script; where they differ from `checks/v64/`, the latter apply.

| Item | Earlier value | Canonical value | Note |
|---|---|---|---|
| XLM-R P3, independent p_B (2,000 replicates) | 0.036; Holm 0.108 | 0.023; Holm 0.068 | a verification run did not reproduce the earlier value; no verdict changes |
| XLM-R P4, independent p_B | 0.064; Holm 0.128 | 0.042; Holm 0.083 | idem |
| XLM-R P7, independent p_B | 0.107; Holm 0.128 | 0.076; Holm 0.083 | idem |
| IndoBERT P3, null-centred Holm-adjusted p | 0.055 to 0.079 across earlier runs | 0.070 | not significant in all of them |
| Leave-one-target-out, null-centred criterion, XLM-R P1, P2, P6 | 8 of 10 analyses (6 with shared indices) | 10 of 10 (independent indices) | earlier computation could not be reproduced with the stored script; shared-index analysis not repeated unless `--loto-scheme cross_target` is run |
| XLM-R P7 per-target, lower limit of the 90% interval (earlier run) | -0.0304 | -0.0290 (per-target) | verdict at +-0.03 borderline |

Source: statements removed from the Supplementary (S2, S18, S20) and kept here so that the article reports only the final method and results.
