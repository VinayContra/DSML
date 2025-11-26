import pandas as pd

df=pd.read_csv("Covid Vaccine Statewise.csv")

print(df.describe())

print(df.columns)


male=df['Male(Individuals Vaccinated)'].sum()
print(male)

female=df['Female(Individuals Vaccinated)'].sum()
print(female)
