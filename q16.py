import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=sns.load_dataset('titanic')

print(df.columns)

plt.figure(figsize=(8,8))
plt.hist(df['fare'].dropna(),bins=30,edgecolor='red')
plt.title("Dist of ticket fare")
plt.xlabel("Fare")
plt.ylabel("No of Passengers")
plt.show()


