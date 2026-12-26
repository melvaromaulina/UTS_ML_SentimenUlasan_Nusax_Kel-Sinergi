import warnings; warnings.filterwarnings("ignore", message="Unknown solver options")
import re, json, time, tempfile, numpy as np, pandas as pd, matplotlib.pyplot as plt, sklearn
from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.preprocessing import FunctionTransformer, MaxAbsScaler
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.feature_selection import SelectKBest, chi2
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.model_selection import StratifiedKFold, GridSearchCV, cross_validate
from sklearn.metrics import f1_score, recall_score
SEED=42
def bersih(t):
    t=str(t).lower()
    for p in [r"https?://\S+|www\.\S+", r"[@#]\w+", r"\d+", r"[^a-z\s]"]: t=re.sub(p," ",t)
    return re.sub(r"\s+"," ",t).strip()
SLANG={"gak":"tidak","ga":"tidak","nggak":"tidak","enggak":"tidak","gk":"tidak","tdk":"tidak","yg":"yang","dgn":"dengan",
 "bgt":"banget","bngt":"banget","udah":"sudah","udh":"sudah","sdh":"sudah","blm":"belum","jg":"juga","aja":"saja","tp":"tapi",
 "dr":"dari","krn":"karena","karna":"karena","bs":"bisa","utk":"untuk","sm":"sama","pake":"pakai","tpt":"tempat","bgs":"bagus"}
NEGASI={"tidak","tak","bukan","belum","jangan","tanpa","kurang","gak","ga","nggak","enggak"}

def normal(t): return [SLANG.get(w,w) for w in bersih(t).split()]
def p_norm(t): return " ".join(normal(t))
def tandai(t):
    out,neg=[],False
    for w in normal(t): out.append("neg_"+w if neg else w); neg=w in NEGASI
    return " ".join(out)
def panjang(s): return np.array([[len(bersih(t).split()),len(t),t.count("!"),t.count("?")] for t in s],float)
def buat(nama,memory=None):
    if nama=="F6+LR":
        v=FeatureUnion([("word",TfidfVectorizer(preprocessor=tandai,sublinear_tf=True)),("char",TfidfVectorizer(preprocessor=p_norm,sublinear_tf=True,analyzer="char_wb",ngram_range=(2,5)))])
        return Pipeline([("v",v),("sel",SelectKBest(chi2,k="all")),("c",LogisticRegression(max_iter=3000,random_state=SEED))],memory=memory)
    if nama=="BoW uni+bi+LR":
        return Pipeline([("v",CountVectorizer(preprocessor=tandai,ngram_range=(1,2))),("c",LogisticRegression(max_iter=3000,random_state=SEED))],memory=memory)
    if nama=="char+panjang+SVM":
        v=FeatureUnion([("char",TfidfVectorizer(preprocessor=bersih,sublinear_tf=True,analyzer="char_wb",ngram_range=(2,5))),
                        ("len",Pipeline([("f",FunctionTransformer(panjang)),("s",MaxAbsScaler())]))])
        return Pipeline([("v",v),("c",LinearSVC(random_state=SEED))],memory=memory)
    return Pipeline([("v",TfidfVectorizer(preprocessor=bersih,sublinear_tf=True)),("c",LogisticRegression(max_iter=1000,random_state=SEED))])
CW=[None,"balanced"]
GRID={"F6+LR":{"c__C":[0.3,1,3,10,30],"c__class_weight":CW,"sel__k":[5000,"all"]},
      "BoW uni+bi+LR":{"c__C":[0.03,0.1,0.3,1,3],"c__class_weight":CW,"v__ngram_range":[(1,1),(1,2)]},
      "char+panjang+SVM":{"c__C":[0.03,0.1,0.3,1,3],"c__class_weight":CW,"v__char__ngram_range":[(2,4),(2,5)]}}
outer=StratifiedKFold(5,shuffle=True,random_state=SEED); inner=StratifiedKFold(5,shuffle=True,random_state=SEED+1)
