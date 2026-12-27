import re, json, numpy as np, pandas as pd, matplotlib.pyplot as plt, seaborn as sns, sklearn
from sklearn.feature_selection import SelectKBest, chi2
from feature_engineering import union
BASE="https://raw.githubusercontent.com/IndoNLP/nusax/main/datasets/sentiment/indonesian/"
dev=pd.concat([pd.read_csv(BASE+"train.csv"),pd.read_csv(BASE+"valid.csv")],ignore_index=True)
X,y=dev["text"],dev["label"]; LABELS=["negative","neutral","positive"]
u=union(); M=u.fit_transform(X); sel=SelectKBest(chi2,k=2000).fit(M,y); nama=u.get_feature_names_out()
urut=np.argsort(np.nan_to_num(sel.scores_))
d=pd.DataFrame({"dipertahankan_skor_tertinggi":[repr(nama[i]) for i in urut[::-1][:15]],"dibuang_skor_terendah":[repr(nama[i]) for i in urut[:15]]})
keep=nama[sel.get_support()]
print("dipertahankan word:",sum(s.startswith("word__") for s in keep),"char:",sum(s.startswith("char__") for s in keep),"dari total",len(nama))
d.to_csv("m3_fitur_terpilih.csv",index=False); d

