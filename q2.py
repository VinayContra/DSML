import pandas as pd
df=pd.read_csv("Telecom_Churn.csv")

print("Minimum:")
print(df.min(numeric_only=True))

print("Maximum")
print(df.max(numeric_only=True))

print("Mean")
print(df.mean(numeric_only=True))

print("\n Range")
print(df.max(numeric_only=True)-df.min(numeric_only=True))

print("\n Std Dev")
print(df.std(numeric_only=True))

print("\n var")
print(df.var(numeric_only=True))

print("\n 25th Percentile")
print(df.quantile(0.25,numeric_only=True))

