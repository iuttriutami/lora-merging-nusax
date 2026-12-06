# Ringkasan v4

## E9

| model                          | method   | predictor       |   mean_rho |   ci_lo |   ci_hi | n_pos   |   p_two_sided |
|:-------------------------------|:---------|:----------------|-----------:|--------:|--------:|:--------|--------------:|
| xlm-roberta-base               | linear   | char_par_XT     |      0.785 |   0.703 |   0.847 | 10/10   |         0.002 |
| xlm-roberta-base               | linear   | char_np_XT      |      0.575 |   0.327 |   0.782 | 9/10    |         0.006 |
| xlm-roberta-base               | linear   | fam_XT          |      0.139 |  -0.043 |   0.322 | 7/10    |         0.188 |
| xlm-roberta-base               | linear   | char_par_Xind   |      0.827 |   0.79  |   0.86  | 10/10   |         0.002 |
| xlm-roberta-base               | linear   | fam_Xind        |      0.448 |   0.379 |   0.514 | 10/10   |         0.002 |
| xlm-roberta-base               | linear   | cos_ind         |      0.767 |   0.708 |   0.825 | 10/10   |         0.002 |
| xlm-roberta-base               | linear   | f1_single_donor |      0.633 |   0.322 |   0.87  | 9/10    |         0.006 |
| xlm-roberta-base               | ties     | char_par_XT     |      0.717 |   0.648 |   0.782 | 10/10   |         0.002 |
| xlm-roberta-base               | ties     | char_np_XT      |      0.485 |   0.272 |   0.668 | 9/10    |         0.008 |
| xlm-roberta-base               | ties     | fam_XT          |      0.116 |  -0.154 |   0.359 | 7/10    |         0.4   |
| xlm-roberta-base               | ties     | char_par_Xind   |      0.772 |   0.7   |   0.84  | 10/10   |         0.002 |
| xlm-roberta-base               | ties     | fam_Xind        |      0.501 |   0.378 |   0.633 | 10/10   |         0.002 |
| xlm-roberta-base               | ties     | cos_ind         |      0.648 |   0.572 |   0.718 | 10/10   |         0.002 |
| xlm-roberta-base               | ties     | f1_single_donor |      0.488 |   0.205 |   0.703 | 8/10    |         0.012 |
| indobenchmark_indobert-base-p1 | linear   | char_par_XT     |      0.14  |  -0.08  |   0.337 | 7/10    |         0.266 |
| indobenchmark_indobert-base-p1 | linear   | char_np_XT      |      0.1   |  -0.127 |   0.293 | 7/10    |         0.406 |
| indobenchmark_indobert-base-p1 | linear   | fam_XT          |      0.314 |   0.1   |   0.496 | 7/10    |         0.021 |
| indobenchmark_indobert-base-p1 | linear   | char_par_Xind   |      0.13  |  -0.055 |   0.287 | 7/10    |         0.215 |
| indobenchmark_indobert-base-p1 | linear   | fam_Xind        |      0.222 |   0.055 |   0.373 | 7/10    |         0.049 |
| indobenchmark_indobert-base-p1 | linear   | cos_ind         |      0.277 |   0.015 |   0.498 | 8/10    |         0.078 |
| indobenchmark_indobert-base-p1 | linear   | f1_single_donor |      0.8   |   0.71  |   0.88  | 10/10   |         0.002 |
| indobenchmark_indobert-base-p1 | ties     | char_par_XT     |     -0.012 |  -0.283 |   0.228 | 5/10    |         0.947 |
| indobenchmark_indobert-base-p1 | ties     | char_np_XT      |     -0.02  |  -0.298 |   0.2   | 6/10    |         0.93  |
| indobenchmark_indobert-base-p1 | ties     | fam_XT          |      0.199 |   0.011 |   0.379 | 6/10    |         0.078 |
| indobenchmark_indobert-base-p1 | ties     | char_par_Xind   |     -0.058 |  -0.29  |   0.157 | 5/10    |         0.65  |
| indobenchmark_indobert-base-p1 | ties     | fam_Xind        |      0.019 |  -0.122 |   0.149 | 5/10    |         0.797 |
| indobenchmark_indobert-base-p1 | ties     | cos_ind         |      0.077 |  -0.188 |   0.33  | 6/10    |         0.613 |
| indobenchmark_indobert-base-p1 | ties     | f1_single_donor |      0.722 |   0.595 |   0.83  | 10/10   |         0.002 |

## E9_fe

