# Ringkasan E14 (amandemen A1)

## E14

| id   | model                          | test                                           |   stat |   ci_lo |   ci_hi | wins           |     p |   p_holm | confirmed   |
|:-----|:-------------------------------|:-----------------------------------------------|-------:|--------:|--------:|:---------------|------:|---------:|:------------|
| C1   | xlm-roberta-base               | merge_core_ties > single_ind                   |  0.012 |   0.008 |   0.017 | 11/11          | 0     |    0.004 | True        |
| C2   | indobenchmark_indobert-base-p1 | merge_core_ties > single_ind                   | -0.026 |  -0.041 |  -0.012 | 1/11           | 0.998 |    1     | False       |
| C3   | xlm-roberta-base               | joint_core > merge_core_ties                   |  0.009 |   0.003 |   0.016 | 9/11           | 0.012 |    0.049 | True        |
| C4   | indobenchmark_indobert-base-p1 | joint_core > merge_core_ties                   |  0.012 |  -0.002 |   0.028 | 8/11           | 0.104 |    0.312 | False       |
| C5   | xlm-roberta-base               | char_top3_anc_linear > rand3_anc_linear        |  0.031 |   0.019 |   0.042 | 10/11          | 0.002 |    0.014 | True        |
| C6   | indobenchmark_indobert-base-p1 | fam_top3_anc_linear > rand3_anc_linear         |  0.025 |   0.012 |   0.038 | 8/11           | 0.004 |    0.023 | True        |
| C7   | indobenchmark_indobert-base-p1 | merge_core_linear_rescaled > merge_core_linear |  0.014 |   0.006 |   0.022 | 8/11           | 0.007 |    0.034 | True        |
| C8   | xlm-roberta-base               | mean rho(char_XT, gain) > 0                    |  0.616 |   0.399 |   0.785 | 10/11 positive | 0.001 |    0.008 | True        |
| C9   | indobenchmark_indobert-base-p1 | mean rho(fam_Xind, gain) < 0                   |  0.279 |   0.197 |   0.361 | 11/11 positive | 1     |    1     | False       |
