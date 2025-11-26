import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# df=pd.read_csv('Titanic.csv')

df=(sns.load_dataset('titanic'))

print(df)

# print(df['survived'].count())

plt.figure(figsize=(6,4))
sns.countplot(data=df,x='sex',hue='survived')
plt.title("Survival count by gender")
plt.show()

plt.figure(figsize=(8,8))
plt.hist(df['age'].dropna(),bins=30,edgecolor='red')
plt.title("Age distribution")
plt.show()

plt.figure(figsize=(7,5))
sns.boxplot(data=df,x='pclass',y='age')
plt.title("Age vs Classes")
plt.show()









