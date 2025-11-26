import pandas as pd
import matplotlib.pyplot as plt

iris=pd.read_csv("IRIS.csv")
print("\n Iris Dataset Loaded Successfully")
nums_cols=iris.select_dtypes(include=['float64','int64'])
plt.figure(figsize=(12,8),edgecolor='red')
nums_cols.boxplot()
plt.title("Boxplot of Iris Dataset Features")
plt.ylabel("Values (cm)")
plt.xticks()  # ye jo hai for the names at bottom jisse usko rotate kr rhe
plt.show()

print(nums_cols.describe())







