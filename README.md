# Machine Learning-Based Network Intrusion Detection

## Research question
How do logistic regression and random forest compare on binary network intrusion classification using the official UNSW-NB15 training and test partitions?

Status: implementation starter; experiments not yet executed.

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
The official split is not evidence of temporal or cross-network generalization. Synthetic traffic, dataset artifacts, class imbalance and possible duplicate flows limit external validity. No performance or novelty claims are made before execution and review.


**Verification note:** Numerical results in prior project notes require independent rerun against the supplied dataset before being cited as verified findings.

## Evaluation protocol and reporting

The experiment compares a majority baseline, balanced logistic regression and balanced random forest. Preprocessing is fitted exclusively on training data. Before running, verify partition provenance against the original dataset distribution: local copies may have misleading filenames. Record row counts, class distributions, file hashes and library versions.

Save the JSON output using `python evaluate.py TRAIN.csv TEST.csv > results.json`. Report precision, recall, F1, ROC-AUC, average precision and confusion matrices for all three models. Check exact feature overlap between partitions before interpreting generalization. No numerical findings are claimed until the experiment has been executed and reviewed.
