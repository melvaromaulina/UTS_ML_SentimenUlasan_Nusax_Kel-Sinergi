import re

def clean_text(t):
    t=str(t).lower()
    for p in [r"https?://\S+|www\.\S+", r"[@#]\w+", r"\d+", r"[^a-z\s]"]: t=re.sub(p," ",t)
    return re.sub(r"\s+"," ",t).strip()

SLANG={"gak":"tidak","ga":"tidak","nggak":"tidak","enggak":"tidak","gk":"tidak","tdk":"tidak","yg":"yang","dgn":"dengan",
 "bgt":"banget","bngt":"banget","udah":"sudah","udh":"sudah","sdh":"sudah","blm":"belum","jg":"juga","aja":"saja","tp":"tapi",
 "dr":"dari","krn":"karena","karna":"karena","bs":"bisa","utk":"untuk","sm":"sama","pake":"pakai","tpt":"tempat","bgs":"bagus"}
def normal(t): return " ".join(SLANG.get(w,w) for w in clean_text(t).split())
