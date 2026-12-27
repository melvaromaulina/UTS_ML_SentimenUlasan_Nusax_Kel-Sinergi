import re, json, numpy as np, pandas as pd, matplotlib.pyplot as plt, seaborn as sns, sklearn
from sklearn.feature_selection import SelectKBest, chi2
BASE="https://raw.githubusercontent.com/IndoNLP/nusax/main/datasets/sentiment/indonesian/"
dev=pd.concat([pd.read_csv(BASE+"train.csv"),pd.read_csv(BASE+"valid.csv")],ignore_index=True)
X,y=dev["text"],dev["label"]; LABELS=["negative","neutral","positive"]

