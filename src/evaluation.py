import re, json, time, tempfile, numpy as np, pandas as pd, matplotlib.pyplot as plt, sklearn
from sklearn.metrics import f1_score, recall_score
from models import buat
SEED=42
BASE="https://raw.githubusercontent.com/IndoNLP/nusax/main/datasets/sentiment/indonesian/"
dev=pd.concat([pd.read_csv(BASE+"train.csv"),pd.read_csv(BASE+"valid.csv")],ignore_index=True)
X,y=dev.text,dev.label
from sklearn.metrics import classification_report, ConfusionMatrixDisplay, roc_auc_score
LABELS=["negative","neutral","positive"]
test=pd.read_csv(BASE+"test.csv"); Xt,yt=test.text,test.label
FINAL="char+panjang+SVM"; P={"c__C":0.3,"c__class_weight":"balanced","v__char__ngram_range":(2,5)}
model=buat(FINAL).set_params(**P).fit(X,y); base=buat("Baseline (kata+LR)").fit(X,y)
pred=model.predict(Xt); pb=base.predict(Xt); print(FINAL,P,"| test:",len(test))
rows=[]; rng=np.random.default_rng(SEED); idx=[rng.integers(0,len(yt),len(yt)) for _ in range(2000)]
for n,m,p in [("Baseline (kata+LR)",base,pb),("Final (char+panjang+SVM)",model,pred)]:
    r=classification_report(yt,p,output_dict=True); s=m.decision_function(Xt) if hasattr(m,"decision_function") else m.predict_proba(Xt)
    boot=[f1_score(yt.values[i],p[i],average="macro") for i in idx]
    rows.append({"model":n,"accuracy":r["accuracy"],"precision":r["macro avg"]["precision"],"recall":r["macro avg"]["recall"],"f1":r["macro avg"]["f1-score"],
      "ci_bawah":np.percentile(boot,2.5),"ci_atas":np.percentile(boot,97.5),"roc_auc":np.mean([roc_auc_score(yt==l,s[:,i]) for i,l in enumerate(m.classes_)])})
ev=pd.DataFrame(rows); ev.to_csv("m7_test.csv",index=False)
diff=[f1_score(yt.values[i],pred[i],average="macro")-f1_score(yt.values[i],pb[i],average="macro") for i in idx]
print("selisih final - baseline, CI 95%:",np.percentile(diff,[2.5,97.5]).round(4))
pk=pd.DataFrame(classification_report(yt,pred,output_dict=True)).T.loc[LABELS].reset_index().rename(columns={"index":"kelas"}); pk.to_csv("m7_per_kelas.csv",index=False)
