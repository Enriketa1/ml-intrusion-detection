import argparse
import json
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import precision_score, recall_score, f1_score, roc_auc_score, average_precision_score, confusion_matrix

def load(path):
    df = pd.read_csv(path)
    y = pd.to_numeric(df["label"], errors="raise")
    if set(y.unique()) != {0, 1}:
        raise ValueError("Expected both binary classes")
    return df.drop(columns=["id", "label", "attack_cat"], errors="ignore"), y

def main():
    p = argparse.ArgumentParser()
    p.add_argument("train")
    p.add_argument("test")
    args = p.parse_args()
    X, y = load(args.train)
    T, z = load(args.test)
    if set(X.columns) != set(T.columns):
        raise ValueError("Feature schema mismatch")
    T = T[X.columns]
    numeric = X.select_dtypes(include="number").columns.tolist()
    categorical = [c for c in X.columns if c not in numeric]
    models = {
        "majority": DummyClassifier(strategy="most_frequent"),
        "logistic": LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42),
        "random_forest": RandomForestClassifier(n_estimators=100, class_weight="balanced", random_state=42, n_jobs=-1),
    }
    results = {}
    for name, model in models.items():
        prep = ColumnTransformer([
            ("num", Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), numeric),
            ("cat", Pipeline([("impute", SimpleImputer(strategy="most_frequent")), ("encode", OneHotEncoder(handle_unknown="ignore"))]), categorical),
        ])
        pipe = Pipeline([("preprocess", prep), ("model", model)])
        pipe.fit(X, y)
        pred = pipe.predict(T)
        prob = pipe.predict_proba(T)[:, 1]
        results[name] = dict(precision=precision_score(z,pred,zero_division=0), recall=recall_score(z,pred,zero_division=0), f1=f1_score(z,pred,zero_division=0), roc_auc=roc_auc_score(z,prob), average_precision=average_precision_score(z,prob), confusion_matrix=confusion_matrix(z,pred,labels=[0,1]).tolist())
    print(json.dumps({"train_rows":len(X),"test_rows":len(T),"metrics":results},indent=2))

if __name__ == "__main__":
    main()
