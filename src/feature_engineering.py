import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion
from data_preprocessing import clean_text, normal

NEGASI={"tidak","tak","bukan","belum","jangan","tanpa","kurang","gak","ga","nggak","enggak"}
def tandai_negasi(t):
    """Token setelah kata negasi diberi awalan neg_ (kata negasinya tetap ada)."""
    out, neg = [], False
    for w in clean_text(t).split():
        out.append("neg_"+w if neg else w); neg = w in NEGASI
    return " ".join(out)
def normal_negasi(t): return tandai_negasi(normal(t))
def panjang(s):
    return np.array([[len(clean_text(t).split()), len(t), t.count("!"), t.count("?")] for t in s], float)
def word(pre=clean_text): return TfidfVectorizer(preprocessor=pre, sublinear_tf=True)
def char(pre=clean_text): return TfidfVectorizer(preprocessor=pre, sublinear_tf=True, analyzer="char_wb", ngram_range=(2,5))
def union(w=clean_text,c=clean_text): return FeatureUnion([("word",word(w)),("char",char(c))])
