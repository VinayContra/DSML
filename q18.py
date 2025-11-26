import pandas as pd

df=pd.read_csv("House Data.csv")

print(df['price'])

df["price"] = df["price"].str.extract(r'(\d+)')[0]
df["price"] = pd.to_numeric(df["price"], errors="coerce")
print(df['price'])
cat="district"
quant="price"
summary=df.groupby(cat)[quant].agg(['mean','max','min','var','std'])
print(summary)

df["GrossSquareMeters"]=df["GrossSquareMeters"].str.extract(r'(\d+)')[0]
df["GrossSquareMeters"]=pd.to_numeric(df["GrossSquareMeters"],errors="coerce")
c="address"
q="GrossSquareMeters"
s=df.groupby(c)[q].agg('mean','median')
print(s)



