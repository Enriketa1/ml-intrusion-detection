# Preliminary experimental results

Executed on the supplied UNSW-NB15 archive. The file named UNSW_NB15_testing-set.csv contains 175,341 rows and was used for training; the file named UNSW_NB15_training-set.csv contains 82,332 rows and was used for testing, consistent with conventional partition sizes. Official file identity has not been independently verified. ID, label and attack_cat excluded; preprocessing fitted on training only. Fixed model parameters as in evaluate.py.

| Model | Precision | Recall | F1 | ROC-AUC | Average precision |
|---|---:|---:|---:|---:|---:|
| Majority | 0.550600 | 1.000000 | 0.710177 | 0.500000 | 0.550600 |
| Logistic regression | 0.802875 | 0.930182 | 0.861853 | 0.955888 | 0.966642 |

Logistic regression confusion matrix (rows actual, columns predicted, order normal/attack): [[26647,10353],[3165,42167]]. Majority matrix: [[0,37000],[0,45332]].

Random forest execution exceeded the runtime limit; no result is available. These are preliminary benchmark measurements, not evidence of deployment performance, novelty or cross-network generalization. False positives remain substantial. Duplicate-flow and temporal leakage audits are pending. Reproduce using the larger file as the first argument and smaller file as the second argument to evaluate.py.


**Verification note:** Numerical results in prior project notes require independent rerun against the supplied dataset before being cited as verified findings.
