import argparse,json
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score,recall_score,f1_score,roc_auc_score,average_precision_score,confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.dummy import DummyClassifier
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
p=argparse.ArgumentParser()
p.add_argument("train")
p.add_argument("test")
args=p.parse_args()
a=pd.read_csv(args.train)
b=pd.read_csv(args.test)
y=a.label
z=b.label
X=a.drop(columns=["id","label","attack_cat"])
T=b.drop(columns=["id","label","attack_cat"])
h=pd.util.hash_pandas_object(X,index=False)
k=pd.util.hash_pandas_object(T,index=False)
keep=~k.isin(h)
num=X.select_dtypes(include="number").columns.tolist()
cat=[c for c in X if c not in num]
prep=ColumnTransformer([("num",make_pipeline(SimpleImputer(strategy="median"),StandardScaler()),num),("cat",make_pipeline(SimpleImputer(strategy="most_frequent"),OneHotEncoder(handle_unknown="ignore")),cat)])
A=prep.fit_transform(X)
B=prep.transform(T)
out={}
for name,m in [("baseline",DummyClassifier(strategy="most_frequent")),("logistic",LogisticRegression(max_iter=1000,class_weight="balanced",random_state=42)),("forest",RandomForestClassifier(n_estimators=15,max_depth=15,class_weight="balanced",random_state=42,n_jobs=2))]:
    m.fit(A,y)
    pred=m.predict(B)
    prob=m.predict_proba(B)[:,1]
    out[name]={}
    for label,mask in [("full",np.ones(len(z),dtype=bool)),("nonoverlap",keep.to_numpy())]:
        t=z[mask]; q=pred[mask]; s=prob[mask]
        out[name][label]=dict(n=len(t),precision=precision_score(t,q,zero_division=0),recall=recall_score(t,q),f1=f1_score(t,q),auc=roc_auc_score(t,s),ap=average_precision_score(t,s),matrix=confusion_matrix(t,q).tolist())
print(json.dumps(out,indent=2))
