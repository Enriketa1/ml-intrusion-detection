# Extended benchmark and feature overlap audit

Baseline and logistic regression measurements were reproduced. The original 100-tree forest exceeded the runtime limit. A separate exploratory forest used 15 trees, max_depth=15, class_weight=balanced, random_state=42, pandas one-hot encoding with test columns aligned to training columns. This differs from the original preprocessing pipeline.

| Model | Precision | Recall | F1 | ROC-AUC | AP |
|---|---:|---:|---:|---:|---:|
| Reduced random forest | .881908 | .966359 | .922204 | .984017 | .988098 |

Confusion matrix: [[31134,5866],[1525,43807]].

Feature-row hashes (excluding id, label, attack_cat) indicate 74,301 repeated training rows beyond first occurrence, 28,386 repeated test rows beyond first occurrence, and 8,541 test rows with a matching training hash (10.37%). Hash matches are a screening measure, not proof of identical underlying flows or leakage. Official split provenance remains unverified. An overlap-excluded sensitivity analysis and temporal/generalization evaluation remain pending. Results are exploratory and not deployment guarantees.


**Verification note:** Numerical results require independent rerun before being cited as verified findings.
