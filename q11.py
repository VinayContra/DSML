import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file directly as a DataFrame
iris = pd.read_csv("IRIS.csv")

print("Iris dataset loaded successfully")

# 1. Feature and its types
print("\nFeature and their types:\n")
for col in iris.columns:
    print(f"{col} --> {iris[col].dtype}")


num_cols=iris.select_dtypes(include=['float64', 'int64']).columns
for col in num_cols:
    plt.figure()
    plt.hist(iris[col].dropna(), bins=20,edgecolor='red')
    plt.title(f"Histogram of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.show()

