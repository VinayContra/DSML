import pandas as pd

df=pd.read_csv("Covid Vaccine Statewise.csv")
print(df.describe())


firstDose=df.groupby('State')['First Dose Administered'].sum()
print(firstDose)


secondDose=df.groupby('State')['Second Dose Administered'].sum()

print(secondDose)