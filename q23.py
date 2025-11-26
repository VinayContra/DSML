from collections import Counter
import pandas as pd
from math import log2
#https://claude.ai/share/c367c630-2fbe-4395-9b2e-261fced612b3

df = pd.DataFrame({
    "Age": ["Young","Young","Middle","Old","Old","Old","Middle",
            "Young","Young","Old","Young","Middle","Middle","Old"],
    "Income":["High","High","High","Medium","Low","Low","Low",
              "Medium","Low","Medium","Medium","Medium","High","Medium"],
    "Married":["No","No","No","No","Yes","Yes","Yes",
               "No","Yes","Yes","Yes","No","Yes","No"],
    "Health":["Fair","Good","Fair","Fair","Fair","Good","Good",
              "Fair","Fair","Fair","Good","Good","Fair","Good"],
    "Class":["No","No","Yes","Yes","Yes","No","Yes",
             "No","Yes","Yes","Yes","Yes","Yes","No"]
})

data=df.to_dict(orient="records")

def entropy(values):
    total=len(values)
    counts=Counter(values)
    ent=0.0
    for c in counts.values():
        p=c/total
        ent-=p*log2(p)
    return ent

def info_gain(dataset,attribute,target="Class"):
    total=len(dataset)
    base=entropy([row[target] for row in dataset])

    groups={}
    for row in dataset:
        key=row[attribute]
        groups.setdefault(key,[]).append(row)

    weight=0.0
    for val,subset in groups.items():
        w=len(subset)/total
        ent=entropy([row[target] for row in subset])
        weight+=w*ent
    return base-weight

IG=info_gain(data,"Age")
print(entropy(df["Class"]))
print(IG)








