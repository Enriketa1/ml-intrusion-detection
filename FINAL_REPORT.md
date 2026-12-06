# Network Intrusion Detection: Feature-Overlap Sensitivity Analysis

Author: Enriketa Hoxha — portfolio project, assisted implementation; not peer reviewed.

## Abstract
This benchmark compares majority classification, logistic regression and a reduced random forest on a supplied UNSW-NB15 archive. An additional evaluation excludes test feature rows matching training feature hashes. Random forest F1 decreases from 0.920606 to 0.912126; ROC-AUC decreases from 0.983602 to 0.981020. Results are descriptive and do not establish deployment performance.

## Methods
Train on 175341 rows from the supplied file named UNSW_NB15_testing-set.csv and test on 82332 rows from the supplied file named UNSW_NB15_training-set.csv. The filenames are reversed relative to conventional partition sizes; official provenance is unverified. Exclude id, label and attack_cat. Fit median imputation, standardization and categorical imputation/one-hot encoding on training only. Use balanced logistic regression and balanced random forest (15 trees, depth 15, seed 42). Evaluate the same fitted models on full and overlap-excluded test sets. Hash screening identifies 8541 matching test rows, leaving 73791. No tuning on the reduced test set.

## Results
| Model | Test subset | Precision | Recall | F1 | ROC-AUC | AP |
|---|---|---:|---:|---:|---:|---:|
| Majority | Full | .550600 | 1 | .710177 | .5 | .550600 |
| Majority | Nonoverlap | .518532 | 1 | .682939 | .5 | .518532 |
| Logistic | Full | .802875 | .930182 | .861853 | .955888 | .966642 |
| Logistic | Nonoverlap | .780656 | .917597 | .843605 | .949310 | .957344 |
| Forest | Full | .875515 | .970595 | .920606 | .983602 | .987568 |
| Forest | Nonoverlap | .864363 | .965476 | .912126 | .981020 | .983703 |

Nonoverlap forest confusion matrix: [[29731,5797],[1321,36942]], rows actual and columns predicted, normal then attack.

## Limitations
Feature hashes screen overlap, not underlying flow identity. Within-split repetitions remain. Removing matching rows changes class prevalence and is not a causal leakage estimate. No temporal or external validation, confidence intervals or novelty claims. Earlier exploratory forest used different preprocessing; this report supersedes its comparison.

## Reproduce
Install requirements.txt and run:
```sh
python sensitivity.py UNSW_NB15_testing-set.csv UNSW_NB15_training-set.csv
```
Argument order applies to the supplied reversed-name archive only. Use the actual training partition first for other copies. Raw data not redistributed. Dataset: https://research.unsw.edu.au/projects/unsw-nb15-dataset


**Verification note:** Numerical results require independent rerun before being cited as verified findings.
