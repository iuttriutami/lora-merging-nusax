# Ringkasan E16

## operators

| model                          | pool   | scenario          |   mean_f1 |   delta_vs_ind |   delta_vs_linear |   ci_lo |   ci_hi | wins   |   p_two_sided |
|:-------------------------------|:-------|:------------------|----------:|---------------:|------------------:|--------:|--------:|:-------|--------------:|
| indobenchmark_indobert-base-p1 | all    | scaled_lambda_dev |     0.697 |          0.081 |             0.043 |   0.028 |   0.061 | 10/10  |         0.002 |
| indobenchmark_indobert-base-p1 | all    | linear_rescaled   |     0.695 |          0.079 |             0.041 |   0.025 |   0.057 | 9/10   |         0.006 |
| indobenchmark_indobert-base-p1 | all    | scaled_x1.5       |     0.695 |          0.078 |             0.041 |   0.028 |   0.054 | 10/10  |         0.002 |
| indobenchmark_indobert-base-p1 | all    | ties              |     0.695 |          0.078 |             0.041 |   0.023 |   0.057 | 9/10   |         0.006 |
| indobenchmark_indobert-base-p1 | all    | scaled_x2.0       |     0.694 |          0.077 |             0.04  |   0.02  |   0.058 | 9/10   |         0.01  |
| indobenchmark_indobert-base-p1 | all    | dare_ties_p0.5    |     0.677 |          0.061 |             0.023 |  -0.004 |   0.049 | 7/10   |         0.133 |
| indobenchmark_indobert-base-p1 | all    | scaled_x3.0       |     0.658 |          0.042 |             0.004 |  -0.031 |   0.039 | 7/10   |         0.824 |
| indobenchmark_indobert-base-p1 | all    | dare_linear_p0.9  |     0.655 |          0.039 |             0.001 |  -0.001 |   0.003 | 6/10   |         0.26  |
| indobenchmark_indobert-base-p1 | all    | scaled_x1.0       |     0.654 |          0.037 |             0     |   0     |   0     | 0/10   |         1     |
| indobenchmark_indobert-base-p1 | all    | dare_linear_p0.5  |     0.654 |          0.037 |            -0     |  -0.001 |   0.001 | 4/10   |         0.922 |
| indobenchmark_indobert-base-p1 | all    | scaled_x0.5       |     0.48  |         -0.136 |            -0.174 |  -0.201 |  -0.145 | 0/10   |         0.002 |
| indobenchmark_indobert-base-p1 | all    | dare_ties_p0.9    |     0.391 |         -0.226 |            -0.263 |  -0.312 |  -0.212 | 0/10   |         0.002 |
| indobenchmark_indobert-base-p1 | core   | scaled_lambda_dev |     0.683 |          0.067 |             0.034 |   0.018 |   0.058 | 10/10  |         0.002 |
| indobenchmark_indobert-base-p1 | core   | scaled_x1.5       |     0.683 |          0.067 |             0.034 |   0.023 |   0.044 | 10/10  |         0.002 |
| indobenchmark_indobert-base-p1 | core   | ties              |     0.681 |          0.064 |             0.031 |   0.017 |   0.043 | 9/10   |         0.004 |
| indobenchmark_indobert-base-p1 | core   | scaled_x2.0       |     0.68  |          0.064 |             0.031 |   0.01  |   0.052 | 9/10   |         0.021 |
| indobenchmark_indobert-base-p1 | core   | dare_ties_p0.5    |     0.677 |          0.061 |             0.027 |   0.007 |   0.046 | 9/10   |         0.027 |
| indobenchmark_indobert-base-p1 | core   | linear_rescaled   |     0.674 |          0.057 |             0.024 |   0.017 |   0.03  | 10/10  |         0.002 |
| indobenchmark_indobert-base-p1 | core   | scaled_x1.0       |     0.65  |          0.033 |             0     |   0     |   0     | 0/10   |         1     |
| indobenchmark_indobert-base-p1 | core   | dare_linear_p0.5  |     0.65  |          0.033 |            -0     |  -0.002 |   0.003 | 6/10   |         0.959 |
| indobenchmark_indobert-base-p1 | core   | dare_linear_p0.9  |     0.649 |          0.032 |            -0.001 |  -0.005 |   0.003 | 6/10   |         0.729 |
| indobenchmark_indobert-base-p1 | core   | dare_ties_p0.9    |     0.645 |          0.028 |            -0.005 |  -0.042 |   0.026 | 6/10   |         0.811 |
| indobenchmark_indobert-base-p1 | core   | scaled_x3.0       |     0.639 |          0.023 |            -0.01  |  -0.056 |   0.035 | 4/10   |         0.629 |
| indobenchmark_indobert-base-p1 | core   | scaled_x0.5       |     0.498 |         -0.118 |            -0.151 |  -0.17  |  -0.131 | 0/10   |         0.002 |
| xlm-roberta-base               | all    | ties              |     0.708 |          0.066 |             0.02  |   0.009 |   0.032 | 9/10   |         0.008 |
| xlm-roberta-base               | all    | scaled_lambda_dev |     0.707 |          0.065 |             0.019 |   0.009 |   0.03  | 9/10   |         0.004 |
| xlm-roberta-base               | all    | linear_rescaled   |     0.701 |          0.06  |             0.014 |   0.004 |   0.024 | 8/10   |         0.025 |
| xlm-roberta-base               | all    | scaled_x2.0       |     0.699 |          0.058 |             0.012 |   0.002 |   0.022 | 6/10   |         0.086 |
| xlm-roberta-base               | all    | scaled_x1.5       |     0.695 |          0.054 |             0.008 |   0.001 |   0.014 | 8/10   |         0.059 |
| xlm-roberta-base               | all    | dare_linear_p0.5  |     0.688 |          0.046 |             0     |  -0.002 |   0.003 | 3/10   |         0.879 |
| xlm-roberta-base               | all    | scaled_x1.0       |     0.687 |          0.046 |             0     |   0     |   0     | 0/10   |         1     |
| xlm-roberta-base               | all    | dare_ties_p0.5    |     0.687 |          0.045 |            -0.001 |  -0.018 |   0.017 | 3/10   |         0.939 |
| xlm-roberta-base               | all    | scaled_x3.0       |     0.686 |          0.045 |            -0.001 |  -0.02  |   0.019 | 4/10   |         0.922 |
| xlm-roberta-base               | all    | dare_linear_p0.9  |     0.683 |          0.042 |            -0.004 |  -0.009 |   0     | 3/10   |         0.129 |
| xlm-roberta-base               | all    | scaled_x0.5       |     0.648 |          0.007 |            -0.039 |  -0.07  |  -0.013 | 3/10   |         0.031 |
| xlm-roberta-base               | all    | dare_ties_p0.9    |     0.197 |         -0.444 |            -0.49  |  -0.529 |  -0.448 | 0/10   |         0.002 |
| xlm-roberta-base               | core   | ties              |     0.712 |          0.07  |             0.007 |  -0     |   0.015 | 7/10   |         0.107 |
| xlm-roberta-base               | core   | linear_rescaled   |     0.712 |          0.07  |             0.007 |  -0.001 |   0.017 | 6/10   |         0.178 |
| xlm-roberta-base               | core   | scaled_lambda_dev |     0.71  |          0.068 |             0.005 |  -0.006 |   0.021 | 6/10   |         0.65  |
| xlm-roberta-base               | core   | scaled_x1.5       |     0.707 |          0.066 |             0.003 |  -0.006 |   0.013 | 5/10   |         0.658 |
| xlm-roberta-base               | core   | dare_linear_p0.5  |     0.706 |          0.064 |             0.001 |  -0.003 |   0.005 | 6/10   |         0.643 |
| xlm-roberta-base               | core   | scaled_x1.0       |     0.705 |          0.063 |             0     |   0     |   0     | 0/10   |         1     |
| xlm-roberta-base               | core   | scaled_x2.0       |     0.686 |          0.045 |            -0.018 |  -0.039 |   0.007 | 2/10   |         0.162 |
| xlm-roberta-base               | core   | dare_linear_p0.9  |     0.686 |          0.044 |            -0.019 |  -0.028 |  -0.01  | 1/10   |         0.008 |
| xlm-roberta-base               | core   | dare_ties_p0.5    |     0.683 |          0.042 |            -0.021 |  -0.034 |  -0.008 | 2/10   |         0.02  |
| xlm-roberta-base               | core   | scaled_x0.5       |     0.65  |          0.008 |            -0.055 |  -0.07  |  -0.042 | 0/10   |         0.002 |
| xlm-roberta-base               | core   | scaled_x3.0       |     0.606 |         -0.035 |            -0.099 |  -0.14  |  -0.056 | 1/10   |         0.004 |
| xlm-roberta-base               | core   | dare_ties_p0.9    |     0.542 |         -0.099 |            -0.162 |  -0.201 |  -0.127 | 0/10   |         0.002 |

## large

| comparison                     |   delta |   ci_lo |   ci_hi | wins   |   p_two_sided |
|:-------------------------------|--------:|--------:|--------:|:-------|--------------:|
| merge_core_linear - single_ind |   0.073 |   0.046 |   0.105 | 10/10  |         0.002 |
| merge_core_ties - single_ind   |   0.039 |   0.008 |   0.077 | 6/10   |         0.051 |
| merge_core_linear - joint_core |  -0.019 |  -0.034 |  -0.005 | 2/10   |         0.027 |
| merge_core_ties - joint_core   |  -0.054 |  -0.068 |  -0.041 | 0/10   |         0.002 |