| model                          | method   | predictor       |   beta_per_SD |   ci_lo |   ci_hi |
|:-------------------------------|:---------|:----------------|--------------:|--------:|--------:|
| xlm-roberta-base               | linear   | char_par_XT     |         0.017 |  -0.025 |   0.059 |
| xlm-roberta-base               | linear   | fam_XT          |         0.009 |  -0.002 |   0.024 |
| xlm-roberta-base               | linear   | fam_Xind        |         0.011 |   0.002 |   0.018 |
| xlm-roberta-base               | linear   | f1_single_donor |         0.068 |   0.028 |   0.107 |
| xlm-roberta-base               | ties     | char_par_XT     |         0.007 |  -0.041 |   0.052 |
| xlm-roberta-base               | ties     | fam_XT          |         0.01  |  -0.005 |   0.027 |
| xlm-roberta-base               | ties     | fam_Xind        |         0.017 |   0.004 |   0.027 |
| xlm-roberta-base               | ties     | f1_single_donor |         0.05  |   0.004 |   0.097 |
| indobenchmark_indobert-base-p1 | linear   | char_par_XT     |        -0.005 |  -0.011 |   0.004 |
| indobenchmark_indobert-base-p1 | linear   | fam_XT          |         0.004 |  -0.002 |   0.011 |
| indobenchmark_indobert-base-p1 | linear   | fam_Xind        |         0.007 |   0.004 |   0.01  |
| indobenchmark_indobert-base-p1 | linear   | f1_single_donor |         0.056 |   0.049 |   0.063 |
| indobenchmark_indobert-base-p1 | ties     | char_par_XT     |        -0.018 |  -0.024 |  -0.01  |
| indobenchmark_indobert-base-p1 | ties     | fam_XT          |         0.003 |  -0.004 |   0.009 |
| indobenchmark_indobert-base-p1 | ties     | fam_Xind        |        -0.002 |  -0.007 |   0.002 |
| indobenchmark_indobert-base-p1 | ties     | f1_single_donor |         0.046 |   0.035 |   0.057 |

## E10

| model                          | scenario              |   mean_f1 |   delta_vs_core_equal_linear |   ci_lo |   ci_hi | wins   |   p_two_sided |
|:-------------------------------|:----------------------|----------:|-----------------------------:|--------:|--------:|:-------|--------------:|
| xlm-roberta-base               | core_equal_linear     |     0.704 |                        0     |   0     |   0     | 0/10   |         1     |
| xlm-roberta-base               | core_equal_ties       |     0.712 |                        0.007 |   0     |   0.015 | 7/10   |         0.104 |
| xlm-roberta-base               | devw_core_linear      |     0.722 |                        0.018 |   0.003 |   0.036 | 7/10   |         0.041 |
| xlm-roberta-base               | devw_core_ties        |     0.72  |                        0.015 |  -0.002 |   0.036 | 6/10   |         0.225 |
| xlm-roberta-base               | devw_top5char_linear  |     0.73  |                        0.026 |   0.005 |   0.052 | 8/10   |         0.027 |
| xlm-roberta-base               | devw_top5char_ties    |     0.731 |                        0.026 |   0.006 |   0.056 | 7/10   |         0.037 |
| xlm-roberta-base               | simw_char_top3_linear |     0.719 |                        0.015 |  -0.01  |   0.043 | 5/10   |         0.381 |
| xlm-roberta-base               | simw_char_top3_ties   |     0.716 |                        0.012 |  -0.008 |   0.037 | 6/10   |         0.441 |
| xlm-roberta-base               | simw_fam_top3_linear  |     0.686 |                       -0.018 |  -0.074 |   0.035 | 4/10   |         0.561 |
| xlm-roberta-base               | simw_fam_top3_ties    |     0.688 |                       -0.017 |  -0.075 |   0.039 | 5/10   |         0.613 |
| indobenchmark_indobert-base-p1 | core_equal_linear     |     0.65  |                        0     |   0     |   0     | 0/10   |         1     |
| indobenchmark_indobert-base-p1 | core_equal_ties       |     0.681 |                        0.031 |   0.017 |   0.043 | 9/10   |         0.004 |
| indobenchmark_indobert-base-p1 | devw_core_linear      |     0.676 |                        0.026 |   0.004 |   0.056 | 8/10   |         0.055 |
| indobenchmark_indobert-base-p1 | devw_core_ties        |     0.687 |                        0.037 |   0.025 |   0.056 | 10/10  |         0.002 |
| indobenchmark_indobert-base-p1 | devw_top5char_linear  |     0.664 |                        0.015 |  -0.001 |   0.033 | 7/10   |         0.15  |
| indobenchmark_indobert-base-p1 | devw_top5char_ties    |     0.683 |                        0.033 |   0.009 |   0.059 | 8/10   |         0.027 |
| indobenchmark_indobert-base-p1 | simw_char_top3_linear |     0.646 |                       -0.004 |  -0.02  |   0.012 | 6/10   |         0.678 |
| indobenchmark_indobert-base-p1 | simw_char_top3_ties   |     0.662 |                        0.012 |  -0.01  |   0.031 | 7/10   |         0.311 |
| indobenchmark_indobert-base-p1 | simw_fam_top3_linear  |     0.672 |                        0.023 |  -0.011 |   0.064 | 7/10   |         0.342 |
| indobenchmark_indobert-base-p1 | simw_fam_top3_ties    |     0.673 |                        0.023 |  -0.01  |   0.064 | 7/10   |         0.326 |
