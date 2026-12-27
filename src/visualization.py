import re, json, time, tempfile, numpy as np, pandas as pd, matplotlib.pyplot as plt, sklearn
from sklearn.metrics import classification_report, ConfusionMatrixDisplay, roc_auc_score
from evaluation import yt, pred, pb, LABELS
fig,ax=plt.subplots(1,2,figsize=(9,3.6))
for a,n,p in zip(ax,["Baseline","Final"],[pb,pred]): ConfusionMatrixDisplay.from_predictions(yt,p,labels=LABELS,ax=a,cmap="Blues",colorbar=False); a.set_title(n+" (test)")
plt.tight_layout(); plt.savefig("fig_m7_cm.png",dpi=170); plt.show()
