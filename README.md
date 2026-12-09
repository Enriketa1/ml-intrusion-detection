# Machine Learning-Based Network Intrusion Detection

## Research question
How do logistic regression and random forest compare on binary network intrusion classification using the official UNSW-NB15 training and test partitions?

Status: majority baseline and logistic regression executed on local dataset copies; random forest pending.

## Dataset
Obtain UNSW_NB15_training-set.csv and UNSW_NB15_testing-set.csv from the [UNSW-NB15 dataset page](https://research.unsw.edu.au/projects/unsw-nb15-dataset). Respect the dataset terms. Raw data is not redistributed.

## Reproduce
Install requirements and run:
```sh
pip install -r requirements.txt
python evaluate.py UNSW_NB15_training-set.csv UNSW_NB15_testing-set.csv
```

The preprocessing pipeline is fitted only on training data. ID, label and attack_cat are excluded from predictors. Models use fixed parameters and seed; test data must not be used for tuning. Metrics include precision, recall, F1, ROC-AUC, average precision and confusion matrix. The majority-class baseline provides context.

## Limitations
The official split is not evidence of temporal or cross-network generalization. Synthetic traffic, dataset artifacts, class imbalance and possible duplicate flows limit external validity. Results are preliminary; no novelty or external generalization claims are made.


**Verification note:** Numerical results in prior project notes require independent rerun against the supplied dataset before being cited as verified findings.

## Evaluation protocol and reporting

The experiment compares a majority baseline, balanced logistic regression and balanced random forest. Preprocessing is fitted exclusively on training data. Before running, verify partition provenance against the original dataset distribution: local copies may have misleading filenames. Record row counts, class distributions, file hashes and library versions.

Save the JSON output using `python evaluate.py TRAIN.csv TEST.csv > results.json`. Report precision, recall, F1, ROC-AUC, average precision and confusion matrices for all three models. Check exact feature overlap between partitions before interpreting generalization. The completed runs are reported below.

## Executed preliminary results

Local files were named in reverse relative to conventional partition sizes; training used 175,341 rows and testing 82,332 rows. Original provenance was not independently authenticated. Exact feature-row hash overlap was found in 8,541 test rows (10.37%), so results do not establish generalization to unseen flows.

| Model | Precision | Recall | F1 | ROC-AUC | Average precision |
|---|---:|---:|---:|---:|---:|
| Majority | .5506 | 1.0000 | .7102 | .5000 | .5506 |
| Logistic regression | .8029 | .9302 | .8619 | .9559 | .9666 |

Logistic regression confusion matrix (actual rows, predicted columns; class order 0,1): [[26647,10353],[3165,42167]]. Random forest did not complete within the execution limit. Results are not overlap-excluded. scikit-learn 1.8.0.
