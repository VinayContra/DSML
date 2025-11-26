import pandas as pd

df=pd.read_csv("IRIS.csv")

print(df['species'].unique())

list=df['species'].unique()

for i in list:
    print(f"Stat for {i}")

    specificRow=df[df['species']==i]
    print(specificRow.describe())